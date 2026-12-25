"""Matched encounters for individual guard traits and stress recovery."""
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
    metrics = page.evaluate("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      const dt=1/120;
      let seed=381;
      const random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      Math.random=random;
      reset();
      for(const key of ['confidence','aggression','experience']){
        const values=enemies.map(e=>e.traits[key]);
        check(new Set(values).size===38&&min(...values)<.1&&max(...values)>.9,key)
      }
      function setup(confidence=.5,aggression=.5,experience=.5){
        Math.random=random;seed=26;
        reset();mode('live');time=10;muted=true;lamp=true;difficulty=1;
        const g=enemies.find(e=>e!==security.operator);
        enemies=[g];Math.random=()=>.5;
        Object.assign(p,{x:610,y:370,a:-PI/2});
        Object.assign(g,{x:390,y:370,a:PI/2,task:'guard',cd:0,nextCover:100,
          traits:{confidence,aggression,experience},loadout:guardKits[0],rounds:30});
        return g
      }
      function step(g){
        time+=dt;guardThink(g,dt);radioTick()
      }
      function firstShot(experience){
        const g=setup(.5,.5,experience);
        for(let i=1;i<=180;i++){
          step(g);
          if(shots.length)return i
        }
        throw Error('never fired')
      }
      const novice=firstShot(.05),veteran=firstShot(.95);
      check(veteran+15<novice,'experience changes time to actual first shot');

      function decision(aggression){
        const g=setup(.5,aggression,.5);
        Object.assign(g,{x:770,a:-PI/2,nextCover:0});
        p.x=390;
        pressureGuard(g,.37);step(g);
        return g.task
      }
      check(decision(.05)==='cover'&&decision(.95)==='fight','aggression affects cover choice');
      function pause(aggression,stress){
        const g=setup(.5,aggression);
        Object.assign(g,{memory:pos(p),stress});
        guardFire(g,220);guardFire(g,220);
        check(!g.shots&&g.rounds===28,'kit still controls burst length');
        return g.cd
      }
      check(pause(.95,0)<pause(.05,0)&&pause(.5,.85)>pause(.5,0),'volley spacing');
      function burst(confidence){
        const g=setup(confidence);
        for(let i=0;i<2;i++){
          const b={x:330,y:375,dx:1,dy:0,group:{}};
          nearGuards(b,120,null);
          const once=g.stress;
          nearGuards({...b},120,null);
          check(g.stress===once,'one stress dose per group')
        }
        check(!g.memory&&!report&&!g.alert&&!g.call,'near misses convey no location');
        return g
      }
      const confident=burst(.95),g=burst(.05);
      check(g.stress>confident.stress&&!confident.hesitateUntil&&g.hesitateUntil>time,'confidence');
      // Isolate hesitation from the separate panic response covered in morale.py.
      g.rallyUntil=time+3;
      const end=g.hesitateUntil;
      pressureGuard(g,.6);
      check(g.stress<=1&&g.hesitateUntil===end,'bounded hesitation');
      step(g);
      check(g.call&&g.alert,'still calls on confirmed sight');
      g.cd=0;
      while(time+dt<end)step(g);
      check(!shots.length&&g.duck>.85,'breaks aim and ducks');
      for(let i=0;i<180&&!shots.length;i++)step(g);
      check(shots.length,'recovers and fires');
      // Hesitation can end before the contact call finishes.
      const deadline=g.call?g.call.start+g.call.duration+dt:time;
      while(!report&&time<deadline)step(g);
      check(report&&intel.contacts===1,'completes contact call');
      const spotter={x:g.x+30,y:g.y};
      check(hasSupport(spotter,p),'active guard covers a teammate');
      time=g.nextHesitation;
      pressureGuard(g,.6);g.flinch=0;
      check(g.hesitateUntil>time&&!hasSupport(spotter,p),'hesitant guard cannot support a push');
      g.alert=false;g.pressure=0;g.stress=1;g.task='hold';
      recoverStress(g,1);const hidden=g.stress;
      g.task='fight';g.alert=true;g.stress=1;recoverStress(g,1);
      check(hidden<g.stress,'cover aids recovery');
      g.stress=1;g.pressure=1;recoverStress(g,1);
      check(g.stress===1,'no recovery under fire');
      g.pressure=0;g.alert=false;
      for(let i=0;i<1600;i++)recoverStress(g,dt);
      check(!g.stress,'eventual recovery');
      const flashed=setup();
      tosses=[{...pos(flashed),age:.61,left:0,burst:0,pulses:0}];
      tickGear(.02);
      check(flashed.stun>0&&flashed.stress>0,'blast adds lingering stress');
      Math.random=random;reset();
      check(enemies.every(e=>!e.stress&&!e.hesitateUntil&&!e.nextHesitation),'clean deployment');
      return {novice,veteran}
    }""")
    browser.close()
    print("Matched first-shot ticks at 120 Hz", metrics)
