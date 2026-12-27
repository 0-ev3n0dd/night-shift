"""Armory appearance preview, saves and physical kit isolation."""
from shutil import which
from playwright.sync_api import sync_playwright
from replayability import GAME

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    page.add_init_script("window.requestAnimationFrame=()=>0")
    page.route("http://localhost/", lambda route: route.fulfill(path=GAME))
    page.goto("http://localhost/")
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    run, key = page.evaluate, page.keyboard.press
    run("""()=>{
      enterHub();useStation(1);drawGear();
      const real=c,art=document.createElement('canvas');
      art.width=230;art.height=190;
      const initial=JSON.stringify([equipped,kit,gun,charges,ammo,p.medSlots,uniformSlots]);
      const variants=new Set();
      c=art.getContext('2d');
      c.translate(-618,-145);
      try{
        for(const style of uniforms)for(let armor=0;armor<3;armor++)for(let gear=0;gear<10;gear++){
          c.clearRect(618,145,230,190);
          benchOperator([gear%4,gear%2,1,2,1,armor,gear,0,gear],style);
          if(gear===0)variants.add(art.toDataURL())
        }
      }finally{c=real}
      if(variants.size!==12)throw Error('missing appearance');
      if(JSON.stringify([equipped,kit,gun,charges,ammo,p.medSlots,uniformSlots])!==initial)
        throw Error('preview mutated live inventory');
      window.swatch=i=>{
        drawGear();
        const a=gearAreas.find(a=>a.row===-6&&a.option===i);
        return [a.x+a.w/2,a.y+a.h/2]
      }
    }""")
    for w, h in ((960, 540), (1440, 900), (1280, 720)):
        page.set_viewport_size(dict(width=w, height=h))
        run("resize()")
        page.mouse.move(*run("swatch(2)"))
        run("drawGear()")
        assert run("uniformDrafts[0]===0&&gearAreas[gearHover]?.row===-6")
    page.mouse.click(*run("swatch(2)"))
    assert run("uniformDrafts[0]===2&&uniformSlots[0]===0")
    key("2")
    assert run("uniformDrafts[1]===2")
    key("ArrowRight")
    assert run("uniformDrafts[0]===2&&uniformDrafts[1]===3&&kit.length===8")
    key("Enter")
    page.reload()
    assert run("activePreset===1&&uniformSlots.join()==='2,3,0,0'")
    run("()=>{enterHub();useStation(1)}")
    key("ArrowUp")
    key("ArrowRight")
    assert run("uniformDrafts[1]===0")
    key("Escape")
    assert run("!uniformDrafts&&uniformSlots[1]===3")
    run("""()=>{
      const saved=JSON.parse(localStorage.getItem(presetKey));
      saved.uniforms=[-1,999,2,'invalid'];
      localStorage.setItem(presetKey,JSON.stringify(saved))
    }""")
    page.reload()
    assert run("uniformSlots.every(i=>i===0)&&activePreset===1")
    assert not errors, errors
    browser.close()
print("120 clothing and gear previews, pointer, keyboard, copy, save, discard and invalid data passed.")
