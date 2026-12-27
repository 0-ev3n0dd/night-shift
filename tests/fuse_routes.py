"""Compare both approaches and the timed crossing for every Short Fuse site pair."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    print(page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      let stream=117;
      Math.random=()=>((stream=Math.imul(1664525,stream)+1013904223>>>0)/4294967296);
      op=1;muted=true;reset();mode('live');
      const seen=new Set();
      let tested=0;
      for(let k=0;k<160&&seen.size<siteChoices[1].length;k++){
        pending[1]=null;lastSites[1]='';brief(1);
        const key=layoutPlan.zones.join();
        if(seen.has(key))continue;
        seen.add(key);mode('ready');openGear(false);
        const signature=()=>[stream,seed,searchId,entryIndex].join(),prior=signature();
        let tries=0;
        while(!planApproaches()&&++tries<800){}
        check(briefingRoutes.pair,'planner timeout');
        const closed=[...layoutPlan.access.keys()];
        for(const i of [0,1]){
          const site=targets[i];
          atlas={scale:2,u:site.x/MW,v:site.y/MH};
          const view=mapView(mapBox(deploymentLayout()));
          canvas.onmousedown({button:0,clientX:view.x+view.z*site.x,clientY:view.y+view.z*site.y});
          check(plannedFirst.get(layoutPlan)===i,'pin');
          const paths=planApproaches(),link=briefingRoutes.pair[1-i].link;
          check(paths.length===9&&paths.every(r=>r.goal===site.id),'wrong direction');
          check(link&&dist(link.points[0],site)===0&&link.goal===targets[1-i].id,'link');
          for(const route of [...paths,link]){
            for(let j=1;j<route.points.length;j++){
              const a=route.points[j-1],b=route.points[j],steps=Math.ceil(dist(a,b)/10);
              for(let n=0;n<steps;n++){
                const x=a.x+(b.x-a.x)*n/steps,y=a.y+(b.y-a.y)*n/steps;
                check(!closed.some(d=>overlap(x,y,d,16)),'closed gate')
              }
            }
            tested++
          }
          check(signature()===prior,'planning changed mission state')
        }
        mode('brief');check(!briefingRoutes,'retained grid')
      }
      check(seen.size===13&&tested===260,'pair coverage '+[seen.size,tested,siteChoices[1].length,...seen]);
      return [seen.size,tested]
    }"""))
    browser.close()
