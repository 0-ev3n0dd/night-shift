"""Check body handling, search rewards and discovery in the packed game."""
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
      function setup(){
        op=0;reset();mode('live');
        const [b,g]=enemies;enemies=[b];
        Object.assign(b,{x:1360,y:2296,hp:0,fall:1,a:-.52});
        Object.assign(p,{x:1360,y:2340,a:0});
        return [b,g]
      }
      for(const hz of [30,60,144]){
        const [b,g]=setup();
        down('KeyB');tick(Math.ceil(hz*.3),hz);
        check(p.action?.body===b&&!b.searched,'grip');
        down('KeyA');tick(Math.round(1.65*hz),hz);up('KeyA');
        down('KeyS');tick(Math.round(.6*hz),hz);up('KeyS');up('KeyB');
        check(!p.action&&p.fatigue>.05&&dist(p,b)<54&&b.x<1285,'drag and drop '+hz+' '+b.x);
        const drop=pos(b);
        tick(20);check(!dist(drop,b),'body remains');
        Object.assign(g,{x:1247,y:2110,a:PI,task:'guard',alert:false,checkAt:0,role:null,listenUntil:0});
        enemies.push(g);inspectScene(g);
        check(!g.call,'crate conceals body');
        Object.assign(g,{x:b.x+135,y:b.y,a:-PI/2,checkAt:0});inspectScene(g);
        check(g.call?.clue===b&&g.task==='investigate'&&!dist(g.goal,drop),'new position investigated');
        b.x+=65;time+=2;radioTick();
        check(b.reported&&!dist(report.at,drop),'report remembers sighting, no tracking')
      }
      {
        const [b,g]=setup();enemies.push(g);g.stun=10;
        armor=14;armorMax=20;
        down('KeyB');up('KeyB');tick(30);
        check(!b.searched,'search takes time');
        mode('paused');mode('live');tick(120);
        check(!b.searched&&armor===14,'pause cancels search');
        down('KeyB');up('KeyB');tick(120);
        check(b.searched&&armor===20&&g.postKnown,'capped armor and post intel');
        down('Tab');frame(last+16);up('Tab');
        armor=1;down('KeyB');up('KeyB');tick(120);
        check(armor===1&&!p.action,'no repeat rewards')
      }
      {
        const [b]=setup();
        b.fall=.7;down('KeyB');up('KeyB');check(!p.action,'still falling');
        b.fall=1;
        Object.assign(p,{x:1600,y:1984});Object.assign(b,{x:1600,y:1936});
        down('KeyB');up('KeyB');check(!p.action,'no reach through closed door');
        Object.assign(p,{x:1247,y:2300});Object.assign(b,{x:1247,y:2340});
        down('KeyB');tick(40);down('KeyW');tick(180);up('KeyW');
        check(p.y>=2282&&b.y>=2321,'cover blocks movement');
        down('KeyR');check(!p.action,'reload releases body');up('KeyR');up('KeyB')
      }
      {
        const [b]=setup();
        Object.assign(p,{x:1300,y:2290});Object.assign(b,{x:1300,y:2249});
        down('KeyB');tick(40);down('KeyA');
        for(let i=0;i<150;i++){
          tick(1);
          check(!solid.some(r=>touches(b.x,b.y,r,14.99)),'body clips crate');
          check(clearView(p,b)&&dist(p,b)<=42.01,'tether crosses corner')
        }
        up('KeyA');up('KeyB')
      }
      {
        const [b,g]=setup();
        p.x=b.x=1600;p.y=2220;b.y=2176;
        const noises=[],original=disturb;
        disturb=(at,radius)=>{if(at===b)noises.push(radius)};
        down('KeyB');tick(40);down('KeyS');tick(80);
        check(noises.includes(110),'drag sound source');
        down('ControlLeft');up('ControlLeft');tick(130);
        check(noises.includes(64),'crouched drag is quieter '+[noises,p.crouch,p.y,b.y,!!p.action]);
        up('KeyS');up('KeyB');disturb=original
      }
      {
        const [b]=setup();capturing='KeyB';captureBinding('KeyJ');
        down('KeyJ');tick(50);check(p.action?.body===b,'remapped drag');
        up('KeyJ');check(!p.action,'remapped release');
        reset();check(enemies.every(e=>!e.searched&&!e.postKnown),'fresh mission');
        reset('range');mode('live');check(!nearbyBody(),'training excluded')
      }
    }""")
    browser.close()
print("Body handling, search, cover, guard discovery, radio memory and controls passed.")
