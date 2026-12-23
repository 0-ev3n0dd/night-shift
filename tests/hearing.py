"""Hearing dose, quiet clues, shared alerts and actual Web Audio output."""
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
      enemies=[g];solid=[];
      Object.assign(p,{x:550,y:520});
      Object.assign(g,{x:660,y:520,memory:null,alert:false,task:'guard',lastHeard:-100});
      const advance=seconds=>{for(let i=0;i<seconds*120;i++)hearingStep(1/120)};
      const original=weapon;
      weapon={...original,quiet:true,muzzle:0};
      reportSound(p,true);const suppressed=p.earLoad;
      weapon={...original,quiet:false,muzzle:0};p.earLoad=0;
      reportSound(p,true);const single=p.earLoad;
      check(single>5*suppressed&&single>g.earLoad,'suppression and distance');
      for(let i=0;i<12;i++){reportSound(p,true);advance(.1)}
      check(p.earLoad>single*2&&p.earLoad<=1,'sustained fire');
      weapon=original;
      advance(4);check(!p.earLoad&&!g.earLoad,'full recovery');
      solid=[{type:'wall',x:590,y:450,w:16,h:140}];
      exposeEars(p,1,580,6);const blocked=g.earLoad;
      solid=[];g.earLoad=0;exposeEars(p,1,580,6);
      check(g.earLoad>4*blocked,'shielded blast');
      hearStep(1);check(!g.memory,'impaired guard misses step');
      advance(4);hearStep(1);check(g.memory&&!report,'guard hears again');
      advance(1);check(!radioActivity&&!paActivity,'private suspicion stays local');
      signal(p,'shot',p);advance(1);
      check(radioActivity>.4&&!paActivity,'shared search traffic');
      g.alert=true;signal(p,'sight',g);advance(1);
      check(radioActivity>.9&&paActivity>.9,'confirmed contact');
      circuits[0].panel.off=true;advance(3);
      check(paActivity<.01&&radioActivity>.9,'power cut leaves radios');
      circuits[0].panel.off=false;advance(1);
      check(paActivity>.9,'powered again');
      security.offline=true;advance(3);check(paActivity<.01,'security offline');
      report=null;g.alert=false;advance(7);check(radioActivity<.01,'stand down');
      tosses=[{...pos(p),age:.61,left:0,burst:0,pulses:0}];tickGear(.02);
      check(p.earLoad===1,'flash detonation');
      mode('paused');frame(last+40);check(p.earLoad===1,'pause freezes recovery');
      reset('hub');check(!radioActivity&&!paActivity&&!p.earLoad,'clean reset');

      reset();state='live';muted=false;
      const hz=48000;
      ac=new OfflineAudioContext(2,hz*5,hz);mixer();
      const tone=ac.createOscillator(),gain=ac.createGain();
      tone.frequency.value=7000;gain.gain.value=.05;
      tone.connect(gain);gain.connect(worldBus);tone.start();tone.stop(1);
      p.earLoad=1;applyHearing(true);
      const restore=ac.suspend(.5),alarm=ac.suspend(1.25),pa=ac.suspend(3.75);
      const render=ac.startRendering();
      await restore;advance(4);applyHearing(true);await ac.resume();
      await alarm;radioActivity=1;adjustBeds();
      bed[0].pan.disconnect();
      bed[1].pan.disconnect();
      await ac.resume();
      await pa;bed[2].pan.disconnect();paActivity=1;adjustBeds();await ac.resume();
      const data=(await render).getChannelData(0);
      const energy=(a,b)=>data.slice(a*hz,b*hz).reduce((sum,v)=>sum+v*v,0);
      check(energy(.7,.95)>100*energy(.2,.45),'high frequencies return');
      check(energy(2.72,2.99)>.001,'rendered radio');
      check(energy(4.2,4.9)>.001,"rendered PA");
    }""")
    browser.close()
    print("Exposure, recovery, guard hearing, alerts, power and rendered sound passed.")
