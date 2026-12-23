"""Run real guard decisions at contested doorways in the packed game."""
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
      function setup(side=1,vertical=false){
        op=0;reset();mode('live');
        const e=enemies[0];enemies=[e];
        Object.assign(p,vertical?{x:278,y:900,a:PI/2}:{x:1600,y:1960+side*42,a:side>0?0:PI});
        Object.assign(e,vertical?{x:390,y:900,a:-PI/2}:{x:1600,y:1960-side*70,a:side>0?PI:0});
        Object.assign(e,{task:'guard',goal:null,until:20,role:null});
        tick(1);
        check(near&&!near.access,'test entrance');
        return [near,e]
      }
      function grip(){
        down('KeyH');tick(84);up('KeyH')
      }
      for(const [side,vertical] of [[1,false],[-1,false],[1,true]]){
        const [d,e]=setup(side,vertical);
        down('KeyH');tick(26);
        check(d.defender===e&&!doorHeld(d),'must reach before resisting');
        tick(56);up('KeyH');
        check(doorHeld(d)&&dist(e,e.action.palm)<24,'hand on panel');
        check(!e.alert&&!report&&!detected,'door movement is not player recognition');
        const angle=d.turn;
        down('KeyW');tick(48);up('KeyW');
        check(d.turn===angle&&!d.pushRate&&e.doorDuty.felt,'pressure resisted');
        down('KeyF');up('KeyF');tick(3);
        check(d.turn===angle&&!d.moving,'tap resisted');
        down('KeyF');p.doorPress.start-=400;tick(1);up('KeyF');tick(100);
        check(!d.defender&&!e.action&&e.stun>0&&d.open&&!d.moving,'kick breaks hold');
        check(!touches(e.x,e.y,d,14.99),'no clipping after kick')
      }
      {
        const [d,e]=setup();
        down('KeyF');up('KeyF');tick(84);
        check(doorHeld(d)&&!d.moving&&!d.open,'catch a normal opening')
      }
      for(const what of ['stun','pressure','destroy','death','retreat']){
        const [d,e]=setup();grip();check(doorHeld(d),'established '+what);
        if(what==='stun')e.stun=1;
        if(what==='pressure')pressureGuard(e,.8);
        if(what==='destroy'){d.ruined=true;solid=solid.filter(r=>r!==d)}
        if(what==='death')e.hp=0;
        if(what==='retreat'){p.y=2220;e.until=time+.5;tick(300)}
        tick(2);
        check(!d.defender&&!e.action?.bracing,'release '+what);
        if(what==='retreat')check(!e.doorDuty&&e.task==='patrol','resume patrol')
      }
      {
        const [d,e]=setup();e.a=0;grip();
        check(!d.defender&&!e.action?.bracing,'no detection behind guard')
      }
      {
        const [d,e]=setup();e.a=0;e.lastHeard=time;e.memory=pos(p);grip();
        check(doorHeld(d),'recent sound on opposite side')
      }
      {
        const [d,e]=setup();changeTask(e,'patrol',pos(p),10);
        down('KeyH');tick(30);up('KeyH');
        check(!d.defender&&e.doorDuty?.yielding,'passing patrol yields')
      }
    }""")
    browser.close()
print("Door response, orientation, pressure, kicks, interruptions and patrol recovery passed.")
