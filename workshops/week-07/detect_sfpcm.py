"""Offline SFPCM evidence-consistency detection. No network/control actions.

W2: TEMP.Veles techniques T1692.001 (commands), T0830 (interception),
T0872 (indicator removal). An alert is a discrepancy, not attribution.
"""
import argparse
from datetime import datetime, timezone
import gzip
import json
from pathlib import Path


def timestamp(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00')).timestamp()


def key(e):
    target = e.get('target') or {}
    return (e.get('ts'), e.get('event_type'),
            e.get('target_name', target.get('name')),
            str(e.get('target_value', target.get('value'))))


def detect(events, local_events):
    local = {key(e) for e in local_events}
    alerts = []
    temps = []
    for e in sorted(events, key=lambda e: (e['ts'], e['id'])):
        if e.get('system') != 'SFPCM':
            continue
        reasons = []
        lag = e['received'] - timestamp(e['ts'])
        if lag > 300:
            reasons.append('receipt_lag_gt_300s')
        if (e.get('event_type') in ('protocol.write', 'process.alarm')
                and key(e) not in local):
            reasons.append('no_exact_local_counterpart')
        if e.get('event_type') == 'protocol.write':
            reasons.append('command_requires_approval_review')
        if e.get('target_name') == 'pool_temp_c_x10':
            # emit(process.alarm) uses degrees C, NOT wire register /10.
            # This decoder is restricted to the captured event schema.
            if e.get('event_type') == 'process.alarm':
                value = float(e['target_value'])
                if value > 52.2 + 0.05:
                    reasons.append('above_source_thermal_invariant_52.2C')
                if temps:
                    prev = temps[-1]
                    dt = timestamp(e['ts']) - timestamp(prev['ts'])
                    if 0 < dt <= 120 and value - float(prev['target_value']) > 20:
                        reasons.append('temperature_step_gt_20C_within_120s')
                temps.append(e)
        if reasons:
            alerts.append(dict(id=e['id'], event_time=e['ts'],
                               receipt_time=datetime.fromtimestamp(
                                   e['received'], timezone.utc).isoformat(),
                               receipt_lag_seconds=round(lag, 6), reasons=reasons))
    return alerts


def load_journal(path):
    opener = gzip.open if str(path).endswith('.gz') else open
    events = []
    with opener(path, 'rt') as stream:
        for line in stream:
            row = json.loads(line)
            try:
                e = json.loads(row.get('MESSAGE', ''))
            except (ValueError, TypeError):
                continue
            if isinstance(e, dict) and e.get('system') == 'SFPCM':
                events.append(e)
    return events


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot', type=Path)
    parser.add_argument('journal', type=Path)
    args = parser.parse_args()
    print(json.dumps(detect(json.loads(args.snapshot.read_text())['events'],
                            load_journal(args.journal)), indent=2))
