"""Verify briefing routes without reading live patrols or modifying navigation."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = open_build(browser, GAME)
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    print(page.evaluate("""()=>{
      let rng=127;
      Math.random=()=>((rng=Math.imul(rng,1664525)+1013904223>>>0)/4294967296);
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      let count=0,alerts=0;
      for(let n=0;n<20;n++){
        const operation=n%4;
        pending[operation]=null;brief(operation);mode('ready');openGear(false);
        const plan=layoutPlan,initial=[rng,seed,searchId,entryIndex].join();
        const goals=plan.sites.length?plan.sites:[sitePool[plan.orders.zone]];
        let tries=0,routes;
        while(!routes&&tries++<400)routes=planApproaches();
        check(routes?.length===9&&routes===planApproaches()&&!briefingRoutes.advance,'cached');
        check(initial===[rng,seed,searchId,entryIndex].join(),'side effect');
        const closed=[...plan.access.keys()];
        for(const [i,path] of routes.entries()){
          check(path,'missing route '+[i,n]);
          let total=0,prev=null;
          const cams=new Set();
          const target=goals[path.goal==='B'?1:0];
          const points=path.points;
          check(dist(points[0],entryPoint(i))===0&&dist(points.at(-1),point(...target))<40,'endpoints');
          for(const here of points){
            if(prev){
              const length=dist(prev,here),steps=Math.max(1,Math.round(Math.max(Math.abs(here.x-prev.x),Math.abs(here.y-prev.y))/20));
              total+=length;
              for(let k=1;k<=steps;k++){
                const x=prev.x+(here.x-prev.x)*k/steps,y=prev.y+(here.y-prev.y)*k/steps;
                check(!closed.some(d=>overlap(x,y,d,16)),'crossed lock');
                const cell=cells[Math.floor(y/20)*strideN+Math.floor(x/20)];
                check(cell.free,'obstacle '+[x,y]);
                for(const mount of plan.cams)if(hypot(mount[0]-x,mount[1]-y)<cameraRange)cams.add(mount)
              }
            }
            prev=here
          }
          check(Math.round(total/unitsPerMetre)===path.metres&&path.cameras===cams.size,'intel');
          alerts+=path.cameras;count++
        }
        chooseEntry(n%9);hoverEntry=(n+3)%9;deployment();
        check(layoutPlan===plan&&entryIndex===n%9,'hover committed entry');
        mode('brief');check(!briefingRoutes,'queue retained')
      }
      check(count===180&&alerts>0,'no warnings');
      return {count,alerts}
    }"""))
    assert not errors, errors
    browser.close()
