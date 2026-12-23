"""Ground kits, weapon exchange, transfer compatibility and physical inventory."""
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
    run, key = page.evaluate, page.keyboard
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    run("""()=>{
      kit=[0,0,1,1,0,1,0,0];reset();mode('live');muted=true;
      Object.assign(p,{x:1600,y:1800,a:0});
      window.guard=enemies[0];enemies=[guard];
      Object.assign(guard,{x:p.x+8,y:p.y-12,a:0,loadout:guardKits[3],rounds:9,hp:0});
      motion(guard,.4);motion(guard,.4);
      window.original=weapon;window.startMass=carriedMass();
      window.floorKit=groundKits[0];
      window.before=JSON.stringify(kit);
    }""")
    assert run("groundKits.length===1&&nearestKit()===floorKit&&guard.disarmed&&!guard.rounds")
    key.down("i")
    key.press("r")
    assert run("!reload&&!p.action&&weapon===original")
    key.press("x")
    run("()=>{animateDoors(.23);operator(p,weaponOrigin());hud();p.x+=120;animateDoors(.8);p.x-=120}")
    assert run("!p.action&&weapon===original")
    key.press("x")
    run("animateDoors(.8)")
    assert run("""weapon===equipped[0]&&weapon.name==='Atlas'&&ammo===9&&weapon.sight===2&&
        weapon.zoom===1.47&&weapon.muzzle===2&&weapon.feed.chamber===4&&
        floorKit.arm===original&&carriedMass()>startMass&&issueMass()===startMass""")
    key.up("i")
    run("()=>{cool=0;shoot();if(ammo!==8)throw Error('recovered shot')}")
    key.down("i")
    key.press("x")
    run("animateDoors(.8)")
    key.up("i")
    assert run("weapon===original&&weapon.quiet&&loaded(floorKit.arm.feed)===8&&carriedMass()===startMass&&JSON.stringify(kit)===before")
    run("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      function drop(i){
        const g={x:p.x,y:p.y,a:0,rounds:guardKits[i].gun.cap,loadout:guardKits[i]};
        releasePrimary(g);releasePrimary(g);return groundKits.at(-1)
      }
      function total(){
        return [equipped[0],...groundKits.map(d=>d.arm)].reduce((n,w)=>n+loaded(w.feed)+reserve(w.feed),0)
         +droppedMags.reduce((n,d)=>n+d.mag.rounds,0)
      }
      let d=drop(0);
      check(!takeSpare(d.arm),'full vest');
      for(let i=0;i<11;i++)expend(p);
      loadGun();reload=tickReload(p,reload,3);
      const partial=weapon.feed.spare.find(m=>m.rounds<30),full=d.arm.feed.spare[0],stock=total();
      const mass=carriedMass();startRecovery(d,false);animateDoors(.5);
      check(total()===stock&&d.arm.feed.spare.includes(partial)&&pocketMag(weapon.feed,0)===full,'trade');
      check(Math.abs(carriedMass()-mass-.144)<1e-6,'mass transfer');
      check(!takeSpare(d.arm),'no gain');
      expend(p);loadGun(false,true);reload=tickReload(p,reload,3);tickGear(1);
      const dropped=droppedMags[0],count=total();
      check(takeSpare(d.arm)&&total()===count,'fill vacancy');
      recoverMag(dropped);check(droppedMags.length===1,'no extra slot');
      const other=drop(1);
      startRecovery(other,true);animateDoors(1);
      check(!nearestMag()&&!takeSpare(d.arm)&&!matchesAmmo(weapon,equipped[1]),'wrong platform');
      check(!matchesAmmo(weapon,{...weapon,ammunition:2}),'wrong cartridge variant');
      const old=pos(other);
      Object.assign(other,{x:p.x+40,y:p.y});
      solid.push({x:p.x+19,y:p.y-12,w:7,h:24,type:'wall'});
      startRecovery(other,true);animateDoors(1);
      check(weapon.name==='Kite','blocked recovery');solid.pop();Object.assign(other,old);
      const tube=drop(2);startRecovery(tube,true);animateDoors(1);
      const donor=drop(2);
      expend(p);loadGun();reload=tickReload(p,reload,1);
      const shells=total();
      check(takeSpare(donor.arm)&&weapon.feed.loose===18&&donor.arm.feed.loose===17&&total()===shells,'shell cap');
      const g={x:p.x,y:p.y,a:0,rounds:1,loadout:guardKits[0]};
      const pending=feedFor(g);guardReload(g);g.reload=tickReload(g,g.reload,.45);
      check(!pending.inserted,'guard removal');releasePrimary(g);
      const interrupted=groundKits.at(-1);
      switchTo(1);tickGear(2);const sidearm=weapon;
      startRecovery(interrupted,true);animateDoors(1);
      check(weapon===sidearm&&equipped[0].feed===pending&&ammo===17,'holstered swap');
      switchTo(0);tickGear(2);
      const sum=total();loadGun();reload=tickReload(p,reload,2);
      check(ammo===31&&total()===sum,'resume');
      reset('range');check(!groundKits.length&&!droppedMags.length&&weapon.quiet,'reset')
    }""")
    assert not errors, errors
    browser.close()
    print("Kit swaps, mass, ammunition compatibility, capacity, interruption and recovery passed.")
