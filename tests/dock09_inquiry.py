"""Staged positions isolate the Dock 09 evidence, interruption and exit rules."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    print(page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      let stream=921;
      Math.random=()=>((stream=Math.imul(1664525,stream)+1013904223>>>0)/4294967296);
      op=0;muted=true;
      const layouts=new Map();
      for(let n=0;n<100;n++){
        pending[0]=null;
        const plan=previewFor(0);
        layouts.set(portSituation(plan),plan)
      }
      check(layouts.size===5,'missing shift');
      function start(kind){
        pending[0]=layouts.get(kind);brief(0);
        const labels=[],old=label;
        label=(s,...args)=>{labels.push(String(s));old(s,...args)};
        uiDraw(1);mode('ready');armory=false;deployment();
        const routes=planApproaches();
        label=old;
        check(!labels.includes('A')&&!labels.some(s=>s==='RECOVER'),'planning disclosed A');
        if(routes)check(routes.every(r=>!r||['D','S'].includes(r.goal)),'entry path');
        reset();mode('live');time=1;
        const b=stats.branch;
        check(!b.paper&&!b.snapshot&&!b.used&&b.inquiry.kind===kind,'dirty retry');
        check(missionMarkers().map(a=>a.id).join()==='D,S'&&!exitZone,'initial GPS');
        floorPlan();drawDevices();objectiveStrip();
        return b
      }
      const at=a=>Object.assign(p,pos(a),{a:0});
      function use(seconds){
        keys.KeyF=true;time+=seconds;
        const result=tickOps(seconds);keys.KeyF=false;return result
      }
      function order(){at({x:918,y:461});readOrder();check(stats.branch.paper,'D')}
      function queue(){
        at(security.desk);keys.KeyV=true;manifestStep(.01);keys.KeyV=false;
        check(stats.branch.snapshot,'S')
      }
      function take(){
        at(manifest.site);manifestStep(.01);use(1.2);manifestStep(.1);
        check(p.shipment&&stats.receipt.recovered,'no case')
      }
      function exit(){
        check(exitZone,'not verified');
        at(exitZone);check(use(1.3)&&extracted,'no extraction')
      }
      for(const kind of layouts.keys()){
        let b=start(kind),copy=pos(b.inquiry.stub);
        take();check(!exitZone&&!extracted&&missionMarkers()[0].id==='B','blind pickup '+kind);
        at(b.at);check(!use(3)&&!exitZone&&!extracted,'walked out without proof');
        transferDesk.ruined=b.admin.desk.ruined=b.archive.desk.ruined=b.customs.desk.ruined=true;
        cutSecurity();hostage.hp=0;
        at(copy);use(.7);at(b.at);use(2);
        check(!exitZone&&!held,'lost contact');
        at(copy);use(2);check(stats.receipt.match==='Carbon copy','physical recovery');exit();
        b=start(kind);check(!dist(copy,b.inquiry.stub),'facts changed on retry')
      }
      let b=start('release');order();take();check(stats.receipt.match==='Dispatch slip','earned fast run');exit();
      b=start('release');take();order();exit();
      b=start('release');order();
      const m=manifest,slip=m.copy;
      requestLockdown({kind:'sight',at:pos(p)});
      check(m.shelter&&m.copy===slip&&m.shelter!==m.stops[0]&&b.inquiry.remaining===35,'desk response');
      check(!m.moved&&!m.guard&&!dist(m.site,m.origin),'case teleported');
      time+=29;lockdownTick();check(!lockdown,'alarm stuck');
      const protectedRoute=transferLeg(m,m.origin);
      check(protectedRoute?.at===m.shelter,'no revised path');
      const courier=enemies.find(g=>g.round&&g!==security.inspector&&g.round.breakAt>time+60);
      Object.assign(courier,pos(m.origin),{a:0});courier.roll.confirmed=time;m.next=time;
      at({x:80,y:2420});manifestStep();
      check(m.guard===courier,'missing guard');
      for(let n=0;n<80&&!m.carrying;n++){time+=1/60;guardThink(courier,1/60);manifestStep(1/60)}
      check(m.carrying&&m.protected&&m.to===m.shelter&&m.copy===slip,'courier ignored order');
      b=start('release');cutSecurity();requestLockdown({kind:'sight',at:pos(p)});
      check(!manifest.shelter&&!b.inquiry.remaining,'offline response');
      b=start('substitute');order();
      check(missionMarkers()[0].id==='?'&&!manifest.copy.path.length,'decoy leaked path');
      at(b.inquiry.falseBay);use(1.5);
      check(b.inquiry.checked&&!p.shipment&&!exitZone&&missionMarkers()[0].id==='A','fake case');
      take();check(!exitZone,'substitute order accepted');queue();exit();
      b=start('substitute');queue();order();check(missionMarkers()[0].id==='A','stale lead overwrote queue');take();exit();
      b=start('amended');order();queue();take();
      check(!exitZone&&missionMarkers()[0].id==='C'&&objective().includes('Customs'),'conflict skipped');
      check(b.inquiry.document.destination!==b.inquiry.queue.destination&&branchHint().includes('Dispatch'),'same destination');
      at(b.customs.at);p.y+=46;use(3);check(stats.receipt.proof==='AUDIT','customs');exit();
      b=start('purge');const i=b.inquiry;
      const panel=circuits[7].panel;panel.off=true;use(100);
      check(!i.erased&&i.remaining===90,'purge continued');
      panel.off=false;use(91);check(i.erased,'online purge');
      at(security.desk);keys.KeyV=true;manifestStep(.1);keys.KeyV=false;check(!b.snapshot,'destroyed queue');
      order();at(b.admin.at);p.y+=46;p.badges.add('Security');use(4);
      check(!exitZone,'erased ledger');take();exit();
      b=start('transmitter');order();take();
      const original=layoutPlan.exit,old=exitZone;
      tagStep(5.1);check(b.inquiry.polls===1,'first pulse');
      at(old);use(.6);tagStep(8.1);use(.7);
      check(!extracted&&!held&&exitZone!==old&&layoutPlan.exit===original&&stats.receipt.out,'moved handoff');
      exit();
      b=start('transmitter');order();cutSecurity();take();
      check(!tagAlarm&&!b.inquiry.switched,'quiet pickup');exit();
      b=start('release');
      if(!traffic.truck)truckAtGate();
      const truck=traffic.truck;
      truck.phase='dock';truck.y=truck.lane.stop;truck.depart=time+10;
      truck.parts[0].y=truck.y;truck.parts[1].y=truck.y+132;
      inquiryStep(b,.01);at(b.inquiry.truck.at);p.y-=29;
      check(nearTask()?.key==='truck','truck approach');use(1);
      truck.phase='depart';use(1.5);check(!b.inquiry.list&&!held,'departed');
      truck.phase='dock';use(2.1);check(b.inquiry.list,'truck bill');take();exit();
      b=start('release');
      const w=civilians.find(w=>w.zone===11);
      Object.assign(w,{x:1600,y:1730});at({x:1600,y:1770});escortOrder(w,true);time+=1;
      check(nearTask()?.key==='ask','no interview');use(2);
      check(b.inquiry.source&&missionMarkers()[0].id==='A'&&!sealRecord(b),'hearsay became proof');
      return 'Five shifts, recovery, briefing, records, worker, truck, purge and diverted X passed'
    }"""))
    assert not errors, errors
    browser.close()
