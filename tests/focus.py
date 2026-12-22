"""Check focus framing on the packed game with Python Playwright and Chromium."""
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    game = Path(__file__).resolve().parents[1] / "index.html"
    page.route("http://localhost/", lambda route: route.fulfill(path=game))
    page.goto("http://localhost/")
    for height in (600, 1080):
        page.set_viewport_size({"width": round(height * 16 / 9), "height": height})
        page.wait_for_function("H===innerHeight")
        page.evaluate("""()=>{
          function check(ok,msg){if(!ok)throw Error(msg)}
          for(let optic=0;optic<3;optic++){
            kit[3]=optic;
            reset('range');
            p.x=bay.x+120;
            const normal=frameAim(1/60);
            gun.steady=1;
            const focused=frameAim(1/60);
            check(focused.body===enemies[3],'lost plate 04');
            const y=footLine()-scaleView()*(focused.origin.z*Math.sqrt(2/3)+focused.distance*pitch());
            check(y>H*.30&&footLine()<=H*.91,'plate too high or feet hidden');
            const pan=panY;
            enemies[3].hp=0;
            frameAim(1/60);
            check(pan===panY,'camera jumped when target dropped');
            gun.steady=0;
            check(frameAim(1/60).distance>=normal.distance&&panY===0&&zoom===1,'release');
            reset();
            Object.assign(p,{x:1350,y:912,a:PI/2});
            enemies=[];
            const hip=frameAim(1/60).distance;
            gun.steady=1;
            const far=frameAim(1/60);
            check(far.distance>hip*1.22&&footLine()<H,'short focused sightline');
            const wall={x:p.x+50,y:850,w:20,h:120,type:'wall'};
            solid.push(wall);
            check(frameAim(1/60).distance===50,'laser through wall');
            for(let i=0;i<60;i++)frameAim(1/60);
            check(panY<H*.07&&Math.abs(zoom-weapon.zoom)<.001,'near focus')
          }
        }""")
    browser.close()
    print("Focus framing, sight distance, target loss, walls and release passed.")
