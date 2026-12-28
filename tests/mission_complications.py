"""Paper Trail unloading, safe detours, stale orders and extraction."""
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
    counts = page.evaluate("""()=>{
      let seed=60;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      function check(ok,msg){if(!ok)throw Error(msg)}
      const far=point(90,2450);
      function deploy(mission=0,entry=2){
        op=mission;entryIndex=entry;pending[op]=null;reset();mode('live');muted=true;
        Object.assign(p,far);
        check(!traffic.diversion&&!doors.some(d=>d.secured),'stale interlock')
      }
      function tick(dt=1/60){
        time+=dt;releaseLocks();trafficStep(dt)
      }
      function dock(hz,priority){
        time=6;trafficStep(1/hz);
        const truck=traffic.truck;
        if(priority!==undefined)truck.priority=priority;
        while(truck.phase==='reverse'&&time<72)tick(1/hz);
        check(truck.phase==='dock','truck failed to dock');
        return traffic.diversion
      }
      function crossing(){
        for(let i=0;i<80;i++){
          deploy();const job=dock(30,true);
          if(job)return job
        }
        throw Error('no safe crossing')
      }
      function latch(job){
        time=job.start;tick();
        check(job.active&&job.gate.d.secured===job&&job.gate.d.access==='lock','no freight lock')
      }
      function routes(){
        const seen=new Set([closestCell(security.desk)]);
        for(const a of seen)for(const b of a.links)
          if(!seen.has(b)&&!blocked(b))seen.add(b);
        for(const g of entries){
          const inside=entryInside(g);
          check(!g.d.access&&seen.has(closestCell(inside)),'isolated entry')
        }
        for(const at of [manifest.site,...manifest.stops,stats.branch.inquiry.stub,hostage,...civilians])
          check(seen.has(closestCell(at)),'isolated person or case')
      }
      let triggered=0,ordinary=0,detours=0,read=0,skipped=0;
      const starts=new Set();
      for(let i=0;i<220&&starts.size<siteChoices[0].length;i++){
        const hz=[30,60,120][i%3];
        deploy(0,i%9);
        const m=manifest,exit=layoutPlan.exit;
        starts.add(room(m.site));
        if(i%2){Object.assign(p,{x:918,y:461,a:0});readOrder();Object.assign(p,far)}
        const job=dock(hz);
        if(!traffic.truck.priority){check(!job,'ordinary load');ordinary++}
        if(!job)continue;
        triggered++;
        check(job.start===time+5&&job.until===traffic.truck.depart,'window');
        const d=job.gate.d;
        const crosses=a=>overlap(a.x,a.y,d,16);
        const before=manifestRoute(m.origin,m.stops[0]);
        for(let j=0;j<5*hz-1;j++)tick(1/hz);
        check(!job.active&&!d.access&&!d.secured,'early latch');
        tick(1/hz);tick(1/hz);
        check(job.active&&d.secured===job&&!pickable(d),'missed latch');
        routes();
        if(before.some(crosses)){
          detours++;
          const plan=transferOrder(m,false);
          check(plan.path.length&&!plan.path.some(crosses),'stale Security route');
          check(m.sheet.path.some(crosses),'paper changed')
        }
        check(i%2?m.copy===stats.branch.inquiry.document:!m.copy,'unexpected intel');
        if(i%2)read++;else skipped++;
        // Keep the original exit, even if the guard never gets the case.
        Object.assign(p,pos(m.site));keys.KeyF=true;tickOps(1.2);manifestStep();
        if(!exitZone){Object.assign(p,pos(stats.branch.inquiry.stub));tickOps(2)}
        check(p.shipment&&stats.receipt.match&&exitZone&&!dist(exitZone,entryPoint(exit)),'case pickup');
        check(traffic.diversion===job,'pickup reset the truck');
        const path=route(p,exitZone,false);
        check(path.length&&dist(path.at(-1),exitZone)<85,'exit blocked');
        Object.assign(p,pos(exitZone));check(tickOps(1.3)&&extracted,'extraction');
        time=job.until;tick();
        check(!traffic.diversion&&!d.secured&&!d.access&&traffic.truck.phase==='depart','late release');
        for(const door of doors)check(door.access===(layoutPlan.access.get(door)||null),'changed layout')
      }
      check(starts.size===siteChoices[0].length&&read&&skipped&&detours&&ordinary,'insufficient coverage');

      // Let an actual courier take the case during a closure. Their path
      // must diverge from the paper copy without revealing the new route.
      {
        let job;
        for(let j=0;j<20;j++){
          job=crossing();
          if(manifest.sheet.path.some(a=>overlap(a.x,a.y,job.gate.d,16)))break
        }
        const m=manifest,d=job.gate.d;
        check(m.sheet.path.some(a=>overlap(a.x,a.y,d,16)),'no affected order');
        Object.assign(p,{x:918,y:461,a:0});readOrder();Object.assign(p,far);
        latch(job);
        const g=enemies.find(e=>e.round&&e!==security.inspector&&e.round.breakAt>time+60);
        Object.assign(g,pos(m.site),{a:0});g.roll.confirmed=time;m.next=time;manifestStep();
        check(m.guard===g,'assignment under freight lock');
        for(let i=0;i<60&&!m.carrying;i++){tick();guardThink(g,1/60);manifestStep()}
        check(m.carrying&&g.path.length&&!g.path.some(a=>overlap(a.x,a.y,d,16)),'courier detour');
        check(m.copy===stats.branch.inquiry.document&&!m.fix&&!dist(missionMarkers()[0],stats.branch.inquiry.falseBay||m.origin),'route leak');
        Object.assign(g,pos(m.to));manifestStep();g.stun=1;manifestStep();
        Object.assign(p,pos(m.origin));manifestStep();
        check(m.fix&&!m.copy&&!dist(m.fix,m.site),'slip after diversion');
        Object.assign(p,pos(m.site));keys.KeyF=true;tickOps(1.2);manifestStep();
        if(!exitZone){Object.assign(p,pos(stats.branch.inquiry.stub));tickOps(2)}
        check(exitZone&&p.shipment&&stats.receipt.match,'dropped case unavailable');
        Object.assign(p,pos(exitZone));check(tickOps(1.3)&&extracted,'detour extraction')
      }
      // An obstruction cancels this exact warning, never silently moving it.
      for(const reason of ['player','guard','worker','probe','swing','wedge','ruin','power','busy']){
        const job=crossing(),gate=job.gate,d=gate.d;
        if(reason==='player')Object.assign(p,pos(gate));
        if(reason==='guard')Object.assign(enemies[0],pos(gate));
        if(reason==='worker')Object.assign(civilians[0],pos(gate));
        if(reason==='probe')p.action={probe:true,door:d};
        if(reason==='swing')orient(d,.4);
        if(reason==='wedge')d.wedge={seen:new Set()};
        if(reason==='ruin')d.ruined=true;
        if(reason==='power')circuits[11].panel.off=true;
        if(reason==='busy')security.alarm=job.until;
        time=job.start;tick();
        check(!traffic.diversion&&!doors.some(b=>b.secured),'unsafe latch '+reason)
      }
      for(const reason of ['security','room','receiving','cut','breach','lockdown']){
        const job=crossing(),d=job.gate.d;
        const patrol=enemies.find(e=>e!==security.operator&&dist(e,job.gate)>200);
        patrol.path=[pos(job.gate)];
        latch(job);check(!patrol.path,'guard kept invalid path');
        if(reason==='cut')cutSecurity();
        if(reason==='security')circuits[7].panel.off=true;
        if(reason==='room')circuits[job.gate.rooms[0]].panel.off=true;
        if(reason==='receiving')circuits[11].panel.off=true;
        if(reason==='breach'){interact(d,true);check(d.breached,'breach failed')}
        if(reason==='lockdown'){
          signal(point(1600,1360),'camera',security.operator);
          check(lockdown&&!traffic.diversion,'alarm priority')
        }
        tick();check(!traffic.diversion&&!d.access&&!d.secured,'failed release '+reason)
      }
      // Live guards, workers, power, truck, warning and replay snapshots.
      let warning,engaged;
      for(let i=0;i<16&&!engaged;i++){
        deploy();
        for(let j=0;j<76*30;j++){
          update(1/30);
          if(traffic.truck&&!traffic.truck.priority)break;
          const job=traffic.diversion;
          if(!job)continue;
          capture(true);
          if(!job.active){warning=track.at(-1);continue}
          engaged=track.at(-1);
          check(!warning.diversion.active&&engaged.diversion.active,'replay mutation');
          scene(frameAim(.016));floorPlan();hud();
          review();replayAt=warning.time;freezeReplay=true;replayFrame(0);
          replayAt=engaged.time;replayFrame(0);
          break
        }
      }
      check(engaged,'live activation');
      brief(0);check(!traffic.diversion&&!doors.some(d=>d.secured),'briefing leak');
      for(const index of [1,2,3]){
        deploy(index);check(!dock(60)&&!traffic.truck.priority,'other mission')
      }
      for(const place of ['hub','range']){
        latch(crossing());reset(place);
        check(!traffic&&!doors.some(d=>d.secured),'training leak')
      }
      return {triggered,ordinary,detours,read,skipped}
    }""")
    assert not errors, errors
    browser.close()
    print("Freight diversions, safety, recovery and extraction passed.", counts)
