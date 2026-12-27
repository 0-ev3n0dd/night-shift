"""Record selected branch demonstrations and their matched direct runs in Chromium."""
from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor
from json import loads
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright
from replayability import DRIVER, GAME
from route_reports import REPORT

# These are selected examples of completed alternate paths, not a random sample.
SEEDS = (75336, 76095, 77115, 78051)


def run(args):
    op, dest = args
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.add_init_script('window.requestAnimationFrame=()=>0')
        page.route('http://localhost/**', lambda route: route.fulfill(path=GAME))
        page.goto('http://localhost/?playtest=1', timeout=120000)
        for plan in ('direct', 'branch'):
            row = page.evaluate(DRIVER, dict(operation=op, routeSeed=SEEDS[op], plan=plan,
                                             hz=30, recover=True))
            raw = page.evaluate(REPORT)
            report = loads(raw)
            assert not errors, errors
            start = row['fingerprint'], report['start'], report['entry'], report['task'], report['field']
            if plan == 'direct':
                initial = start
            else:
                assert initial == start, 'different deployments'
                assert report['decisions'] and row['outcome'] == 'won', row['events']
                assert ('VALE', 'SECURITY', 'DISPATCH', 'ROSTER')[op] in report['approach']
            print(op, plan, row['outcome'], row['time'], row['shots'], row['hp'],
                  row['fingerprint'], report['approach'], flush=True)
            (dest / f'{op}-{plan}.json').write_text(raw+'\n')
        browser.close()


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(3) as pool:
        list(pool.map(run, [(i, args.output) for i in (3, 1, 2, 0)]))
