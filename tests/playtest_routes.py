"""Automated comparison only. Human playtest records are collected separately."""
import csv
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright
from replayability import DRIVER, GAME
from timing import LOG


def batch(cases, folder):
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page()
        page.add_init_script('window.requestAnimationFrame=()=>0')
        page.route('http://localhost/', lambda route: route.fulfill(path=GAME))
        page.goto('http://localhost/', timeout=120000)
        for label, case in cases:
            trial = page.evaluate(DRIVER, dict(case, recover=True))
            (folder / (label + '.json')).write_text(json.dumps(trial))
            print(label, trial['outcome'], trial['time'], trial['backsteps'], flush=True)
        browser.close()


def summarize(folder):
    rows = {p.stem: json.loads(p.read_text()) for p in sorted(folder.glob('*.json'))}
    assert len(rows) == 13
    for i in range(4):
        direct = rows[str(i)+'direct']
        assignment = rows[str(i)+'assignment']
        for key in ('fingerprint', 'entry', 'task', 'room', 'field'):
            assert direct[key] == assignment[key], (i, key)
    fields = ('operation', 'scenario', 'plan', 'entry', 'outcome', 'time', 'hp', 'rank',
              'task', 'room', 'started', 'completed', 'field', 'fieldAt', 'limit',
              'tagAt', 'pings', 'transfer', 'fingerprint')
    with (folder / 'step65.csv').open('w', newline='') as output:
        writer = csv.writer(output, lineterminator='\n')
        writer.writerow(['run', *fields, 'backsteps'])
        for label, row in rows.items():
            writer.writerow([label, *(row[k] for k in fields), json.dumps(row['backsteps'])])


def door_cases(base):
    cases = [('stall%02d' % i, dict(base[(i-1)*2 + (i == 16)])) for i in [2, 13, 19, 16, 4]]
    cases[-1][1]['plan'] = 'assignment'
    return cases


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=False)
    base = json.loads(LOG.read_text().split('const trials = ')[1].strip().rstrip(';'))
    cases = door_cases(base)
    for i in (3, 1, 2, 0):
        for plan in ['direct', 'assignment']:
            # Paper Trail pair 21 offers the sleeve and an armed direct return.
            cases.append((str(i) + plan, dict(operation=i, plan=plan, site=base[40]['site'], hz=30)))
    with ProcessPoolExecutor(max_workers=4) as workers:
        jobs = [workers.submit(batch, cases[i::4], folder) for i in range(4)]
        for job in jobs:
            job.result()
    summarize(folder)
