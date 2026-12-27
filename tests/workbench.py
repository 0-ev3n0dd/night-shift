"""Armory mount geometry, preview isolation, input and saved fittings."""
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    page.add_init_script("window.requestAnimationFrame=()=>0")
    game = Path(__file__).resolve().parents[1] / "index.html"
    page.route("http://localhost/", lambda route: route.fulfill(path=game))
    page.goto("http://localhost/")
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    run, key = page.evaluate, page.keyboard.press
    run("""()=>{
      enterHub();useStation(1);
      window.target=(row,option,last=false)=>{
        const hits=gearAreas.filter(a=>a.row===row&&a.option===option);
        const a=hits.at(last?-1:0);
        return [a.x+a.w/2,a.y+a.h/2]
      };
      window.verifyMounts=()=>{
        const check=(ok,msg)=>{if(!ok)throw Error(msg+' '+kit)};
        for(let index=0;index<4;index++){
          kit[0]=index;
          for(let n=0;n<4;n++){
            kit[2]=kit[4]=n%3;kit[3]=n;
            drawGear();
            const areas=gearAreas.filter(a=>a.row===-3);
            check(areas.length===6,'three labels and mounts');
            for(const a of areas){
              check(a.x>=0&&a.x+a.w<=W&&a.y>=0&&a.y+a.h<=H,'bounds');
              check(gearAreas[hitGear(a.x+a.w/2,a.y+a.h/2)]===a,'target');
              const next=(kit[a.option]+1)%(gearOptions[a.option].length-1);
              pickGear(gearAreas.indexOf(a));
              check(kit[a.option]===next&&gearRow===a.option,'cycle');
              gearKey('ArrowLeft')
            }
          }
        }
        for(let i=0;i<3;i++){
          kit[1]=i;previewSlot=1;drawGear();
          check(!gearAreas.some(a=>a.row===-3),'sidearm')
        }
        previewSlot=0
      }
    }""")
    for width, height in [(1280, 720), (960, 540), (1440, 900)]:
        page.set_viewport_size({"width": width, "height": height})
        run("()=>{resize();verifyMounts()}")
    key("Escape")
    run("()=>{useStation(1);drawGear()}")
    key("2")
    run("()=>drawGear()")
    page.mouse.move(*run("target(2,1)"))
    run("""()=>{
      const text=[],original=label;
      label=(s,...args)=>{text.push(String(s));original(s,...args)};
      try{drawGear()}finally{label=original}
      if(!text.includes('Suppressor')||!text.some(s=>s.includes('+450 g'))||
         !benchPreview().gun.quiet||kit[2]||presets[0][2])throw Error('hover isolation')
    }""")
    page.mouse.click(*run("target(-3,2,true)"))
    run("()=>drawGear()")
    assert run("kit[2]===1&&gearRow===2&&!weapon.quiet")
    page.mouse.click(*run("target(-3,3)"))
    key("ArrowDown")
    key("ArrowRight")
    assert run("kit.slice(2,5)") == [1, 2, 1]
    run("()=>drawGear()")
    page.mouse.move(*run("target(2,2)"))
    assert run("benchPreview().gun.muzzle===2&&kit[2]===1")
    key("Enter")
    assert run("weapon.quiet&&weapon.sight===2&&weapon.grip===1")
    page.reload()
    assert run("activePreset===1&&kit[2]===1&&presets[0][2]===0")
    run("()=>{enterHub();useStation(1);drawGear()}")
    page.mouse.click(*run("()=>{const a=gearAreas.find(a=>a.row===-3&&a.option===2);return [a.x+8,a.y+8]}"))
    assert run("kit[2]===2")
    key("Escape")
    assert run("kit[2]===1&&weapon.quiet&&presets[1][2]===1")
    assert not errors, errors
    browser.close()
    print("Workbench placement, sidearms, preview, controls, save and cancel passed.")
