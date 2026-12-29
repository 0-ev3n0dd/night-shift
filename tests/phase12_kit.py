"""Build the Phase 12 kit, exercise its local route viewer and deploy Paper Trail."""
import itertools
import json
from pathlib import Path
from shutil import which
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from playwright.sync_api import sync_playwright

project = Path(__file__).resolve().parents[1]
with TemporaryDirectory() as tmp, sync_playwright() as runner:
    root = Path(tmp)
    subprocess.run([sys.executable, project / 'desktop/paper_playtest.py', root], check=True)
    with ZipFile(root / 'Paper-Trail-Playtest.zip') as z:
        assert z.testzip() is None
        assert len(z.read('investigation.csv').splitlines()) == 51
        assert z.read('index.html') == (project / 'index.html').read_bytes()
        z.extractall(root)
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = browser.new_page(viewport={'width': 1110, 'height': 850})
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    files = {name: root/name for name in ('index.html', 'playtest.html', 'Paper-Trail-Routes.html', 'Paper-Trail-Witness.html')}

    def serve(route):
        name = route.request.url.split('?')[0].split('/')[-1]
        if name in files:
            route.fulfill(path=files[name])
        else:
            route.abort()

    page.context.route('**/*', serve)
    page.goto('http://localhost/Paper-Trail-Witness.html')
    assert page.locator('#review').is_visible(), errors
    assert '121.10 s' in page.locator('.pairs').inner_text()
    assert page.locator('.runTitle').count() == 2
    page.goto('http://localhost/Paper-Trail-Routes.html')
    assert page.locator('#review').is_visible(), errors
    for pair in itertools.permutations(range(5), 2):
        page.evaluate("""([i,j])=>{
         choices[0].selectedIndex=i;choices[1].selectedIndex=j;comparePaper()
        }""", pair)
        assert page.locator('.runTitle').count() == 2
        page.locator('#cursor').press('Home')
        assert page.locator('#cursor').input_value() == '0'
        page.locator('#cursor').press('End')
        page.get_by_label('Compare return paths').check()
    page.set_viewport_size({'width': 390, 'height': 750})
    assert page.evaluate('document.body.scrollWidth<=innerWidth')
    page.set_viewport_size({'width': 1110, 'height': 850})
    page.goto('http://localhost/playtest.html')
    for plan in ('branch', 'ledger', 'offline', 'clerk'):
        pair = [root / 'examples' / f'75336-{key}.json' for key in ('direct', plan)]
        page.locator('input[type=file]').set_input_files(pair)
        page.locator('#review').wait_for(timeout=5000)
    for seed in (75337,75338):
        pair = [root / 'runs' / f'{seed}-{key}.json' for key in ('dispatch','security')]
        page.locator('input[type=file]').set_input_files(pair)
        page.locator('tr').filter(has_text='Shipment').wait_for(timeout=5000)
        assert 'mission plans differ' not in page.locator('#status').inner_text()
        text = page.locator('table').inner_text()
        assert ('Moved from' if seed == 75337 else 'Carbon copy') in text
    pair = sorted((root / 'step168' / 'runs').glob('*.json'))
    page.locator('input[type=file]').set_input_files(pair)
    page.locator('tr').filter(has_text='First pin kept').filter(has_text='Freight worker').wait_for()
    for text in ('Worker named bay', 'SEAL', 'lockdown', '23 s after pickup'):
        assert text in page.locator('table').inner_text()
    with page.expect_popup() as win:
        page.locator('.launch').click()
    game = win.value
    game.on('pageerror', lambda e: errors.append(str(e)))
    game.wait_for_function("typeof playtesting!=='undefined'&&playtesting&&state==='home'&&!groundJob", timeout=90000)
    for key in ['ArrowDown', 'ArrowDown', 'Enter']:
        game.keyboard.press(key)
    for state in ('missions', 'brief'):
        game.wait_for_function(f"state==='{state}'&&buttons.length>0")
        game.keyboard.press('Enter')
    game.wait_for_function("state==='ready'&&op===0")
    game.keyboard.press('Enter')
    game.wait_for_function("state==='live'&&trial&&time>.15")
    game.keyboard.down('Tab')
    game.wait_for_function('keys.Tab')
    assert game.evaluate("trial.operation==='PAPER TRAIL'&&branchHint().length>0")
    game.keyboard.press('f')
    game.keyboard.up('Tab')
    game.wait_for_function('trial && stats.branch.inquiry.firstPin')
    game.keyboard.press('Escape')
    game.wait_for_function("state==='paused'")
    game.evaluate('showTrial()')
    assert 'Which clue' in game.locator('#trialQuestion').inner_text()
    with game.expect_download() as output:
        game.locator('#saveTrial').click()
    report = json.loads(output.value.path().read_text())
    assert report['investigation']['firstPin']['name']
    assert report['investigation']['browsed'] == 1
    assert report['investigation']['verified'] is None
    page.locator('input[type=file]').set_input_files([output.value.path(), pair[0]])
    page.locator('tr').filter(has_text='First pin kept').wait_for(timeout=5000)
    assert report['investigation']['firstPin']['name'] in page.locator('table').inner_text()
    assert not errors, errors
    print('20 ordered comparisons, mobile width, imports, keyboard pins and local export passed')
    browser.close()
