"""Paper Trail courier duty, physical case custody, discovery and extraction."""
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
      let seed=58;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      function check(ok,msg){if(!ok)throw Error(msg)}
      const far=point(90,2450);
      function deploy(){
        op=0;entryIndex=2;pending[0]=null;reset();mode('live');muted=true;
        Object.assign(p,far);
        check(manifest.site===targets[0]&&dist(manifest.origin,manifest.site)===0,'initial case');
        const {dispatch,spread}=schedules[layoutPlan.shift];
        check(!manifest.moved&&!manifest.guard&&!manifest.fix&&
          manifest.next>=dispatch&&manifest.next<dispatch+spread,'stale duty');
        return manifest
      }
      function fixture(){
        const m=deploy(),g=enemies.find(b=>b.round&&b!==security.inspector&&b.round.breakAt>100);
        time=m.next;
        Object.assign(g,pos(m.site),{a:0});g.roll.confirmed=time;
        m.next=time;
        return [m,g]
      }
      function take(hz=60){
        const [m,g]=fixture();
        manifestStep();check(m.guard===g&&g.task==='courier','no assignment');
        for(let i=0;i<hz&&!m.carrying;i++){
          time+=1/hz;guardThink(g,1/hz);manifestStep()
        }
        check(m.carrying&&m.moved&&!dist(g,m.site),'collection');
        check(room(m.to)!==layoutPlan.holding&&room(m.to)!==room(m.origin),'destination');
        check(!m.fix&&missionMarkers().every(a=>a.id!=='A'),'unseen pickup');
        return [m,g]
      }
      function recover(m){
        check(!m.carrying&&!m.guard&&targets.length===1,'stale courier');
        const end=route(security.desk,m.site,true).at(-1)||security.desk;
        check(dist(end,m.site)<73&&clearView(end,m.site),'unreachable case');
        Object.assign(p,pos(end));keys.KeyF=true;
        check(nearTask()===m.site,'no interaction');
        tickOps(.45);check(!exitZone,'instant pickup');
        tickOps(.7);manifestStep();
        check(!exitZone&&p.shipment&&m.site.done,'unverified drop');
        Object.assign(p,pos(stats.branch.inquiry.stub));tickOps(2);
        check(exitZone&&stats.receipt.match&&dist(exitZone,entryPoint(layoutPlan.exit))===0,'wrong exit');
        Object.assign(p,pos(exitZone));
        check(tickOps(1.3)&&extracted,'cannot extract')
      }
      // The case remains at the original site if the player wins the race.
      {
        const [m,g]=fixture();
        circuits[7].panel.off=true;manifestStep();check(!m.guard,'dispatch without power');
        circuits[7].panel.off=false;time+=5;manifestStep();
        check(m.guard===g,'no retry');
        guardThink(g,.016);check(g.action?.manifest,'missing reach');
        Object.assign(p,pos(m.origin));keys.KeyF=true;tickOps(.15);manifestStep();
        check(!m.guard&&!m.moved&&!g.action&&!dist(m.site,m.origin),'stolen during hold');
        tickOps(1);manifestStep();check(!exitZone&&p.shipment&&m.site.done,'early recovery needs proof')
      }

      // Exercise the live simulation, including scheduled patrols, physical
      // handoffs, real doors, stale player intel and after-action playback.
      seed=580;
      {
        const m=deploy(),exit=layoutPlan.exit;
        let log,carried=0,stamp;
        for(let f=0;f<30*115;f++){
          update(1/30);
          if(m.carrying){
            const g=m.guard;
            check(g.round&&!g.station&&g!==security.inspector&&!g.roll.late,'post stripped');
            check(!dist(m.site,g)&&!nearTask(),'case detached');
            check(!m.fix&&missionMarkers().every(a=>a.id!=='A'),'leaked position');
            if(++carried===25){
              capture(true);log=track.at(-1);stamp=pos(m.site);
              check(log.parcel.moving,'no replay carrier')
            }
          }else if(m.moved)break
        }
        check(carried>25&&layoutPlan.exit===exit&&!m.guard&&!dist(m.site,m.to),'delivery failed');
        check(!dist(log.parcel,stamp)&&dist(log.parcel,m.site)>20,'replay mutation');
        check(!m.fix&&missionMarkers().every(a=>a.id!=='A'),'leaked destination');
        Object.assign(p,pos(m.origin));manifestStep();
        check(m.fix&&!m.fix.moving&&!dist(m.fix,m.site)&&!nearTask(),'dispatch slip');
        check(objective().includes(rooms[room(m.site)][4]),'wrong room');
        capture(true);floorPlan();scene(frameAim(.016));recover(m);
        capture(true);check(!track.at(-1).parcel,'duplicate case');
        review();replayAt=log.time;freezeReplay=true;replayFrame(0)
      }

      for(const hz of [30,60,120]){
        const [m,g]=take(hz);
        // Only the courier moves during this clock check. Clear stationary bystanders.
        enemies=[g,security.operator];civilians=[];
        Object.assign(p,pos(g));manifestStep();
        check(!nearTask()&&m.fix?.moving,'guard inventory interactable');
        Object.assign(p,far);const last=pos(m.fix);
        for(let i=0;i<hz*2;i++){time+=1/hz;guardThink(g,1/hz);manifestStep()}
        check(m.carrying&&dist(last,m.site)>30&&!dist(last,m.fix),'tracking '+[hz,m.carrying,dist(last,m.site),dist(last,m.fix),g.task,time,m.ping,g.x,g.y,m.origin.x,m.origin.y]);
        time=m.ping+.01;manifestStep();
        check(!dist(m.fix,m.site)&&m.fix.moving,'missing battery fix');
        cutSecurity();manifestStep();
        check(!m.guard&&!m.carrying,'console cut');
        time+=6;manifestStep();check(!m.fix.moving&&!dist(m.fix,m.site),'tag lost with power');
        recover(m)
      }
      for(const reason of ['death','surrender','stun','alarm','investigation','power','timeout','door']){
        const [m,g]=take();
        if(reason==='death')g.hp=0;
        if(reason==='surrender'){g.crisis={};changeTask(g,'surrender',null)}
        if(reason==='stun')g.stun=1;
        if(reason==='alarm'){
          signal(point(1600,1360),'camera',security.operator);
          time+=3.1;lockdownTick();check(lockdown.active,'no lockdown')
        }
        if(reason==='investigation')changeTask(g,'investigate',pos(p),6);
        if(reason==='power')switchBreaker(circuits[room(m.to)].panel);
        if(reason==='timeout')time=g.until+.1;
        if(reason==='door'){
          const gate=insideLinks.find(a=>a.d&&!a.d.access);
          Object.assign(g,pos(gate),{stun:1});
          orient(gate.d,PI/2);gate.d.open=true;manifestStep();
          orient(gate.d,0);gate.d.open=false;
          check(!touches(m.site.x,m.site.y,gate.d,15),'case in leaf')
        }
        manifestStep();
        check(!m.guard&&!m.carrying&&dist(m.site,g)<58,'bad drop '+reason);
        if(reason==='investigation')check(g.task==='investigate','new duty overwritten');
        if(reason==='surrender')check(g.task==='surrender','surrender overwritten');
        time+=100;lockdownTick();manifestStep();check(!m.guard,'second transfer');
        recover(m)
      }
      {
        const [m,g]=take();
        Object.assign(p,pos(security.desk));manifestStep();
        check(m.fix?.moving,'desk tracking');
        brief(0);check(!manifest,'replan leak')
      }
      for(const index of [1,2,3]){
        op=index;reset();time=40;manifestStep();
        check(!manifest&&targets.length===[1,2,1,0][index],'mission leak')
      }
      for(const place of ['hub','range']){
        take();reset(place);check(!manifest,'training leak')
      }
    }""")
    assert not errors, errors
    browser.close()
    print("Manifest transfers, discovery, interrupted custody, tracking, replay and extraction passed.")
