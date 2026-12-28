"""Follow a single evidence case through both rigs and interrupted pickup."""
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
      op=0;muted=true;reset();mode('live');
      const m=manifest,site=m.site,g=enemies[0];
      Object.assign(p,pos(site));
      const draw=sealedCase;
      let copies;
      sealedCase=(bill,...args)=>{
        if(bill!==m.bill)check(stats.branch.inquiry.falseBay&&bill.serial!==m.bill.serial,'different case');
        else copies++;
        draw(bill,...args)
      };
      const count=()=>{
        copies=0;drawDevices();operator(p,weaponOrigin());operator(g);
        check(copies===1,'copies '+copies+' at '+held)
      };
      m.guard=g;g.action={manifest:true,age:.4};count();
      g.action=null;m.moved=m.carrying=true;count();
      m.guard=null;m.carrying=false;m.fix=pos(site);count();
      check(nearTask()===site,'out of reach');
      for(const t of [.1,.26,.44,.64,.81,.85,.99]){
        keys.KeyF=true;
        tickOps(1.1*t);count();
        keys.KeyF=false;
        tickOps(.01);
        check(!site.done&&!p.shipment&&!held,'cancel');count()
      }
      keys.KeyF=true;tickOps(1.11);manifestStep();
      check(p.shipment===m.bill&&site.done&&!exitZone&&manifest===m,'pickup');count();
      reset('hub');check(!p.shipment&&!manifest,'hub leak');
      return m.bill.seal
    }"""))
    browser.close()
