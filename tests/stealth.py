"""Integrated stealth checks for the packed mission build."""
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
      const dt=1/120;
      reset();mode('live');lamp=false;muted=true;difficulty=1;time=10;
      const [g,ally]=enemies.filter(e=>e!==security.operator);
      enemies=[g,ally];
      Object.assign(p,{x:2110,y:590,forward:0,right:0,duck:0});
      Object.assign(g,{x:2110,y:435,a:PI,task:'guard',cd:20,until:100,checkAt:100});
      Object.assign(ally,{x:550,y:580});
      function sample(initial=0){
        g.glimpse=initial;guardThink(g,dt);
        check(!g.alert&&!detected,'one frame cannot confirm');
        return g.glimpse
      }
      // Compare the same lane before patrol flashlights have swung onto it.
      const mains=sample();hearStep(1);
      check(mains>0&&!g.memory,'powered pumps cover walking');
      circuits[3].panel.off=true;
      const dark=sample();hearStep(1);
      check(dark>0&&dark<mains&&g.memory&&!report,'outage trades sight for sound');
      check(sample()>dark&&!ally.clues.sound,'local sound sharpens recognition');
      time+=.8;hearStep(1);
      check(g.task==='investigate'&&!report&&!detected,'repeated quiet steps');
      enemies=[];powerStep(4.1);enemies=[g,ally];time+=4.1;
      const standbyView=sample();
      check(standbyView>dark&&standbyView<mains&&!machineField(g).level,'emergency light only');
      circuits[4].panel.off=true;powerStep(.01);
      check(sample()===dark,'generator isolation restores blackout');
      g.torch=.55;lightingStep(dt);
      check(sample()>dark,'patrol light reveals movement');
      g.torch=0;beamExposure=0;
      circuits[3].panel.off=circuits[4].panel.off=false;powerStep(.01);
      p.forward=1.4;check(sample()>mains,'sprinting');
      p.forward=0;p.duck=1;check(sample()<mains,'crouching');p.duck=0;

      // A discovery and a sound may reinforce each other locally.
      Object.assign(ally,{x:2110,y:563,hp:0,fall:1});
      g.checkAt=0;g.listenUntil=0;inspectScene(g);
      check(g.call?.clue===ally&&sample()>mains&&!report,'evidence sharpens attention');
      const evidence=attention(g,p);
      disturb(p,280);
      check(attention(g,p)===evidence,'do not interrupt evidence call');
      g.call=null;disturb(p,280);
      check(attention(g,p)>evidence&&attention(g,p)<=.85,'combined clues capped');
      const frozen=pos(p);
      p.x+=220;ally.x+=220;
      check(!attention(g,p)&&dist(g.clues.sound.at,frozen)===0&&g.clues.evidence.at.x===2110,
        'clues cannot follow hidden movement');
      Object.assign(p,frozen);
      time+=10;check(!attention(g,p),'clues expire');

      const lens={x:g.x,y:g.y,a:PI};
      clouds=[{x:2110,y:515,elapsed:.12,refresh:0}];tickSmoke(.01);
      const thin=sample(),camera=cameraClarity(lens,viewpoint());
      check(thin>0&&thin<mains&&camera>0&&camera<1,'thin smoke attenuates both');
      g.lastGlimpse=pos(p);
      clouds[0].elapsed=2;tickSmoke(.01);lamp=true;
      check(!sample(.6)&&g.clues.glimpse&&!cameraSees(lens,viewpoint()),'dense smoke stops sight');
      time+=1;hearStep(1.8);
      check(g.clues.sound.until>time&&!sample()&&!report&&!detected,'hearing through smoke');
      clouds=[];solid.push({type:'wall',x:2050,y:490,w:120,h:12});
      check(!sample()&&!report,'no confirmation through walls');
      reset();check(enemies.every(e=>!attention(e,p)),'mission reset');

      // Same real boot contact in the Generator aisle with its breaker on/off.
      mode('live');lamp=false;time=10;kit[5]=0;
      const watcher=enemies.find(e=>e!==security.operator);enemies=[watcher];
      Object.assign(watcher,{x:2570,y:520,a:-PI/2,task:'guard',cd:20,until:100,checkAt:100});
      Object.assign(p,{x:2415,y:520,a:PI/2,paceEnergy:1,forward:1});
      function cross(){
        watcher.glimpse=0;
        footContact(p,177*dt,dt,1);guardThink(watcher,dt);
        return watcher.glimpse
      }
      const before=cross();
      check(before>0&&!watcher.memory,'generator masks real footfall');
      circuits[4].panel.off=true;
      const after=cross();
      check(after>0&&after<before&&watcher.clues.sound&&!report,'darker aisle, exposed step');

      reset();mode('live');lamp=false;
      const cam=mountCamera([1388,920,PI/2,1],0);
      security.cameras=[cam];Object.assign(p,{x:1540,y:920});
      function exposure(){
        security.exposure=0;tickSecurity(.2);return security.exposure
      }
      const still=exposure();p.forward=1;
      check(still>0&&exposure()>still,'motion speeds camera lock');
      p.forward=0;p.duck=1;check(exposure()<still,'low posture on camera');
      p.duck=0;clouds=[{x:1470,y:920,elapsed:.12,refresh:0}];tickSmoke(.01);
      check(exposure()>0&&exposure()<still,'camera integrates smoke');
      clouds[0].elapsed=2;tickSmoke(.01);
      check(!exposure()&&!report,'camera loses sight in dense smoke');
    }""")
    browser.close()
    print("Lighting, movement, smoke, local sound, evidence and outage checks passed.")
