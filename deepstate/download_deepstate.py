"""Download and store a DeepState battlefield-map snapshot.

Copyright (c) 2026 Walker Rowe. SPDX-License-Identifier: MIT.
Data source: DeepStateMap.Live (https://deepstatemap.live/en).
Concepts, project design, and most code: Walker Rowe.
AI tools were used to review, debug, document, and enhance this work.

DeepState supplies the geometries, labels, classifications and snapshot time;
this program does not independently verify those observations.
"""
from datetime import datetime, timezone
import hashlib
import json
import logging
import os
from pathlib import Path
from urllib.parse import quote_plus

import certifi
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import BulkWriteError
import requests

ROOT = Path(__file__).resolve().parent
URL = "https://deepstatemap.live/api/history/last"
LOG = logging.getLogger("deepstate.download")


class DownloadError(RuntimeError):
    """Safe-to-log validation or configuration guidance."""


def download_snapshot():
    response = requests.get(URL, timeout=(10, 60))
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, dict) or type(data.get("id")) is not int or data["id"] <= 0:
        raise DownloadError("DeepState response lacks a valid snapshot epoch")
    features = data.get("map", {}).get("features")
    if not isinstance(features, list) or not features:
        raise DownloadError("DeepState response contains no snapshot features")
    return data


def snapshot_documents(data):
    """Preserve the existing hash definition, including the snapshot epoch."""
    documents = {}
    for feature in data["map"]["features"]:
        if not isinstance(feature, dict) or feature.get("type") != "Feature":
            raise DownloadError("DeepState snapshot contains a malformed feature")
        document = dict(feature)
        document["epoch_time"] = data["id"]
        encoded = json.dumps(document, sort_keys=True)
        document["doc_hash"] = hashlib.sha256(encoded.encode("utf-8")).hexdigest()
        documents[document["doc_hash"]] = document
    return list(documents.values())


def mongo_client():
    missing = [key for key in ("MONGODB_USER", "MONGODB_PWD", "CLUSTER") if not os.getenv(key)]
    if missing:
        raise DownloadError("Missing MongoDB settings: " + ", ".join(missing))
    uri = "mongodb+srv://{}:{}@{}".format(
        quote_plus(os.environ["MONGODB_USER"]), quote_plus(os.environ["MONGODB_PWD"]),
        os.environ["CLUSTER"],
    )
    return MongoClient(uri, tlsCAFile=certifi.where(), serverSelectionTimeoutMS=30000)


def store_snapshot(collection, epoch, documents):
    indexes = collection.index_information().values()
    if not any(index.get("key") == [("doc_hash", 1)] and index.get("unique") for index in indexes):
        raise DownloadError("MongoDB geodata requires its existing unique doc_hash index")
    inserted = 0
    duplicates = 0
    try:
        result = collection.insert_many(documents, ordered=False)
        inserted = len(result.inserted_ids)
    except BulkWriteError as exc:
        details = exc.details
        errors = details.get("writeErrors", [])
        if (not errors or any(error.get("code") != 11000 for error in errors)
                or details.get("writeConcernErrors")):
            # Never print raw driver errors or source documents in Actions logs.
            raise DownloadError("MongoDB snapshot insertion failed; analysis must not run") from None
        inserted = details.get("nInserted", 0)
        duplicates = len(errors)
    expected_hashes = [document["doc_hash"] for document in documents]
    stored = collection.count_documents({"epoch_time": epoch, "doc_hash": {"$in": expected_hashes}})
    if stored != len(documents):
        raise DownloadError("Downloaded snapshot is not fully stored; analysis must not run")
    LOG.info("Snapshot %s: %s source features verified in MongoDB (%s inserted, %s duplicates)",
             epoch, stored, inserted, duplicates)


def main():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    load_dotenv(ROOT / ".env")
    try:
        data = download_snapshot()
        documents = snapshot_documents(data)
        with mongo_client() as client:
            store_snapshot(client.geodb.geodata, data["id"], documents)
        LOG.info("DeepState download succeeded: source snapshot %s UTC",
                 datetime.fromtimestamp(data["id"], timezone.utc).isoformat())
        return 0
    except DownloadError as exc:
        LOG.error("%s", exc)
    except Exception as exc:
        # Network/driver exceptions can include a credential-bearing URI.
        LOG.error("DeepState download failed (%s); analysis must not run", type(exc).__name__)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
