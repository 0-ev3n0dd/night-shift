"""Matched Paper Trail openings with ordinary gameplay and HUD lead selection."""
import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

from replayability import DRIVER, GAME
from route_reports import REPORT


def run(group):
    seed, entry, examples = group
    rows = []
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.add_init_script('window.requestAnimationFrame=()=>0')
        page.route('http://localhost/**', lambda route: route.fulfill(path=GAME))
        page.goto('http://localhost/' + ('?playtest=1' if examples else ''), timeout=120000)
        for name in ('dispatch', 'security'):
            a = page.evaluate(DRIVER, dict(operation=0, routeSeed=seed, plan=name,
                                           hz=30, recover=True, entrance=entry))
            assert not errors, errors
            b = page.evaluate("""()=>({shift:stats.branch.inquiry.kind,
              decisions:stats.branch.events.map(e=>e.title).join(' / '),
              proof:stats.receipt.match||stats.receipt.proof||'',
              finalExit:stats.receipt.out||stats.receipt.bill.exit})""")
            if examples:
                (examples / f'{seed}-{name}.json').write_text(page.evaluate(REPORT)+'\n')
            assert a['outcome'] != 'won' or b['proof']
            row = {k: a[k] for k in ('scenario','entry','fingerprint','plan','outcome','time','shots','hp','leg')}
            rows.append({**row, **b})
            print(seed, name, a['entry'], b['shift'], a['outcome'], a['time'], a['leg'], flush=True)
        assert rows[0]['fingerprint'] == rows[1]['fingerprint']
        browser.close()
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--examples', type=Path, help='Replay just the two illustrated shifts and export local reports')
    args = parser.parse_args()
    if args.examples:
        args.examples.mkdir(parents=True, exist_ok=True)
    starts = [(75332+i, (7,3,8,2,6)[i%5], args.examples)
              for i in ([5, 6] if args.examples else range(25))]
    with ProcessPoolExecutor(3) as pool, args.output.open('w', newline='') as out:
        writer = None
        for group in pool.map(run, starts):
            if writer is None:
                writer = csv.DictWriter(out, fieldnames=group[0], lineterminator='\n')
                writer.writeheader()
            writer.writerows(group)
            out.flush()
