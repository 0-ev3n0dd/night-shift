"""A physical Dispatch order and an escorted witness can replace the case only at X."""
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
      mode('operators');switchOperator(1);brief(0);reset();mode('live');capture(true);
      function escort(){
        Object.assign(p,{x:1600,y:1770,a:0});
        Object.assign(hostage,{x:1600,y:1730,a:PI});
        startRelease(hostage);cuffStep(1.2);time+=2;
        check(hostage.escort.moving,'release')
      }
      function order(){
        Object.assign(p,{x:918,y:461,a:0});readOrder()
      }
      function use(dt){
        keys.KeyF=true;time+=dt;const end=tickOps(dt);keys.KeyF=false;return end
      }
      function go(){Object.assign(p,pos(stats.branch.at));Object.assign(hostage,pos(p))}
      escort();go();manifest.copy=manifest.sheet;
      check(!branchTask(),'screen grab accepted');
      time=8;order();check(stats.branch.paper,'paper after snapshot');
      manifest.copy=null;manifest.fix=pos(targets[0]);go();drawDevices();
      hostage.escort.moving=false;check(!branchTask(),'waiting');
      hostage.escort.moving=true;hostage.x+=145;
      check(!use(2.1)&&!extracted,'too far');
      go();use(1.2);check(held>.55,'started');
      hostage.x+=145;use(.9);check(!held&&!exitZone,'left during signing');
      go();check(use(2.01)&&hostage.safe&&extracted,'no witness extraction');
      check(!targets[0].done&&!p.shipment&&!stats.receipt.recovered,'counterfeit case');
      mode('won');uiDraw(0);openRouteReview();
      check(career.report.card&&career.report.witness&&career.next===1,'chapter');
      check(routeReview.events.some(e=>e.title==='Vale signed'),'missing signature');
      for(const loss of ['witness','records']){
        reset();mode('live');
        check(!stats.branch.paper&&!stats.branch.used,'stale order');
        if(loss==='records')transferDesk.ruined=true;
        order();check(!!stats.branch.paper===(loss==='witness'),'paper');
        if(loss==='witness')hostage.hp=0;
        go();check(!branchTask(),'invalid route');
        Object.assign(p,pos(targets[0]));use(1.2);
        if(!exitZone){
          Object.assign(p,pos(stats.branch.inquiry.stub));use(2)
        }
        check(exitZone&&p.shipment&&stats.receipt.match,'lost fallback');
        Object.assign(p,pos(exitZone));check(use(1.3)&&!stats.receipt.witness,'case exit')
      }
      return 'witness, blocked filing, loss and original fallback'
    }"""))
    browser.close()
