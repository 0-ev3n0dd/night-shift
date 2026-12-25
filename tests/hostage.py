"""Paper Trail hostage rescue, interrupted release and separate outcomes."""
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
    run("""()=>{
      op=0;muted=true;
      let seed=47;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      window.check=(ok,msg)=>{if(!ok)throw Error(msg)};
      window.textOf=draw=>{
        const lines=[],original=label;
        label=(s,...args)=>{lines.push(s);original(s,...args)};
        try{draw()}finally{label=original}
        return lines.join('|')
      };
      const roomsSeen=new Set();
      for(let i=0;i<240&&roomsSeen.size<28;i++){
        const plan=previewFor(0),zone=plan.holding;
        entryIndex=i%9;
        brief(0);
        check(!plan.zones.includes(zone)&&previewFor(0)===plan,'rerolled room');
        if(!roomsSeen.has(zone)){
          check(textOf(()=>uiDraw(0)).includes('OPTIONAL RESCUE   /   '+rooms[zone][4]),'briefing');
          check(textOf(()=>deployment()).split('|').includes('H'),'plan marker')
        }
        reset();mode('live');
        check(hostage.task==='captive'&&room(hostage)===zone&&hostage.wrists===1,'holding room');
        check(enemies.some(e=>room(e)===zone)&&enemies.length===38&&staffed(),'patrol');
        roomsSeen.add(zone);
        let approach=false;
        for(let j=0;j<8;j++){
          const a=j*PI/4;
          Object.assign(p,{x:hostage.x-40*sin(a),y:hostage.y+40*cos(a),a});
          if(solid.some(r=>touches(p.x,p.y,r,15)))continue;
          if(interactionList().some(a=>a.id==='freeHostage'))approach=true
        }
        check(approach,'no accessible side in '+zone)
      }
      check(roomsSeen.size===28,'variety');
      window.setup=()=>{
        op=0;kit[6]=9;reset();mode('live');enemies=[];
        Object.assign(p,{x:1600,y:1770,a:0});
        Object.assign(hostage,{x:1600,y:1730,a:PI});
        civilians=[hostage];charges=0;
      };
      window.tick=n=>{while(n--)update(1/120)};
      window.debrief=()=>{
        const prior=state;state='lost';
        try{return textOf(()=>uiDraw(0))}finally{state=prior}
      };
      setup();
      check(debrief().includes('STILL CAPTIVE'),'captive outcome');
      commandWorker(hostage,'followWorker');commandWorker(hostage,'stopWorker');
      alarmWorker(hostage,p,'shot');tick(80);
      check(!hostage.escort&&!hostage.command&&hostage.task==='captive','premature release');
      check(textOf(()=>floorPlan()).split('|').includes('H'),'map marker');
      check(interactionList().map(a=>a.id).join()==='freeHostage','release prompt')
    }""")
    key.press("f")
    run("tick(70);frame(last+1)")
    assert run("p.action.freeing&&hostage.wrists===1&&!cuffDrawn()")
    key.press("f")
    assert run("!p.action&&hostage.task==='captive'")
    for control in ["w", "r", "x", "Tab", "Escape"]:
        run("setup()")
        key.press("f")
        run("tick(40)")
        key.press(control)
        assert run("!p.action&&hostage.task==='captive'"), control
    for change in ["p.a=PI", "p.y+=55", "alarmWorker(hostage,p,'pass')",
                   "civilians=[]", "solid.push({x:1570,y:1748,w:60,h:5,type:'wall'})"]:
        run("setup()")
        key.press("f")
        run("tick(75);" + change + ";animateDoors(1)")
        assert run("!p.action&&!hostage.escort&&hostage.wrists===1"), change
    run("""()=>{
      for(const hz of [30,60,120]){
        setup();charges=3;
        startRelease(hostage);
        for(let i=1;i<1.2*hz;i++)animateDoors(1/hz);
        check(hostage.task==='captive'&&!loadDistribution().transfer,'early or consumed');
        animateDoors(1/hz);
        check(hostage.escort.moving&&charges===3&&!p.action,'completion '+hz)
      }
      setup();bindings.KeyF='KeyJ';capture(true)
    }""")
    key.press("j")
    run("tick(170);capture(true);frame(last+1)")
    assert run("hostage.escort.moving&&hostage.wrists<.05&&!charges&&!canFree(hostage)")
    assert run("!textOf(()=>floorPlan()).split('|').includes('H')")
    key.press("j")
    assert run("!hostage.escort.moving&&debrief().includes('LEFT BEHIND')")
    key.press("j")
    assert run("hostage.escort.moving")
    run("""()=>{
      alarmWorker(hostage,p,'shot');
      check(!hostage.escort.moving,'under fire');
      layoutPlan.exit=2;extract();Object.assign(p,pos(exitZone));
      Object.assign(hostage,{x:p.x,y:p.y-35});
      evacuateWorkers();check(!hostage.safe,'waiting');
      check(interactionList().map(a=>a.id).join()==='task,followWorker','recall at exit')
    }""")
    key.down("j")
    run("tick(40)")
    key.press("ArrowDown")
    assert run("wheel&&choice.id==='followWorker'&&!held&&!extracted")
    key.up("j")
    run("""()=>{
      check(hostage.escort.moving,'wheel recall');
      time+=.5;capture(true);evacuateWorkers();
      check(hostage.safe&&!evacuated&&!civilians.length&&!extracted,'false credit');
      check(debrief().includes('HOSTAGE   /   RESCUED'),'success');
      capture(true);
      check(track[0].workers[0][3]==='captive'&&track[0].workers[0][6]&&
        track.at(-2).workers[0][5]&&!track.at(-1).workers.length,'replay');
      review();replayFrame(.01);
      setup();startRelease(hostage);p.duck=1;launch(p,0,true);advanceRounds(.04);
      check(!hostage.hp&&!p.action&&!stats.hits&&debrief().includes('HOSTAGE   /   KILLED'),'casualty');
      check(!debrief().includes('CIVILIANS DOWN'),'double counted');
      setup();check(hostage.hp&&!hostage.safe&&!hostage.escort,'retry');
      for(op=1;op<4;op++){reset();check(!hostage&&layoutPlan.holding===null,'other mission')}
      op=0;reset('hub');check(!hostage,'hub');reset('range');check(!hostage,'range')
    }""")
    assert not errors, errors
    browser.close()
    print("28 holding rooms, release, interruption, escort, outcomes, replay and resets passed.")
