"""Exercise the packed game controls and reload animations with Playwright."""
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    game = Path(__file__).resolve().parents[1] / "index.html"
    page.route("http://localhost/", lambda route: route.fulfill(path=game))
    page.goto("http://localhost/")
    key = page.keyboard
    run = page.evaluate
    wait = page.wait_for_function
    run("""()=>{reset('hub');mode('hub');Object.assign(p,pos(stations[0]))}""")
    key.press("e")
    assert run("state==='hub'")
    key.press("f")
    assert run("state==='missions'")
    run("()=>{reset('range');mode('live')}")
    for code, sign in [("q", -1), ("e", 1)]:
        key.down(code)
        wait(f"p.peek*{sign}>18 && slot===0")
        key.up(code)
        wait("Math.abs(p.peek)<1")
    key.press("ControlLeft")
    assert run("p.crouch")
    key.press("ControlRight")
    assert not run("p.crouch")
    key.press("x")
    assert run("slot===1")
    # Keep the Receiving doorway isolated from random patrols.
    door = """()=>{op=0;reset();mode('live');enemies=[];
        Object.assign(p,{x:1600,y:2002,a:0});update(.01);
        if(!near)throw Error('missing door');window.testDoor=near}"""
    run(door)
    key.press("f")
    assert run("testDoor.open&&!testDoor.kick")
    wait("!testDoor.moving&&!p.action")
    key.press("f")
    assert run("!testDoor.open")
    run(door)
    run("testDoor.access='lock'")
    key.press("f")
    assert run("!testDoor.open")
    key.down("f")
    wait("testDoor.open&&testDoor.kick&&!testDoor.access")
    key.up("f")
    assert run("testDoor.open")
    run(door)
    key.down("f")
    key.press("p")
    key.up("f")
    assert run("!testDoor.open&&!p.doorPress")
    run(door)
    run("Object.assign(p,pos(targets[0]))")
    key.down("f")
    wait("!!exitZone")
    key.up("f")
    assert run("!testDoor.open")
    run("Object.assign(p,{x:480,y:1840})")
    key.press("f")
    assert run("security.offline")
    run("""()=>{
      reset('range');mode('live');
      for(let i=0;i<6;i++){
        kit[0]=i%4;kit[1]=i%2;issueKit();
        if(i>=4)switchTo(1);
        swap=0;expend(p);
        loadGun();
        for(let j=0;j<100;j++){
          operator(p,weaponOrigin());
          update(weapon.load/100)
        }
        update(.001);
        if(ammo!==weapon.cap+Number(!weapon.pellets&&weapon.name!=="Rook")||reload)throw Error('incomplete reload '+weapon.name)
      }
      kit[0]=2;issueKit();while(ammo)expend(p);loadGun();
      update(weapon.load);
      if(ammo!==1||!reload||!gun.continuing)throw Error('shell chain');
      shoot();
      if(reload||ammo!==0)throw Error('shell interrupt')
    }""")
    run("""()=>{
      reset('range');mode('live');
      for(let i=0;i<4;i++)for(let j=0;j<2;j++){
        kit[0]=i;kit[1]=j;issueKit();while(ammo>2)expend(p);
        p.duck=j;
        for(const target of [1,0]){
          switchTo(target);
          const before=ammo;
          for(let n=0;n<24;n++){
            operator(p,weaponOrigin());
            shoot();loadGun();switchTo(1-target);
            if(ammo!==before||reload||slot!==target)throw Error('swap interrupted');
            tickGear(swapLength/24)
          }
          tickGear(.001);
          if(swap||ammo!==(target?weapon.cap:2))throw Error('lost rounds');
          while(ammo>1)expend(p)
        }
        if(loaded(equipped[1].feed)!==1)throw Error('lost holstered ammunition')
      }
    }""")
    assert not errors, errors
    browser.close()
    print("Station, lean, crouch, swap, door, objective, console and reload checks passed.")
