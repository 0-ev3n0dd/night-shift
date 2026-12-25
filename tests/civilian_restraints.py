"""Civilian restraint input, interruptions, shared cuffs and outcomes."""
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
      op=0;kit[6]=9;reset();mode('live');muted=true;
      window.guard=enemies.find(g=>g!==security.operator);enemies=[];targets=[];
      Object.assign(p,{x:1600,y:1770,a:0});
      window.w=civilians[0];civilians=[w];
      Object.assign(w,{x:1600,y:1730,a:PI,nextLook:0});
      window.tick=n=>{while(n--)update(1/120)}
    }"""
    run(setup)
    key.press("g")
    assert run("!p.action&&!tosses.length&&charges===3")
    key.press("f")
    assert run("!interactionList().some(a=>a.id==='cuff')")
    run("tick(100)")
    assert run("interactionList().map(a=>a.id).join()==='stopWorker,coverWorker,followWorker,cuff'")
    key.down("f")
    run("tick(38)")
    key.press("ArrowUp")
    run("frame(last+1)")
    assert run("wheel.worker===w&&choice.id==='cuff'")
    key.up("f")
    assert run("preferences.get('worker')==='cuff'&&p.action.cuff===w")
    run("tick(65);frame(last+1)")
    assert run("w.wrists>.9&&charges===3&&loadDistribution().transfer===90")
    key.press("f")
    run("tick(50)")
    assert run("!p.action&&w.wrists<.01&&w.hands>.98&&charges===3&&!loadDistribution().transfer")
    # Losing compliance while choosing may never redirect a press.
    key.down("f")
    run("tick(38)")
    assert run("choice.id==='cuff'")
    run("alarmWorker(w,p,'pass')")
    key.up("f")
    assert run("!p.action&&!w.command&&!wheel&&charges===3")

    for fps in (30, 60, 120):
        run(setup)
        key.press("f")
        run("tick(100);window.initialMass=loadDistribution().total")
        key.press("f")
        assert run("p.action.cuff===w")
        run("fps=>{for(let i=1;i<.9*fps;i++)update(1/fps)}", fps)
        assert run("charges===3&&initialMass===loadDistribution().total&&w.task==='stopped'")
        run("fps=>update(1/fps)", fps)
        assert run("""!p.action&&w.hp&&w.task==='restrained'&&!w.command&&!w.danger&&
          charges===2&&initialMass-loadDistribution().total===90&&!groundKits.length&&
          !w.crisis&&!cleared(w)&&!stats.hits&&commandTarget()===w&&interactionList().map(a=>a.id).join()==='followWorker'""")
        key.press("g")
        assert run("!p.action&&charges===2")
    run("""()=>{
      const before=pos(w);
      alarmWorker(w,p,'shot');commandWorker(w,'coverWorker');time+=15;tick(90);
      capture(true);scene(frameAim(.01));
      if(dist(before,w)||w.duck<.7||w.wrists<.99||track.at(-1).workers[0][3]!=='restrained')
        throw Error('restraint did not persist');
      function reportLine(){
        const original=label,lines=[];
        label=text=>lines.push(String(text));
        state='lost';
        try{uiDraw(0)}finally{label=original;state='live'}
        return lines.find(t=>t.startsWith('CIVILIANS DOWN'))
      }
      if(!reportLine().includes('RESTRAINED   1'))throw Error('missing living restraint');
      p.duck=1;p.y+=100;
      launch(p,0,true);advanceRounds(.05);capture(true);
      if(w.hp||w.task!=='down'||stats.hits||groundKits.length||charges!==2)
        throw Error('civilian casualty credited as hostile');
      if(!track.some(s=>s.workers[0][3]==='restrained'))throw Error('replay mutated');
      if(reportLine().includes('RESTRAINED'))throw Error('double-counted casualty');
      review();replayFrame(0)
    }""")
    run(setup)
    key.press("f")
    run("tick(100)")
    for button in ("w", "Escape", "g"):
        key.press("g")
        run("tick(38)")
        assert run("p.action?.cuff===w")
        key.press(button)
        assert run("!p.action&&charges===3")
        run("if(state!=='live')mode('live')")
    run("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      const wall={x:1580,y:1748,w:40,h:4,type:'wall'};
      for(const block of [()=>solid.push(wall),()=>p.a=PI,()=>p.y+=20,
          ()=>{w.command.until=time+.1},()=>civilians=[],()=>charges=0,
          ()=>{for(let i=0;i<2;i++)clouds.push({x:1600,y:1750,radius:90,opacity:1,rim:Array(plumeRays).fill(90)})}]){
        useGear();check(p.action?.cuff===w,'retry');
        animateDoors(.37);block();animateDoors(.6);
        check(!p.action&&w.task==='stopped'&&(charges===3||charges===0),'lost eligibility');
        if(solid.at(-1)===wall)solid.pop();
        p.a=0;p.y=1770;civilians=[w];charges=3;clouds=[];w.command.until=time+10
      }
      useGear();alarmWorker(w,p,'pass');check(!p.action&&charges===3,'panic');
      commandWorker(w,'coverWorker');useGear();check(!p.action,'cover order')
    }""")
    # Guard and civilian actions draw from the same three belt slots.
    run(setup)
    run("""()=>{
      commandWorker(w,'stopWorker');tick(100);
      Object.assign(guard,{x:p.x+23,y:p.y-31,stun:3});
      enemies=[guard];useGear();
      if(p.action?.cuff!==guard)throw Error('guard priority');
      animateDoors(1);enemies=[];groundKits.length=0;
      if(!guard.crisis?.secured||charges!==2)throw Error('guard supply');
      for(let i=0;i<3;i++){
        const worker={...w,task:'stopped',command:{id:'stopWorker',until:time+5}};
        civilians=[worker];useGear();animateDoors(1);
        if((worker.task==='restrained')!==(i<2)||charges!==Math.max(0,1-i))
          throw Error('shared cuff supply')
      }
      if(interactionList().some(a=>a.id==='cuff'))throw Error('empty option');
      reset();if(charges!==3||civilians.some(c=>!c.hostage&&(c.task!=='work'||c.wrists)))
        throw Error('deployment reset')
    }""")
    assert not errors, errors
    browser.close()
    print("Civilian restraint wheel, timing, interruptions, shared supply and outcomes passed.")
