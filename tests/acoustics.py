"""Wet boot contacts, equipment noise, local hearing and first reflections."""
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
      reset();mode('live');muted=true;
      const guard=enemies.find(e=>e!==security.operator);
      enemies=[guard];
      const original=play;
      let events=[],heard=0;
      const hearing=hearStep;
      hearStep=force=>{heard=force;hearing(force)};
      play=(name,level,o,options)=>events.push({name,level,o,options});
      function step(o,speed,side=1){
        events=[];heard=0;o.gait=null;o.paceEnergy=(speed/177)**2;
        footContact(o,speed/120,1/120,side);
        return events.find(e=>e.name==='rattle')?.level||0
      }
      Object.assign(p,{x:1570,y:2100,a:0,duck:0});
      Object.assign(guard,{x:1600,y:1930,task:'guard',memory:null});
      const d=doors.find(d=>d.hy===1960&&d.hx===1555);
      orient(d,0);const normal=step(p,177),splashForce=heard;
      check(!guard.memory&&events.some(v=>v.name==='splash')&&ripples.length===1,'closed door');
      orient(d,PI/2);step(p,177);
      check(guard.memory&&!guard.alert&&!report,'open door hearing while muted');
      guard.memory=null;guard.lastHeard=-100;guard.task='guard';
      p.duck=1;step(p,88);check(!guard.memory&&heard<splashForce,'slow crouch');
      p.duck=0;p.x=1710;step(p,177);
      check(heard<splashForce&&!events.some(v=>v.name==='splash'),'wet pavement');
      p.x=1669;step(p,177,-1);check(events.some(v=>v.name==='splash'),'left boot in water');
      step(p,177,1);check(!events.some(v=>v.name==='splash'),'right boot dry');
      kit[5]=0;const light=step(p,177),lightForce=heard;
      kit[5]=2;const heavy=step(p,177);
      check(heavy>normal&&normal>light&&heard>lightForce,'carried load');
      check(step(p,265)>heavy&&step(p,91)<light,'momentum');
      step(p,0);check(!events.length,'stationary');
      Object.assign(guard,{x:1570,y:2100,a:0});
      check(step(guard,145)>0&&events.some(e=>e.name==='splash'&&e.o===guard)&&!heard,'guard foley');
      time+=1;drawRipples();check(!ripples.length,'ripple decay');
      Object.assign(p,{x:0,y:0,a:0});
      const wall={type:'wall',x:100,y:-180,w:20,h:360},source={x:0,y:80};
      solid=[wall];
      const right=earlyReturns(source)[0];
      check(right&&right.pan>.7&&Math.abs(right.at.y-40)<.01,'specular point');
      p.a=PI;check(earlyReturns(source)[0].pan<-.7,'listener rotation');p.a=0;
      wall.type='locker';const metal=earlyReturns(source)[0];
      wall.type='crate';const wood=earlyReturns(source,4)[0];
      check(metal.gain>wood.gain&&metal.cutoff>wood.cutoff,'material');
      wall.type='wall';wall.x=210;
      check(earlyReturns(source)[0].delay>right.delay,'extra travel time');
      wall.x=100;solid.push({type:'wall',x:42,y:54,w:15,h:14});
      check(!earlyReturns(source).some(v=>v.at.x===100),'blocked return');
      const leaf={type:'door',hx:100,hy:-5,base:PI/2};solid=[leaf];orient(leaf,0);
      check(earlyReturns(source).length===1,'door return');
      orient(leaf,-PI/2);check(!earlyReturns(source).length,'door moved');
      reset('hub');check(!poolAt(1570,2100)&&!ripples.length,'training reset');
      play=original;muted=false;
      ac=new OfflineAudioContext(2,48000,48000);mixer();
      for(const kind of ['rattle','splash']){
        const samples=new Set();
        for(let i=0;i<4;i++){
          const data=caseSample(kind,i).getChannelData(0);
          const energy=data.reduce((s,x)=>s+x*x,0);
          check(energy>1&&Number.isFinite(energy),'silent or invalid '+kind);
          samples.add(energy)
        }
        check(samples.size===4,'sample variety')
      }
      Object.assign(p,{x:0,y:0,a:0});solid=[wall];
      const voice=ac.createBufferSource();voice.buffer=caseSample('splash',0);
      reflections(voice,p,.8,3);voice.start();
      const result=await ac.startRendering();
      const energy=i=>result.getChannelData(i).reduce((s,x)=>s+x*x,0);
      check(energy(1)>energy(0)*3&&energy(1)>0,'rendered right reflection')
    }""")
    browser.close()
print("Puddles, kit noise, guard hearing, moving doors and stereo returns passed.")
