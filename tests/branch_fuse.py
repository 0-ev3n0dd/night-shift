"""Stage both orders, interrupt the remote hold and check local fallback."""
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
      const calls=[],seen=new Set();
      signal=(at,kind)=>calls.push(kind);
      function work(t,dt,key=true){
        Object.assign(p,pos(t));keys.KeyF=key;time+=dt;return tickOps(dt)
      }
      for(let roll=0;roll<150&&seen.size<13;roll++){
        pending[1]=null;lastSites[1]='';brief(1);
        const id=layoutPlan.zones.join();if(seen.has(id))continue;
        seen.add(id);
        for(const first of [0,1]){
          pending[1]=layoutPlan;reset();mode('live');capture(true);
          const a=targets[first],b=targets[1-first],desk=security.desk;
          work(b,1.36);work(b,.04,false);check(b.synced&&!b.done,'staged');
          const panel=circuits[room(a)].panel;
          switchBreaker(panel);calls.length=0;work(a,2.61);
          check(!calls.includes('decoy')&&stats.branch.silent===a.id&&fuse===90,'dark');
          switchBreaker(panel);
          work(desk,.01,false);check(atConsole()&&!branchTask(),'unauthorized');
          if(first)takeBadge(security.operator);
          else Object.assign(job,{id:'tools',done:true});
          check(branchTask()===stats.branch,'access '+id);
          const actions=interactionList(true),choice=actions.find(s=>s.target===stats.branch);
          check(choice&&actions.some(s=>s.id==='feeds'),'wheel');
          useInteraction(choice,true);time+=1;tickOps(1);
          check(held===.5,'partial');
          const live=circuits[room(b)].panel;
          switchBreaker(live);time+=.05;tickOps(.05);updateUse(.05);
          check(!held&&!using&&!b.done&&fuse<89,'lost power');
          switchBreaker(live);
          work(desk,2);
          check(exitZone&&b.done&&!fuse&&stats.pair.safe.join('')===a.id+b.id,'remote');
          check(work(exitZone,1.26),'extract');mode('won');openRouteReview();
          check(routeReview.events.some(e=>e.title==='Remote '+b.id),'review')
        }
      }
      check(seen.size===13,'coverage');
      reset();mode('live');check(!stats.branch.used&&!stats.branch.silent,'reset');
      work(targets[0],1.4);work(targets[1],2.61);takeBadge(security.operator);
      cutSecurity();work(security.desk,3);check(!exitZone,'offline');
      work(targets[0],1.31);check(exitZone&&!stats.branch.used,'local');
      return seen.size*2+' remote crossings and offline fallback'
    }"""))
    browser.close()
