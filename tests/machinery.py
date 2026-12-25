"""Paper Trail lift cycles, breaker isolation, worker safety and local sound masking."""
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
      let seed=5401;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      function check(ok,msg){if(!ok)throw Error(msg)}
      function away(){Object.assign(p,{x:90,y:2480})}
      let w,j,g;
      function start(id=2){
        op=0;pending[0]=null;reset();mode('live');muted=true;away();
        g=enemies.find(e=>e!==security.operator);
        w=civilians[id];j=w.freight;
        Object.assign(w,{...pos(j.load.stand),a:j.load.a});
        enemies=[];civilians=[w]
      }
      function tick(n,hz=60){
        for(let i=0;i<n;i++){
          time+=1/hz;powerStep(1/hz);liftStep(1/hz);workerStep(w,1/hz)
        }
      }
      for(const hz of [30,60,120]){
        start();
        check(j.load.zone===11&&j.store.zone===10,'wrong circuit');
        tick(hz*2,hz);
        const panel=circuits[11].panel,age=j.lift.age,pose=liftPose(j);
        check(liftRunning(j)&&pose.shut>.95&&machineField(j.load).level>.6,'active motor');
        switchBreaker(panel);
        check(!liftRunning(j)&&!machineField(j.load).level,'breaker failed to silence motor');
        tick(6*hz,hz);
        check(emergencyLamp(circuits[11])&&j.lift.age===age&&liftPose(j).shut===pose.shut,'standby advanced lift');
        check(!j.loaded&&!j.carrying&&!j.deliveries&&!w.speed&&!w.path.length,'premature pickup');
        check(freightJobs[0].loaded&&!freightJobs[0].lift,'unrelated circuit stopped');
        switchBreaker(panel);tick(hz,hz);
        check(j.lift.age>age+.99&&!j.carrying,'lost progress');
        tick(2*hz,hz);
        check(j.carrying&&j.loaded&&!j.lift,'worker did not resume');

        // A load already on its way can be parked at a dead return lift.
        const store=circuits[10].panel;
        switchBreaker(store);
        for(let i=0;i<40*hz&&!j.lift;i++)tick(1,hz);
        check(j.lift&&j.bin===j.store&&!j.carrying,'lost load in transit');
        tick(5*hz,hz);
        check(!j.deliveries&&j.loaded&&!j.handling&&(!w.speed||w.maintenance),'unpowered delivery');
        switchBreaker(store);tick(2*hz,hz);
        check(liftRunning(j)&&j.loaded&&!j.deliveries,'credit before return');
        const mark=j.lift.age;
        store.broken=true;tick(hz,hz);
        check(!liftRunning(j)&&j.lift.age===mark&&!j.deliveries,'broken panel ran');
        store.broken=false;tick(4*hz,hz);
        check(j.deliveries===1&&j.carrying&&!j.loaded,'missing or duplicate delivery')
      }

      // A foot on the deck stops the stroke without creating a solid.
      start(0);
      const count=solid.length;
      for(let i=0;i<36;i++)update(1/60);
      check(liftRunning(j),'mission clock');
      const stroke=j.lift.age;
      Object.assign(p,pos(j.load));liftStep(.4);
      check(j.lift.age===stroke&&!liftRunning(j)&&!machineField(p).level,'player interlock');
      away();Object.assign(g,pos(j.load));enemies=[g];liftStep(.4);
      check(j.lift.age===stroke&&solid.length===count,'guard interlock');
      enemies=[];liftStep(.25);
      check(j.lift.age>stroke,'interlock latched');
      mode('paused');const paused=j.lift.age;frame(last+80);
      check(j.lift.age===paused,'paused lift');

      // The breaker can interrupt the reach until the hands own the tote.
      start(0);tick(180);
      check(!j.lift&&j.loaded&&j.handling>0&&j.handling<.5,'expected reach');
      const panel=circuits[1].panel;
      switchBreaker(panel);tick(60);
      check(!j.carrying&&!j.handling&&j.loaded,'released on dead deck');
      switchBreaker(panel);tick(45);
      check(j.carrying,'missing pickup');
      switchBreaker(panel);tick(60);
      check(j.carrying&&j.loaded&&!j.handling,'power stole carried tote');

      start(0);tick(40);
      switchBreaker(circuits[1].panel);
      Object.assign(p,{x:w.x,y:w.y+95});commandWorker(w,'stopWorker');away();tick(90);
      check(w.task==='stopped'&&w.hands>.95&&!j.carrying,'orders lost during outage');
      switchBreaker(circuits[1].panel);tick(240);
      check(!j.lift&&j.loaded&&!j.carrying&&w.task==='stopped','restart overrode Stop');
      tick(420);check(j.carrying,'did not resume after order');

      start(0);tick(40);
      switchBreaker(circuits[1].panel);
      const waiting=j.lift.age;
      alarmWorker(w,point(w.x,w.y+120),'shot');tick(90);
      check(w.danger&&w.task!=='work'&&j.lift.age===waiting,'threat ignored');
      switchBreaker(circuits[1].panel);civilians=[];
      liftStep(3);
      check(!j.lift&&j.loaded&&!j.carrying,'machine needed a worker tick');

      // Same listener, same step, only the motor state differs.
      start(0);tick(36);
      Object.assign(g,{x:1114,y:393,task:'guard',memory:null,stun:0,alert:false,lastHeard:-100});
      Object.assign(p,{x:1090,y:540,a:0});enemies=[g];
      const masked=acousticField(p).path(g,166).cost;
      hearStep(1);check(masked>166&&!g.memory,'running motor exposed quiet step');
      circuits[1].panel.off=true;
      check(acousticField(p).path(g,166).cost<166,'stopped motor still masked');
      hearStep(1);check(g.memory&&!dist(g.memory,p),'guard missed unmasked step');
      circuits[1].panel.off=false;enemies=[];
      liftStep(3);check(!machineField(g).level,'idle motor still masked');

      // Render the existing machinery bus in isolation, then cut its circuit.
      start(0);tick(36);
      Object.assign(p,{x:1040,y:393,a:0});
      check(machineField(p).pan>.7,'motor bearing');p.a=PI;
      check(machineField(p).pan<-.7,'listener rotation');p.a=0;
      scene(frameAim(.01));
      const hz=48000;
      ac=new OfflineAudioContext(2,hz*3,hz);muted=false;mixer();
      for(const i of [0,2,3])bed[i].pan.disconnect();
      adjustBeds();
      const off=ac.suspend(1.4),render=ac.startRendering();
      await off;circuits[1].panel.off=true;adjustBeds();await ac.resume();
      const result=await render;
      const energy=(channel,t)=>result.getChannelData(channel).slice(t*hz,(t+.6)*hz).reduce((s,x)=>s+x*x,0);
      check(energy(1,.65)>energy(0,.65)*2&&energy(1,.65)>energy(1,2.3)*4,'motor mix did not pan or fade');
      muted=true;reset('hub');check(!freightJobs.length&&!machineField(p).level,'hub leak');
      op=1;reset();check(!freightJobs.length,'other mission leak')
    }""")
    assert not errors, errors
    browser.close()
    print("Lift timing, worker safety, local circuits, recovery, hearing and stereo motor sound passed.")
