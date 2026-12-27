"""Load four matched reports from Step 145, then verify event limits and legacy import."""
from json import dumps, loads
from shutil import which
from playwright.sync_api import sync_playwright

from replayability import GAME

folder = GAME.parent / 'docs/step145/runs'
with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = browser.new_page()
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.route('http://localhost/', lambda r: r.fulfill(path=GAME.with_name('playtest.html')))
    page.goto('http://localhost/')
    page.set_default_timeout(5000)
    files = page.locator('input[type=file]')
    for op in range(4):
        pair = [folder / f'{op}-{plan}.json' for plan in ('direct', 'branch')]
        files.set_input_files(pair)
        report = loads(pair[1].read_text())
        row = page.locator('tr').filter(has_text='Approach')
        assert ' '.join(report['approach'].split()) in ' '.join(row.inner_text().split())
        select = page.locator('select').last
        event = report['decisions'][0]
        assert event[3] in select.inner_text()
        select.select_option(value=str(event[0]))
        assert float(page.locator('#cursor').input_value()) == event[0]
        assert page.get_by_label('Compare return paths').is_visible() == (op != 3)
    def send(report):
        def file(name, data):
            return dict(name=name, mimeType='application/json', buffer=dumps(data).encode())
        files.set_input_files([file('base.json', loads(pair[0].read_text())), file('other.json', report)])
    for malformed in ([event]*25, [[1, 12001, 100, 'outside']], [[0, 10, 10, 'X'*65]], 'wrong'):
        send(dict(report, decisions=malformed))
        page.get_by_text('Choose two valid Night Shift playtest reports.').wait_for()
        assert not page.locator('#review').is_visible()
    report.pop('approach')
    report.pop('decisions')
    send(report)
    page.locator('#review').wait_for()
    assert not errors, errors
    browser.close()
    print('Four pairs, route events, optional fields and validation passed.')
