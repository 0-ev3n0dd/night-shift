"""The two planning panels must agree with the accepted shift and never spend live RNG."""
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
      const sites=new Set(),jobs=new Set();
      for(let i=0;i<48;i++){
        if(i%16===0){mode('operators');switchOperator(i/16)}
        pending[1]=null;
        const offer=i%2?generateDispatch(3*i+(4-activeOperator)%3):null;
        brief(1,offer);
        const plan=layoutPlan,old=label,lines=[],before=[stream,seed];
        label=(s,...a)=>{lines.push(String(s));old(s,...a)};
        uiDraw(0);label=old;
        check([stream,seed].join()===before.join()&&buttons.length===3,'side effect');
        check(plan.zones.every(z=>lines.includes(rooms[z][4])),'site');
        check(lines.includes(job.condition)&&lines.some(s=>s.includes(job.effect)),'terms');
        check(!offer||lines.includes(dispatchTerms(offer)),'client');
        jobs.add(job.id);sites.add(plan.zones.join());
        const id=job.id;
        reset();mode('live');
        check(layoutPlan===plan&&job.id===id&&targets.every((t,i)=>room(t)===plan.zones[i]),'entry');
        mode('home')
      }
      check(sites.size>=10&&jobs.size===3,'coverage');
      return [sites.size,jobs.size]
    }"""))
    browser.close()
