"""Bleeding controls, wrap inventory and equipment tradeoffs."""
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
    page.evaluate("()=>{gearRow=6;kit[6]=7;gearKey('ArrowRight');closeArmory(true)}")
    page.reload()
    page.evaluate("""()=>{
      const check=(v,msg)=>{if(!v)throw Error(msg)};
      const key=(code,down=true)=>window.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code}));
      const tap=k=>{key(k);key(k,false)};
      function tick(n,hz=60){
        for(let i=0;i<n;i++){time+=1/hz;traumaStep(1/hz);tickGear(1/hz);updateUse(1/hz)}
      }
      check(kit[6]===8,'saved kit');
      for(const hz of [30,60,144]){
        reset();mode('live');muted=true;
        const [b]=enemies;enemies=[];
        Object.assign(p,{x:1360,y:2340,a:0,hp:40});
        const first=p.medSlots[0],mass=loadDistribution();
        check(charges===2&&mass.total===issueDistribution().total,'full load');
        tap('KeyG');check(p.hp===40&&charges===2&&!tosses.length,'no quick heal or throw');
        p.bleed=.1;p.injuries={arm:.5,torso:0,leg:0};
        key('KeyG');tick(hz/2,hz);
        const held=loadDistribution();
        check(held.transfer===180&&held.total===mass.total&&held.belt===mass.belt-180,'drawn mass');
        operator(p,weaponOrigin());hud();
        key('KeyG',false);tick(hz,hz);
        check(p.medSlots[0]===first&&loadDistribution().belt===mass.belt,'return wrap');
        key('KeyG');tick(hz-1,hz);check(charges===2&&p.bleed,'wait for completion');
        tick(1,hz);key('KeyG',false);
        check(!p.bleed&&!p.bloodDebt&&p.hp===40&&p.injuries.arm===.5,'bleed only');
        check(charges===1&&!p.medSlots[0]&&loadDistribution().total===mass.total-180,'single spend');
        Object.assign(b,{x:1360,y:2296,hp:0,fall:1,a:0});enemies=[b];
        tap('KeyB');bodyStep(1);
        check(charges===2&&b.spentAid&&!b.aidPacket&&loadDistribution().total===mass.total,'resupply');
        check(!restock(b)&&notice.includes('WRAP +1'),'one recovery');
      }
      enemies=[];tick(90);p.bleed=.1;
      key('KeyF');updateUse(.31);hud();
      check(wheel&&choice.id==='heal'&&choice.hold==='Apply wrap','medical wheel');
      cycleInteraction(1);key('KeyF',false);
      check(p.dressing&&!p.dressing.packet,'manual pressure');
      tap('KeyF');tap('KeyF');check(p.dressing&&!p.dressing.packet,'remember pressure');
      tap('KeyF');key('KeyF');updateUse(.31);cycleInteraction(-1);key('KeyF',false);
      check(p.dressing?.packet,'select wrap');tick(30);tap('KeyW');tick(1);
      check(!p.dressing&&charges===2,'movement cancel');
      tap('KeyF');tick(60);check(!p.bleed&&charges===1,'remember wrap');
      tick(60);p.bleed=.1;tap('KeyF');tick(60);tick(60);p.bleed=.1;
      check(!charges&&interactionList().map(a=>a.id).join()==='pressure','empty fallback');
      kit[6]=1;reset();mode('live');enemies=[];p.bleed=.1;p.hp=40;
      tap('KeyF');tick(99);check(!p.bleed&&p.hp===80&&charges===1,'medkit wheel');
    }""")
    assert not errors, errors
    browser.close()
    print("Wrap inventory, timing, interruptions, wheel, resupply and medkits passed.")
