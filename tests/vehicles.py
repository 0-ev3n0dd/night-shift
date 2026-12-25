"""Dock 09 arrivals, pedestrian safety, cover, extraction and spatial audio."""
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
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.evaluate("""async()=>{
      let seed=56;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      function check(ok,message){if(!ok)throw Error(message)}
      function start(i){
        op=i;previewFor(op).shift=0;reset();mode('live');muted=true;
        Object.assign(p,{x:1600,y:2300,a:0});
        enemies=[];civilians=[]
      }
      function advance(seconds,hz=60){
        for(let i=0;i<Math.round(seconds*hz);i++){time+=1/hz;trafficStep(1/hz)}
      }
      function routes(t){
        for(let i=0;i<entries.length;i++){
          const a=entryPoint(i),door=entries[i];
          const path=route(a,door,false);
          check(path.length&&dist(path.at(-1),door)<35,'entry blocked '+i);
          check(path.every(cell=>!touches(cell.x,cell.y,t,16)),'walk through truck '+i)
        }
      }
      for(const [i,hz] of [30,60,120,60].entries()){
        start(i);
        const count=solid.length,events=[];
        let last;
        for(let frame=0;frame<255*hz;frame++){
          advance(1/hz,hz);
          const t=traffic.truck;
          if(t?.phase!==last){
            last=t?.phase;events.push(last||'gone');
            if(last==='dock'){
              check(t.y===t.lane.stop&&t.lane===loadingLanes[t.trip],'wrong bay');
              routes(t)
            }
            if(!t)check(solid.length===count,'stale truck')
          }
          if(!t)continue;
          check(t.parts.every(r=>solid.includes(r))&&t.parts[0].y===t.y&&t.parts[1].y===t.y+132,'physics lag');
          check(entries.every((_,n)=>{
            const a=entryPoint(n);return !touches(a.x,a.y,t,85)
          }),'extraction overlap');
          check(!props.some(r=>r!==yardBoundary&&t.x<r.x+r.w&&t.x+t.w>r.x&&
            t.y<r.y+r.h&&t.y+t.h>r.y),'truck clips scenery')
        }
        check(events.join()==='reverse,dock,depart,gone,reverse,dock,depart,gone','schedule '+hz+' '+events)
      }

      start(0);
      Object.assign(p,{x:1776,y:2410});
      advance(64);
      const t=traffic.truck;
      function stopped(y){
        check(t.blocked&&!t.speed&&Math.abs(t.y-y)<.01,'unsafe stop '+t.y+' expected '+y);
        advance(1);check(t.y===y,'creeping')
      }
      stopped(2447);
      p.x=1600;enemies=[{x:1776,y:2310,hp:100}];
      advance(.4);check(!t.speed,'no restart delay');
      advance(4);stopped(2347);
      enemies=[];civilians=[{x:1776,y:2190,hp:100}];
      advance(4);stopped(2227);
      civilians=[];
      const cargo={type:'crate',x:1750,y:2110,w:38,h:30};
      solid.push(cargo);advance(5);stopped(2150);
      solid.pop();advance(4);
      check(t.phase==='dock','did not resume');
      const cell=cells[Math.floor((t.y+60)/20)*strideN+Math.floor(t.lane.x/20)];
      check(cell.free&&blocked(cell)&&workerBlocked(cell),'truck missing from navigation');
      Object.assign(p,{x:t.x-17,y:t.y+68,a:PI/2});
      const hit={},face=findPlayerCover(1,0);
      check(face?.r===t,'no cover');attachCover(face);
      check(ray(p,1,0,130,48,0,hit)===17&&hit.surface===t.parts[0]&&surfaceKind(hit.surface)==='metal','box shot');
      check(ray(point(p.x,t.y+160),1,0,130,80)===130&&ray(p,1,0,130,80)===17,'cab height');
      stampHit(hit.surface,{x:t.x,y:p.y,z:48},'metal');
      check(scars.get(hit.surface)[0].y===68,'impact detached');
      scene(frameAim(.016));capture(true);
      const recorded=track.at(-1).vehicle;
      advance(t.depart-time+.2);
      check(!p.brace&&t.phase==='depart'&&!t.speed,'cover release');
      Object.assign(p,{x:1776,y:2430});advance(5);
      stopped(2430-37-t.h);
      p.x=1600;advance(46);
      check(!traffic.truck&&!blocked(cell)&&!workerBlocked(cell),'exit cleanup');
      capture(true);check(recorded.y===2060&&!track.at(-1).vehicle,'replay mutation');
      review();replayAt=t.depart-1;replayFrame(.02);

      previewFor(op).shift=0;reset();mode('live');muted=true;
      Object.assign(p,{x:90,y:2480});
      for(let n=0;n<69*30;n++)update(1/30);
      check(traffic.truck?.phase==='dock','live update '+[time,traffic.truck?.phase,traffic.truck?.y,traffic.truck?.blocked]);
      for(const place of ['hub','range']){
        reset(place);advance(20);
        check(!traffic&&!solid.some(r=>r.vehicle),'truck in '+place)
      }
      start(0);advance(11);
      const at=traffic.truck;
      Object.assign(p,{x:at.x-80,y:at.y-2,a:0});
      check(machineField(p).level>0,'no engine masking');
      const hz=48000;
      ac=new OfflineAudioContext(2,hz,hz);muted=false;mixer();
      for(let i=0;i<4;i++)bed[i].pan.disconnect();
      adjustBeds();
      const sound=await ac.startRendering();
      const energy=i=>sound.getChannelData(i).reduce((s,x)=>s+x*x,0);
      check(energy(1)>2*energy(0),'truck sound not on right')
    }""")
    assert not errors, errors
    browser.close()
    print("Vehicle schedules, safe stops, entry routes, cover, replay and spatial sound passed.")
