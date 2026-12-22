"""Smoke visibility, equipment controls and physical projectile checks."""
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
      const key=(code,on=true)=>window.dispatchEvent(new KeyboardEvent(on?'keydown':'keyup',{code}));
      const tick=n=>{for(let i=0;i<n;i++)tickGear(1/120)};
      kit[6]=3;reset();mode('live');
      const g=enemies.find(e=>e!==security.operator);enemies=[g];
      Object.assign(p,{x:1600,y:1790,a:0});
      Object.assign(g,{x:1610,y:1475,a:PI,cd:10,until:12});
      const cam={x:1600,y:1460,a:PI};
      const cost=acousticField(p)(g);
      check(cameraSees(cam,viewpoint())&&sightLine(g,p),'open lane');
      key('KeyG');check(primed&&charges===2&&!tosses.length,'preview');
      scene(frameAim(.01));
      canvas.dispatchEvent(new MouseEvent('mousedown',{button:0}));
      key('KeyG',false);
      check(!primed&&!tosses.length&&!stats.fired,'cancel consumes nothing');
      key('KeyG');mode('paused');key('KeyG',false);mode('live');
      check(!primed&&charges===2,'pause cancels');
      key('KeyG');canvas.dispatchEvent(new MouseEvent('mousedown',{button:2}));
      const target=throwPlan();
      check(target.d===128,'short throw');
      key('KeyG',false);releaseInput('Mouse2');
      tick(70);check(!clouds.length&&charges===1&&dist(tosses[0],target)<.01,'landing point and fuse');
      tick(220);
      check(!cameraSees(cam,viewpoint())&&!sightLine(p,g)&&!sightLine(g,p),'mutual concealment');
      check(cost===acousticField(p)(g)&&clearView(g,p),'sound and movement unaffected');
      check(!g.stun&&!detected&&g.task==='investigate','local hiss');
      const aim=frameAim(.01);
      check(!aim.body&&aim.distance<dist(p,g),'no reticle lock');
      scene(aim);feedDisplay();capture(true);
      const snapshot=track.at(-1).smoke[0];
      check(snapshot.rim.length===96&&snapshot.opacity===1,'replay footprint');
      launch(p,0,true);advanceRounds(.04);
      check(g.hp<2,'round crosses smoke');
      tick(950);check(!clouds.length&&sightLine(g,p)&&cameraSees(cam,viewpoint()),'dissipation');
      check(snapshot.opacity===1,'replay mutated');
      time=10;capture(true);review();replayFrame(0);
      reset();mode('live');enemies=[];
      Object.assign(p,{x:1600,y:2120,a:0});
      key('KeyG');key('KeyG',false);tick(300);
      check(clouds[0].y===1975,'closed door stops canister');
      check(!obscured({x:1600,y:1920},{x:1600,y:1820}),'smoke leaked through door');
      useGear();tick(230);
      check(clouds.length===2&&!charges,'overlap and inventory');
      reset('range');check(!clouds.length&&!primed&&!tosses.length,'reset');
      for(const i of [0,1,2]){
       kit[6]=i;reset();mode('live');enemies=[];p.hp=50;
       key('KeyG');
       if(i===1)check(p.hp===90&&!primed,'immediate medkit');
       key('KeyG',false);
       check(charges===(i===2?2:1),'existing charge counts');
       if(i!==1)check(tosses.length===1&&tosses[0].decoy===(i===2),'throw equipment');
       tick(460);check(!clouds.length&&!tosses.length,'equipment lifetime')
      }
      ac=new OfflineAudioContext(2,48000,48000);
      const vent=caseSample('smokeVent',0).getChannelData(0);
      check(vent.every(Number.isFinite)&&vent.some(v=>v>.1),'hiss generation')
    }""")
    browser.close()
    print("Smoke, CCTV, hearing, projectiles, throws, cancellation and gear passed.")
