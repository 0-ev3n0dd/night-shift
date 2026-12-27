"""Replay the same firefight with and without the final night vision composite."""
import argparse
import csv
from hashlib import sha256
from pathlib import Path
from shutil import which
from statistics import median

from playwright.sync_api import sync_playwright

from transitions import CYCLE, GAME, INIT, graphics, open_build


# Change only presentation. Disabling the goggles would also change the weapon
# light, exposure, detection and the simulation under comparison.
CONTROL = """skip=>{
 const paint=intensify;
 window.passes=0;
 intensify=()=>{
  passes++;
  if(!skip)paint()
 }
}"""


def measure(runner, args):
    rows = []
    state = device = None
    print('Build', sha256(args.build.read_bytes()).hexdigest(), flush=True)
    for pair in range(2):
        browser = runner.chromium.launch(executable_path=args.browser or which('chromium'), headless=False)
        info = graphics(browser, browser.new_browser_cdp_session(), args.require_hardware)
        if device is not None and info != device:
            raise ValueError('Renderer changed')
        device = info
        for turn in range(2):
            skip = bool(pair ^ turn)
            page = open_build(browser, args.build)
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.bring_to_front()
            page.evaluate(INIT, False)
            page.evaluate(CONTROL, skip)
            sample = page.evaluate(CYCLE, 240)
            assert not errors and page.evaluate('passes') == 80, errors
            if state is not None and state != sample['scene']:
                raise ValueError('Different simulation checkpoints')
            state = sample['scene']
            gaps = sample['combat']['gaps']
            assert len(gaps) == 240 and min(gaps) > 0
            name = 'control' if skip else 'normal'
            print(pair+1, name, 'median / p95', flush=True)
            for segment, group in [('before', gaps[:79]), ('night', gaps[79:159]), ('after', gaps[159:])]:
                print(segment, round(median(group), 2), round(sorted(group)[(95*len(group)-1)//100], 2), flush=True)
            for frame, gap in enumerate(gaps, 1):
                rows.append((pair+1, turn+1, name, frame, int(80 <= frame < 160), round(gap, 2)))
            page.close()
        browser.close()
    with args.output.open('w', newline='') as out:
        writer = csv.writer(out, lineterminator='\n')
        writer.writerow(['pair', 'order', 'view', 'frame', 'goggles', 'interval_ms'])
        writer.writerows(rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build', type=Path, default=GAME)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--browser')
    parser.add_argument('--require-hardware', action='store_true')
    with sync_playwright() as runner:
        measure(runner, parser.parse_args())
