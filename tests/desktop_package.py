"""Launch the extracted Linux build in server-only mode and check the real game."""
import argparse
from http.client import HTTPConnection
from pathlib import Path
from shutil import which
from subprocess import PIPE, Popen, run
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from playwright.sync_api import sync_playwright
from rendering import GAME

HOST = '127.0.0.1:49637'
URL = 'http://' + HOST + '/'


def check_http():
    conn = HTTPConnection(HOST, timeout=10)
    for method, path, host, want in (
            ('GET', '/', HOST, 200), ('HEAD', '/index.html', HOST, 200),
            ('GET', '/START.txt', HOST, 404), ('GET', '/', 'example.com', 403),
            ('POST', '/', HOST, 405)):
        conn.request(method, path, headers={'Host': host})
        response = conn.getresponse()
        data = response.read()
        assert response.status == want
        if want == 200:
            assert response.getheader('Cache-Control') == 'no-store'
            assert data == (GAME.read_bytes() if method == 'GET' else b'')
    conn.close()


def play(path):
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page(viewport=dict(width=1280, height=720))
        errors, external = [], []
        page.on('pageerror', lambda e: errors.append(e.stack))
        page.on('request', lambda r: external.append(r.url) if r.url.startswith('http') and
                not r.url.startswith(URL) else None)
        page.goto(URL, timeout=90000)
        page.wait_for_function("state==='home'&&!groundJob", timeout=90000)
        page.keyboard.press('Enter')
        page.wait_for_function("state==='hub'&&time>0")
        page.evaluate("""()=>{
          mode('operators');switchOperator(1);openArchive()
        }""")
        with page.expect_download() as event:
            page.evaluate('downloadOperator()')
        assert event.value.path().stat().st_size > 100
        page.reload()
        page.wait_for_function("state==='home'&&activeOperator===1&&!groundJob", timeout=90000)
        # Simulate a web save on a separate origin. Use a real download
        # and file chooser to transfer it into the extracted Linux build.
        web = browser.new_page()
        web.route('http://localhost/', lambda route: route.fulfill(path=GAME))
        web.goto('http://localhost/', timeout=90000)
        web.wait_for_function("state==='home'&&!groundJob", timeout=90000)
        expected = web.evaluate('''()=>{
          mode('operators');switchOperator(2);op=0;reset();mode('live');
          time=82;hostage.safe=true;job.done=true;mode('won');mode('home');
          openArchive();return operatorFile()
        }''')
        with web.expect_download() as transfer:
            web.evaluate('downloadOperator()')
        page.evaluate('openArchive()')
        with page.expect_file_chooser() as picker:
            page.evaluate('chooseOperatorFile()')
        picker.value.set_files(transfer.value.path())
        page.wait_for_function("archiveReview?.action==='RESTORE'")
        assert page.evaluate('career.runs===0')
        page.evaluate('applyArchive()')
        page.reload()
        page.wait_for_function("state==='home'&&activeOperator===1&&!groundJob", timeout=90000)
        assert page.evaluate('operatorFile()') == dict(expected, slot=1)
        assert page.evaluate("career.report.witness&&career.wins===1")
        web.close()
        page.evaluate('mode("missions");acceptDispatch()')
        page.wait_for_function("state==='brief'&&buttons.length>0")
        page.keyboard.press('Enter')
        page.wait_for_function("state==='ready'")
        page.keyboard.press('Enter')
        page.wait_for_function("state==='live'&&time>.1")
        assert page.evaluate("!!dispatch&&rooms.length===101&&!!job")
        if path:
            page.screenshot(path=path)
        assert not external and not errors, (external, errors)
        browser.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('--image', type=Path)
    args = parser.parse_args()
    with TemporaryDirectory() as directory:
        with ZipFile(args.archive) as package:
            name = 'Night-Shift/NightShift'
            assert package.getinfo(name).external_attr >> 16 & 0o111
            binary = Path(package.extract(name, directory))
        binary.chmod(0o700)
        command = [str(binary), '-serve']
        with Popen(command, stdout=PIPE, text=True, cwd=directory) as server:
            try:
                assert 'NIGHT SHIFT' in server.stdout.readline()
                assert server.stdout.readline().strip() == URL
                check_http()
                other = run(command, capture_output=True, timeout=5, cwd=directory)
                assert other.returncode != 0 and b'Cannot start' in other.stderr
                play(args.image)
            finally:
                server.terminate()
    print('Verified loopback, asset bytes, second-launch handling, hub, save transfer, reload and contract deployment.')
