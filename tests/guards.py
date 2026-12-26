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
        if(g.rounds===30&&!g.reload&&g.feed?.chamber===1){reloaded=true;break}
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
    assert counts == [14, 8, 8, 8], counts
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


def check_crouch(page):
    # Dispatch desk runs from y=578 to y=644. Check actual rounds as well
    # as the render decision and laser when a guard moves back from it.
    result = page.evaluate("""()=>{
      function check(py,y){
        reset();
        const g=enemies[0];
        enemies=[g];
        Object.assign(p,{x:1100,y:py,a:0});
        Object.assign(g,{x:1110,y,a:PI,duck:1});
        // A randomized Dispatch worker can be closer than the guard.
        // Check that interception explicitly, then isolate the desk.
        if(py===735&&y===455){
          const worker={x:1110,y:690,hp:100,civilian:true,duck:0};
          civilians=[worker];
          if(frameAim(0).body!==worker)throw Error('Laser skipped a closer worker')
        }
        civilians=[];
        const aim=frameAim(.01);
        const visible=guardVisible(g,10,y-py,dist(p,g));
        shoot();
        for(let i=0;i<25;i++)advanceRounds(1/120);
        return [visible,aim.body===g,stats.hits]
      }
      return [check(541,370),check(735,455),check(735,560)]
    }""")
    assert result == [[True, True, 1], [True, True, 1], [False, False, 0]], result


def check_reactions(page):
    result = page.evaluate("""()=>{
      reset();
      const [g,ally]=enemies;
      enemies=[g,ally];
      Object.assign(g,{x:490,y:370,a:PI/2,loadout:guardKits[1],rounds:36});
      Object.assign(ally,{x:340,y:370});
      const b={x:400,y:395,dx:1,dy:0,group:{}};
      nearGuards(b,120,null);
      const initial=g.pressure;
      for(let i=0;i<7;i++)nearGuards({...b},120,null);
      const once=initial>0&&initial===g.pressure&&g.flinch>0&&!g.memory&&!report;
      // A desk separates the passing round from this guard.
      Object.assign(g,{x:1100,y:565,pressure:0});
      nearGuards({x:1000,y:610,dx:1,dy:0},160,null);
      const screened=g.pressure===0;
      Object.assign(g,{x:390,y:370,memory:{x:790,y:370},nextCover:100});
      Object.assign(ally,{x:390,y:480});
      guardFire(g,400);
      const single=g.shots===0&&g.rounds===35&&g.cd>g.loadout.gun.interval;
      Object.assign(ally,{task:'fight',memory:pos(g.memory),alert:true});
      const supported=hasSupport(g,g.memory);
      ally.reload=1;
      const unsupported=!hasSupport(g,g.memory);
      Object.assign(g,{task:'fight',cover:{low:true,hide:pos(g)},pressure:0,shots:1});
      pressureGuard(g,.6);
      const withdrew=g.task==='cover'&&!g.shots;
      return [once,screened,single,supported,unsupported,withdrew]
    }""")
    assert all(result), result


def check_tracking(page):
    result = page.evaluate("""()=>{
      reset();
      const g=enemies[0];
      enemies=[g];
      Object.assign(g,{x:1100,y:455,a:PI,cd:5,loadout:guardKits[0]});
      Object.assign(p,{x:1100,y:720,a:0});
      guardThink(g,1/120);
      p.x+=20;
      guardThink(g,1/120);
      const lag=g.alert&&g.track.x>1100&&g.track.x<1120;
      const last=g.track.x;
      p.duck=1;p.x+=12;
      guardThink(g,1/120);
      return [lag,!g.alert,g.track.x===last,g.memory.x===1120]
    }""")
    assert all(result), result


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
        check_crouch(page)
        check_reactions(page)
        check_tracking(page)
        check_weapons(page)
        check_cover(page, "low", [770, 390, 390, 370])
        check_cover(page, "lean", [1350, 590, 1370, 370])
        check_cover(page, "step", [450, 670, 390, 370])
        assert not errors, errors
        browser.close()
        print("Guard weapons, friendly fire, cover, visibility, tracking, reactions and reload checks passed.")
