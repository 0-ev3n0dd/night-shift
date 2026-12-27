"""Run and verify the standalone 90-second desktop check in a focused browser."""
import argparse
import json
from hashlib import sha256
from pathlib import Path
from shutil import which
from tempfile import TemporaryDirectory

from playwright.sync_api import sync_playwright

from desktop_check import GAME, export
from transitions import graphics


def check(browser, path):
    errors, requests = [], []
    page = browser.new_page(viewport={'width': 1280, 'height': 720})
    page.on('pageerror', lambda err: errors.append(str(err)))
    page.on('request', lambda req: requests.append(req.url[:100]))
    page.add_init_script("localStorage.setItem('night-shift-test','unchanged')")
    page.route('http://localhost/', lambda route: route.fulfill(path=path))
    page.goto('http://localhost/', timeout=120000)
    page.bring_to_front()
    page.locator('#begin').click()
    page.locator('#repeat').wait_for(timeout=220000)
    print(page.locator('#bench').inner_text(), flush=True)
    assert not errors, errors
    assert page.locator('#saveBench').is_visible()
    with page.expect_download() as result:
        page.locator('#saveBench').click()
    data = json.loads(result.value.path().read_text())
    assert data['build'] == sha256(GAME.read_bytes()).hexdigest()
    assert data['durationMs'] >= 90000 and data['shots'] >= 10
    metrics = data['frameMs']
    assert metrics['first']['samples'] + metrics['later']['samples'] == metrics['all']['samples']
    assert metrics['rain']['samples'] == metrics['all']['samples']
    assert metrics['gunfire']['samples'] and metrics['night']['samples']
    assert data['resources']['audioFrames'] and not data['resources']['stoppedFrames']
    for period, events in data['stalls'].items():
        assert len(events) <= 5
        gaps = [r['gapMs'] for r in events]
        assert gaps == sorted(gaps, reverse=True)
        for r in events:
            assert r['gapMs'] >= 50 and (r['activeMs'] < 60000) == (period == 'first')
            assert r['callbackMs'] >= r['sceneMs'] + r['simulationMs'] - .01
            assert r['betweenMs'] >= 0
    if data['resources']['worstMs'] >= 50:
        assert max(r['gapMs'] for group in data['stalls'].values() for r in group) == data['resources']['worstMs']
    assert page.evaluate("localStorage.length===1&&localStorage.getItem('night-shift-test')==='unchanged'")
    assert all(url.startswith(('http://localhost/', 'blob:', 'data:')) for url in requests), requests
    page.close()
    return data


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--require-hardware', action='store_true')
    parser.add_argument('--browser', help='Path to the desktop Chrome or Chromium executable')
    parser.add_argument('--displays', action='store_true', help='Also check first frames back from the map and CCTV')
    args = parser.parse_args()
    with TemporaryDirectory() as tmp, sync_playwright() as runner:
        path = Path(tmp)/'check.html'
        export(path, long_session=True, displays=args.displays)
        browser = runner.chromium.launch(executable_path=args.browser or which('chromium'), headless=False)
        desktop = graphics(browser, browser.new_browser_cdp_session(), args.require_hardware)
        data = check(browser, path)
        if args.displays:
            from repeated_views import check as check_displays
            check_displays(data['displays'])
        # Only the local automation output includes browser driver details.
        data['desktop'] = desktop
        args.output.write_text(json.dumps(data, indent=2)+'\n')
        browser.close()
