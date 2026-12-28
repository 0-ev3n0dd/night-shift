"""Paper Trail rain, localized masking, transfer continuity and offline audio."""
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
    result = page.evaluate("""async()=>{
      let seed=61;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      function check(ok,msg){if(!ok)throw Error(msg)}
      function deploy(index=0){
        op=index;entryIndex=2;pending[index]=null;reset();mode('live');muted=true;
        Object.assign(p,{x:90,y:2450})
      }
      function front(westbound=false){
        squall={start:16,westbound,speed:MW/16,duration:29}
      }
      const directions=new Set(),starts=new Set();
      for(let i=0;i<12;i++){
        deploy();
        check(squall.start>=16&&squall.start<34&&!rainAt(p.x),'early rain');
        directions.add(squall.westbound);starts.add(squall.start)
      }
      check(directions.size===2&&starts.size>1,'fixed schedule');
      for(const west of [true,false]){
        front(west);
        const near=west?MW:0,far=MW-near;
        check(!rainAt(near,16)&&rainAt(near,18.5)===.5,'abrupt onset');
        check(rainAt(near,22)===1&&!rainAt(far,22),'front direction');
        check(rainAt(near,42)===.5&&rainAt(far,42)===1,'trailing edge');
        check(!rainAt(far,65),'never cleared')
      }
      // Only the listener's surroundings mask a clue. Ordinary direct
      // distances still serve radio reports and other non-hearing queries.
      deploy();front();
      const g=enemies.find(e=>e!==security.operator);
      enemies=[g];civilians=[];
      function listen(at,force=1){
        Object.assign(g,pos(at),{task:'guard',memory:null,alert:false,role:null,stun:0,
          earLoad:0,lastHeard:-100});
        hearStep(force);
        return !!g.memory
      }
      Object.assign(p,{x:800,y:2460});
      const yard=point(930,2460);
      time=10;check(listen(yard),'ordinary walking');
      const field=acousticField(p);
      time=36;
      check(!listen(yard)&&!report&&!g.alert,'walking audible in downpour');
      check(field(yard)===130&&field.path(yard,166).cost>215,'physical masking');
      check(field.path(yard,1190).cost<150,'loud noise overmasked');
      check(listen(yard,2.35),'sprint inaudible');
      check(maskedLevel(.12,listenerMask(yard))<.08&&maskedLevel(.7,listenerMask(yard))===.7,
        'quiet audio mix');
      time=66;check(listen(yard),'hearing did not recover');

      time=36;
      const office=point(540,536),hall=point(1500,910);
      check(rainNoise(office)<rainNoise(hall)&&rainNoise(hall)<rainNoise(yard),'roof shielding');
      Object.assign(p,{x:1370,y:910});
      check(!listen(hall),'transfer hall roof');
      Object.assign(p,{x:410,y:536});circuits[0].panel.off=true;
      check(listen(office),'insulated room');
      const gate=entries[2].d,at=point(1640,1890),shut=rainNoise(at);
      orient(gate,PI/4);const partial=rainNoise(at);
      orient(gate,PI/2);const open=rainNoise(at);
      check(shut<partial&&partial<open,'door aperture');
      check(!rainSpill(point(1600,1540),11).leak,'spill distance');
      // The Security door is close to Lockers but a wall separates them.
      orient(entries[0].d,PI/2);
      check(!rainSpill(point(680,1900),8).leak,'spill through adjacent wall');
      orient(gate,0);gate.ruined=true;
      check(rainNoise(at)===open,'missing leaf');

      // A blackout stops motors but leaves rain on the roof.
      const pump=point(2110,435),withPump=listenerMask(pump);
      circuits[3].panel.off=true;powerStep(4.1);
      check(!machineField(pump).level&&listenerMask(pump)===rainNoise(pump)&&
        listenerMask(pump)>0&&listenerMask(pump)<withPump,'rain during outage');

      // The courier still collects a single case. Power loss interrupts
      // custody and the slip links to the dropped case through heavy rain.
      for(const hz of [30,60,120]){
        deploy();front(hz===60);time=36;
        const m=manifest,guard=enemies.find(e=>e.round&&e!==security.inspector&&e.round.breakAt>105);
        Object.assign(guard,pos(m.site),{a:0});guard.roll.confirmed=time;
        manifestStep();check(m.guard===guard&&rainAt(guard.x)===1,'assignment in rain');
        for(let j=0;j<hz&&!m.carrying;j++){
          time+=1/hz;guardThink(guard,1/hz);manifestStep()
        }
        check(m.carrying&&!m.fix&&missionMarkers().every(a=>a.id!=='A'),'pickup leak');
        Object.assign(guard,pos(m.to));manifestStep();capture(true);
        circuits[7].panel.off=true;manifestStep();
        check(!m.guard&&!m.carrying&&rainAt(m.site.x)>.95,'outage drop');
        Object.assign(p,pos(m.origin));manifestStep();
        check(m.fix&&!dist(m.fix,m.site),'slip');
        Object.assign(p,pos(m.site));keys.KeyF=true;tickOps(1.2);manifestStep();
        check(p.shipment&&!exitZone&&rainAt(p.x)>.95,'weather ended on recovery');
        Object.assign(p,pos(stats.branch.inquiry.stub));tickOps(2);
        check(exitZone&&stats.receipt.match,'no physical fallback');
        Object.assign(p,pos(exitZone));check(tickOps(1.3)&&extracted,'extraction')
      }
      // Exercise the live renderer outdoors and inside, then check a
      // replay frame after the same band has moved on.
      deploy();front();time=26;
      Object.assign(p,{x:1570,y:2200});frame(last+16);
      Object.assign(p,{x:2310,y:1280});frame(last+16);
      const fixed=time;mode('paused');frame(last+40);check(time===fixed,'pause advanced front');
      mode('live');capture(true);floorPlan();
      for(const reduced of [true,false]){
        reduce=reduced;rainImpacts();yardRain();rainMap(time)
      }
      check(!ripples.length&&!report,'cosmetic impacts caused clues');
      time=70;capture(true);review();replayAt=fixed;freezeReplay=true;replayFrame(0);
      check(rainAt(100,replayAt)===1&&!rainAt(100),'replay clock');
      brief(0);check(!squall,'briefing leak');
      for(const i of [1,2,3]){
        deploy(i);time=36;check(!squall&&!rainNoise(yard),'other mission')
      }
      for(const dest of ['hub','range']){
        deploy();reset(dest);check(!squall&&!listenerMask(p),'training')
      }

      // Isolate the existing stereo rain loop and measure its output at
      // the same position before, during and after the passing front.
      deploy();front();Object.assign(p,yard);time=10;muted=false;
      const hz=48000;
      ac=new OfflineAudioContext(2,4*hz,hz);mixer();adjustBeds();
      for(const layer of bed.slice(1))layer.pan.disconnect();
      const rise=ac.suspend(1.25),fall=ac.suspend(2.6),render=ac.startRendering();
      await rise;time=36;adjustBeds();await ac.resume();
      await fall;time=66;adjustBeds();await ac.resume();
      const data=(await render).getChannelData(0);
      function energy(start){
        return data.slice(start*hz,(start+.5)*hz).reduce((sum,x)=>sum+x*x,0)
      }
      const before=energy(.7),peak=energy(2),after=energy(3.4);
      check(before>0&&after>0&&peak>3*max(before,after),'stereo rain envelope');
      return {before,peak,after}
    }""")
    assert not errors, errors
    browser.close()
    print("Rain travel, hearing, doorway spill, outages, transfer, replay and audio passed.", result)
