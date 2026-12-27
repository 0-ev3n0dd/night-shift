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
    def open_wheel(button="j"):
        key.down(button)
        run(step, 40)
        assert run("!!wheel")

    run(setup)
    assert run("interactionList().map(a=>a.id).join()==='door,ease,wedge,kick'")
    key.press("ArrowDown")
    assert run("!wheel")
    open_wheel("f")
    assert run("choice.id==='door'&&!leaf.open")
    mouse.wheel(0, 120)
    page.wait_for_function("choice?.id==='ease'", polling=30, timeout=3000)
    run("frame(last+1)")
    x, y, scale = run("()=>{const {x,y,scale}=wheelLayout();return [x,y,scale]}")
    mouse.move(x, y+79*scale)
    assert run("choice.id==='wedge'&&!p.a&&!p.action&&charges===2")
    mouse.click(490, 440, button="right")
    key.up("f")
    assert run("!wheel&&!choice&&!focus&&!leaf.open")
    open_wheel("f")
    key.press("Escape")
    key.up("f")
    assert run("state==='live'&&!wheel")
    open_wheel("f")
    mouse.click(700, 420)
    key.up("f")
    assert run("!wheel&&!fire&&ammo===30&&!leaf.open&&!preferences.size")
    open_wheel("f")
    key.press("ArrowDown")
    key.up("f")
    run(step, 65)
    assert run("!wheel&&p.action.manual&&leaf.turn&&heldLabel('KeyH')==='F'")
    # The support hand works the latch while the firing hand tracks the sight.
    assert_aim = """closing=>{
      if(!p.action?.manual||p.action.closing!==closing)throw Error('lost door grip');
      const {origin,distance}=frameAim(1/120);
      const draw=heldWeapon,stroke=line,dot=oval;
      let yaw,laser=false,reticle=false;
      try{
        heldWeapon=(w,profile,point,angle,...rest)=>{
          if(w===weapon)yaw=angle;
          draw(w,profile,point,angle,...rest)
        };
        line=(...args)=>{if(args[4]==='#ff614b96')laser=true;stroke(...args)};
        oval=(...args)=>{if(args[4]==='#ffe6da')reticle=true;dot(...args)};
        drawPlayerAndFire(distance,origin)
      }finally{heldWeapon=draw;line=stroke;oval=dot}
      if(!laser||!reticle)throw Error('missing laser or reticle');
      if(!(Math.abs(yaw+p.a-bearing())<1e-6&&Math.abs(lampBearing()-bearing())<1e-6))
        throw Error('gun or light diverged from aim');
      return distance
    }"""
    assert run(assert_aim, False) < 140
    mouse.down(button="right")
    run(step, 100)
    assert run("focus&&gun.steady>.95")
    assert run(assert_aim, False) > 140
    key.press("f")
    assert run("!keys.KeyH&&!keys.KeyF&&!p.action&&!leaf.kick&&focus")
    angle = run("Math.abs(leaf.turn)")
    key.press("f")
    run(step, 28)
    assert run("p.action?.closing&&focus")
    assert 0 < run("Math.abs(leaf.turn)") < angle
    mouse.move(x+12, y+79*scale)
    assert run("p.a!==0")
    run(assert_aim, True)
    key.down("q")
    run(step, 42)
    assert run("p.peek < -20")
    assert run(assert_aim, True) < 140
    key.up("q")
    key.press("f")
    mouse.up(button="right")
    run(step, 30)
    key.down("h")
    key.down("e")
    heading = run("p.a")
    key.down("ArrowRight")
    run(step, 6)
    key.up("ArrowRight")
    assert run("p.a") > heading
    run(step, 95)
    assert run("p.peek>20&&p.action.manual&&!p.action.closing")
    key.up("e")
    key.up("h")
    mouse.down(button="right")
    key.down("h")
    run(step, 40)
    assert run("focus&&p.action.closing")
    assert run(assert_aim, True) > 140
    angle, heading, rounds = run("[leaf.turn,bearing(),ammo]")
    mouse.click(490, 440)
    assert run("!p.action&&focus&&shots.length===1")
    assert run("leaf.turn") == angle
    assert abs(run("Math.atan2(shots[0].dx,-shots[0].dy)") - heading) < 1e-6
    assert run("ammo") == rounds - 1
    run(step, 5)
    assert run("leaf.turn") == angle
    key.up("h")
    mouse.up(button="right")
    run(setup)
    key.press("2")
    run(step, 140)
    assert run("slot===1")
    mouse.down(button="right")
    key.down("h")
    run(step, 90)
    assert run(assert_aim, False) < 140
    mouse.up(button="right")
    assert run("!focus&&p.action.manual")
    key.up("h")
    run(setup)
    open_wheel("f")
    assert run("choice.id==='ease'")
    key.press("ArrowDown")
    key.up("f")
    run(step, 110)
    assert run("leaf.wedge&&charges===1&&!keys.KeyG&&!primed")
    key.press("f")
    run(step, 75)
    assert run("!leaf.wedge&&charges===2&&!leaf.open")
    page.reload()
    run(setup)
    assert run("preferred(interactionList()).id==='wedge'")
    run("charges=0")
    assert run("preferred(interactionList()).id==='door'")
    run("charges=2")
    open_wheel("f")
    assert run("choice.id==='wedge'")
    key.press("Escape")
    key.up("f")
    key.down("Shift")
    assert run("preferred(interactionList()).tap==='Kick'")
    key.press("f")
    key.up("Shift")
    assert run("leaf.open&&leaf.kick&&leaf.breached&&!wheel&&!p.doorPress")
    run(setup)
    assert run("preferred(interactionList()).id==='wedge'")
    open_wheel("f")
    run("leaf.access='lock'")
    key.up("f")
    assert run("!wheel&&!p.action&&!leaf.open&&!p.doorPress")
    run("""()=>{
      reset();mode('live');Object.assign(p,{x:480,y:1840});near=null;
      capturing='KeyF';captureBinding('KeyJ')
    }""")
    open_wheel()
    key.press("ArrowDown")
    key.up("j")
    assert run("keys.KeyV&&!security.offline&&heldLabel('KeyV')==='J'")
    run("frame(last+1)")
    key.press("j")
    assert run("!keys.KeyV&&!security.offline")
    key.press("j")
    assert run("keys.KeyV&&!security.offline")
    key.press("j")
    open_wheel()
    key.press("ArrowUp")
    key.up("j")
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
    assert run("!wheel&&p.action?.body")
    key.up("j")
    run("enemies[0].searched=false")
    open_wheel()
    key.press("ArrowDown")
    assert run("choice.id==='drag'")
    key.up("j")
    run(step, 40)
    assert run("p.action?.body&&!p.action.search")
    key.press("j")
    assert run("!p.action&&!keys.KeyB")
    run("""()=>{
      reset();mode('live');enemies=[];Object.assign(p,{x:1600,y:2237,a:0});
      update(.01);expend(p);expend(p)
    }""")
    open_wheel()
    key.press("ArrowUp")
    assert run("choice.id==='drop'")
    key.up("j")
    assert run("reload&&weapon.feed.job.drop")
    run("()=>{reset('range');mode('live')}")
    old = run("rangeMode")
    open_wheel()
    key.press("ArrowDown")
    key.up("j")
    assert run("rangeMode") == (old + 1) % 3
    key.press("j")
    assert run("rangeMode") == (old + 2) % 3
    open_wheel()
    key.press("ArrowDown")
    key.up("j")
    assert run("armory&&!wheel&&!using")
    run(setup)
    run("""()=>{
      const b={x:p.x+10,y:p.y,hp:0,fall:1};
      enemies=[b];window.testBody=b;
    }""")
    assert run("interactionList().map(a=>a.id).join()==='door,ease,wedge,kick,body,drag'")
    key.down("j")
    run("()=>{updateUse(.3);near=null}")
    key.up("j")
    assert run("!p.action&&!leaf.open&&!keys.KeyB&&!p.doorPress")
    run("""()=>{
      reset();mode('live');
      const b=enemies[0];enemies=[b];
      Object.assign(p,{x:1600,y:1800,a:0});
      Object.assign(b,{x:1608,y:1788,a:0,loadout:guardKits[3],rounds:9,hp:0});
      motion(b,.4);motion(b,.4)
    }""")
    open_wheel()
    for _ in range(run("interactionList().length")):
        if run("choice.id==='swap'"):
            break
        key.press("ArrowUp")
    assert run("choice.id==='swap'")
    key.up("j")
    run("animateDoors(.85)")
    assert run("weapon.name==='Atlas'")
    for width,height in [(960,540),(1280,720),(1920,1080)]:
        page.set_viewport_size({"width":width,"height":height})
        run(setup)
        run("()=>{resize();frame(last+1)}")
        open_wheel()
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
        mouse.move(x+79*scale, y)
        assert run("choice.id==='ease'")
        assert run("""()=>{
          orient(leaf,.5);p.a=.5;panX=14;panY=-9;zoom=1.25;
          const {x,y}=wheelLayout(),z=scaleView();
          const dx=leaf.hx-p.x,dy=leaf.hy-p.y;
          return Math.abs(x-W/2-panX-z*(dx*cos(p.a)+dy*sin(p.a)+72.5))<.01&&
            Math.abs(y-footLine()-z*pitch()*(dy*cos(p.a)-dx*sin(p.a)+8-40.5*Math.SQRT2))<.01
        }""")
        key.press("Escape")
        key.up("j")
        run("()=>{near=null;Object.assign(p,{x:1600,y:2237,a:0})}")
        open_wheel()
        assert run("wheel&&!wheel.door&&wheelLayout().x>W*.65")
        key.press("Escape")
        key.up("j")
    assert not errors, errors
    browser.close()
    print("Action wheel, aimed door swings, shortcuts, remaps, holds, targets and cancellation passed.")
