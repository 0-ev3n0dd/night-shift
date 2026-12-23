"""Check partial door swings, obstruction, input and actual gap geometry."""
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
    page.evaluate("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      const down=code=>window.dispatchEvent(new KeyboardEvent('keydown',{code}));
      const up=code=>window.dispatchEvent(new KeyboardEvent('keyup',{code}));
      function tick(n,hz=120){while(n--)update(1/hz)}
      function setup(side=1){
        op=0;reset();mode('live');enemies=[];
        Object.assign(p,{x:1624,y:1960+side*42,a:side===1?0:PI});
        tick(1);check(near?.hx===1555&&near.hy===1960,'Receiving entrance');
        return near
      }
      for(const side of [-1,1])for(const hz of [30,60,144]){
        const d=setup(side);
        down('KeyH');tick(hz,hz);up('KeyH');
        const angle=d.turn;
        check(Math.abs(angle+side*.8992*PI/4)<.0001,'signed swing at '+hz);
        tick(hz,hz);check(d.turn===angle&&!p.action,'released gap remains');
        down('KeyH');tick(hz+2,hz);up('KeyH');
        check(!d.turn&&!d.open&&!p.action,'shut');
        down('KeyH');tick(3*hz,hz);up('KeyH');
        check(d.open&&d.turn===-side*PI/2,'full manual open');
        down('KeyF');up('KeyF');tick(hz,hz);
        check(!d.open&&!d.turn,'tap closes')
      }
      const d=setup();
      const front={x:1635,y:2000},back={x:1635,y:1870};
      const cost=()=>acousticField(front)(back);
      const shut=cost();
      check(!sightLine(front,back),'closed sightline');
      down('KeyH');tick(132);up('KeyH');
      const partial=cost();
      check(sightLine(front,back)&&sightLine(back,front),'both see through slit');
      for(const x of [1600,1635]){
        const strike={};
        const hit=contact({x,y:2000,z:35},0,-1,130,true,0,strike);
        check(x===1600?strike.surface===d&&hit.distance<130:hit.distance===130,'bullet sweep '+x)
      }
      check(touches(1610,1910,d,15),'partial panel collision');
      check(!touches(1600,1960,d,15),'old footprint vacated');
      for(let i=0;i<120;i++)move(p,0,-1);
      check(p.y>1890,'body cannot follow the narrow shot');
      p.y=2002;
      const sign=Math.sign(d.turn);
      down('KeyF');up('KeyF');tick(100);
      check(d.open&&d.turn===sign*PI/2,'tap finishes swing');
      check(shut>partial&&partial>cost(),'sound attenuation follows gap');
      for(let i=0;i<120;i++)move(p,0,-1);
      check(p.y===1882,'walk through fully opened doorway');
      setup();Object.assign(p,{x:278,y:900,a:PI/2});tick(1);
      const west=near;
      check(west?.hx===320,'West Transfer');
      down('KeyH');tick(95);
      const other={x:362,y:900,hp:1};
      interact(west,false,other);
      check(!west.moving,'guard cannot take over active grip');
      up('KeyH');interact(west,false,other);tick(100);
      check(west.open&&west.turn===-PI/2,'guard continues partial swing on original side');
      for(const side of [-1,1]){
        const door=setup(side);
        const guard={x:1610,y:1960-side*54,hp:1};
        enemies=[guard];down('KeyH');
        for(let j=0;j<200;j++)animateDoors(1/120);
        up('KeyH');
        check(Math.abs(door.turn)>.1&&!p.action&&notice==='DOOR BLOCKED','blocked opening');
        check(!touches(guard.x,guard.y,door,14.99),'no clipping');
        enemies=[];down('KeyH');tick(180);up('KeyH');
        check(!door.turn,'reverse after contact');
        down('KeyH');tick(270);up('KeyH');
        enemies=[guard];down('KeyH');
        for(let j=0;j<250;j++)animateDoors(1/120);
        up('KeyH');
        check(!door.open&&door.turn&&!p.action&&notice==='DOOR BLOCKED','blocked closing');
        check(!touches(guard.x,guard.y,door,14.99),'no clipping on close')
      }
      for(const access of ['sealed','lock']){
        const door=setup();door.access=access;
        down('KeyH');tick(70);up('KeyH');
        check(!door.turn&&door.access===access,'access respected')
      }
      const paused=setup();down('KeyH');tick(60);const frozen=paused.turn;
      mode('paused');up('KeyH');mode('live');tick(60);
      check(!p.action&&paused.turn===frozen,'pause releases grip');
      const away=setup();down('KeyH');tick(35);p.y=2100;tick(4);
      check(!p.action&&away.turn,'walking out of reach releases grip');up('KeyH');
      const old=defaultBindings();delete old.KeyH;old.KeyQ='KeyH';
      localStorage.setItem(bindingStore,JSON.stringify(old))
    }""")
    page.reload()
    assert page.evaluate("bindings.KeyQ==='KeyH'&&bindings.KeyH!=='KeyH'")
    browser.close()
print("Door angles, obstruction, sight, projectile clearance, sound and input passed.")
