"""Exercise the keybindings menu with real browser keyboard and mouse input."""
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.add_init_script("window.requestAnimationFrame=()=>0")
    game = Path(__file__).resolve().parents[1] / "index.html"
    page.route("http://localhost/", lambda route: route.fulfill(path=game))
    page.goto("http://localhost/")
    run, key = page.evaluate, page.keyboard

    def click(index):
        x, y = run("""i=>{
          frame(last+1);
          const b=buttons.at(i);
          return [b.x+b.w/2,b.y+b.h/2]
        }""", index)
        page.mouse.click(x, y)

    click(-1)
    assert run("state==='settings'")
    click(-2)
    assert run("state==='bindings'")
    click(0)
    key.press("Escape")
    assert run("!capturing&&bindings.KeyW==='KeyW'")
    key.press("ArrowRight")
    key.press("Enter")
    assert run("capturing==='Mouse0'")
    key.press("Escape")
    click(9)
    key.press("e")
    assert run("bindings.KeyF==='KeyE'&&bindings.KeyE==='KeyF'")
    click(run("actions.indexOf('Mouse2')"))
    page.mouse.click(300, 300, button="middle")
    click(0)
    key.press("i")
    click(5)
    key.press("c")
    click(run("actions.indexOf('Mouse0')"))
    key.press("j")
    page.reload()
    assert run("bindLabel('KeyF')==='E'&&bindLabel('Mouse2')==='MMB'")
    run("()=>{reset('range');mode('live')}")
    key.down("i")
    assert run("keys.KeyW")
    key.up("i")
    key.down("w")
    assert run("!keys.KeyW")
    key.up("w")
    key.press("c")
    assert run("p.crouch")
    page.mouse.down(button="middle")
    assert run("focus")
    page.mouse.up(button="middle")
    assert not run("focus")
    key.down("j")
    assert run("fire&&ammo===weapon.cap-1")
    key.up("j")
    assert not run("fire")
    key.press("p")
    click(-1)
    click(-2)
    assert run("state==='bindings'")
    key.press("Escape")
    key.press("Escape")
    assert run("state==='paused'")
    run("()=>{reset('hub');mode('hub');Object.assign(p,pos(stations[0]))}")
    key.press("e")
    assert run("state==='missions'")
    door = """()=>{
       reset();mode('live');enemies=[];
       Object.assign(p,{x:1600,y:2002,a:0});update(.01);
       window.leaf=near
    }"""
    run(door)
    key.press("e")
    assert run("leaf.open&&!leaf.kick")
    run(door)
    key.down("e")
    run("()=>{pendingUse.age=.3;update(.01)}")
    assert run("wheel&&!leaf.open")
    key.press("ArrowUp")
    assert run("choice.id==='kick'")
    key.up("e")
    assert run("leaf.open&&leaf.kick")
    key.press("p")
    click(3)
    click(-2)
    click(-1)
    page.reload()
    assert run("actions.every(k=>bindings[k]===k)")
    assert not errors, errors
    browser.close()
    print("Bindings, cancel, swapping, persistence, remapped actions and defaults passed.")
