"""Compare five opening strategies over ten consecutive Paper Trail layouts."""
import argparse
import csv
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

from replayability import DRIVER, GAME
from route_reports import REPORT

PLANS = ('direct', 'branch', 'ledger', 'offline', 'clerk')


def compare(args):
    seed, dest = args
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page()
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.add_init_script('window.requestAnimationFrame=()=>0')
        page.route('http://localhost/**', lambda route: route.fulfill(path=GAME))
        page.goto('http://localhost/?playtest=1', timeout=120000)
        data = []
        for plan in PLANS:
            row = page.evaluate(DRIVER, dict(operation=0, routeSeed=seed, plan=plan, hz=30, recover=True))
            raw = page.evaluate(REPORT)
            report = json.loads(raw)
            assert not errors, errors
            if plan == 'direct':
                initial = row['fingerprint']
            assert row['fingerprint'] == initial, 'scenario drift'
            if row['outcome'] == 'won':
                assert report['extracted'] and report['route']['actions'][-1][3] == 'X'
            run = {k: row[k] for k in ('scenario', 'fingerprint', 'plan', 'origin', 'exit', 'outcome',
                                      'leg', 'time', 'shots', 'hp', 'violations', 'rescued', 'rank')}
            run['approach'] = ' '.join(report['approach'].split())
            run['events'] = ' / '.join(ev[3] for ev in report['decisions'])
            data.append(run)
            (dest / f'{seed}-{plan}.json').write_text(raw+'\n')
            print(seed, plan, run['outcome'], run['time'], run['approach'], flush=True)
        browser.close()
        return data


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--count', type=int, default=10)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(3) as pool:
        rows = [row for group in pool.map(compare, [(75332+i, args.output) for i in range(args.count)])
                for row in group]
    with (args.output / 'paper.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
