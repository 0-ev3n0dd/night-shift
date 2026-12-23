"""Vent routing, local suspicion, power-dependent masking and stereo transit."""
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
    page.evaluate("""async()=>{
      function check(ok,message){if(!ok)throw Error(message)}
      reset();mode('live');time=10;muted=true;
      const g=enemies.find(e=>e!==security.operator);
      enemies=[g];
      for(const {inlet,outlet,id} of ducts){
        for(const end of [inlet,outlet])
          check(!solid.some(r=>touches(end.x,end.y,r,24)),id+' obstructed');
        check(ductPath(inlet,outlet)?.outlet===outlet&&ductPath(outlet,inlet)?.outlet===inlet,id+' both ways')
      }
      const {inlet,outlet}=ducts[0];
      check(!ductPath(inlet,inlet)&&!ductPath(inlet,ducts[2].outlet),'unlinked rooms');
      function listen(at){
        Object.assign(g,{...at,task:'guard',memory:null,stun:0,alert:false,lastHeard:-100})
      }
      Object.assign(p,inlet);listen(outlet);
      check(acousticField(p)(g)>220,'ordinary route blocked');
      hearStep(.78);check(!g.memory,'fan masks quiet step');
      circuits[1].panel.off=true;powerStep(.1);
      hearStep(.78);check(g.memory&&dist(g.memory,outlet)===0,'passive duct during outage');
      listen(outlet);hearStep(1.5);
      check(g.task==='investigate'&&!report&&!g.role&&dist(g.memory,outlet)===0,'local clue');
      listen(outlet);disturb(p,220);
      check(g.memory&&dist(g.memory,outlet)===0,'impact location');
      listen(outlet);const noise=weapon.noise;weapon.noise=220;
      signal(p,"shot");weapon.noise=noise;
      check(!report&&g.task==="investigate"&&dist(g.memory,outlet)===0,"duct-only shot stays local");
      enemies=[];circuits[1].panel.off=false;powerStep(.1);
      Object.assign(p,{x:2110,y:590});listen(point(2110,435));enemies=[g];
      hearStep(1);check(!g.memory&&machineField(g).level>.2,'pump masks walking');
      const generator=point(2500,625),idle=machineField(generator).level;
      enemies=[];circuits[3].panel.off=true;powerStep(4.1);
      check(emergencyLamp(circuits[3])&&machineField(g).level===0,'standby leaves pumps off');
      check(machineField(generator).level>idle,'generator ramps up');
      enemies=[g];hearStep(1);check(g.memory&&dist(g.memory,p)===0,'unmasked footsteps');
      circuits[4].panel.off=true;powerStep(.1);
      check(machineField(generator).level===0,'isolated generator');
      circuits[3].panel.off=false;powerStep(.1);
      listen(g);hearStep(1);check(!g.memory,'restored pumps mask again');

      Object.assign(p,{x:outlet.x-48,y:outlet.y,a:0});
      const mix=ventMix(inlet,0);
      p.a=Math.PI;
      check(mix.pan>0&&ventMix(inlet,0).pan<0,'listener-relative grille');
      muted=false;ac=new OfflineAudioContext(2,48000,48000);mixer();
      const src=ac.createBufferSource();src.buffer=caseSample('splash',0);
      ventSend(src,mix,.8);src.start();
      const result=await ac.startRendering();
      const energy=i=>result.getChannelData(i).reduce((sum,x)=>sum+x*x,0);
      check(energy(1)>2*energy(0)&&energy(1)>.00001,'stereo duct return');
      check(!result.getChannelData(1).slice(0,240).some(Boolean),'transit delay');
      ac=new OfflineAudioContext(2,48000,48000);master=null;mixer();
      Object.assign(g,{...inlet,paceEnergy:1,duck:0});
      footContact(g,177/120,1/120,1);
      check([...activeSounds].some(v=>v.vent),"guard step feeds vent");
      reset('hub');check(!ductPath(inlet,outlet)&&!machineField(generator).level,'hub isolated')
    }""")
    browser.close()
