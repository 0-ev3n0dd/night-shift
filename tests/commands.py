"""Paper Trail commands, local hearing, compliance and reachable cover."""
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
      window.guard=enemies.find(e=>e!==security.operator);enemies=[];targets=[];
      Object.assign(p,{x:1600,y:1860,a:0});
      window.w=civilians[0];window.other=civilians[1];civilians=[w];
      Object.assign(w,{x:1605,y:1660,a:0,nextLook:0});
      window.tick=n=>{while(n--)update(1/120)}
    }"""
    run(setup)
    assert run("interactionList().map(a=>a.id).join()==='stopWorker,coverWorker'")
    key.down("f")
    run("tick(38);frame(last+1)")
    assert run("wheel.worker===w&&Math.abs(wheelLayout().x-W/2)<35&&wheelLayout().y<footLine()")
    key.press("Escape")
    key.up("f")
    assert run("!w.command&&!wheel&&state==='live'")
    run(setup)
    key.press("f")
    assert run("workerStatus(w)==='Responding'&&!w.hands")
    run("tick(100);frame(last+1)")
    assert run("w.hands>.98&&w.task==='stopped'&&!w.speed&&!w.path.length")
    key.press("f")
    run("tick(15)")
    assert run("w.hands>.98&&w.task==='stopped'")
    key.down("f")
    run("tick(38)")
    key.press("ArrowDown")
    assert run("choice.id==='coverWorker'")
    key.up("f")
    assert run("w.command.id==='coverWorker'&&preferences.get('worker')==='coverWorker'")
    run("""()=>{
      for(let i=0;i<480;i++){
        const before=pos(w);tick(1);
        if(dist(before,w)>1.4||solid.some(r=>touches(w.x,w.y,r,14.99)))throw Error('unsafe path')
      }
    }""")
    assert run("w.task==='covered'&&workerCovered(w,w.command.from)&&w.duck>.98&&w.hands<.01")
    run("tick(900)")
    assert run("!w.command")
    page.reload()
    run(setup)
    run("capturing='KeyF';captureBinding('KeyJ')")
    key.press("j")
    assert run("w.command.id==='coverWorker'")
    # A different worker must never inherit a held command.
    for change in ["w.hp=0", "w.y=1530", "p.a=PI", "solid.push({x:1550,y:1750,w:100,h:24,type:'wall'})"]:
        run(setup)
        key.down("j")
        run("tick(38)")
        assert run("wheel.worker===w")
        run("Object.assign(other,{x:1600,y:1660});civilians.push(other);" + change)
        key.up("j")
        assert run("!wheel&&!pendingUse&&!w.command&&!other.command"), change
    run(setup)
    run("near=entries[2].d")
    assert run("interactionList().some(a=>a.id==='door')&&!interactionList().some(a=>a.target===w)")
    run("""()=>{
      near=null;kit[6]=9;issueKit();Object.assign(guard,{x:1600,y:1820,stun:3});enemies=[guard]
    }""")
    assert run("cuffTarget()===guard&&interactionList().every(a=>a.target!==w)")
    run(setup)
    run("""()=>{
      Object.assign(guard,{x:1540,y:1810,stun:0,role:null,alert:false,task:'guard',order:null,call:null,crisis:null});
      enemies=[guard];exposeEars(w,1,75,headHeight(w));commandWorker(w,'stopWorker')
    }""")
    assert run("workerStatus(w)==='Not heard'&&!w.command&&guard.task==='investigate'&&!report")
    run("hearingStep(2);commandWorker(w,'stopWorker')")
    assert run("!!w.command")
    run(setup)
    run("Object.assign(w,{x:2110,y:435});Object.assign(p,{x:2110,y:690});commandWorker(w,'stopWorker')")
    assert run("machineField(w).level>0&&!w.command")
    run("circuits[3].panel.off=true;powerStep(4.1);commandWorker(w,'stopWorker')")
    assert run("!!w.command")
    run(setup)
    run("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      commandWorker(w,'stopWorker');
      const calm=w.command.respond-time;
      alarmWorker(w,p,'pass');
      check(!w.command&&workerStatus(w)==='Panicked','interrupt before compliance');
      commandWorker(w,'stopWorker');
      check(!w.command,'panic refusal');
      commandWorker(w,'coverWorker');
      check(w.command.respond-time>calm,'slower under stress');
      tick(145);check(w.command.started,'cover during panic');
      alarmWorker(w,point(w.x,w.y+50),'shot');check(!w.command,'gunfire breaks compliance')
    }""")
    for fps in (30, 60, 144):
        run(setup)
        run("""fps=>{
          w.a=PI;
          const advance=n=>{while(n--){time+=1/fps;workerStep(w,1/fps)}};
          advance(Math.ceil(.6*fps));
          const start=pos(w);
          if(w.task!=='flee'||!w.speed)throw Error('expected flight');
          commandWorker(w,'stopWorker');advance(fps);
          if(w.hands<.98||dist(start,w)>22)throw Error('failed to brake');
          solid=[];commandWorker(w,'coverWorker');advance(fps*2);
          if(w.task!=='pinned'||w.duck<.98)throw Error('open floor is unsafe');
          solid=props.concat(doors);advance(fps*5);
          if(w.task!=='covered')throw Error('failed to retry')
        }""", fps)
    run("reset()")
    assert run("civilians.every(c=>!c.command&&!c.hands&&!c.panicUntil)&&!pendingUse")
    run("reset('hub')")
    assert run("!commandTarget()")
    assert not errors, errors
    browser.close()
    print("Civilian commands, hearing, interruptions and cover passed.")
