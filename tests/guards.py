"""Exercise the packed game in Chromium. Requires Python Playwright."""
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright


def check_cover(page, kind, coords):
    result = page.evaluate("""([x,y,px,py])=>{
      reset();
      mode('live');
      const g=enemies[0];
      enemies=[g];
      Object.assign(p,{x:px,y:py,hp:1000});
      Object.assign(g,{x,y,a:atan2(px-x,y-py),memory:pos(p),loadout:guardKits[0],rounds:2});
      if(!seekCover(g))throw Error('No cover');
      const type=g.cover.low?'low':g.cover.lean?'lean':'step';
      let hidden=false,exposed=false,reloaded=false,protectedReload=false;
      for(let i=0;i<840;i++){
        update(1/120);
        const visible=sightLine(g,p);
        if(g.task==='hold'&&!visible){
          hidden=true;
          if(g.reload)protectedReload=true
        }
        if(g.task==='fight'&&visible&&g.rounds===1){
          const v=viewpoint(g),d=dist(p,v);
          exposed=guardVisible(g,v.x-p.x,v.y-p.y,d);
          if(type!=='step'){
            const a=atan2(v.x-p.x,p.y-v.y);
            if(contact(viewpoint(),sin(a),-cos(a),d+20,true).body!==g)
              throw Error('Exposed guard cannot be hit')
          }
          c.save();scene(frameAim(.01));c.restore()
        }
        if(g.rounds===30){reloaded=true;break}
      }
      mode('home');
      return [type,hidden,exposed,protectedReload,reloaded]
    }""", coords)
    assert result == [kind, True, True, True, True], result


def check_weapons(page):
    counts = page.evaluate("""()=>{
      reset();
      return guardKits.map(kit=>enemies.filter(e=>e.loadout===kit).length)
    }""")
    assert counts == [4, 2, 2, 2], counts
    for index, burst, projectiles in [(0, 2, 2), (1, 3, 3), (2, 1, 8), (3, 1, 1)]:
        result = page.evaluate("""([index,burst])=>{
          reset();
          const [g,ally]=enemies;
          enemies=[g,ally];
          const profile=guardKits[index];
          Object.assign(p,{x:610,y:370});
          Object.assign(g,{x:390,y:370,a:PI/2,memory:pos(p),loadout:profile,
                           rounds:profile.gun.cap,nextCover:100});
          Object.assign(ally,{x:490,y:370});
          guardFire(g,220);
          if(shots.length||g.rounds!==profile.gun.cap)throw Error('Fired through teammate');
          ally.y=520;
          for(let j=0;j<burst;j++)guardFire(g,220);
          const results=[profile.gun.cap-g.rounds,shots.length,g.shots,
                         shots.every(s=>s.speed===profile.gun.speed&&s.damage>0)];
          if(burst>1){
            shots=[];
            guardFire(g,220);
            ally.y=370;
            guardFire(g,220);
            if(shots.length!==1||g.shots)throw Error('Burst continued through teammate');
          }
          return results
        }""", [index, burst])
        assert result == [burst, projectiles, 0, True], result


if __name__ == "__main__":
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which("chromium"))
        page = browser.new_page()
        errors = []
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        game = Path(__file__).resolve().parents[1] / "index.html"
        page.route("http://localhost/", lambda route: route.fulfill(path=game))
        page.goto("http://localhost/")
        page.wait_for_function("buttons.length>0")
        check_weapons(page)
        check_cover(page, "low", [770, 390, 390, 370])
        check_cover(page, "lean", [1350, 590, 1370, 370])
        check_cover(page, "step", [450, 670, 390, 370])
        assert not errors, errors
        browser.close()
        print("Guard weapons, friendly fire, cover, visibility and reload checks passed.")
