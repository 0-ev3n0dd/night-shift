"""Real file chooser and download, preview, cancellation, undo, reload and write rollback."""
import json
from pathlib import Path
from shutil import which
import sys

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    run = page.evaluate
    errors = []
    page.on('pageerror', lambda e: errors.append(e.stack))

    def click(i):
        x, y = run("""i=>{frame(last+1);const {x,y,w,h}=buttons[i];return [x+w/2,y+h/2]}""", i)
        page.mouse.click(x, y)

    def load(data):
        run("archiveNote=''")
        with page.expect_file_chooser() as event:
            click(1)
        event.value.set_files(dict(name='backup.json', mimeType='application/json', buffer=data))
        page.wait_for_function('!!archiveReview||!!archiveNote', polling=20)

    run("""()=>{
      reticleSize=2;captions=true;persist();
      mode('operators');switchOperator(1);mode('ready');openGear(true);
      kit[0]=1;uniformDrafts[0]=3;closeArmory(true);
      op=0;reset();mode('live');time=80;job.fieldDone=true;hostage.safe=true;mode('won');
      mode('home')
    }""")
    page.wait_for_function('!document.pointerLockElement', polling=25)
    snapshot = run('operatorFile()')
    assert run('validOperatorFile(operatorFile())&&career.report.witness&&purchases.spent===480')
    click(4)
    click(3)
    assert run("state==='archive'")
    with page.expect_download() as event:
        click(0)
    payload = event.value.path().read_bytes()
    assert json.loads(payload) == snapshot
    before = run('JSON.stringify(localStorage)')
    for data in (b'{', b'a'*65537, b'{}', json.dumps(dict(snapshot, version=2)).encode(),
                 json.dumps(dict(snapshot, gear={})).encode(), json.dumps(dict(snapshot, slot=0)).encode()):
        load(data)
        assert run('!archiveReview&&!!archiveNote&&JSON.stringify(localStorage)') == before
    click(2)
    assert run("archiveReview.action==='RESET'&&selection===0")
    page.keyboard.press('Escape')
    assert run("!archiveReview&&state==='archive'&&career.next===1")
    click(2)
    click(1)
    assert run('career.runs===0&&kit[0]===0&&balance()===1200&&captions')
    click(2)
    click(1)
    assert run('operatorFile()') == snapshot
    run("""()=>{
      const put=Storage.prototype.setItem;
      Storage.prototype.setItem=function(key,value){
        if(key===operatorKey(presetKey))throw Error('quota');
        put.call(this,key,value)
      };
      window.restoreStorage=()=>Storage.prototype.setItem=put
    }""")
    old = run('JSON.stringify(localStorage)')
    click(2)
    click(1)
    assert run("archiveNote.includes('Storage')&&JSON.stringify(localStorage)") == old
    assert run('operatorFile()') == snapshot
    run('void restoreStorage()')
    page.keyboard.press('Escape')
    click(2)
    click(4)
    click(3)
    load(payload)
    assert run("archiveReview.action==='RESTORE'&&activeOperator===2&&career.runs===0")
    run('frame(last+10)')
    if len(sys.argv) > 1:
        page.screenshot(path=Path(sys.argv[1])/'backup123.png')
    click(1)
    assert run('operatorFile()') == dict(snapshot, slot=2)
    page.reload()
    assert run('operatorFile()') == dict(snapshot, slot=2)
    assert run('activeOperator===2&&captions&&reticleSize===2&&uniformSlots[0]===3')
    run("mode('operators');switchOperator(1)")
    assert run('operatorFile()') == snapshot
    assert not errors, errors
    browser.close()
