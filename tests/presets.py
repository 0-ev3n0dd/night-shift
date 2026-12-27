"""Saved presets, isolation, armory inputs, range and mission issue."""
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
    run, key = page.evaluate, page.keyboard.press
    legacy = [1, 1, 2, 0, 1, 2, 3]
    run("v=>localStorage.setItem('nightshift.gear.v1',JSON.stringify(v))", legacy)
    page.reload()
    assert run("kit") == legacy + [0]
    run("()=>{enterHub();useStation(1);drawGear()}")
    key("2")
    key("ArrowRight")
    assert run("kit[0]===2&&presets[0][0]===1&&!presets[1]")
    key("Escape")
    assert run("state==='hub'&&kit[0]===1&&!localStorage.getItem(presetKey)")

    def pick(row, option):
        x, y = run("""([row,option])=>{
          drawGear();
          const a=gearAreas.find(a=>a.row===row&&a.option===option);
          return [a.x+a.w/2,a.y+a.h/2]
        }""", [row, option])
        page.mouse.click(x, y)

    run("()=>useStation(1)")
    pick(-2, 1)
    second = [2, 0, 1, 2, 2, 0, 9, 2]
    for row, value in enumerate(second):
        pick(row, value)
    assert run("kit") == second
    key("3")
    key("ArrowRight")
    key("4")
    pick(6, 8)
    key("1")
    assert run("kit") == legacy + [0]
    key("2")
    assert run("kit") == second
    page.locator("main > button").click()
    assert run("activePreset===1&&weapon.index===2&&charges===3&&!armor")
    page.reload()
    assert run("kit") == second
    assert run("presets") == [legacy + [0], second, second[:-1]+[0], second[:-2]+[8,0]]
    run("()=>{op=0;reset();mode('live')}")
    assert run("weapon.index===2&&weapon.ammunition===2&&equipped[1].index===4&&charges===3")
    run("()=>{enterHub();startRange();ammo=2;window.before=weapon;useStation(1)}")
    key("4")
    key("ArrowRight")
    key("2")
    key("ArrowLeft")
    pick(-1, 0)
    assert run("state==='live'&&weapon===before&&ammo===2&&kit[0]===2&&presets[3][0]===2")
    run("()=>useStation(1)")
    key("4")
    key("Enter")
    assert run("state==='live'&&charges===2&&p.medSlots.length===2&&weapon!==before")
    page.reload()
    assert run("activePreset===3&&kit[6]===8")
    run("""()=>{
      const data=JSON.parse(localStorage.getItem(presetKey));
      data.slots[3][0]=99;data.slots[2]=null;
      localStorage.setItem(presetKey,JSON.stringify(data))
    }""")
    page.reload()
    assert run("activePreset===0&&!presets[3]&&!presets[2]&&presets[1][6]===9")
    run("""()=>{
      Storage.prototype.setItem=()=>{throw new Error('quota')};
      enterHub();useStation(1);selectPreset(1);closeArmory(true);
      useStation(1)
    }""")
    assert run("!presetStorage&&selectedPreset===1&&kit[6]===9")
    assert not errors, errors
    browser.close()
    print("Legacy kits, four presets, cancellation, range, deployment and storage fallback passed.")
