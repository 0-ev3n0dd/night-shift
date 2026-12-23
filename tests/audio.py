"""Check game acoustics, movement, local hearing and rendered stereo audio."""
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    game = Path(__file__).resolve().parents[1] / "index.html"
    page.route("http://localhost/", lambda r: r.fulfill(path=game))
    page.goto("http://localhost/")
    page.evaluate("""()=>{
      const check=(ok,label)=>{if(!ok)throw Error(label)};
      reset();mode('live');
      const e=enemies[0];enemies=[e];
      Object.assign(p,{x:1500,y:1220,a:0});
      Object.assign(e,{x:1720,y:1220,task:'guard',hp:2,stun:0,alert:false});
      solid=[];
      const clear=spatial(e);
      check(clear.pan>.9&&spatial({x:1280,y:p.y}).pan<-.9,'stereo bearings');
      p.a=PI;check(spatial(e).pan<-.9,'listener rotation');p.a=0;
      check(spatial({x:1900,y:p.y}).level<clear.level,'distance');
      const obstacle={x:1610,y:1100,w:14,h:250,type:'wall'};
      solid=[obstacle];
      const blocked=spatial(e);
      check(blocked.level<clear.level*.5&&blocked.cutoff<clear.cutoff*.3,'wall');
      obstacle.type='desk';
      check(spatial(e,false,3).wall&&!spatial(e,false,47).wall,'sound height');
      const doorLeaf={type:'door',hx:1610,hy:1175,base:PI/2};
      solid=[doorLeaf];orient(doorLeaf,0);
      check(spatial(e).wall,'closed door');
      orient(doorLeaf,PI/2);
      check(!spatial(e).wall,'open door');
      solid=[];muted=true;
      hearStep(.35);check(!e.memory,'soft steps');
      hearStep(2.2);check(e.task==='investigate'&&!report&&!e.alert,'local hearing while muted');
      enemies=[];muted=false;
      const original=play,events=[];
      play=(name,level,o,opts)=>events.push({name,level,o});
      function gait(speed,actor=p){
        events.length=0;actor.paceEnergy=0;
        actor.phase=0;actor.gait=null;
        for(let i=0;i<240;i++){
          actor.mx=speed/120;motion(actor,1/120)
        }
        return events.filter(v=>v.name==='floor'&&v.o===actor).map(v=>v.level)
      }
      const slow=gait(91),walk=gait(177),fast=gait(265);
      check(slow.length<walk.length&&walk.length<fast.length,'cadence');
      check(max(...slow)<max(...walk)&&max(...walk)<max(...fast),'speed gain');
      const before=p.paceEnergy;
      footContact(p,0,.01,0);
      check(p.paceEnergy<before&&p.paceEnergy>before*.8,'momentum decay');
      check(!gait(0).length&&max(...gait(57,e))<max(...gait(146,e)),'guard movement');
      for(const loadout of guardKits){
        e.loadout=loadout;e.rounds=0;e.feed=issueFeed(loadout.gun,0);guardReload(e);events.length=0;
        while(e.reload>0)e.reload=tickReload(e,e.reload,1/120);
        const cues=events.filter(v=>v.o===e).map(v=>v.name);
        check(loadout.gun.pellets?cues.filter(n=>n==='shell').length===3:
              cues.join()==='release,cloth,latch,cloth,seat,bolt,snap','guard foley '+cues)
      }
      reset('range');mode('live');solid=[];
      function input(modifier){
        Object.assign(p,{x:bay.x,y:bay.y,a:0,paceEnergy:0,duck:0,crouch:false});
        keys={};focus=false;step=0;events.length=0;
        window.dispatchEvent(new KeyboardEvent('keydown',{code:'KeyD'}));
        if(modifier==='focus')canvas.dispatchEvent(new MouseEvent('mousedown',{button:2}));
        else if(modifier)window.dispatchEvent(new KeyboardEvent('keydown',{code:modifier}));
        for(let i=0;i<120;i++)update(1/120);
        return events.filter(v=>v.name==='grid').map(v=>v.level)
      }
      const aim=input('focus'),normal=input(),run=input('ShiftLeft'),low=input('ControlLeft');
      check(aim.length>0&&low.length>0&&max(...aim)<max(...normal)&&
            max(...low)<max(...normal)&&max(...normal)<max(...run),'movement input mix');
      play=original;mode('paused')
    }""")
    for rate in (44100, 48000, 96000):
        page.reload()
        page.evaluate("""async rate=>{
          reset();state='live';solid=[];p.a=0;
          ac=new OfflineAudioContext(2,rate,rate);
          mixer();
          const source={x:p.x+180,y:p.y,loadout:guardKits[0]};
          reportSound(source,false);
          updateAudio();state='paused';
          if(!master||Object.keys(verb).length!==3)throw Error('audio initialization');
          const output=await ac.startRendering();
          const energy=i=>output.getChannelData(i).reduce((a,x)=>a+x*x,0);
          if(!(energy(1)>energy(0)*1.2))throw Error('stereo mix '+rate)
        }""", rate)
    browser.close()
    print("Footfalls, guard hearing, reload cues, obstructions and stereo renders passed.")
