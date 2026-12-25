"""Step 64 briefing stability, optional tasks, pressure and medal boundaries."""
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
    page.goto("http://localhost/", timeout=120000)
    page.evaluate("""()=>{
      let seed=64;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      function check(ok,message){if(!ok)throw Error(message)}
      const shifts=new Set();
      kit[6]=0;
      for(let i=0;i<30;i++)check(rollLayout(3).orders.field!=='arrest','no cuffs available');
      kit[6]=cuffKit;
      for(let i=0;i<4;i++){
        const pairs=new Set();
        for(let k=0;k<55;k++){
          const plan=previewFor(i),{id,field,zone,key}=plan.orders;
          check(sitePool[zone]&&zone!==plan.holding&&!plan.zones.includes(zone),'overlapping orders');
          if(!i){
            shifts.add(plan.shift);
            check(!courierStops(point(...plan.sites[0]),plan.holding).some(a=>room(a)===zone),'transfer overlap')
          }
          pairs.add(id+'/'+field);
          if(k<3){
            const prev=localStorage.getItem(key)?.split('/');
            check(!prev||prev[0]!==id&&prev[1]!==field,'repeated order');
            brief(i);entryIndex=k;
            check(job.id===id&&previewFor(i)===plan,'entry reroll');
            reset();mode('live');
            check(job.field===field&&job.id===id&&layoutPlan===plan&&!job.started,'briefing mismatch');
            check(localStorage.getItem(key)===id+'/'+field,'missing persistence');
            check(room(job)===zone&&dist(route(p,job,false).at(-1),job)<73,'unreachable objective');
            lastOrders[i]=undefined
          }else pending[i]=null
        }
        check(pairs.size>=4,'poor variety '+i)
      }
      check(shifts.size===4,'schedule coverage');
      function deploy(i,field){
        op=i;entryIndex=2;reset();mode('live');muted=true;
        if(field)job.field=field
      }
      function use(t,dt){
        Object.assign(p,pos(t));
        check(nearTask()===t,'wrong interaction '+t.action);
        keys.KeyF=true;tickOps(dt);keys.KeyF=false
      }
      const send=signal,calls=[];
      signal=(at,kind)=>calls.push({at,kind});
      for(let i=0;i<4;i++)for(const [id,title,effect,kind] of siteOrders[i]){
        deploy(i);
        Object.assign(job,{id,title,effect,kind});
        calls.length=0;
        if(id==='sleeve')tagAlarm={remaining:5};
        if(id==='timer')fuse=32;
        use(job,.75);tickOps(.1);use(job,.75);
        check(!job.started,'interrupted hold');
        tickOps(.1);beginUse();
        check(keys.KeyF,'interact key '+id);
        tickOps(1.4);releaseInput('KeyF');
        check(job.started&&!nearTask(),'repeated prompt');
        if(kind==='link'){
          jobStep(3);p.x+=200;jobStep(6);
          check(job.progress===3&&!job.done,'copy out of range');
          Object.assign(p,pos(job));jobStep(3)
        }
        if(kind==='plant'){
          p.x+=179;jobStep(.1);check(!job.done,'premature trigger');p.x++;jobStep(.1)
        }
        check(earned(id),'incomplete '+id);
        if(id==='sleeve')check(!tagAlarm,'sleeve');
        if(id==='trace'){
          manifest.moved=true;manifestStep();
          targets[0].x+=20;manifestStep();
          check(manifest.fix?.x===targets[0].x,'live trace')
        }
        if(id==='divert'||id==='lure')check(calls.length===1&&calls[0].at===job,'decoy');
        if(id==='blackout')check(security.offline,'blackout');
        if(id==='timer')check(fuseSeconds()===120&&Math.abs(fuse-58.9)<.001,'extend active fuse '+fuse);
        if(id==='tools'||id==='isolate'){
          use(targets[0],id==='tools'?1.3:2.6);
          check(fuse===90&&calls.length===(id==='tools'?1:0),'disarm '+id)
        }
        if(i===2){
          use(targets[0],1.1);tickOps(5);
          check(calls.length===(id==='jam'?1:2),'relay pulses');
          if(id==='mirror')check(calls[1].at===job,'mirror');
          tickOps(12);check(!!exitZone===(id==='key'),'cipher')
        }
      }
      signal=send;
      deploy(0,'intel');Object.assign(p,{x:918,y:461,a:0});readOrder();fieldStep();
      check(job.fieldDone,'order');
      deploy(0,'worker');evacuated=1;fieldStep();check(job.fieldDone,'escort');
      for(const i of [0,2,3]){
        deploy(i,'feeds');security.cameras[0].broken=true;fieldStep();check(!job.fieldDone,'one lens');
        security.cameras[1].broken=true;fieldStep();check(job.fieldDone,'two lenses')
      }
      for(const i of [1,2]){
        deploy(i,'desk');use(targets[0],2.6);cutSecurity();fieldStep();
        check(job.missed&&!job.fieldDone,'late cut');
        deploy(i,'desk');cutSecurity();use(targets[0],2.6);check(job.fieldDone,'early cut')
      }
      for(const ok of [false,true]){
        deploy(1,'second');use(targets[+ok],2.6);check(job.fieldDone===ok,'order of charges');
        deploy(1,'quick');use(targets[0],2.6);time=ok?45:45.1;use(targets[1],2.6);
        check(job.fieldDone===ok&&exitZone,'charge interval');
        deploy(2,'steady');use(targets[0],1.1);
        if(!ok){p.x+=300;tickOps(1);Object.assign(p,pos(targets[0]))}
        tickOps(25);check(job.fieldDone===ok&&exitZone,'link interruption')
      }
      deploy(3,'yield');enemies[0].task=enemies[1].task='surrender';fieldStep();check(job.fieldDone,'yield');
      deploy(3,'arrest');Object.assign(enemies[0],{task:'surrender',crisis:{secured:true}});
      fieldStep();check(job.fieldDone,'arrest');
      for(const speed of [0,235]){
        deploy(0);extract();tagAlarm={remaining:5};p.vx=speed;p.vy=0;
        const rate=speed?2:1;
        tagStep(5/rate-.1);check(tagAlarm.remaining<1,'early pulse');
        tagStep(.1);check(Math.abs(tagAlarm.remaining-8)<.001,'chirp');
        circuits[7].panel.off=true;tagAlarm.remaining=.1;tagStep(20);
        circuits[7].panel.off=false;tagStep(2.9);check(tagAlarm.remaining<1,'restart warning');
        tagStep(.1);check(tagAlarm.remaining>7,'restart chirp')
      }
      deploy(0);
      const par=parTime();
      function grade(want){finish(true);check(medal===want,'rank '+medal+' expected '+want)}
      p.hp=60;time=par-.1;detected=true;grade('A');
      job.done=true;grade('S');job.done=false;job.fieldDone=true;grade('S');
      job.fieldDone=false;detected=false;grade('S');
      time=par;grade('A');p.hp=59;grade('B');
      detected=true;p.hp=60;hostage.safe=true;time=par+59;grade('S');
      time++;grade('A');check(records['0-'+difficulty].rank===3&&records['0-'+difficulty].quiet,'old records');
      reset('hub');check(!job,'training leak')
    }""")
    browser.close()
    assert not errors, errors
    print("Orders, fields, timing, pressure, grades and persistence passed.")
