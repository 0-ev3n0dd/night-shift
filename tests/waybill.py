"""Verify the briefing against accepted plans without disclosing the moving target."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    print(page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      const stamps=new Set(),shifts=new Set();
      let stream=126;
      Math.random=()=>((stream=Math.imul(1664525,stream)+1013904223>>>0)/4294967296);
      for(let i=0;i<36;i++){
        if(i===12||i===24){mode('operators');switchOperator(i/12)}
        pending[0]=null;
        const offer=i%2?generateDispatch(i*3+(3-activeOperator)%3):null;
        brief(0,offer);
        const plan=layoutPlan,ticket=waybill(plan);
        const random=[stream,seed].join(),old=label,lines=[];
        label=(s,...args)=>{lines.push(String(s));old(s,...args)};
        uiDraw(123);label=old;
        check(buttons.length===3&&[stream,seed].join()===random,'briefing side effects');
        check([ticket.seal,'DISPATCH / SECURITY',ticket.exit].every(s=>lines.includes(s)),'bill');
        check(lines.some(s=>s.includes(ticket.earliest)&&s.includes(ticket.shift)),'timing');
        check(lines.some(s=>s.includes(ticket.witness)),'holding');
        check(!lines.includes(siteNames(plan)),'hidden origin printed');
        stamps.add(ticket.seal);shifts.add(ticket.shift);
        entryIndex=i%9;
        reset();mode('live');
        check(layoutPlan===plan&&manifest.bill.seal===ticket.seal&&
          manifest.next>=schedules[plan.shift].dispatch,'changed on entry');
        check(!manifest.fix&&!manifest.copy,'premature intel');
        mode('home')
      }
      check(stamps.size>=28&&shifts.size===4,'variation');
      return [stamps.size,shifts.size]
    }"""))
    browser.close()
