"""A selected, no-fire return compared with its regular control, outside the 50-run sample."""
from argparse import ArgumentParser
import json
from pathlib import Path
from shutil import which
from tempfile import TemporaryDirectory

from playwright.sync_api import sync_playwright

from replayability import DRIVER, GAME
from route_reports import REPORT


def compare(folder):
    folder.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page()
        errors = []
        page.on('pageerror', lambda e: errors.append(e.stack))
        page.add_init_script("window.requestAnimationFrame=()=>0")
        page.route('http://localhost/**', lambda r: r.fulfill(path=GAME))
        page.goto('http://localhost/?playtest=1', timeout=120000)
        paths, runs = [], []
        for plan in ('direct', 'apron'):
            run = page.evaluate(DRIVER, dict(site=47, plan=plan, hz=30))
            print(plan, run['time'], run['outcome'], run['rank'], run['shots'], run['contact'], flush=True)
            assert run['outcome'] == 'won' and run['pickup'] and run['scenario'] == 63083
            raw = page.evaluate(REPORT)
            report = json.loads(raw)
            assert report['extracted'] and report['detected'] == (plan == 'direct')
            assert report['rank'] == run['rank'] and len(raw.encode()) < 100000
            path = folder / (plan + '.json')
            path.write_text(raw)
            paths.append(path)
            runs.append(run)
        direct, apron = runs
        assert direct['fingerprint'] == apron['fingerprint'] and direct['pickup'] == apron['pickup']
        assert not direct['ghost'] and apron['ghost'] and apron['rank'] == 'S'
        assert not apron['shots'] and apron['tagAt'] is None and apron['contact'] is None
        assert not errors, errors
        viewer = browser.new_page(viewport={'width': 1130, 'height': 1000})
        viewer.on('pageerror', lambda e: errors.append(e.stack))
        viewer.route('http://localhost/', lambda r: r.fulfill(path=GAME.with_name('playtest.html')))
        viewer.goto('http://localhost/')
        viewer.locator('input[type=file]').set_input_files(paths)
        viewer.get_by_label('Compare return paths').check(timeout=5000)
        assert 'RETURN' in viewer.locator('#stamp').inner_text()
        viewer.locator('#review').screenshot(path=folder / 'return.png')
        assert not errors, errors
        browser.close()


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, nargs='?')
    args = parser.parse_args()
    with TemporaryDirectory() as temp:
        compare(args.output or Path(temp))
