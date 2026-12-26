"""Separate the Step 78 architecture and lighting changes in disposable pages."""
import argparse
import json
from hashlib import sha256
from pathlib import Path
from shutil import which
from statistics import median
from tempfile import TemporaryDirectory

from playwright.sync_api import sync_playwright

from transitions import CYCLE, INIT, STAGES, graphics, open_build


def variants(before, after, tmp):
    # Architecture includes doors, roofs, grilles, freight and bay markings.
    # Lighting includes room illumination, thresholds and CCTV visibility.
    old, new = before.read_text(), after.read_text()
    cuts = ['function drawFreightPads(', 'function stageLights(', ' yardRoad(onScreen);',
            'stageLights(', ' floorTotes(scenery', ' // Only the inspected leaf']
    def parts(html):
        offsets = [0]
        for cut in cuts:
            offsets.append(html.index(cut, offsets[-1]))
        return [html[a:b] for a, b in zip(offsets, offsets[1:]+[None])]

    layers = [parts(old), parts(new)]
    result = {'baseline': before, 'both': after}
    for name, i in [('architecture', 1), ('lighting', 0)]:
        path = tmp / (name + '.html')
        path.write_text(''.join(layers[i if k % 2 else 1-i][k] for k in range(len(cuts)+1)))
        result[name] = path
    return result


def measure(browser, paths, output, require_hardware):
    report = dict(device=graphics(browser, browser.new_browser_cdp_session(), require_hardware),
                  builds={key: sha256(path.read_bytes()).hexdigest() for key, path in paths.items()}, runs=[])
    pages, errors = {}, []
    for name, path in paths.items():
        pages[name] = open_build(browser, path)
        pages[name].on('pageerror', lambda error: errors.append(str(error)))
    order = ['baseline', 'architecture', 'both', 'lighting']
    for turn, names in enumerate([order, order[::-1]]):
        states = []
        for name in names:
            page = pages[name]
            page.bring_to_front()
            if not turn:
                page.evaluate(INIT, False)
                page.evaluate(STAGES)
            sample = page.evaluate(CYCLE, 60)
            assert not errors, errors
            states.append(sample['scene'])
            combat = sample['combat']
            report['runs'].append(dict(turn=turn, variant=name, **combat))
            gaps = sorted(combat['gaps'])
            print(turn, name, round(median(gaps), 2), round(gaps[56], 2),
                  {key: round(median(row[key] for row in combat['stages']), 2)
                   for key in ('simulation', 'structures', 'architecture', 'patrol', 'callback', 'remaining')},
                  flush=True)
        assert all(state == states[0] for state in states), 'Combat diverged'
        output.write_text(json.dumps(report, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('step77', type=Path)
    parser.add_argument('step78', type=Path)
    parser.add_argument('--require-hardware', action='store_true')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    with TemporaryDirectory() as tmp, sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'), headless=False)
        measure(browser, variants(args.step77, args.step78, Path(tmp)), args.output, args.require_hardware)
        browser.close()
