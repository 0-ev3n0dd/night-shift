"""Local Paper Trail maintenance visits, guard coordination, interlocks and interruptions."""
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
      let seed=5501;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      function check(ok,msg){if(!ok)throw Error(msg)}
      function away(){Object.assign(p,{x:90,y:2480})}
      let w,g,j,pad,grid,f,dt;
      function start(id=0,store=false,hz=60){
        op=0;pending[0]=null;reset();mode('live');muted=true;away();lamp=false;
        dt=1/hz;
        g=enemies.find(e=>e!==security.operator);
        w=civilians[id];j=w.freight;
        enemies=[];civilians=[w,hostage];
        pad=store?j.store:j.load;
        j.bin=pad;j.loaded=store;j.lift={age:.7};
        Object.assign(w,{...pos(pad.stand),a:pad.a});
        grid=circuits[pad.zone];f=grid.panel;
        switchBreaker(f)
      }
      function tick(){
        time+=dt;animateDoors(dt);powerStep(dt);liftStep(dt);workerStep(w,dt);
        check(!solid.some(r=>touches(w.x,w.y,r,14.99)),'entered solid')
      }
      function run(seconds){for(let i=0;i<Math.round(seconds/dt);i++)tick()}
      function until(test,seconds,why){
        const end=time+seconds;
        while(!test()&&time<end)tick();
        check(test(),why+' '+[time,w.id,w.task,w.x,w.y,grid.zone,w.maintenance?.held])
      }
      function atPanel(){
        until(()=>w.task==='panelCheck'&&w.maintenance.held>.7,160,'no panel inspection')
      }
      // All eight endpoints, both sides of the Receiving circuit boundary.
      for(let id=0;id<4;id++)for(const store of [false,true]){
        start(id,store,[30,60,120][(id+Number(store))%3]);
        run(6);check(!w.maintenance&&!powered(grid.zone)&&emergencyLamp(grid),'response delay');
        until(()=>w.maintenance?.held>.8,3,'missed stalled lift');
        check(w.task==='liftCheck'&&w.duck>.7&&dist(w,pad.stand)<3&&grid.outage.technician===w,'remote lift check');
        capture(true);operator(w);
        atPanel();
        check(dist(w,f)<=32&&clearView(w,f)&&room(w)===f.house&&!powered(grid.zone),'remote reset');
        check(j.lift.age===.7&&!j.carrying&&!j.deliveries,'transfer during visit');
        check(workerStatus(w)==='Checking breaker','status');
        capture(true);operator(w);
        const since=time-w.maintenance.held;
        until(()=>powered(grid.zone),2,'missed reset');
        check(time-since>=1.8-1e-5&&time-since<=1.8+dt+.0001,'inspection duration');
        check(!grid.outage&&!w.maintenance&&w.task==='work'&&!report&&!intel.contacts&&!detected,'cleanup or intel leak');
        run(4);check(!j.lift&&j.deliveries===Number(store)&&j.loaded!==store,'transfer did not restart');
        check(track[0].workers[0][3]==='liftCheck'&&track.at(-1).workers[0][3]==='panelCheck','replay mutation');
        review();replayFrame(0)
      }

      // Security gets first refusal. A live assignment blocks civilian
      // service, while abandoning a visit makes the panel available.
      start();Object.assign(g,{x:1120,y:500,task:'guard',alert:false,stun:0});
      enemies=[g];run(8);
      check(g.service?.job===grid.outage&&!w.maintenance,'double dispatch');
      changeTask(g,'investigate',pos(f),10);
      until(()=>w.maintenance,2,'no handoff');
      check(!g.service&&grid.outage.technician===w,'guard still assigned');
      enemies=[];atPanel();
      Object.assign(g,{...pos(pad),task:'guard',alert:false,stun:0});enemies=[g];
      run(2);check(!g.service&&!w.maintenance.held&&!powered(grid.zone),'occupied lift restarted');
      enemies=[];run(1);check(!powered(grid.zone),'partial reset retained');
      clouds=[{...pos(w),elapsed:2,refresh:0}];tickSmoke(.01);run(1);
      check(!w.maintenance.held&&!powered(grid.zone),'smoke did not interrupt');
      clouds=[];run(2);
      check(powered(grid.zone)&&!w.maintenance,'failed safe restart');

      // The same deck interlock also protects a guard's breaker reset.
      start();Object.assign(g,{x:1120,y:500,task:'guard',alert:false,stun:0});
      enemies=[g];run(2);
      Object.assign(g,{...pos(closestCell(f)),a:0});
      Object.assign(p,pos(pad));
      for(let i=0;i<120;i++)checkBreaker(g,dt);
      check(!g.service.held&&!powered(grid.zone),'guard restarted occupied lift');
      away();
      for(let i=0;i<120&&g.service;i++)checkBreaker(g,dt);
      check(powered(grid.zone)&&!g.service,'guard did not resume');

      // An idle worker in another room can see a local lighting failure,
      // but should never visit their distant cargo before this breaker.
      start();switchBreaker(f);
      grid=circuits[11];f=grid.panel;
      Object.assign(w,{x:1590,y:1650,nextPlan:Infinity});
      switchBreaker(f);run(7);
      check(w.task==='panelCheck'&&!w.maintenance.lift,'unrelated lift inspection');
      until(()=>powered(11),76,'local lighting response');

      start();atPanel();const visit=w.maintenance;
      alarmWorker(w,point(w.x,w.y+120),'shot');
      check(!w.maintenance&&!grid.outage.technician&&w.danger,'panic retained assignment');
      run(4);check(!powered(grid.zone)&&w.task!=='work','remote panic reset');
      until(()=>powered(grid.zone),130,'no retry after danger');
      check(visit.held<1.8,'stale inspection continued');

      start();atPanel();
      Object.assign(p,{x:w.x,y:w.y+100});
      commandWorker(w,'stopWorker');away();run(1);
      check(!w.maintenance&&w.task==='stopped'&&!powered(grid.zone),'Stop ignored');
      run(6);check(!grid.outage.technician&&!powered(grid.zone),'work during compliance');
      switchBreaker(f);run(5);check(powered(grid.zone)&&!w.maintenance,'player restoration reversed');

      start();atPanel();switchBreaker(f);tick();
      check(powered(grid.zone)&&!w.maintenance&&!grid.outage,'stale worker after external reset');
      switchBreaker(f);run(2);check(!powered(grid.zone)&&!w.maintenance,'old assignment reused');

      start();atPanel();f.broken=true;run(14);
      check(grid.outage.inspected&&!grid.outage.technician&&!w.maintenance&&!powered(grid.zone),'broken panel repair loop');
      check(!j.carrying&&!j.deliveries&&!report&&!intel.contacts,'broken panel bypass');

      // No remote repairs, including a physically unreachable local panel.
      start();Object.assign(w,{x:1590,y:1630});w.nextPlan=Infinity;
      run(14);check(!w.maintenance&&!hostage.maintenance&&!powered(grid.zone),'remote assignment');
      start();
      const cell=closestCell(f);
      // Override only the inbound cells, leaving their shared offsets intact.
      const inbound=cell.links.map(q=>[q,q.steps]);
      for(const [q] of inbound)q.steps=q.steps.filter(offset=>q.i+offset!==cell.i);
      run(10);check(!powered(grid.zone)&&!grid.outage.technician,'unreachable panel');
      for(const [q,edges] of inbound)q.steps=edges;
      until(()=>powered(grid.zone),85,'retry after access restored');

      start();atPanel();reset();
      check(civilians.every(o=>!o.maintenance)&&circuits.every(c=>!c.outage),'mission cleanup');
      reset('hub');check(!civilians.length&&!circuits.length,'hub leak')
    }""")
    assert not errors, errors
    browser.close()
    print("Eight lift visits, guard handoff, safety, interruptions, damage, access, replay and resets passed.")
