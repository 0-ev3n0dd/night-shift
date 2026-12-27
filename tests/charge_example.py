"""Export the selected Step 140 pair using the game's own voluntary route recorder."""
from json import loads
from shutil import which

from playwright.sync_api import sync_playwright
from replayability import DRIVER, GAME
from route_reports import REPORT

folder = GAME.parent / 'docs/step140'
with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = browser.new_page()
    page.add_init_script("window.requestAnimationFrame=()=>0")
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.route('http://localhost/**', lambda route: route.fulfill(path=GAME))
    page.goto('http://localhost/?playtest=1', timeout=120000)
    for first, order in enumerate(('AB', 'BA')):
        run = page.evaluate(DRIVER, dict(operation=1, plan='direct', hz=30,
                                         pairSeed=65006, firstCharge=first))
        raw = page.evaluate(REPORT)
        report = loads(raw)
        assert report['elapsed'] == run['time'] and report['extracted']
        assert ''.join(a[3] for a in report['route']['actions']) == order+'X'
        assert not errors, errors
        print(order, run['time'], run['shots'], run['fingerprint'], report['route']['actions'])
        (folder / (order+'.json')).write_text(raw+'\n')
    page.route('http://localhost/playtest.html', lambda route: route.fulfill(path=GAME.with_name('playtest.html')))
    page.goto('http://localhost/playtest.html')
    page.locator('input[type=file]').set_input_files([folder/'AB.json', folder/'BA.json'])
    row = page.locator('tr').filter(has_text='Timed crossing').inner_text()
    assert 'A → B' in row and 'B → A' in row and not errors, errors
    assert page.locator('#review').is_visible()
    print(row)
    browser.close()
