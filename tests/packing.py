"""Check armory pocket choices against the actual issued inventory."""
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
      muted=true;reset();mode('live');
      function check(ok,msg){if(!ok)throw Error(msg+' '+kit)}
      for(let i=0;i<4;i++)for(let j=0;j<2;j++)for(let mask=0;mask<32;mask++){
        kit=[i,j,0,1,0,1,mask%10,0,mask];
        issueKit();
        const preview=issueDistribution(),live=loadDistribution();
        check(JSON.stringify(preview)===JSON.stringify(live),'incorrect mass');
        for(const [side,arm] of equipped.entries()){
          const f=arm.feed;
          check(f.slots===(side?2:3)&&loaded(f)===arm.cap,'capacity');
          let spare=0;
          for(let k=0;k<f.slots;k++){
            const expected=mask&(1<<(k+side*3))?0:arm.cap;
            check((pocketRounds(f,k)??0)===expected,'wrong pocket');
            spare+=expected
          }
          check(reserve(f)===spare,'wrong reserve');
          if(side){switchTo(1);swap=0}
          expend(p);expend(p);loadGun();
          check(!!reload===!!spare,'empty reserve');
          if(reload){
            const pocket=f.job.pocket;
            check(pocketRounds(f,pocket)===arm.cap,'drew from empty pouch');
            reload=tickReload(p,reload,weapon.load+1);
            check(loaded(f)>arm.cap-2,'reload failed')
          }
        }
      }
      // The same empty slot can take a recovered magazine or a group of shells.
      for(const index of [0,2]){
        kit=[index,0,0,1,0,1,0,0,2];issueKit();
        const arm=buildGun(0);arm.feed=issueFeed(arm);
        const before=loadDistribution().vest;
        check(takeSpare(arm),'could not recover');
        check(pocketRounds(weapon.feed,1)===weapon.cap,'wrong recovery slot');
        check(loadDistribution().vest-before===(index?258:480),'recovered mass');
        check(!takeSpare(arm),'over capacity')
      }
    }""")
    page.reload()
    run("""()=>{
      enterHub();useStation(1);
      window.center=(row,option)=>{
        drawGear();
        const a=gearAreas.find(a=>a.row===row&&a.option===option);
        if(hitGear(a.x+a.w/2,a.y+a.h/2)!==gearAreas.indexOf(a))throw Error('overlap');
        return [a.x+a.w/2,a.y+a.h/2]
      }
    }""")

    def click(row, option):
        page.mouse.click(*run(f"center({row},{option})"))

    for width, height in [(960, 540), (1440, 900), (1280, 720)]:
        page.set_viewport_size({"width": width, "height": height})
        run("()=>resize()")
        for count in [1, 2]:
            for index in range(5):
                click(-4, index)
            assert run("kit[8]||0") == (31 if count == 1 else 0)
    key("2")
    click(0, 2)
    click(1, 1)
    click(-4, 1)
    click(-4, 3)
    click(-5, 6)
    assert run("kit[6]===1&&kit[8]===10&&weapon.index===0")
    for gear in range(10):
        page.mouse.move(*run(f"center(6,{gear})"))
        assert run("""gear=>{
          drawGear();
          const config=benchPreview().config,load=issueDistribution(config);
          return config[6]===gear&&load.helmet===(gear===4?720:0)&&kit[6]===1
        }""", gear)
    key("Enter")
    assert run("weapon.index===2&&weapon.feed.loose===12&&equipped[1].feed.loose===6&&p.medSlots.length===2")
    page.reload()
    assert run("activePreset===1&&kit[8]===10&&readGear('nightshift.gear.v1').length===8")
    run("()=>{enterHub();startRange();expend(p);window.original=weapon;useStation(1)}")
    key("3")
    assert run("kit[8]===10")
    key("ArrowRight")
    key("Escape")
    assert run("kit[8]===10&&weapon===original&&ammo===5&&!presets[2]")
    run("()=>{op=0;reset();mode('live')}")
    assert run("weapon.feed.loose===12&&equipped[1].feed.loose===6&&kit[6]===1")
    assert not errors, errors
    browser.close()
    print("256 pocket layouts, reloads, recovery, controls, presets and mission issue passed.")
