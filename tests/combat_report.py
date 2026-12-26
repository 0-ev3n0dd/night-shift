"""Summarize matched 240-frame comparisons across fresh and reused browser pages."""
import argparse
import csv
import json
from math import isfinite
from pathlib import Path
from statistics import median


def same_desktop(expected, actual, name):
    for field in ('browser', 'renderer', 'driver', 'device', 'canvas', 'hardware'):
        if field not in actual or expected[field] != actual[field]:
            raise ValueError(f'Different or missing {field} in {name}')


def summarize(reports, live=None, require_hardware=False):
    rows = []
    baseline, candidate = [build['build'] for build in reports[0]['pair']]
    if baseline == candidate:
        raise ValueError('Expected two distinct builds')
    if require_hardware and reports[0].get('hardware') is not True:
        raise ValueError('Hardware Canvas 2D unavailable or unconfirmed')
    if live is not None:
        same_desktop(reports[0], live.get('desktop', {}), '90-second check')
        if live.get('build') != candidate or live.get('durationMs', 0) < 90000:
            raise ValueError('Expected a complete 90-second check of the candidate')
    for run, report in enumerate(reports, 1):
        same_desktop(reports[0], report, f'run {run}')
        pair = report['pair']
        if len(pair) != 2 or {p['build'] for p in pair} != {baseline, candidate}:
            raise ValueError(f'Different builds in run {run}')
        first = pair[0]['build'] == baseline
        a, b = pair if first else pair[::-1]
        if not a['cycles'] or len(a['cycles']) != len(b['cycles']):
            raise ValueError(f'Incomplete cycles in run {run}')
        for turn, (left, right) in enumerate(zip(a['cycles'], b['cycles'])):
            if left['scene'] != right['scene']:
                raise ValueError(f'Different combat states in run {run}, cycle {turn+1}')
            row = dict(run=run, cycle=turn+1, first='baseline' if first else 'candidate')
            for label, cycle in [('baseline', left), ('candidate', right)]:
                combat = cycle['combat']
                gaps = combat['gaps']
                if len(gaps) != 240 or 'stages' in combat or not all(isfinite(x) and x > 0 for x in gaps):
                    raise ValueError('Use uninstrumented 240-frame pairs')
                # CYCLE toggles the goggles before one-based frames 80 and 160.
                for name, values in [('all', gaps), ('night', gaps[79:159]), ('day', gaps[:79]+gaps[159:])]:
                    row[f'{label}_{name}_median'] = round(median(values), 2)
                    row[f'{label}_{name}_p95'] = round(sorted(values)[len(values)*95//100-1], 2)
                row[f'{label}_max'] = round(max(gaps), 2)
                row[f'{label}_arrival'] = round(cycle['arrival']['gaps'][0], 2)
            rows.append(row)
            first = not first
    return rows


def print_summary(rows):
    for key in ('all_median', 'all_p95', 'night_p95', 'day_p95', 'max', 'arrival'):
        pairs = [(r['baseline_'+key], r['candidate_'+key]) for r in rows]
        print(key, [round(median(group), 2) for group in zip(*pairs)],
              sum(y < x for x, y in pairs), 'of', len(rows), 'lower')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reports', nargs='+', type=Path, help='First report lists the baseline first')
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--live', type=Path, help='Validate the candidate report from long_session.py')
    parser.add_argument('--require-hardware', action='store_true')
    args = parser.parse_args()
    reports = [json.loads(p.read_text()) for p in args.reports]
    live = json.loads(args.live.read_text()) if args.live else None
    try:
        rows = summarize(reports, live, args.require_hardware)
    except ValueError as error:
        parser.error(str(error))
    print('Builds', [b['build'][:12] for b in reports[0]['pair']], 'hardware', reports[0]['hardware'])
    print_summary(rows)
    for label, first in [('First cycles', True), ('Repeated cycles', False)]:
        group = [r for r in rows if (r['cycle'] == 1) == first]
        if group and len(group) < len(rows):
            print(label)
            print_summary(group)
    if live is not None:
        print('Real clock p95, first minute and later', [live['frameMs'][k]['p95'] for k in ('first', 'later')])
    with args.output.open('w', newline='') as out:
        writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
