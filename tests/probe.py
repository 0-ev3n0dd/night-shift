"""Exercise the live door probe, optical limits, controls, noise and mass."""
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
    run, key = page.evaluate, page.keyboard
    run("()=>{gearRow=6;kit[6]=6;gearKey('ArrowRight');closeArmory(true)}")
    page.reload()
    setup = """(side=1)=>{
      op=0;muted=true;reset();mode('live');window.guards=enemies;enemies=[];
      Object.assign(p,{x:1600,y:1960+side*41,a:side>0?0:PI});
      update(.01);window.leaf=near;window.mass=loadDistribution()
    }"""
    tick = "n=>{while(n--)update(1/120)}"
    run(setup, 1)
    assert run("kit[6]===7&&charges===1&&interactionList().map(a=>a.id).join()==='door,ease,probe,kick'")
    key.down("f")
    run(tick, 40)
    key.press("ArrowDown")
    key.press("ArrowDown")
    assert run("wheel&&choice.id==='probe'")
    key.up("f")
    run(tick, 55)
    assert run("probeDrawn()&&p.action.age<p.action.span&&!leaf.open&&loadDistribution().transfer===350")
    run("frame(last+1)")
    run(tick, 60)
    assert run("p.action.age===p.action.span&&mass.total===loadDistribution().total&&p.action.lens.y<leaf.hy")
    run("""()=>{
      function check(v,msg){if(!v)throw Error(msg)}
      const a=p.action,o=a.lens,g=guards[0];
      const see=()=>probeSees(a,g);
      Object.assign(g,{x:o.x,y:o.y-154,hp:100});enemies=[g];
      check(see()&&!sightLine(p,g),'separate optical origin');
      const oldOperator=operator,oldLabel=label;
      let drawn=0;
      operator=(actor,...args)=>{if(actor===g)drawn++;oldOperator(actor,...args)};
      label=(text,...args)=>{
        check(!String(text).includes('DOOR PROBE')&&!String(text).includes('PAN'),'no monitor');
        oldLabel(text,...args)
      };
      try{
        frame(last+16);
        check(drawn===1&&panY>0&&!leaf.open,'native guard in main scene')
      }finally{operator=oldOperator;label=oldLabel}
      solid.push({type:'crate',x:o.x-40,y:o.y-80,w:80,h:40});
      check(!see(),'low cover');solid.pop();
      clouds=[{x:o.x,y:o.y-80,radius:65,rim:Array(plumeRays).fill(65),opacity:1}];
      check(!see(),'smoke');clouds=[];
      const grid=circuits[room(o)];
      grid.panel.off=true;grid.lamps.forEach(f=>f.broken=true);
      check(!see()&&probeRange(o)===105,'outage');
      grid.panel.off=false;grid.lamps.forEach(f=>f.broken=false);
      check(see(),'power restored');
      turnOperator(4);check(a.yaw===1.1&&!see()&&p.a===0,'pan only');
      turnOperator(-8);check(a.yaw===-1.1,'pan stop');
      enemies=[]
    }""")
    for width,height in [(960,540),(1280,720),(1920,1080)]:
        page.set_viewport_size({"width":width,"height":height})
        run("()=>{resize();frame(last+1)}")
    key.press("f")
    assert run("!p.action&&!leaf.open&&loadDistribution().belt===mass.belt")
    for side in (-1, 1):
        run(setup, side)
        run("leaf.access='lock'")
        key.press("f")
        run(tick, 110)
        assert run(f"p.action?.probe&&(leaf.hy-p.action.lens.y)*{side}>0&&leaf.access==='lock'")
        key.press("a")
        assert run("!p.action&&!leaf.open")
    run(setup, 1)
    key.press("f")
    run("leaf.moving=true")
    run(tick, 1)
    assert run("!p.action")
    run(setup, 1)
    run("""()=>{
      const g=guards[0],far=guards[1];
      for(const [e,x] of [[g,1620],[far,1890]])Object.assign(e,{x,y:1920,role:null,task:'patrol',alert:0,call:null,stun:0});
      enemies=[g,far];capturing='KeyF';captureBinding('KeyJ')
    }""")
    key.press("j")
    run("animateDoors(1)")
    assert run("guards[0].task==='investigate'&&guards[0].clues.sound&&!guards[1].clues.sound&&!detected")
    key.press("j")
    assert run("!p.action")
    run(setup, 1)
    key.press("j")
    page.mouse.click(300, 220)
    assert run("!fire&&!p.action&&ammo===30")
    key.press("j")
    key.press("Escape")
    assert run("!p.action&&state==='paused'")
    run(setup, 1)
    for condition in ["access='sealed'", "wedge={}", "open=true", "turn=.2", "ruined=true"]:
        run(setup, 1)
        run("leaf."+condition)
        assert run("!interactionList().some(a=>a.id==='probe')")
    run(setup, 1)
    run("""()=>{
      const d=doors.find(d=>d.hx===820&&d.hy===515);
      d.access='lock';near=d;
      Object.assign(p,{x:d.hx-38,y:d.hy+45,a:PI/2});
      startProbe(d);animateDoors(.9);
      if(!p.action?.probe||p.action.lens.x<=d.hx)throw Error('side mount');
      const g=guards[0];Object.assign(g,{x:d.hx+88,y:d.hy+45});enemies=[g];
      if(!probeSees(p.action,g))throw Error('side view');
      d.ruined=true;animateDoors(.01);
      if(p.action)throw Error('stale view')
    }""")
    assert not errors, errors
    browser.close()
    print("Probe controls, visibility, guard response, lighting and kit checks passed.")
