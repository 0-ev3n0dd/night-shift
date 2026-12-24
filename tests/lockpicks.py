"""Quiet entry, local sound, kit handling and existing breach controls."""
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
      gearRow=6;kit[6]=5;gearKey('ArrowRight');closeArmory(true)
    }""")
    page.reload()
    page.evaluate("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      const down=code=>window.dispatchEvent(new KeyboardEvent('keydown',{code}));
      const up=code=>window.dispatchEvent(new KeyboardEvent('keyup',{code}));
      const tap=k=>{down(k);up(k)};
      function tick(n){while(n--)update(1/120)}
      check(kit[6]===6&&equipmentCount()===1,'saved kit');
      muted=true;op=0;
      let guards;
      function setup(side=1){
        reset();mode('live');guards=enemies;enemies=[];
        Object.assign(p,{x:1624,y:1960+side*42,a:side===1?0:PI});
        tick(1);near.access='lock';return near
      }
      for(const side of [-1,1]){
        const d=setup(side),mass=loadDistribution();
        check(interactionList().map(a=>a.id).join()==='pick,kick','choices');
        tap('KeyG');check(!primed&&charges===1&&!tosses.length,'cannot throw picks');
        down('KeyF');tick(40);check(wheel&&choice.id==='pick','wheel');
        up('KeyF');tick(130);
        const load=loadDistribution();
        check(load.transfer===120&&mass.belt-load.belt===120&&load.total===mass.total,'tool in hand');
        operator(p,weaponOrigin());hud();
        tick(165);
        check(!d.access&&!d.breached&&!d.open&&!d.turn&&!d.moving&&!p.action,'closed and unlocked');
        check(charges===1&&loadDistribution().belt===mass.belt&&!security.offline,'reusable');
        tap('KeyF');check(d.open&&!d.kick,'standard opening')
      }
      let d=setup();
      for(const code of ['KeyW','KeyF','ShiftLeft']){
        tap('KeyF');tick(75);check(p.action?.pick,'tap starts picking');
        tap(code);check(!p.action&&d.access==='lock','interrupt '+code)
      }
      tap('KeyF');tick(50);mode('paused');mode('live');
      check(!p.action&&d.access==='lock','pause cancels');
      tap('KeyF');tick(20);p.x=d.hx+6;tick(1);
      check(!p.action&&d.access==='lock','lost reach');
      tap('KeyF');check(!p.action,'too far');
      d=setup();tap('KeyF');tick(30);d.secured={};animateDoors(.1);
      check(!p.action&&interactionList()[0].title==='Powered lock'&&!interactionList().some(a=>a.id==='pick'),'power interlock');
      d.access='sealed';tap('KeyF');check(!p.action&&!d.open,'barricade');
      d=setup();down('ShiftLeft');tap('KeyF');up('ShiftLeft');
      check(d.breached&&d.kick,'sprint breach');
      d=setup();tap('KeyF');
      const [close,far]=guards;
      for(const [e,x] of [[close,1638],[far,1890]])
        Object.assign(e,{x,y:1994,role:null,task:'patrol',alert:0,call:null,stun:0});
      enemies=[close,far];animateDoors(.92);
      check(close.task==='investigate'&&close.clues.sound&&!far.clues.sound,'local investigation');
      enemies=[];d.access=null;animateDoors(.2);
      check(!p.action&&!d.open,'external unlock');
      reset();mode('live');enemies=[];
      const lock=doors.find(d=>pickable(d)&&!d.secured);
      check(lock,'mission lock');
      const at=latchPoint(lock,1);
      Object.assign(p,{x:at.x-22*lock.v,y:at.y+22*lock.u});near=lock;
      const other=doors.filter(d=>d!==lock&&d.access);
      capturing='KeyF';captureBinding('KeyJ');tap('KeyJ');animateDoors(2.5);
      check(!lock.access&&other.every(d=>d.access),'only selected lock opens locally')
    }""")
    browser.close()
    print("Lockpick kit, door states, interruptions and local sound passed.")
