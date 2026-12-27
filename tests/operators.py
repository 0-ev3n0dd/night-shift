"""Check legacy saves, independent operator files, and storage denial."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = open_build(browser, GAME)
    run = page.evaluate
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    run("""()=>{
      localStorage.clear();
      localStorage.setItem('nightshift.ops.1',JSON.stringify({records:{'0-1':{rank:2,best:92,quiet:true}},reduce:true,difficulty:2}));
      localStorage.setItem('nightshift.gear.v1',JSON.stringify([1,0,0,1,0,1,0]));
    }""")
    page.reload()
    snapshot = run("JSON.stringify(localStorage)")
    assert run("activeOperator===0&&reduce&&difficulty===2&&records['0-1'].best===92&&kit[0]===1")
    run("uiDraw(10)")
    for i in range(4):
        page.keyboard.press('ArrowDown')
    page.keyboard.press('Enter')
    assert run("state==='operators'")
    run("uiDraw(10)")
    assert run("JSON.stringify(localStorage)") == snapshot
    page.keyboard.press('ArrowDown')
    page.keyboard.press('Enter')
    assert run("state==='home'&&activeOperator===1&&kit[0]===0&&!Object.keys(records).length&&reduce")
    run("""()=>{
      mode('ready');openGear(true);selectPreset(2);kit[0]=2;
      uniformDrafts[2]=3;closeArmory(true);
      op=0;reset();mode('live');difficulty=1;
      time=54.5;detected=false;p.hp=100;mode('won');
      finish(true);mode('home')
    }""")
    assert run("career.runs===1&&career.wins===1&&career.quiet===1&&career.seconds===54")
    assert run("JSON.parse(localStorage.getItem('nightshift.ops.1')).records['0-1'].best===92")
    assert run("!localStorage.getItem(presetKey)")
    page.reload()
    assert run("activeOperator===1&&records['0-1'].best===54.5&&kit[0]===2&&activePreset===2&&uniformSlots[2]===3")
    run("""()=>{
      op=2;reset();mode('live');switchOperator(0);
      if(activeOperator!==1)throw Error('switched during mission');
      time=72;mode('lost');mode('home')
    }""")
    assert run("career.wins===1&&career.runs===2")
    run("mode('operators');switchOperator(0)")
    assert run("kit[0]===1&&career.runs===0&&records['0-1'].best===92&&difficulty===1")
    run("mode('operators');switchOperator(1)")
    assert run("activePreset===2&&kit[0]===2&&career.runs===2")
    run("""()=>{
      localStorage.setItem(rosterKey,'18');
      localStorage.setItem(operatorKey('nightshift.ops.1',2),'{"records":{"1-2":"bad"},"career":{"runs":-22}}')
    }""")
    page.reload()
    assert run("activeOperator===0")
    run("mode('operators');switchOperator(2)")
    assert run("!Object.keys(records).length&&career.runs===0")
    page.add_init_script("""Object.defineProperty(window,'localStorage',{get(){throw Error('disabled')}})""")
    page.reload()
    run("""()=>{
      if(stored)throw Error('storage notice');
      mode('operators');switchOperator(1);op=1;reset();mode('live');
      time=8;mode('lost');mode('operators');switchOperator(2);
      if(career.runs)throw Error('mixed profiles');
      mode('operators');switchOperator(1);
      if(career.runs!==1)throw Error('session progress')
    }""")
    assert not errors, errors
    browser.close()
