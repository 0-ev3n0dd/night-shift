"""Civilian escort orders, separation, physical routes and safe extraction."""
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
    run, key = page.evaluate, page.keyboard
    setup = """()=>{
      op=0;kit[6]=0;reset();mode('live');muted=true;
      window.other=civilians[1];enemies=[];targets=[];
      Object.assign(p,{x:1600,y:1770,a:0});
      window.w=civilians[0];civilians=[w];
      Object.assign(w,{x:1600,y:1730,a:PI,nextLook:0});
      window.tick=n=>{while(n--)update(1/120)}
    }"""
    run(setup)
    run("commandWorker(w,'followWorker')")
    assert run("!w.escort")
    key.press("f")
    run("tick(100)")
    key.down("f")
    run("tick(38)")
    key.press("ArrowUp")
    run("frame(last+1)")
    assert run("wheel.worker===w&&choice.id==='followWorker'")
    key.up("f")
    run("tick(60)")
    assert run("w.escort.moving&&w.hands<.01&&preferences.get('worker')==='followWorker'")
    key.press("f")
    run("window.waitAt=pos(w);p.y+=95;tick(100)")
    assert run("!w.escort.moving&&w.task==='waiting'&&!dist(waitAt,w)&&w.duck>.75")
    key.down("Tab")
    run("frame(last+1)")
    key.up("Tab")
    run("capturing='KeyF';captureBinding('KeyJ');w.earLoad=1")
    key.press("j")
    assert run("!w.escort.moving&&workerStatus(w)==='Not heard'")
    run("w.earLoad=0")
    key.press("j")
    run("tick(140)")
    assert run("w.escort.moving&&dist(w,p)<76&&dist(w,p)>=31")
    run("alarmWorker(w,p,'pass');tick(60)")
    assert run("!w.escort&&w.panicUntil>time&&w.task!=='following'")

    run(setup)
    run("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      Object.assign(w,{task:'restrained',wrists:1});
      commandWorker(w,'followWorker');
      p.y+=110;tick(130);
      check(w.task==='restrained'&&w.wrists>.99&&w.duck<.05&&dist(w,p)<76,'bound walk');
      alarmWorker(w,p,'shot');tick(120);
      check(!w.escort.moving&&w.duck>.75&&!w.crisis&&!cleared(w),'bound shelter');
      commandWorker(w,'followWorker');
      const at=pos(p);p.x+=700;tick(360);
      check(!w.escort.moving&&!dist(at,w.escort.last),'lost contact');
      Object.assign(p,at);tick(30);check(!w.escort.moving,'must call back')
    }""")

    run(setup)
    run("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      const d=entries[2].d;
      Object.assign(p,{x:1600,y:2030});Object.assign(w,{x:1600,y:1840});
      d.access=null;orient(d,PI/2);d.open=true;
      escortOrder(w,true);tick(35);check(w.path.length,'route to receiving');
      orient(d,0);d.open=false;
      const seen=pos(w.escort.last);p.y+=120;tick(360);
      check(!w.escort.moving&&w.y<1940&&!dist(seen,w.escort.last),'closed door or tracking through wall');
      orient(d,PI/2);d.open=true;
      p.y=2020;commandWorker(w,'followWorker');tick(210);
      check(w.y>1960&&dist(w,p)<76,'reopened route');
      const last=pos(w.escort.last);
      clouds.push({x:1600,y:2040,elapsed:0,opacity:0,radius:0,refresh:0,rim:[]});
      for(let i=0;i<120;i++)tickSmoke(1/60);
      p.y+=155;
      for(let i=0;i<180;i++){time+=1/60;workerStep(w,1/60)}
      check(!w.escort.moving&&!dist(last,w.escort.last),'smoke separation')
    }""")

    # Walk through each real exterior leaf and into the active extraction zone.
    run(setup)
    run("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      for(const [i,g] of entries.entries()){
        const hz=[30,60,120][i%3],dt=1/hz;
        layoutPlan.exit=i;extract();
        const d=g.d,dx=Math.sign(exitZone.x-g.x),dy=Math.sign(exitZone.y-g.y);
        d.access=null;orient(d,PI/2);d.open=true;
        Object.assign(w,{x:g.x-69*dx,y:g.y-69*dy,a:atan2(dx,-dy)});
        Object.assign(p,{x:g.x-23*dx,y:g.y-23*dy});
        civilians=[w];evacuated=0;escortOrder(w,true);
        for(let j=0;j<6*hz&&!evacuated;j++){
          const before=pos(w),stride=min(168*dt,dist(p,exitZone));
          time+=dt;p.x+=dx*stride;p.y+=dy*stride;
          workerStep(w,dt);evacuateWorkers();
          check(dist(before,w)<202*dt,'teleport '+i);
          check(!solid.some(r=>touches(w.x,w.y,r,14.99)),'collision '+i)
        }
        check(!civilians.length&&evacuated===1&&dist(w,exitZone)<85&&!extracted,'exit '+i);
        evacuateWorkers();check(evacuated===1,'duplicate')
      }
    }""")

    # Walk the original group and a mixed group through each real leaf.
    # Leave room behind the queue for the desk in Security.
    run("""()=>{
      const groups=[[4,60],[5,30],[5,60],[5,120]];
      for(const [count,hz] of groups)for(const [i,g] of entries.entries()){
        const dt=1/hz,mixed=count===5;
        reset();mode('live');enemies=[];layoutPlan.exit=i;extract();
        civilians=[...civilians.slice(0,4),hostage];
        if(mixed){
          Object.assign(hostage,{x:p.x+40,y:p.y});p.a=PI/2;startRelease(hostage);animateDoors(1.2);
          if(!hostage.escort?.moving)throw Error('hostage release '+i)
        }else civilians=civilians.filter(w=>!w.hostage);
        const dx=Math.sign(exitZone.x-g.x),dy=Math.sign(exitZone.y-g.y);
        g.d.access=null;orient(g.d,PI/2);g.d.open=true;
        Object.assign(p,{x:g.x-25*dx,y:g.y-25*dy});
        for(const [j,w] of civilians.entries()){
          const back=j===4?135:j<2?72:mixed?108:113,side=j===4?0:j%2?20:-20;
          Object.assign(w,{x:g.x-back*dx-side*dy,y:g.y-back*dy+side*dx,a:atan2(dx,-dy)});
          if(solid.some(r=>touches(w.x,w.y,r,15)))throw Error("spawn "+i+" "+j)
          escortOrder(w,true)
        }
        for(let j=0;j<10/dt&&civilians.length;j++){
          time+=dt;
          const stride=min(168*dt,dist(p,exitZone));
          p.x+=dx*stride;p.y+=dy*stride;
          for(const w of civilians){
            workerStep(w,dt);
            if(civilians.some(v=>w!==v&&dist(v,w)<30))throw Error('worker overlap '+i)
          }
          evacuateWorkers()
        }
        if(evacuated!==4||!!hostage.safe!==mixed)throw Error('group exit '+i+' / '+count+' people at '+hz+' Hz')
      }
    }""")

    run(setup)
    run("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      layoutPlan.exit=2;extract();Object.assign(p,pos(exitZone));
      Object.assign(w,{x:p.x,y:p.y-45});Object.assign(other,{x:p.x+60,y:p.y-30});
      civilians=[w,other];escortOrder(w,false);escortOrder(other,false);
      time+=.5;evacuateWorkers();check(!evacuated,'waited');
      escortOrder(w,true);capture(true);time+=.5;evacuateWorkers();capture(true);
      check(evacuated===1&&civilians[0]===other&&!stats.hits,'wrong worker');
      check(track[0].workers.length===2&&track.at(-1).workers[0][4]===other.id,'snapshot identity');
      const original=label,lines=[];
      label=text=>lines.push(String(text));state='lost';
      try{uiDraw(0)}finally{label=original;state='live'}
      check(lines.some(t=>t.includes('CIVILIANS DOWN   0 / 2')&&t.includes('SAFE   1')),'debrief');
      keys.KeyF=true;check(tickOps(2)&&extracted&&evacuated===1,'optional rescue');
      review();replayFrame(.05);
      reset();check(!evacuated&&civilians.every(o=>!o.escort),'deployment reset');
      reset('hub');check(!evacuated&&!civilians.length,'hub reset')
    }""")
    assert not errors, errors
    browser.close()
    print("Follow, Wait, panic, separation, nine exits, replay and debrief passed.")
