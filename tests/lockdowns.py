"""Confirmed reports, safe temporary locks, PA shelter and vehicle recall."""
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
      let seed=57;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      function check(ok,msg){if(!ok)throw Error(msg)}
      function setup(i=0){
        op=i%4;entryIndex=i%9;reset();mode('live');muted=true;
        Object.assign(p,{x:100,y:2420});
        check(onDesk()&&!lockdown,'reset')
      }
      function contact(){
        signal(point(1600,1360),'camera',security.operator);
        check(lockdown,'no warning')
      }
      function tick(seconds,hz=60){
        for(let i=0;i<Math.round(seconds*hz);i++){
          time+=1/hz;releaseLocks();lockdownTick();trafficStep(1/hz)
        }
      }
      function locked(){return doors.filter(d=>d.secured)}
      function routes(){
        const seen=new Set([closestCell(security.desk)]);
        for(const a of seen)for(const b of a.links)
          if(!seen.has(b)&&!blocked(b)&&!outside(b.x,b.y))seen.add(b);
        for(const g of entries){
          const pt=point(g.x+(g.x===320?42:g.x===2880?-42:0),g.y+(g.y===300?42:g.y===1960?-42:0));
          check(!g.d.access&&seen.has(closestCell(pt)),'isolated entry')
        }
        for(const t of [...targets,...enemies,...civilians])
          check(seen.has(closestCell(t)),'isolated target or person')
      }

      setup();
      const caller=enemies.find(g=>g!==security.operator&&!atStation(g));
      signal(caller,'decoy',p);signal(caller,'evidence',caller);
      check(!lockdown,'noise or evidence started lockdown');
      circuits[7].panel.off=true;signal(caller,'sight',caller);
      check(!lockdown,'unpowered desk');
      circuits[7].panel.off=false;security.operator.stun=1;signal(caller,'sight',caller);
      check(!lockdown,'unattended desk');
      security.operator.stun=0;signal(caller,'sight',caller);
      check(lockdown&&!lockdown.active,'no report');
      security.operator.stun=1;tick(.1);
      check(!lockdown,'warning continued without operator');

      // A real camera report, deliveries and the full game loop.
      setup();security.cameras[0]=mountCamera([1388,920,PI/2,1],0);
      Object.assign(p,{x:1540,y:920});tickSecurity(1.2);
      check(lockdown&&detected,'CCTV');
      Object.assign(p,{x:80,y:2430});
      for(let i=0;i<200;i++)update(1/60);
      check(lockdown?.active&&paActivity>.9,'live activation');
      scene(frameAim(.016));floorPlan();
      cutSecurity();
      check(!lockdown&&!locked().length&&!doors.some(d=>d.access==='lock'),'override');

      for(let i=0;i<36;i++){
        const hz=[30,60,120][i%3];
        setup(i);contact();
        const list=lockdown.planned;
        check(list.length>0&&list.length<=2&&list.every(g=>lockWarning(g.d)),'invalid plan');
        tick(2.9,hz);check(!lockdown.active&&!locked().length,'early latch');
        report=null;tick(.2,hz);
        check(lockdown.active&&locked().length===list.length,'missing locks');
        check(locked().every(d=>d.access==='lock'&&d.secured===lockdown&&!d.turn),'bad latch');
        routes();
        if(op!==3){
          keys.KeyF=true;
          for(const t of targets){
            Object.assign(p,pos(t));tickOps(3);
            if(op===2)tickOps(25)
          }
          check(exitZone,'objectives blocked');
          Object.assign(p,pos(exitZone));check(tickOps(2)&&extracted,'extraction blocked')
        }
        tick(23.8,hz);check(lockdown&&!traffic.truck,'early stand down or arrival');
        tick(.2,hz);check(!lockdown&&traffic.truck&&!locked().length,'stand down');
        for(const d of doors)check(d.access===(layoutPlan.access.get(d)||null),'layout mutated')
      }

      for(const reason of ['player','worker','patrol','wedge','swing','breach','breaker','probe']){
        setup();contact();
        const g=lockdown.planned[0],d=g.d;
        if(reason==='player')Object.assign(p,pos(g));
        if(reason==='worker')Object.assign(civilians[0],pos(g));
        if(reason==='patrol')Object.assign(enemies.find(e=>e!==security.operator),pos(g));
        if(reason==='wedge')d.wedge={seen:new Set()};
        if(reason==='swing')orient(d,.4);
        if(reason==='breach')d.breached=true;
        if(reason==='breaker')circuits[g.rooms.find(z=>z!==7)].panel.off=true;
        if(reason==='probe')p.action={probe:true,door:d};
        tick(3.1);
        check(lockdown.active&&!d.access&&locked().every(r=>lockdown.planned.some(g=>g.d===r)),reason)
      }
      setup();contact();tick(4);
      const local=locked()[0],zone=local.lockGate.rooms.find(n=>n!==7);
      const affected=locked().filter(d=>d.lockGate.rooms.includes(zone));
      switchBreaker(circuits[zone].panel);tick(.1);
      check(lockdown.active&&affected.every(d=>!d.access),'local release');
      switchBreaker(circuits[zone].panel);tick(.1);
      check(!local.access,'unexpected relatch');

      setup();contact();tick(4);
      const first=locked()[0];
      interact(first,true);check(first.breached&&!first.secured&&!first.access,'breach');
      tick(15);contact();tick(10);
      check(lockdown?.active&&!first.access,'extension or relatch');
      circuits[7].panel.off=true;tick(.1);
      check(!lockdown&&!locked().length,'power loss');
      circuits[7].panel.off=false;tick(1);
      check(!lockdown,'stale contact restarted alarm');

      setup();tick(8.8);contact();
      const t=traffic.truck;
      tick(3.8);check(t.phase==='depart'&&!t.speed&&t.y>t.lane.stop,'recall '+[t.phase,t.speed,t.y]);
      Object.assign(p,{x:t.lane.x,y:2510});tick(5);
      check(t.blocked&&t.y+t.h<p.y-15,'unsafe recall');
      p.x=1600;tick(9);check(!traffic.truck,'exit');
      // Late recall can finish braking right at the bay. Skip the usual dwell.
      setup();tick(11);contact();
      const late=traffic.truck;tick(3.8);
      check(late.phase==='depart'&&late.y>=late.lane.stop,'late recall');

      setup();tick(17);contact();capture(true);
      const warning=track.at(-1).alarm;
      const parked=traffic.truck;
      Object.assign(p,{x:parked.x-17,y:parked.y+65,a:PI/2});
      attachCover(findPlayerCover(1,0));
      tick(3.2);capture(true);
      check(!p.brace&&parked.phase==='depart','parked cover');
      const active=track.at(-1).alarm;
      const w=civilians[0],job=w.freight;
      job.carrying=true;job.lift=null;
      workerStep(w,.1);
      check(w.task==='shelter'&&!w.danger&&!job.carrying&&w.duck>0,'shelter');
      const bin=job.bin;
      escortOrder(w,true);workerStep(w,.016);
      check(w.escort?.moving,'escort overridden');
      w.escort=null;w.task='shelter';
      cutSecurity();workerStep(w,.016);
      check(w.task==='work'&&job.bin===bin,'freight recovery');
      capture(true);
      check(!warning.active&&active.active&&active.doors.length&&!track.at(-1).alarm,'replay mutation');
      review();replayAt=17;replayFrame(0);
      for(const dest of ['hub','range']){
        setup();contact();reset(dest);check(!lockdown&&!locked().length,'training leak')
      }
    }""")
    assert not errors, errors
    browser.close()
    print("Lockdown warning, power, 36 mission routes, threshold safety, shelter, recall and replay passed.")
