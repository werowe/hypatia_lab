"""Publication regressions using synthetic history; no network or credentials."""
import json
import ast
import os
from pathlib import Path
import unittest
from unittest.mock import patch, MagicMock

import check_hotspot as notifier
import hotspot_selector as selector
import test_hotspot_notifications as existing

history, FIRST = existing.history, existing.FIRST


class MapPublicationTests(unittest.TestCase):
    run_check = existing.NotificationTests.run_check
    state = existing.NotificationTests.state
    tearDown = existing.NotificationTests.tearDown

    def setUp(self):
        existing.NotificationTests.setUp(self)
        self.output = self.root / "public"
        self.github_output = self.root / "github-output"
        patch.dict(os.environ, {"GITHUB_OUTPUT": str(self.github_output)}).start()

    def prepare(self, frame):
        with patch.object(notifier, "load_history", return_value=frame):
            return notifier.check(prepare_map=self.output)

    def test_prepare_does_not_notify_or_acknowledge_before_deployment(self):
        frame = history(FIRST)
        self.assertEqual(self.prepare(frame), 0)
        self.telegram.assert_not_called()
        self.assertFalse((self.root / ".hotspot_notification_state.json").exists())
        self.assertEqual(self.github_output.read_text(), "publish=true\n")
        self.assertEqual([p.name for p in self.output.iterdir()], ["index.html"])
        page = (self.output / "index.html").read_text()
        for expected in ('scrollWheelZoom: true', 'zoomControl: true', 'L.control.layers',
                         '2026-11-01', '2026-11-05', 'DeepStateMap.Live',
                         'does not independently verify', 'EPSG:3035'):
            self.assertIn(expected, page)
        payload = json.loads(page.split('type="application/json">')[1].split('</script>')[0])
        self.assertAlmostEqual(payload['hotspot']['gain_km2_in_window'], 4, places=5)
        self.assertEqual(set(payload), {'area', 'snapshots', 'hotspot', 'lookback_days', 'min_gain_km2'})
        self.assertEqual(set(payload['snapshots']), {'baseline_date', 'latest_date'})
        notifier.notify_published("https://example.test/deepstate/")
        self.assertEqual(self.telegram.call_count, 1)
        self.assertIn("https://example.test/deepstate/", self.telegram.call_args.args[0])
        self.assertEqual(len(self.state()['alerts']), 1)
        with self.assertRaisesRegex(RuntimeError, 'state changed'):
            notifier.notify_published("https://example.test/deepstate/")
        self.assertEqual(self.telegram.call_count, 1)
        self.github_output.unlink()
        self.prepare(frame)
        self.assertFalse(self.github_output.exists())
        self.assertFalse((self.output / 'index.html').exists())

    def test_no_gain_never_generates_or_sets_publication_output(self):
        with patch('publish_map.generate_map') as generate:
            self.assertEqual(self.prepare(history([('2026-11-05', (), False, False)])), 0)
        generate.assert_not_called()
        self.telegram.assert_not_called()
        self.assertFalse(self.github_output.exists())

    def test_failed_generation_never_notifies_or_acknowledges(self):
        with patch('publish_map.generate_map', side_effect=ValueError('bad geometry')):
            with self.assertRaisesRegex(ValueError, 'bad geometry'):
                self.prepare(history(FIRST))
        self.telegram.assert_not_called()
        self.assertFalse((self.root / '.hotspot_pending_map.json').exists())
        self.assertFalse((self.root / '.hotspot_notification_state.json').exists())
        self.assertFalse(self.github_output.exists())

    def test_failed_post_deployment_send_can_retry(self):
        self.prepare(history(FIRST))
        self.telegram.side_effect = RuntimeError('Delivery failed')
        with self.assertRaises(RuntimeError):
            notifier.notify_published('https://example.test/deepstate/')
        self.assertFalse((self.root / '.hotspot_notification_state.json').exists())
        self.telegram.side_effect = None
        notifier.notify_published('https://example.test/deepstate/')
        self.assertEqual(len(self.state()['alerts']), 1)

    def test_page_whitelists_properties_and_escapes_source_labels(self):
        frame = history(FIRST)
        frame.at[0, 'properties'] = {'name': 'liberated </script><script>alert(1)</script>',
                                     'private': 'test-credential-must-not-leak'}
        with patch.dict(os.environ, {'MONGODB_PWD': 'test-credential-must-not-leak'}):
            self.prepare(frame)
        page = (self.output / 'index.html').read_text()
        self.assertNotIn('test-credential-must-not-leak', page)
        self.assertNotIn('</script><script>alert(1)', page)
        self.assertIn('\\u003c/script>', page)

    def test_mongodb_state_is_durable_and_missing_state_fails_closed(self):
        frame = history(FIRST)
        self.run_check(frame)
        state = self.state()
        client = MagicMock()
        client.__enter__.return_value = client
        collection = client.geodb.hotspot_notifications
        collection.find_one.return_value = {'state': state}
        collection.update_one.return_value.matched_count = 1
        with patch.dict(os.environ, {'HOTSPOT_STATE_BACKEND': 'mongodb'}), \
                patch.object(notifier, 'mongo_client', return_value=client):
            self.telegram.reset_mock()
            self.prepare(frame)
            self.telegram.assert_not_called()
            collection.update_one.assert_called_once()
            collection.find_one.return_value = None
            with self.assertRaisesRegex(RuntimeError, 'Migrate notification state'):
                self.prepare(frame)

    def test_recorded_replay_publishes_without_notifying_or_changing_state(self):
        frame = history(FIRST)
        self.run_check(frame)
        self.telegram.reset_mock()
        ledger = self.root / '.hotspot_notification_state.json'
        before = ledger.read_bytes()
        with patch.object(notifier, 'load_history', return_value=frame), \
                patch.object(notifier, 'prepare_hotspot_comparison', side_effect=AssertionError('Detector must not run')):
            notifier.publish_last_recorded(self.output)
        self.telegram.assert_not_called()
        self.assertEqual(ledger.read_bytes(), before)
        self.assertFalse((self.root / '.hotspot_pending_map.json').exists())
        self.assertEqual(self.github_output.read_text(), 'publish=true\n')
        page = (self.output / 'index.html').read_text()
        payload = json.loads(page.split('type="application/json">')[1].split('</script>')[0])
        self.assertEqual(payload['hotspot'], self.state()['alerts'][-1]['details'])
        self.assertEqual(payload['area'], self.state()['alerts'][-1]['selected_area'])

    def test_recorded_replay_selects_newest_alert_and_excludes_later_snapshots(self):
        from publish_map import generate_recorded_map
        first = history(FIRST)
        self.run_check(first)
        second = history(FIRST + [('2026-11-06', ('A', 'B'), True, True)])
        self.run_check(second)
        later = history(FIRST + [('2026-11-06', ('A', 'B'), True, True),
                                 ('2026-11-07', ('A', 'B', 'T'), True, True)])
        state = self.state()
        state['alerts'].reverse()  # Selection must not depend on list order.
        with patch('publish_map.generate_map') as generate:
            generate_recorded_map(later, state, self.output)
        frame, area, details, _ = generate.call_args.args
        self.assertEqual(int(frame['epoch_time'].max()), int(second['epoch_time'].max()))
        self.assertEqual(str(details['latest_date'].date()), '2026-11-06')
        self.assertAlmostEqual(details['new_gain_km2_in_window'], 1.0, places=5)
        with self.assertRaisesRegex(ValueError, 'No recorded qualifying change'):
            generate_recorded_map(later, {'alerts': []}, self.output)


class NotebookCompatibilityTests(unittest.TestCase):
    def test_notebook_selection_and_measurements_are_preserved(self):
        # Execute just the original selector definitions, never notebook I/O.
        notebook = json.loads(Path(__file__).with_name('time_series_whole_country.ipynb').read_text())
        tree = ast.parse(''.join(notebook['cells'][1]['source']))
        constants = {'LOOKBACK_DAYS', 'HOTSPOT_WINDOW_KM', 'HOTSPOT_STRIDE_KM', 'MIN_GAIN_KM2', 'AREA_CRS'}
        functions = {'_deepstate_status', '_union_status', 'select_weekly_ukrainian_hotspot'}
        tree.body = [node for node in tree.body
                     if (isinstance(node, ast.FunctionDef) and node.name in functions)
                     or (isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)
                         and node.targets[0].id in constants)]
        namespace = vars(selector).copy()
        exec(compile(tree, '<notebook selector>', 'exec'), namespace)
        for key in constants:
            self.assertEqual(namespace[key], getattr(selector, key))
        frame = history(FIRST)
        expected_area, expected = namespace['select_weekly_ukrainian_hotspot'](frame)
        actual_area, actual = selector.select_weekly_ukrainian_hotspot(frame)
        self.assertEqual(expected_area, actual_area)
        for key, value in expected.items():
            self.assertEqual(value, actual[key])


if __name__ == '__main__':
    unittest.main()
