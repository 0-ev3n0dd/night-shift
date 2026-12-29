"""Compare escorting a loader with asking them to wait. Keep every outcome."""
import argparse
import csv
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright
from replayability import DRIVER, GAME
from route_reports import REPORT


def pair(args):
    game, seed, reports, entry = args
    rows = []
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.add_init_script('window.requestAnimationFrame=()=>0')
        page.route('http://localhost/**', lambda route: route.fulfill(path=game))
        page.goto('http://localhost/?playtest=1', timeout=120000)
        for plan in ('loader', 'rendezvous'):
            data = page.evaluate(DRIVER, dict(operation=0, routeSeed=seed, plan=plan,
                                              hz=30, entrance=entry, recover=True))
            raw = page.evaluate(REPORT)
            assert not errors, errors
            report = json.loads(raw)
            i = report['investigation']
            assert i['firstPin']['name'] == 'Freight worker'
            assert data['outcome'] != 'won' or (i['match'] and report['extracted'])
            if reports:
                (reports / f'{seed}-{plan}.json').write_text(raw+'\n')
            decisions = [event[3] for event in report['decisions']]
            row = {k: data[k] for k in ('scenario', 'fingerprint', 'entry', 'plan', 'outcome',
                                         'leg', 'time', 'shots', 'hp', 'violations')}
            row.update(condition=i['condition'], tip='Worker named bay' in decisions,
                       waited='Loader waiting' in decisions, fled='Loader fled' in decisions,
                       pickup=i['pickup'], verified=i['verified'], proof=i['match'],
                       transfer=i['transfer'], movement=i['movement'], diverted=i.get('diversion'),
                       exit=report['exit'])
            print(seed, plan, row['outcome'], row['time'], row['proof'], flush=True)
            rows.append(row)
        assert rows[0]['fingerprint'] == rows[1]['fingerprint']
        browser.close()
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--entry', type=int, default=2, choices=range(9))
    parser.add_argument('--game', type=Path, default=GAME)
    parser.add_argument('--reports', type=Path)
    args = parser.parse_args()
    if args.reports:
        args.reports.mkdir(parents=True, exist_ok=True)
    groups = [(args.game, seed, args.reports, args.entry) for seed in range(75332, 75342)]
    with ProcessPoolExecutor(3) as pool, args.output.open('w', newline='') as out:
        writer = None
        for rows in pool.map(pair, groups):
            if not writer:
                writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator='\n')
                writer.writeheader()
            writer.writerows(rows)
            out.flush()
