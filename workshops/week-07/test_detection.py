import copy
import json
from pathlib import Path
import unittest

from detect_sfpcm import detect, key, load_journal

E = Path(__file__).parent / 'evidence/20261201T0426Z'


class DetectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.events = json.loads((E / 'siem-sfpcm-high.json').read_text())['events']
        cls.local = load_journal(E / 'journal.jsonl.gz')

    def test_incident_and_baseline(self):
        alerts = {r['id']: r['reasons'] for r in detect(self.events, self.local)}
        for i in [175254, 175272, 175273]:
            self.assertIn('no_exact_local_counterpart', alerts[i])
            self.assertIn('receipt_lag_gt_300s', alerts[i])
        self.assertIn('above_source_thermal_invariant_52.2C', alerts[175273])
        self.assertIn('temperature_step_gt_20C_within_120s', alerts[175273])
        for i in [160961, 160962]:
            self.assertEqual(alerts[i], ['command_requires_approval_review'])

    def test_no_artificial_alert_for_matched_normal_temperature(self):
        e = copy.deepcopy(next(e for e in self.events if e['id'] == 175272))
        e['received'] = __import__('detect_sfpcm').timestamp(e['ts'])
        local = dict(e)
        self.assertEqual(detect([e], [local]), [])

    def test_other_system_ignored(self):
        e = dict(self.events[0], system='PSI')
        self.assertEqual(detect([e], []), [])

    def test_historical_scenario_not_exonerated(self):
        alerts = {r['id']: r['reasons'] for r in detect(self.events, self.local)}
        self.assertIn('no_exact_local_counterpart', alerts[116177])

    def test_flat_and_nested_schemas_match(self):
        e = next(e for e in self.events if e['id'] == 160962)
        self.assertIn(key(e), {key(e) for e in self.local})


if __name__ == '__main__':
    unittest.main()
