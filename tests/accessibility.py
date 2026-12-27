"""Exercise accessibility using the settings menu and real focus inputs."""
from pathlib import Path
from shutil import which
import sys

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    errors = []
    page.on('pageerror', lambda err: errors.append(err.stack))
    run = page.evaluate
    run('configure();frame(last+1)')
    for i in (4, 7, 8, 9, 9):
        run('i=>selection=i', i)
        page.keyboard.press('ArrowRight')
    run('frame(last+1)')
    if len(sys.argv) > 1:
        page.screenshot(path=Path(sys.argv[1])/'settings122.png')
    page.reload()
    assert run("toggleFocus&&captions&&reticleColor===1&&reticleSize===2")
    run("""()=>{
      reset();mode('live');muted=true;
      const g=enemies[0];
      Object.assign(g,{x:p.x+30,y:p.y,stun:0});
      p.a=0;
      speakGuard(g,'hold');
      if(guardCaption?.pan<.32||guardCaption?.text!==guardWords.hold)throw Error('muted caption');
      const first=guardCaption;
      g.x+=800;speakGuard(g,'medic');
      if(guardCaption!==first)throw Error('remote speech');
      frame(last+1)
    }""")
    if len(sys.argv) > 1:
        page.screenshot(path=Path(sys.argv[1])/'caption122.png')
    for expected in (True, False, True):
        page.mouse.click(450, 350, button='right')
        assert run('focus') == expected
    page.keyboard.press('Escape')
    assert run("state==='paused'&&!guardCaption&&!focus")
    run("configure();uiDraw(1);selection=3")
    page.keyboard.press('ArrowLeft')
    run("mode('live')")
    page.mouse.down(button='right')
    assert run('focus')
    page.mouse.up(button='right')
    assert not run('focus')
    run("""localStorage.setItem('nightshift.options.v1',
        JSON.stringify({reticleColor:-1,reticleSize:6,captions:'true',toggleFocus:1}))""")
    page.reload()
    assert run('!reticleSize&&!reticleColor&&!captions&&!toggleFocus')
    assert not errors, errors
    browser.close()
