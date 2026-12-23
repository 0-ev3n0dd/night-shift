"""Packet ownership, carried load, interruption and field resupply."""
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
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      const key=(code,down=true)=>window.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code}));
      const tap=code=>{key(code);key(code,false)};
      let b,initial;
      function setup(gear=1){
        kit[6]=gear;reset();mode('live');muted=true;
        [b]=enemies;enemies=[b];
        Object.assign(b,{x:1360,y:2296,hp:0,fall:1,a:0});
        Object.assign(p,{x:1360,y:2340,a:0});
        initial=carriedMass()
      }
      function inventory(n,msg){
        check(charges===n&&p.medSlots.filter(Boolean).length===n,msg+' count');
        check(Math.abs(carriedMass()-initial+.75*(2-n))<1e-8,msg+' mass');
        check(p.medSlots.every((item,i)=>!item||item.slot===i),msg+' location')
      }
      function ticks(n,hz=120){
        for(let i=0;i<n;i++){time+=1/hz;traumaStep(1/hz);tickGear(1/hz)}
      }
      for(const hz of [30,60,144]){
        setup();tap('KeyG');inventory(2,'full health');
        const [first,second]=p.medSlots;
        p.hp=48;p.bleed=.1;p.lastWound={zone:'arm',time};
        key('KeyG');ticks(hz/2,hz);
        check(treatmentPose(p).drawn&&p.care.packet===first,'draw from first slot');
        inventory(2,'in hand');operator(p,weaponOrigin());hud();
        key('KeyG',false);ticks(hz,hz);
        check(!p.care&&!p.dressing&&p.hp===48&&p.medSlots[0]===first,'cancel returns same packet');
        key('KeyG');ticks(Math.ceil(1.65*hz)-1,hz);inventory(2,'before commit');
        ticks(1,hz);key('KeyG',false);inventory(1,'stabilize');
        check(!p.bleed&&p.hp===88&&!p.medSlots[0]&&p.medSlots[1]===second,'single consumption');
        ticks(hz,hz);tap('KeyG');inventory(0,'quick heal');
        check(p.hp===100&&p.care.packet===second,'second slot');
        tap('KeyX');ticks(hz,hz);inventory(0,'interrupted cosmetic pose');
        check(!p.care&&!spendPacket(second),'no double spend')
      }
      setup();const supply=b.aidPacket;
      tap('KeyB');bodyStep(1);inventory(2,'full belt');
      check(b.searched&&b.aidPacket===supply,'leave packet');
      p.hp=45;tap('KeyG');ticks(130);armor=1;
      tap('KeyB');bodyStep(.5);mode('paused');mode('live');
      inventory(1,'search cancelled');check(b.aidPacket===supply,'retained by guard');
      tap('KeyB');bodyStep(.6);operator(p,weaponOrigin());bodyStep(.4);
      inventory(2,'replenish');
      check(p.medSlots[0]===supply&&b.spentAid&&!b.aidPacket&&armor===1,'transfer only once');
      tap('KeyG');ticks(130);tap('KeyB');inventory(1,'no duplicate');
      check(!p.action&&p.hp===100,'no repeat search');
      setup();b.spentAid=true;p.hp=60;tap('KeyG');ticks(140);tap('KeyB');bodyStep(1);
      inventory(1,'spent guard kit');
      setup(0);tap('KeyB');bodyStep(1);
      check(!p.medSlots.length&&charges===2&&b.aidPacket&&carriedMass()===initial,'other loadout');
      setup();p.hp=40;p.bleed=.1;key('KeyT');ticks(432);key('KeyT',false);
      inventory(2,'manual pressure');check(!p.bleed&&p.hp===40,'no healing');
      setup();bindings.KeyG='KeyJ';p.hp=35;p.bleed=.1;
      key('KeyJ');ticks(60);key('KeyJ',false);inventory(2,'remapped release');
      key('KeyJ');ticks(198);key('KeyJ',false);inventory(1,'remapped commit');
      key('KeyJ');key('KeyJ',false);inventory(1,'cooldown');
      key('KeyI');hud();key('KeyI',false);bindings.KeyG='KeyG';
      setup();p.hp=1;p.bleed=1;key('KeyG');ticks(210);
      inventory(2,'death before treatment');check(!p.hp&&!p.dressing,'no revival');
    }""")
    assert not errors, errors
    browser.close()
    print("Medical slot identity, treatment, pressure, cancellation, mass and resupply passed.")
