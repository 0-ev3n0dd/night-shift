"""Paper Trail case alarm, local hearing, power cuts, replay and extraction."""
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    page.add_init_script("window.requestAnimationFrame=()=>0")
    game = Path(__file__).resolve().parents[1] / "index.html"
    page.route("http://localhost/", lambda route: route.fulfill(path=game))
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.goto("http://localhost/")
    page.evaluate("""async()=>{
      let seed=62;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      function check(ok,msg){if(!ok)throw Error(msg)}
      function deploy(index=0){
        op=index;entryIndex=2;
        // Isolate contact-armed alarms. Transmitters arm on pickup and
        // have a dedicated diversion and blackout test in dock09_inquiry.
        if(!index){
          for(let n=0;n<60&&portSituation(previewFor(0))!=='release';n++)pending[0]=null;
          check(portSituation(previewFor(0))==='release','no ordinary load')
        }
        reset();mode('live');muted=true;
        check(!tagAlarm&&!extracted&&!exitZone&&onDesk(),'fresh deployment');
        return enemies.find(g=>g!==security.operator&&!g.station)
      }
      function take(){
        Object.assign(p,pos(stats.branch.inquiry.stub));keys.KeyF=true;tickOps(2);
        Object.assign(p,pos(targets[0]));
        tickOps(1.2);manifestStep();keys.KeyF=false;
        check(exitZone&&stats.receipt.match&&dist(exitZone,entryPoint(layoutPlan.exit))===0,'case pickup')
      }
      function watch(dt){time+=dt;tagStep(dt)}
      function alarm(){signal(point(1300,880),'camera',security.operator)}
      function stand(g,at){
        Object.assign(g,pos(at),{task:'guard',alert:false,earLoad:0,memory:null,role:null,
          stun:0,call:null,order:null,lastHeard:-100})
      }

      const caller=deploy();
      beginCall(caller,'contact',p);caller.stun=1;radioTick();caller.stun=0;
      check(intel.interrupted===1&&!tagAlarm,'interrupted contact');
      signal(p,'decoy',p);signal(p,'evidence',caller);
      check(!tagAlarm,'noise or evidence');
      circuits[7].panel.off=true;signal(p,'sight',caller);
      circuits[7].panel.off=false;security.operator.stun=1;signal(p,'sight',caller);
      security.operator.stun=0;
      check(!tagAlarm,'report without desk');
      take();watch(20);
      check(!tagAlarm&&!objective().includes('Tag'),'quiet return');
      alarm();check(tagAlarm?.remaining===5,'late alert');
      watch(2);alarm();check(tagAlarm.remaining===3,'repeat report reset warning');

      for(let i=0;i<entries.length;i++){
        const g=deploy(),hz=[30,60,120][i%3];
        layoutPlan.exit=i;
        beginCall(g,'contact',p);time+=g.call.duration+.01;radioTick();
        check(tagAlarm&&lockdown&&objective().includes('Tag armed'),'completed call');
        time+=29;lockdownTick();tagStep(29);
        check(!lockdown&&tagAlarm.remaining===5,'alarm did not outlive lockdown');
        take();
        const far=enemies.find(b=>b!==g&&b!==security.operator);
        enemies=[g,far];report=null;transmissions=[];squall=null;
        Object.assign(p,{x:800,y:2460});
        stand(g,point(890,2460));stand(far,point(1250,2460));
        for(let k=1;k<5*hz;k++)watch(1/hz);
        check(!g.memory&&objective().includes('1s'),'premature chirp');
        watch(1/hz);capture(true);
        const frame=track.at(-1),at=pos(p);
        check(g.task==='investigate'&&dist(g.memory,at)===0&&g.clues.sound,'local clue');
        check(!far.memory&&!g.alert&&!report&&!transmissions.length,'global tracking');
        check(frame.event.text==='CASE TAG'&&frame.goal.includes('8s'),'replay');
        p.x+=900;
        for(let k=1;k<8*hz;k++)watch(1/hz);
        check(g.lastHeard===frame.time&&dist(g.memory,at)===0&&dist(frame.event.at,at)===0,
              'old sound followed carrier');
        stand(g,point(1750,2460));watch(1/hz);
        check(g.lastHeard===time&&dist(g.memory,p)===0,'repeat chirp');
        check(!doors.some(d=>d.secured),'tag relocked doors');
        const prior=exitZone;
        tickOps(0);
        check(exitZone===prior,'ordinary tag diverted X');
        Object.assign(p,pos(exitZone));keys.KeyF=true;
        check(tickOps(1.3)&&extracted,'extraction '+i);
        const last=intel.event;watch(10);
        check(intel.event===last&&!objective().includes('Tag'),'alarm after extraction')
      }

      const listener=deploy();alarm();take();
      enemies=[listener,security.operator];squall=null;
      const panel=circuits[7].panel;
      watch(4.8);panel.off=true;watch(12);
      check(objective().includes('paused')&&intel.event.text!=='CASE TAG','blackout');
      panel.off=false;watch(2.9);
      check(intel.event.text!=='CASE TAG','no restoration warning');
      const {inlet,outlet}=ducts[0];
      Object.assign(p,pos(inlet));stand(listener,outlet);
      watch(.1);
      check(listener.memory&&dist(listener.memory,outlet)===0,'vent leaked carrier position');
      const gate=entries[2];
      Object.assign(p,entryInside(gate));stand(listener,point(gate.x,gate.y+155));
      watch(8);check(!listener.memory,'shut door failed to attenuate chirp');
      orient(gate.d,PI/2);watch(8);
      check(listener.memory&&dist(listener.memory,p)===0,'open door blocked chirp');
      Object.assign(p,{x:800,y:2460});stand(listener,point(1080,2460));
      squall={start:time,westbound:false,speed:MW/16,duration:29};
      watch(8);check(!listener.memory,'downpour failed to mask chirp');
      squall=null;watch(8);check(listener.memory,'listener stayed masked');
      cutSecurity();const last=intel.event;watch(12);
      check(!tagAlarm&&intel.event===last,'console override');
      deploy();take();alarm();tagAlarm.remaining=.001;
      update(1/60);
      check(tagAlarm.remaining>7&&intel.event.text==='CASE TAG','live simulation');
      hud();floorPlan();capture(true);review();replayFrame(0);
      for(const i of [1,2,3]){deploy(i);alarm();check(!tagAlarm,'other operation')}
      for(const place of ['hub','range']){
        deploy();alarm();reset(place);check(!tagAlarm,'training leak')
      }
      deploy();alarm();take();
      muted=false;ac=new OfflineAudioContext(2,24000,48000);mixer();
      watch(5);
      const samples=(await ac.startRendering()).getChannelData(0);
      function peak(start,end){
        return samples.slice(start*48,end*48).reduce((a,b)=>max(a,Math.abs(b)),0)
      }
      check(peak(10,55)>.001&&peak(130,175)>.001&&peak(0,500)<1,'audible tag pair')
    }""")
    assert not errors, errors
    browser.close()
print("Case alarm, local clues, all exits, breaker recovery, reset and audio passed.")
