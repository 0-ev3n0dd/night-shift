"""Exercise the interaction wheel with real keyboard, mouse and wheel events."""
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
    run, key, mouse = page.evaluate, page.keyboard, page.mouse
    step = "n=>{while(n--)update(1/120)}"
    setup = """()=>{
      op=0;kit[6]=5;reset();mode('live');enemies=[];muted=true;
      Object.assign(p,{x:1606,y:2004,a:0});update(.01);window.leaf=near
    }"""
    run(setup)
    assert run("interactionList().map(a=>a.id).join()==='door,ease,wedge'")
    mouse.wheel(0, 120)
    page.wait_for_function("choice?.id==='ease'", polling=30, timeout=3000)
    run("frame(last+1)")
    x, y, scale = run("()=>{const {x,y,scale}=wheelLayout();return [x,y,scale]}")
    mouse.move(x-68*scale, y+40*scale)
    assert run("choice.id==='wedge'&&!p.a&&!p.action&&charges===2")
    mouse.click(490, 440, button="right")
    assert run("!wheel&&!choice&&!focus&&!leaf.open")
    key.press("ArrowDown")
    key.press("Escape")
    assert run("state==='live'&&!wheel")
    key.press("ArrowDown")
    mouse.click(700, 420)
    assert run("!wheel&&!fire&&ammo===30")
    key.press("ArrowDown")
    key.down("f")
    run(step, 65)
    assert run("!wheel&&p.action.manual&&leaf.turn&&heldLabel('KeyH')==='F'")
    key.up("f")
    assert run("!keys.KeyH&&!keys.KeyF&&!p.action&&!leaf.kick")
    run(setup)
    key.press("ArrowUp")
    key.down("f")
    run(step, 110)
    key.up("f")
    assert run("leaf.wedge&&charges===1&&!keys.KeyG&&!primed")
    key.press("ArrowDown")
    key.down("f")
    run(step, 75)
    key.up("f")
    assert run("!leaf.wedge&&charges===2&&!leaf.open")
    key.press("ArrowDown")
    run("leaf.access='lock'")
    key.press("f")
    assert run("!wheel&&!p.action&&!leaf.open&&!p.doorPress")
    run("""()=>{
      reset();mode('live');Object.assign(p,{x:480,y:1840});near=null;
      capturing='KeyF';captureBinding('KeyJ')
    }""")
    key.press("ArrowDown")
    key.down("j")
    assert run("keys.KeyV&&!security.offline&&heldLabel('KeyV')==='J'")
    run("frame(last+1)")
    key.up("j")
    assert run("!keys.KeyV&&!security.offline")
    key.press("j")
    assert run("security.offline")
    run("""()=>{
      reset();mode('live');const b=enemies[0];enemies=[b];
      Object.assign(b,{x:1360,y:2296,hp:0,fall:1,a:-.52});
      Object.assign(p,{x:1360,y:2340,a:0})
    }""")
    key.press("j")
    run(step, 120)
    assert run("enemies[0].searched")
    key.down("j")
    run(step, 40)
    assert run("p.action?.body&&!p.action.search")
    key.up("j")
    assert run("!p.action&&!keys.KeyB")
    run("""()=>{
      reset();mode('live');enemies=[];Object.assign(p,{x:1600,y:2237,a:0});
      update(.01);expend(p);expend(p)
    }""")
    key.press("ArrowUp")
    assert run("choice.id==='drop'")
    key.press("j")
    assert run("reload&&weapon.feed.job.drop")
    run("()=>{reset('range');mode('live')}")
    old = run("rangeMode")
    key.press("ArrowDown")
    key.press("j")
    assert run("rangeMode") == (old + 1) % 3
    key.press("ArrowUp")
    key.press("j")
    assert run("armory&&!wheel&&!using")
    run(setup)
    run("""()=>{
      const b={x:p.x+10,y:p.y,hp:0,fall:1};
      enemies=[b];window.testBody=b;
    }""")
    assert run("interactionList().map(a=>a.id).join()==='door,ease,wedge,body'")
    key.press("ArrowUp")
    key.down("j")
    run("()=>{near=null;bodyStep(.33)}")
    key.up("j")
    assert run("!p.action&&!leaf.open&&!keys.KeyB&&!p.doorPress")
    run("""()=>{
      reset();mode('live');
      const b=enemies[0];enemies=[b];
      Object.assign(p,{x:1600,y:1800,a:0});
      Object.assign(b,{x:1608,y:1788,a:0,loadout:guardKits[3],rounds:9,hp:0});
      motion(b,.4);motion(b,.4)
    }""")
    key.press("ArrowUp")
    assert run("choice.id==='swap'")
    key.press("j")
    run("animateDoors(.85)")
    assert run("weapon.name==='Atlas'")
    for width,height in [(960,540),(1280,720),(1920,1080)]:
        page.set_viewport_size({"width":width,"height":height})
        run(setup)
        run("()=>{resize();frame(last+1)}")
        key.press("ArrowUp")
        run("frame(last+1)")
        assert run("choice.id==='wedge'")
        x, y, scale = run("()=>{const {x,y,scale}=wheelLayout();return [x,y,scale]}")
        radius = 100 * scale
        assert abs(x - run("W/2+panX+scaleView()*(leaf.hx+72.5-p.x)")) < .01
        assert abs(y - run("footLine()+scaleView()*pitch()*(leaf.hy+8-p.y-40.5*Math.SQRT2)")) < .01
        assert 0 < x-radius and x+radius < width
        assert y-radius > 0 and y+radius < height - run("151*missionScale()")
        # Painting the wheel must leave the world outside the ring unchanged.
        assert run("""()=>{
          c.save();c.setTransform(Z,0,0,Z,0,0);
          box(0,0,W,H,'#ffffff');drawWheel();c.restore();
          const pixels=c.getImageData(0,0,Math.floor((wheelLayout().x-wheelLayout().scale*100-100)*Z),Math.floor(H*Z)).data;
          return new Uint32Array(pixels.buffer).every(pixel=>pixel===0xffffffff)
        }""")
        mouse.move(x, y-79*scale)
        assert run("choice.id==='door'")
        mouse.move(x+68*scale, y+40*scale)
        assert run("choice.id==='ease'")
        assert run("""()=>{
          orient(leaf,.5);p.a=.5;panX=14;panY=-9;zoom=1.25;
          const {x,y}=wheelLayout(),z=scaleView();
          const dx=leaf.hx-p.x,dy=leaf.hy-p.y;
          return Math.abs(x-W/2-panX-z*(dx*cos(p.a)+dy*sin(p.a)+72.5))<.01&&
            Math.abs(y-footLine()-z*pitch()*(dy*cos(p.a)-dx*sin(p.a)+8-40.5*Math.SQRT2))<.01
        }""")
        key.press("Escape")
        run("()=>{near=null;Object.assign(p,{x:1600,y:2237,a:0})}")
        key.press("ArrowDown")
        assert run("wheel&&!wheel.door&&wheelLayout().x>W*.65")
        key.press("Escape")
    assert not errors, errors
    browser.close()
    print("Action wheel, shortcuts, remaps, holds, targets and cancellation passed.")
