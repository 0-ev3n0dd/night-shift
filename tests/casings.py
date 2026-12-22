"""Exercise ejection, contacts, sleeping cases and spatial casing audio."""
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
    page.evaluate("""async ()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      reset();mode('live');
      const guard=enemies[0],original=play,events=[];
      enemies=[];solid=[];Object.assign(p,{x:0,y:0,a:0});
      play=(name,level,o,options)=>events.push({name,level,options});
      const tick=n=>{for(let i=0;i<n;i++)tickCases(1/120)};
      const make=(x,y,h,vx=0)=>Object.assign(spawnCase(p,arsenal[0],0,viewpoint()),
        {x,y,h,vx,vy:0,vz:0});
      for(let i=0;i<10;i++)launch(p,0,true);
      check(new Set(casings.map(b=>b.vx)).size>8,'ejection variety');
      tick(360);
      check(casings.every(b=>b.asleep&&b.h===0),'settling');
      const count=events.length;tick(60);
      check(count===events.length,'idle noise');
      clearCases();events.length=0;
      const sleeve=make(12,0,31,-85);tick(1);
      check(sleeve.vx>0,'body deflection');
      clearCases();
      Object.assign(guard,{x:150,y:0,a:0,loadout:guardKits[0],rounds:5});
      launch(guard,0,false);
      check(casings.length===1&&casings[0].x>145,'guard ejection');
      clearCases();events.length=0;
      const wall={type:'wall',x:60,y:-100,w:10,h:200};solid=[wall];
      let b=make(57,0,35,225);tick(1);
      check(b.x<60&&b.vx<0&&events[0].name==='brass','wall');
      clearCases();wall.type='crate';
      b=make(65,0,46);tick(160);
      check(b.h===42&&b.asleep,'crate surface');
      clearCases();b=make(57,0,52,230);tick(9);
      check(b.x>70,'cleared crate');
      clearCases();solid=[];events.length=0;
      b=make(62,0,0,170);
      const other=make(66,0,0);other.asleep=true;tick(1);
      check(other.vx>b.vx&&!other.asleep&&events.some(e=>e.name==='caseTap'),'momentum transfer');
      clearCases();events.length=0;
      b=make(65,0,0,85);tick(1);
      check(events.some(e=>e.name==='caseRoll'),'rolling');
      clearCases();
      const d={type:'door',base:0,angularSpeed:2,hx:80,hy:0,from:0,clock:.25,moving:true};
      orient(d,.4);doors.push(d);solid=[d];
      b=make(d.cx-6*d.v,d.cy+6*d.u,0);b.asleep=true;tick(1);
      check(!touches(b.x,b.y,d,1)&&!b.asleep&&b.vy>0,'swinging door');
      doors.pop();solid=[];
      for(const actor of [p,guard]){
        clearCases();events.length=0;
        enemies=actor===p?[]:[guard];
        Object.assign(actor,{x:actor===p?0:110,y:0,a:0,phase:0,forward:1,right:0,peek:0,hp:1});
        b=make(actor.x-8,-7,0);b.asleep=true;
        tick(1);
        check(b.vy<0&&events.some(e=>e.name==='caseStep'),actor===p?'player boot':'guard boot');
        actor.forward=0;
      }
      enemies=[];clearCases();weapon=arsenal[2];
      launch(p,0,true);tick(30);check(!casings.length,'early pump');
      tick(7);check(casings.length===1&&casings[0].shell,'pump ejection');
      clearCases();weapon={...arsenal[5]};
      launch(p,0,true);launch(p,0,true);
      check(!casings.length,'cylinder retention');
      reloadAudio(p,.18,.2);reloadAudio(p,.18,.2);
      check(casings.length===2,'spent cylinder count');
      for(let i=0;i<200;i++)make(160,i,0);
      check(casings.length===caseLimit,'capacity');
      reset('range');check(!casings.length,'cleanup');
      play=original;ac=new OfflineAudioContext(2,48000,48000);mixer();
      for(const [i,name] of ['caseStep','caseTap','caseRoll'].entries()){
        play(name,.2,{x:p.x+50,y:p.y},{height:1,delay:i*.25});
      }
      const output=await ac.startRendering();
      const samples=output.getChannelData(1);
      for(let i=0;i<3;i++){
        const slice=samples.slice(i*12000,i*12000+11000);
        check(slice.every(Number.isFinite)&&slice.some(x=>Math.abs(x)>.001),'silent cue '+i)
      }
    }""")
    browser.close()
    print("Casing travel, doors, collisions, boots, reloads, sleep and sound passed.")
