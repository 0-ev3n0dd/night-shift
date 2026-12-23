"""Profile seeded simulation CPU time in the packed game, excluding rendering and audio."""
from pathlib import Path
from shutil import which
import sys
from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    page.add_init_script("window.requestAnimationFrame=()=>0")
    game = Path(__file__).resolve().parents[1] / "index.html"
    page.route("http://localhost/", lambda route: route.fulfill(path=game))
    page.goto("http://localhost/")
    if "--profile" in sys.argv:
        session = page.context.new_cdp_session(page)
        session.send("Profiler.enable")
        session.send("Profiler.start")
    for mission in [-1, 0, 1, 2, 3]:
        result = page.evaluate("""index=>{
          let seed=12345+index;
          Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
          op=Math.max(0,index);pending[op]=null;
          reset();mode('live');
          Object.assign(p,{x:390,y:370,a:Math.PI/2,hp:100000});
          [[770,390],[450,670]].forEach(([x,y],i)=>{
            Object.assign(enemies[i],{x,y,a:atan2(p.x-x,y-p.y),memory:pos(p)})
          });
          signal(pos(p),'sight',enemies[0]);
          const times=[];
          for(let batch=0;batch<60;batch++){
            const begin=performance.now();
            for(let step=0;step<24;step++){
              fire=batch%5<3;
              if(!ammo&&!reload)loadGun();
              update(1/120)
            }
            times.push(performance.now()-begin)
          }
          if(state!=='live'||stats.fired<30||!Number.isFinite(p.hp))throw Error('Invalid firefight');
          times.sort((a,b)=>a-b);
          return [ops[op][0],stats.fired,p.hp,times.reduce((a,b)=>a+b),times[56]]
        }""", mission)
        if mission >= 0:
            print("%s | %d shots | %d HP | %.1f ms total | %.1f ms p95 per 24 ticks" % tuple(result))
    if "--profile" in sys.argv:
        nodes = session.send("Profiler.stop")["profile"]["nodes"]
        for node in sorted(nodes, key=lambda n: -n["hitCount"])[:15]:
            print(node["callFrame"]["functionName"], node["hitCount"])
    browser.close()
