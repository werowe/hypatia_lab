"""Downloader failure/retry regressions; no live API or database calls."""
import copy
import hashlib
import json
import unittest
from unittest.mock import MagicMock, patch

from pymongo.errors import BulkWriteError
import requests

import download_deepstate as downloader

FEATURE = {"type": "Feature", "geometry": {"type": "Point", "coordinates": [35, 49]},
           "properties": {"name": "test source feature"}}
SNAPSHOT = {"id": 1796591855, "map": {"features": [FEATURE]}}


class DownloadTests(unittest.TestCase):
    def setUp(self):
        configure_logging = patch.object(downloader.logging, 'basicConfig')
        configure_logging.start()
        self.addCleanup(configure_logging.stop)

    def collection(self):
        collection = MagicMock()
        collection.index_information.return_value = {
            "existing_hash_index": {"key": [("doc_hash", 1)], "unique": True}}
        collection.insert_many.return_value.inserted_ids = ["id"]
        collection.count_documents.return_value = 1
        return collection

    def test_hash_remains_compatible_with_existing_snapshots(self):
        data = copy.deepcopy(SNAPSHOT)
        documents = downloader.snapshot_documents(data)
        legacy = dict(FEATURE, epoch_time=SNAPSHOT["id"])
        expected = hashlib.sha256(json.dumps(legacy, sort_keys=True).encode()).hexdigest()
        self.assertEqual(documents[0]["doc_hash"], expected)
        self.assertEqual(data, SNAPSHOT)
        collection = self.collection()
        downloader.store_snapshot(collection, SNAPSHOT["id"], documents)
        self.assertEqual(collection.count_documents.call_args.args[0]["epoch_time"], SNAPSHOT["id"])

    def test_already_stored_snapshot_is_a_successful_retry(self):
        collection = self.collection()
        collection.insert_many.side_effect = BulkWriteError({
            "nInserted": 0, "writeErrors": [{"code": 11000}], "writeConcernErrors": []})
        with self.assertLogs(downloader.LOG, level='INFO') as logs:
            downloader.store_snapshot(collection, SNAPSHOT['id'], downloader.snapshot_documents(SNAPSHOT))
        self.assertIn('0 inserted, 1 duplicates', '\n'.join(logs.output))

    def test_nonduplicate_write_errors_and_write_concern_failures_stop_analysis(self):
        for details in (
            {'nInserted': 0, 'writeErrors': [{'code': 121}]},
            {'nInserted': 0, 'writeErrors': [{'code': 11000}], 'writeConcernErrors': [{'code': 64}]},
        ):
            with self.subTest(details=details):
                collection = self.collection()
                collection.insert_many.side_effect = BulkWriteError(details)
                with self.assertRaisesRegex(downloader.DownloadError, 'analysis must not run'):
                    downloader.store_snapshot(collection, SNAPSHOT['id'], downloader.snapshot_documents(SNAPSHOT))

    def test_incomplete_storage_is_not_reported_as_success(self):
        collection = self.collection()
        collection.count_documents.return_value = 0
        with self.assertRaisesRegex(downloader.DownloadError, 'not fully stored'):
            downloader.store_snapshot(collection, SNAPSHOT['id'], downloader.snapshot_documents(SNAPSHOT))

    def test_missing_unique_index_prevents_unsafe_insertion(self):
        collection = self.collection()
        collection.index_information.return_value = {}
        with self.assertRaisesRegex(downloader.DownloadError, 'unique doc_hash'):
            downloader.store_snapshot(collection, SNAPSHOT['id'], downloader.snapshot_documents(SNAPSHOT))
        collection.insert_many.assert_not_called()

    def test_http_failure_exits_nonzero_before_database_access(self):
        with patch.object(downloader.requests, 'get') as get, \
                patch.object(downloader, 'mongo_client') as client, \
                patch.object(downloader, 'load_dotenv'), self.assertLogs(downloader.LOG, level='ERROR'):
            get.return_value.raise_for_status.side_effect = requests.HTTPError('source unavailable')
            self.assertEqual(downloader.main(), 1)
            client.assert_not_called()

    def test_bad_source_payload_is_rejected(self):
        with patch.object(downloader.requests, 'get') as get:
            for data in ({}, {'id': True}, {'id': 1796591855, 'map': {'features': []}}):
                get.return_value.json.return_value = data
                with self.subTest(data=data), self.assertRaises(downloader.DownloadError):
                    downloader.download_snapshot()

    def test_database_failure_never_logs_credentials(self):
        with patch.object(downloader, 'download_snapshot', return_value=SNAPSHOT), \
                patch.object(downloader, 'mongo_client', side_effect=RuntimeError('mongodb://private-password')), \
                patch.object(downloader, 'load_dotenv'), self.assertLogs(downloader.LOG, level='ERROR') as logs:
            self.assertEqual(downloader.main(), 1)
        self.assertNotIn('private-password', '\n'.join(logs.output))


if __name__ == '__main__':
    unittest.main()
