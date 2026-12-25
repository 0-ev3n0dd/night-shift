"""Physical break handoffs, finite coverage and interrupted duty in the packed game."""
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
    page.evaluate("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      let seed,g,cover,spare,dt;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      function deploy(i){
        seed=415+i;op=i;pending[i]=null;
        reset();mode('live');muted=true;lamp=false;
        Object.assign(p,{x:90,y:2480})
      }
      function setup(hz=30){
        dt=1/hz;deploy(1);
        g=enemies.find(b=>b.round);
        [cover,spare]=enemies.filter(readyPost);
        enemies=[g,cover,spare,security.operator];
        Object.assign(g,{x:1590,y:1650});
        Object.assign(cover,{x:1590,y:1510});
        Object.assign(spare,{x:390,y:370});
        g.home=pos(g);g.loop=[pos(g),point(1590,1790)];
        cover.home=cover.station=pos(cover);spare.home=spare.station=pos(spare);
        g.round.breakAt=0
      }
      function until(test,limit,why){
        const end=time+limit;
        while(time<end&&!test())update(dt);
        check(test(),why+' '+[time,relief?.stage,g.task,g.x,g.y,cover.task,cover.x,cover.y])
      }
      function stage(s,limit=10){until(()=>relief?.stage===s,limit,s)}

      for(const hz of [30,60,120]){
        setup(hz);stage('meet');
        const job=relief,stamp=g.roll.confirmed,origin=pos(g);
        check(job.cover===cover&&readyPost(spare)&&!readyPost(cover),'reserve committed');
        while(relief?.stage==='meet'){
          check(!dist(g,origin)&&onDesk(),'wait until relief arrives');
          update(dt)
        }
        check(relief?.stage==='out'&&dist(cover,job.meet)<16&&dist(g,cover)<100,'first handoff');
        const post=pos(cover);
        stage('rest');
        check(dist(g,job.rest)<16&&dist(g,origin)>95,'physical rest point');
        const start=time,at=pos(g);
        capture(true);const frame=track.at(-1);
        check(frame.rotation.stage==='rest'&&frame.posts.filter(q=>q.ready).length===1,'record rotation');
        while(relief?.stage==='rest'){
          check(!dist(cover,post)&&!dist(g,at)&&readyPost(spare)&&onDesk(),'physical cover');
          check(g.roll.confirmed===stamp&&!g.roll.late&&!report&&!detected,'excused absence');
          if(time-start>6&&time-start<6+dt*1.1)operator(g);
          update(dt)
        }
        check(time-start>=11.99&&time-start<12+2*dt,'simulation clock');
        check(relief?.stage==='back'&&!readyPost(cover),'return before release');
        until(()=>!relief,10,'second handoff');
        check(atCheckpoint(g)&&dist(cover,post)<4&&!readyPost(cover),'handoff in person');
        check(g.round.breakAt>time+200&&!g.roll.sent,'rescheduled');
        until(()=>readyPost(cover)&&g.roll.confirmed>stamp,9,'reserve back and fresh report');
        check(!dist(frame.rotation.guard,at)&&frame.rotation.stage==='rest','frozen replay');
        until(()=>g.index===1&&g.task==='guard',10,'resume next checkpoint');
        check(!g.roll.late&&!g.roll.sent&&!report&&!detected,'no false dispatch');
        mode('lost');review();replayAt=frame.time;freezeReplay=true;replayFrame(0)
      }

      setup();security.alarm=5;
      until(()=>g.task==='patrol',3,'postpone during alarm');
      check(!relief&&readyPost(cover),'no alarm departure');
      stage('meet',15);
      security.alarm=time+5;update(dt);
      check(!relief&&!g.rotating&&!cover.rotating,'cancel inbound relief');
      setup();spare.stun=8;
      until(()=>g.task==='patrol',3,'reserve unavailable');
      check(!relief&&readyPost(cover),'keep last reserve');
      setup();stage('meet');
      cover.path=[];update(dt);
      check(!relief&&!dist(g,g.home)&&g.round.breakAt>time,'failed approach');
      setup();stage('rest');
      check(dispatchPost(pos(g),'backup')&&transmissions[0].to===spare,
            'relief cannot be double booked');
      setup();stage('rest');
      signal(point(1590,1760),'sight',spare);update(dt);
      check(!relief&&!g.rotating&&!cover.rotating&&report,'radio recall');
      setup();stage('rest');
      cover.stun=2;update(dt);
      check(!relief&&g.task==='patrol'&&dist(g.goal,g.home)===0,'coverage lost');
      setup();stage('rest');
      circuits[7].panel.off=true;update(dt);
      check(!relief&&!g.rotating&&!cover.rotating&&!g.roll.late,'desk offline');
      setup();stage('rest');
      disturb(pos(g),80);update(dt);
      check(!relief&&['investigate','scan'].includes(g.task)&&!report&&!detected,
            'preserve investigation');
      setup();stage('rest');
      const last=pos(g.roll.at);
      g.hp=0;update(dt);
      check(!relief&&!g.rotating&&!g.roll.late&&dist(g,last)>95,'loss ends relief');
      time=g.roll.due;rollCall();
      check(g.roll.late&&!dist(g.roll.at,last),'missing guard retains last fix');
      setup();stage('meet');reset('hub');
      check(!relief&&!enemies.some(e=>e.rotating),'hub cleanup');

      // Actual rosters and timing. Watch the first complete rotation on each map.
      for(let i=0;i<4;i++){
        deploy(i);
        const roster=enemies.filter(b=>b.round);
        check(roster.length===35&&new Set(roster.map(b=>b.round.breakAt)).size===35,'stagger');
        let job,rested=false,returned=false;
        for(let j=0;j<30*110;j++){
          update(1/30);
          check(onDesk()&&enemies.length===38,'staffing');
          if(relief){
            job??=relief;
            check(time>=schedules[layoutPlan.shift].relief&&job===relief&&readyPost(enemies.find(b=>b.station&&b!==job.cover)),
                  'one rotation at a time');
            check(!job.g.roll.late&&!job.g.roll.sent,'no false welfare check');
            if(job.stage==='rest')rested=true
          }else if(job){
            returned=atCheckpoint(job.g)&&job.g.round.breakAt>time+200;
            break
          }
        }
        check(rested&&returned&&!detected,'full rotation on operation '+[i,time,job?.stage,rested,returned,detected,job?.cover.x,job?.cover.y])
      }
    }""")
    browser.close()
    print("Relief coverage, handoffs, break timing, interruptions, replay and four rosters passed.")
