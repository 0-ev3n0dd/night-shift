"""Forwarding, stolen cards, temporary power loss, broken desks and lost buyer trace."""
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
      const setup=()=>{
        mode('operators');switchOperator(1);career.next=2;career.report={cipher:true,witness:true};
        brief(2);reset();mode('live');capture(true);
        Object.assign(p,pos(targets[0]));keys.KeyF=true;time=1.2;tickOps(1.2);keys.KeyF=false
      };
      const desk={x:918,y:461,a:0};
      const step=dt=>{time+=dt;return tickOps(dt)},calls=[];
      signal=(at,kind)=>calls.push({at,kind});
      for(const damaged of [false,true]){
        setup();Object.assign(job,{id:'mirror',done:false});
        step(4.8);Object.assign(p,desk);check(!branchTask(),'early');
        Object.assign(p,pos(targets[0]));step(.3);
        Object.assign(p,desk);check(!branchTask(),'no card');
        const card=enemies.find(e=>e.badge==='Terminal');takeBadge(card);
        check(branchTask()===stats.branch,'card denied');
        keys.KeyF=true;step(1.3);check(held>.5,'hold');
        const panel=circuits[1].panel;switchBreaker(panel);step(1.2);
        check(!held&&!stats.branch.forward,'lost power');switchBreaker(panel);
        step(2.41);keys.KeyF=false;
        check(stats.branch.forward&&job.missed&&!job.fieldDone,'trace');
        Object.assign(p,pos(stats.branch.home));
        check(!exitZone&&!nearTask()&&missionMarkers()[0].id==='X','early exit');
        step(5.1);check(calls.at(-1).at===clipboard,'alarm source');
        const saved=linkTime;
        switchBreaker(panel);step(6);check(linkTime===saved&&missionMarkers()[0]===targets[0],'offline');
        if(damaged)transferDesk.ruined=true;
        switchBreaker(panel);step(5.1);
        if(damaged){
          check(linkTime===saved&&!exitZone,'destroyed');
          Object.assign(p,pos(targets[0]))
        }else check(linkTime>saved,'recovered');
        step(20);check(exitZone&&linkTime===relaySeconds(),'completion');
        Object.assign(p,pos(exitZone));keys.KeyF=true;check(step(1.3),'extract');
        mode('won');uiDraw(0);
        check(career.next===3&&!career.report.buyer,'lead');
        openRouteReview();check(routeReview.events.some(e=>e.title==='Forwarding'),'event')
      }
      setup();step(26);check(job.fieldDone&&exitZone&&!stats.branch.used,'local trace');
      return 'remote, power interruption, manual recovery and buyer'
    }"""))
    browser.close()
