"""Check vertical movement and shot placement in the packed game."""
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    game = Path(__file__).resolve().parents[1] / "index.html"
    page.route("http://localhost/", lambda route: route.fulfill(path=game))
    page.goto("http://localhost/")
    page.evaluate("""()=>{
      function check(ok,message){if(!ok)throw Error(message)}
      kit[0]=0;
      reset('range');mode('live');
      p.x=bay.x+120;
      const plate=enemies[3];
      time=1;weaponMotion(1/120,0,0);
      const idle=gun.bob;
      focus=true;gun.steady=1;weaponMotion(1/120,0,0);
      check(idle>0&&gun.bob>0&&gun.bob<idle,'focused breath');
      function tap(){
        const aim=frameAim(1/60);
        check(aim.body===plate,'missing plate');
        const z=aim.origin.z+aim.distance*aim.origin.slope;
        shoot();
        for(let i=0;i<30;i++)advanceRounds(1/120);
        check(Math.abs(plate.holes.at(-1)[1]+z*Math.sqrt(2/3))<.001,'laser / impact mismatch')
      }
      tap();
      weaponMotion(weapon.interval,0,0);cool=0;
      tap();
      check(plate.holes.length===2&&plate.holes[1][1]<plate.holes[0][1]-1,'no climb');
      weaponMotion(1,0,0);
      check(gun.rise<.0001&&Math.abs(gun.yaw)<.0001,'recovery');
      const o=weaponOrigin();
      check(!contact(o,0,-1,490,true,.08).body,'overhead hit');
      check(contact(o,0,-1,490,true,-.2).distance===o.z/.2,'ground collision');
      kit[0]=2;reset('range');shoot();
      check(shots.length===8&&shots.some(b=>b.slope>0)&&shots.some(b=>b.slope<0),'pellet cone')
    }""")
    browser.close()
    print("Breathing, recoil, recovery, impact height and pellet spread passed.")
