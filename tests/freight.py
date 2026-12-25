"""Paper Trail freight, abandoned totes, physical recovery and route clearance."""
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
    page.evaluate("""()=>{
      let seed=43;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      function check(ok,msg){if(!ok)throw Error(msg)}
      function away(){Object.assign(p,{x:90,y:2480})}
      function setup(){
        op=0;pending[0]=null;entryIndex=2;reset();mode('live');muted=true;away();
        check(freightJobs.length===17&&!hostage.freight,'staffing');
        enemies=[];
        return civilians[2]
      }
      // Exercise complete loaded and empty legs with a real shift layout.
      for(const hz of [30,60,120]){
        const receiver=setup(),staff=civilians.filter(w=>w.freight);
        const walls=solid.length;
        let crossed=false,returned=false;
        for(const j of freightJobs)for(const pad of [j.load,j.store]){
          check(pad.stand.free&&!solid.some(r=>touches(pad.x,pad.y,r,14)),'blocked pad');
          check(doors.every(d=>hypot(d.hx-pad.x,d.hy-pad.y)>100),'door swing')
        }
        for(let i=0;i<hz*126;i++){
          const before=freightJobs.map(j=>j.deliveries);
          time+=1/hz;liftStep(1/hz);
          for(const [id,j] of freightJobs.entries()){
            if(j.deliveries!==before[id])check(j.bin===j.store&&!j.carrying&&!j.loaded,'false delivery')
          }
          for(const w of staff){
            const j=w.freight,old=pos(w),has=j.carrying;
            workerStep(w,1/hz);
            check(dist(old,w)<=(has?(j.loaded?35:46):52)/hz+.001,'wrong pace or teleport');
            if(i%10===0)check(!solid.some(r=>touches(w.x,w.y,r,14.99)),'wall clipping');
            if(has!==j.carrying){
              check(w.duck>.65&&dist(w,j.at.stand)<=3,'transfer away from pad');
              if(!has&&!j.loaded)returned=true
            }
            if(w===receiver&&room(w)===10&&j.loaded&&j.carrying)crossed=true
          }
          if(staff.every(w=>w.freight.deliveries>=2))break
        }
        const unfinished=staff.filter(w=>w.freight.deliveries<2);
        check(crossed&&returned&&!unfinished.length,'incomplete routes '+hz+' Hz '+unfinished.map(w=>w.id));
        check(solid.length===walls&&!detected&&!intel.contacts,'blocked floor or false alarm')
      }
      function tick(w,seconds){
        for(let i=0;i<Math.round(seconds*60);i++){time+=1/60;liftStep(1/60);workerStep(w,1/60)}
      }
      function carrier(){
        const w=setup(),j=w.freight;
        civilians=[w];
        Object.assign(w,{...pos(j.load.stand),a:j.load.a});
        w.x+=6;
        tick(w,5);
        check(j.carrying&&!j.handling&&j.loaded,'pickup after a nudge');
        Object.assign(w,{x:1600,y:1660,a:0,path:[],nextPlan:time});
        return w
      }
      let w=carrier(),j=w.freight;
      capture(true);
      Object.assign(p,{x:1600,y:1830,a:0});
      scene(frameAim(.01));
      commandWorker(w,'stopWorker');
      const bin=j.bin;
      check(!j.carrying&&bin!==j.load&&dist(w,bin)<17,'did not put down tote');
      tick(w,1);
      check(w.task==='stopped'&&w.hands>.95&&!j.carrying,'stop ignored');
      capture(true);scene(frameAim(.01));
      check(track[0].workers[0][7]===2&&!track.at(-1).workers[0][7],'mutable replay');
      away();tick(w,7);
      check(j.bin===bin&&!j.carrying&&!j.deliveries,'lift during stop');
      tick(w,6);
      check(j.loaded&&j.carrying&&j.bin===bin,'did not reclaim tote');
      review();replayFrame(0);

      w=carrier();j=w.freight;
      alarmWorker(w,{x:1600,y:1840},'shot');
      const left=j.bin;
      tick(w,3);
      check(!j.carrying&&j.loaded&&w.danger&&dist(w,left)>45,'did not abandon load');
      let recovered=false;
      for(let i=0;i<60*60&&!j.deliveries;i++){
        tick(w,1/60);
        if(!recovered&&j.carrying){
          check(!w.danger&&dist(w,left)<26&&j.bin===left,'remote pickup');
          recovered=true
        }
      }
      check(recovered&&j.deliveries===1,'failed to resume after flight');

      w=carrier();j=w.freight;
      const d=entries[2].d;
      d.access=null;orient(d,PI/2);d.open=true;
      const gap=closestCell({x:1600,y:1950});
      Object.assign(w,{x:gap.x,y:1910,a:PI,path:[gap],nextPlan:time+5});
      orient(d,0);d.open=false;
      tick(w,.5);
      check(!w.path.includes(gap)&&w.y<1920&&!j.deliveries,'walked through leaf');
      tick(w,35);
      check(j.deliveries===1,'failed to replan');

      w=carrier();j=w.freight;
      Object.assign(p,{x:1600,y:1830,a:0});
      commandWorker(w,'stopWorker');tick(w,1);commandWorker(w,'followWorker');
      tick(w,1);
      check(w.escort?.moving&&!j.carrying&&!j.deliveries,'escort conflict');
      w=carrier();j=w.freight;
      Object.assign(p,{x:1600,y:1830,a:0});
      launch(p,0,true);advanceRounds(.04);
      check(!w.hp&&!j.carrying&&dist(w,j.bin)<17,'casualty kept tote');
      scene(frameAim(.01));setup();
      check(!freightJobs.includes(j)&&freightJobs.every(job=>job.bin===job.load),'stale cargo');
      for(op=1;op<4;op++){reset();check(!freightJobs.length,'different mission')}
      op=0;reset('hub');check(!freightJobs.length,'hub');
      reset('range');check(!freightJobs.length,'training')
    }""")
    assert not errors, errors
    browser.close()
    print("Freight cycles at 30/60/120 Hz, interruptions, recovery, doors, replay and resets passed.")
