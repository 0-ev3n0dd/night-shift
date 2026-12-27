"""Exercise the comparison using the four pairs produced by route_reports.py."""
import argparse
import json
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

from replayability import GAME


def verify(folder):
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page()
        requests, errors = [], []
        page.on('request', lambda r: requests.append(r.url))
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.route('http://localhost/', lambda r: r.fulfill(path=GAME.with_name('playtest.html')))
        page.goto('http://localhost/')
        page.set_default_timeout(4000)
        files = page.locator('input[type=file]')
        review = page.locator('#review')
        slider = page.locator('#cursor')
        for op in range(4):
            first, second = [folder/f'{op}{name}.json' for name in ['direct', 'assignment']]
            files.set_input_files([first, second])
            review.wait_for()
            report = json.loads(second.read_text())
            assert float(slider.input_value()) == report['elapsed']
            assert 'END' in page.locator('.runTitle').first.inner_text()
            page.locator('.runTitle input').last.uncheck()
            page.locator('select').last.select_option(value=str(report['completed']))
            assert page.locator('.runTitle input').last.is_checked()
            assert float(slider.input_value()) == report['completed']
            assert report['room'] in page.locator('.runTitle').last.inner_text()
            slider.press('Home')
            assert float(slider.input_value()) == 0
            slider.press('End')
            assert float(slider.input_value()) == report['elapsed']
        for w in [375, 768, 1440]:
            page.set_viewport_size({'width': w, 'height': 900})
            assert page.evaluate('document.body.scrollWidth<=innerWidth'), w
            page.locator('#trace').hover()
            assert page.locator('#place').is_visible()

        def load(variant):
            files.set_input_files([dict(name='run.json', mimeType='application/json', buffer=first.read_bytes()),
                                   dict(name='test.json', mimeType='application/json',
                                              buffer=json.dumps(variant).encode())])

        route = dict(report['route'], checks=[[1, 480, 1700, .4]], opens=1)
        load(dict(report, route=route, blocks=[dict(start=3, seconds=.3, x=480, y=1700, room='SECURITY')]))
        review.wait_for()
        menu = page.locator('select').last
        assert 'Door stop' in menu.inner_text() and 'Map · 0.4 s' in menu.inner_text()
        for t in ['1', '3']:
            menu.select_option(value=t)
            assert slider.input_value() == t
        for bad in [dict(points=[]), dict(points=[[0, -10, 38]]), dict(rooms=[]),
                    dict(actions=[[1, 3, 1, 'other']]), dict(checks=[[1, 2, 3, -1]])]:
            load(dict(report, route=dict(route, **bad)))
            page.get_by_text('Choose two valid Night Shift playtest reports.').wait_for()
            assert not review.is_visible()
        load(dict(report, version=89))
        page.locator('table').wait_for()
        assert not review.is_visible()
        assert requests == ['http://localhost/'] and not errors, (requests, errors)
        browser.close()
        print('Four route pairs, event jumps, compact layout, invalid input and legacy reports passed.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    verify(parser.parse_args().folder)
