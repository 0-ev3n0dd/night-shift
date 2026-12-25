"""Replay Step 63 direct routes or try six optional assignments in a separate folder."""
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from shutil import which
import sys

from playwright.sync_api import sync_playwright
from replayability import DRIVER, GAME
from replay_report import shared_return

ROOT = Path(__file__).resolve().parents[1]
LOG = ROOT / 'docs/step63/trials.js'


def batch(rows, folder, assignments=False):
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page()
        page.add_init_script('window.requestAnimationFrame=()=>0')
        page.route('http://localhost/', lambda route: route.fulfill(path=GAME))
        page.goto('http://localhost/', timeout=120000)
        for baseline in rows:
            trial = dict(baseline, plan='assignment') if assignments else baseline
            r = page.evaluate(DRIVER, trial)
            profile = page.evaluate('schedules[layoutPlan.shift].name')
            assert all(r[k] == baseline[k] for k in ['origin','scenario','exit','entry','holding','rainFrom'])
            new = dict(pair=baseline['pair'],profile=profile,**r)
            new.update(page.evaluate('({task:job.id,room:rooms[job.zone][4],done:job.done,limit:parTime()})'))
            new['overlap'] = shared_return(baseline,r)
            (folder / f"{new['pair']:02}.json").write_text(json.dumps(new))
            print(new['pair'],profile,r['outcome'],r['time'],r['rank'],r['transfer'],r['shift'],r['freightLock'],flush=True)
        browser.close()


def export(base, folder):
    """Keep only comparable measurements in the repository, with traces local."""
    import csv
    from statistics import median

    results = [json.loads((folder / f"{r['pair']:02}.json").read_text()) for r in base]
    fields = ('pair', 'scenario', 'origin', 'entry', 'exit', 'profile', 'outcome', 'time',
              'rank', 'pickup', 'tagAt', 'pings', 'heard', 'transfer', 'shiftStarted',
              'shift', 'dock', 'freightLock', 'diverted', 'overlap')
    compare = ('outcome', 'time', 'rank', 'pickup', 'pings', 'heard', 'transfer', 'shift', 'freightLock')
    with (folder / 'step64.csv').open('w', newline='') as output:
        writer = csv.writer(output, lineterminator='\n')
        writer.writerow([*fields, *('old_' + k for k in compare)])
        for old, current in zip(base, results):
            assert old['pair'] == current['pair'] and current['scenario'] == old['scenario']
            writer.writerow([*(current[key] for key in fields), *(old[k] for k in compare)])
    for rows in [base, results]:
        wins = [r for r in rows if r['outcome'] == 'won']
        print(len(wins), 'extractions, median', median(r['time'] for r in wins),
              'S', sum(r['rank'] == 'S' for r in wins))
        print({key: sum(r[key] for r in rows) for key in
               ['transfer', 'shiftStarted', 'shift', 'dock', 'freightLock', 'diverted', 'pings', 'heard']})
    overlaps = [r['overlap'] for r in results if r['overlap'] is not None]
    print('Median shared return (%)', median(overlaps), 'below 75%', sum(v < 75 for v in overlaps))


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=True)
    if any(folder.glob('*.json')):
        sys.exit('Use a fresh folder to keep the comparisons separate.')
    base = json.loads(LOG.read_text().split('const trials = ')[1].strip().rstrip(';'))[::2]
    if '--assignments' in sys.argv:
        # First Step 63 start for each schedule and each site assignment.
        batch([r for r in base if r['pair'] in (1, 2, 3, 4, 7, 9)], folder, assignments=True)
        sys.exit()
    # Give the expensive west terminal route its own worker.
    with ProcessPoolExecutor(max_workers=4) as pool:
        jobs = [pool.submit(batch,group,folder) for group in [[base[0]],base[1::3],base[2::3],base[3::3]]]
        for job in jobs:
            job.result()
    export(base, folder)
