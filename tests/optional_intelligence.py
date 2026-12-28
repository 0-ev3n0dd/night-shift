"""Optional Paper Trail intelligence, stale plans and independent case recovery."""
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
      let seed=59;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      function check(ok,msg){if(!ok)throw Error(msg)}
      const desk={x:918,y:461,a:0},far=point(90,2450);
      function deploy(){
        op=0;entryIndex=2;pending[0]=null;reset();mode('live');muted=true;
        Object.assign(p,far);
        check(!manifest.copy&&!manifest.fix&&!canReadOrder(),'inherited intel');
        return manifest
      }
      function suitablePlan(accept){
        for(let i=0;i<50;i++){
          const m=deploy();
          if(accept(m))return m
        }
        throw Error('No independent circuit for this scenario')
      }
      const key=(code,on)=>window.dispatchEvent(new KeyboardEvent(on?'keydown':'keyup',{code}));
      const name=a=>rooms[room(a)][4];
      function checkPlan(order,m){
        const path=order.path;
        check(!dist(path[0],m.origin)&&!dist(path.at(-1),m.stops[0]),'endpoints');
        check(path.every((a,i)=>!i||dist(path[i-1],a)<31),'route discontinuity');
        check(order.destination===name(m.stops[0])&&room(m.stops[0])!==layoutPlan.holding,'wrong room');
        check(order.earliest===m.next&&orderCaption(order).includes(clockText(m.next)),'dispatch time')
      }
      const starts=new Set();
      for(let i=0;i<350&&starts.size<siteChoices[0].length;i++){
        const m=deploy();starts.add(room(m.site));
        check(m.sheet.status==='PLANNED','printed status');
        checkPlan(m.sheet,m);
        for(const at of [stats.branch.inquiry.stub,stats.branch.inquiry.falseBay].filter(Boolean)){
          const near=route(m.origin,at,true).at(-1);
          check(near&&dist(near,at)<73&&clearView(near,at),'inaccessible supporting evidence')
        }
        const end=route(m.origin,desk,true).at(-1);
        Object.assign(p,pos(end));check(canReadOrder(),'desk unreachable');
        Object.assign(p,desk);readOrder();floorPlan();
        check(m.copy===stats.branch.inquiry.document&&!m.guard&&!m.moved,'reading affected dispatch')
      }
      check(starts.size===siteChoices[0].length,'missing starting rooms');

      // Context changes during a hold must not cause a vault or reveal an order.
      {
        const m=deploy();
        Object.assign(p,desk);floorPlan();scene(frameAim(.016));
        check(interactionList().some(a=>a.id==='order'),'no prompt');
        key('KeyF',true);updateUse(.4);check(wheel,'no wheel');
        transferDesk.ruined=true;key('KeyF',false);readOrder();floorPlan();
        check(!m.copy&&!wheel&&!p.action?.vault&&!canReadOrder(),'destroyed sheet');
        transferDesk.ruined=false;
        p.y=466;
        clouds.push({x:918,y:440,radius:140,opacity:1,rim:Array(plumeRays).fill(140)});
        check(!canReadOrder(),'read through smoke');clouds.length=0;
        Object.assign(p,desk);
        circuits[1].panel.off=true;
        key('KeyF',true);key('KeyF',false);
        check(m.copy===stats.branch.inquiry.document&&!canReadOrder()&&!m.fix,'paper in blackout');
        floorPlan();scene(frameAim(.016))
      }

      // A feed snapshot requires actual viewing and does not follow the player.
      {
        const m=suitablePlan(plan=>plan.stops.every(t=>circuits[room(t)].panel!==circuits[7].panel));
        const first=circuits[room(m.stops[0])].panel;
        Object.assign(p,pos(security.desk));manifestStep();check(!m.copy,'proximity');
        keys.KeyV=true;keys.Tab=true;manifestStep();check(!m.copy,'map over feed');
        keys.Tab=false;circuits[7].panel.off=true;manifestStep();feedDisplay();
        check(!m.copy,'unpowered console');
        circuits[7].panel.off=false;consoleDesk.ruined=true;manifestStep();
        check(!m.copy,'broken console');
        consoleDesk.ruined=false;manifestStep();feedDisplay();
        check(m.copy.status==='QUEUED','queue');checkPlan(m.copy,m);
        const snap=m.copy;
        first.off=true;time+=1;manifestStep();check(m.copy===snap,'early refresh');
        time+=1.1;manifestStep();feedDisplay();
        check(m.copy.destination===name(m.stops.find(at=>powered(room(at))))&&m.sheet.destination===snap.destination,'reroute');
        const revised=m.copy;first.off=false;
        Object.assign(p,far);time+=3;manifestStep();floorPlan();
        check(m.copy===revised&&!m.fix,'remote refresh');
        Object.assign(p,pos(security.desk));
        for(const at of m.stops)circuits[room(at)].panel.off=true;
        manifestStep();feedDisplay();floorPlan();
        check(m.copy.status==='ON HOLD'&&!m.copy.path.length,'false route');
        const hold=m.copy;cutSecurity();time+=3;manifestStep();
        check(m.copy===hold,'cut feed')
      }

      // The existing interaction wheel also acquires the order. An assignment
      // reveals neither the courier's approach nor their current coordinates.
      {
        const m=deploy(),g=enemies.find(b=>b.round&&b!==security.inspector&&b.round.breakAt>100);
        time=m.next;Object.assign(g,pos(m.site));g.roll.confirmed=time;
        Object.assign(p,pos(security.desk));
        key('KeyF',true);updateUse(.4);check(wheel,'security wheel');
        choice=pendingUse.list.find(a=>a.id==='feeds');key('KeyF',false);
        manifestStep();feedDisplay();
        check(m.guard===g&&m.copy.status==='ASSIGNED'&&!m.fix,'assigned order');
        check(!dist(m.copy.path[0],m.origin)&&m.copy.path[0]!==m.site,'copied route');
        key('KeyF',true);key('KeyF',false);
        check(!keys.KeyV&&!security.offline,'exit feeds')
      }

      // A printed order remains a forecast through an unseen reroute and drop.
      // The Step 58 slip still supersedes it even if both intel sources are lost.
      for(const read of [true,false]){
        const m=suitablePlan(plan=>circuits[room(plan.site)].panel!==circuits[room(plan.stops[0])].panel);
        const exit=layoutPlan.exit;
        if(read){Object.assign(p,desk);readOrder();Object.assign(p,far)}
        transferDesk.ruined=true;
        circuits[room(m.stops[0])].panel.off=true;
        const g=enemies.find(b=>b.round&&b!==security.inspector&&b.round.breakAt>100);
        time=m.next;Object.assign(g,pos(m.site),{a:0});g.roll.confirmed=time;
        manifestStep();check(m.guard===g,'assignment');
        for(let i=0;i<60&&!m.carrying;i++){time+=1/60;guardThink(g,1/60);manifestStep()}
        check(m.carrying&&m.to===m.stops.find(at=>powered(room(at))),'actual reroute');
        Object.assign(g,pos(m.to));manifestStep();g.stun=1;manifestStep();
        check(!m.carrying&&!m.fix&&missionMarkers().every(a=>dist(a,m.site)>0),'position leaked');
        check(read?m.copy===stats.branch.inquiry.document&&m.copy.destination!==name(m.to):!m.copy,'knowledge changed');
        floorPlan();cutSecurity();Object.assign(p,pos(m.origin));manifestStep();
        check(m.fix&&!m.copy&&!dist(m.fix,m.site),'dispatch slip');floorPlan();
        Object.assign(p,pos(m.site));keys.KeyF=true;tickOps(1.2);manifestStep();
        if(!exitZone){Object.assign(p,pos(stats.branch.inquiry.stub));tickOps(2)}
        check(p.shipment&&stats.receipt.match&&exitZone&&!dist(exitZone,entryPoint(exit)),'pickup');
        Object.assign(p,pos(exitZone));check(tickOps(1.3)&&extracted,'extraction')
      }
      deploy();Object.assign(p,desk);readOrder();brief(0);check(!manifest,'briefing');
      for(const index of [1,2,3]){
        op=index;reset();Object.assign(p,desk);manifestStep();
        check(!manifest&&!canReadOrder(),'other mission')
      }
      for(const place of ['hub','range']){
        deploy();Object.assign(p,desk);readOrder();reset(place);
        check(!manifest&&!canReadOrder(),'training')
      }
    }""")
    assert not errors, errors
    browser.close()
    print("Transfer plans, Dispatch, Security, stale orders, slip recovery and opt-out passed.")
