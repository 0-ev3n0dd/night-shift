"""Intercept through the actual relay clock, independent proof, signal faults and career transfer."""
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
      mode('operators');switchOperator(1);
      function stand(at){Object.assign(p,pos(at))}
      function step(dt,press=false){keys.KeyF=press;time+=dt;const end=tickOps(dt);keys.KeyF=false;return end}
      function arm(cipher){
        career.next=2;career.report={witness:true,cipher};brief(2);reset();mode('live');
        stand(security.desk);
        check(!fieldOptions().length,'no authority');
        takeBadge(security.operator);
        const a=interactionList().find(a=>a.target.key==='record');
        useInteraction(a,true);step(2.1,true);updateUse(.1);
        check(stats.branch.armed&&!linkTime,'arming');
        stand(targets[0]);step(1.2,true);step(5);
        return stats.branch
      }
      for(const cipher of [false,true]){
        const b=arm(cipher);
        stand(security.desk);step(10);check(!b.tape&&linkTime<6,'second clock');
        stand(targets[0]);step(5);check(b.tape&&!exitZone,'tape');
        stand(security.desk);step(1.3,true);
        const panel=circuits[7].panel;
        switchBreaker(panel);step(1.3,true);
        check(!held&&b.tape&&!exitZone,'reader offline');
        switchBreaker(panel);step(2.6,true);
        check(exitZone&&linkTime<11&&!job.fieldDone&&b.identity===cipher,'false live record');
        stand(exitZone);check(step(1.3,true),'exit');mode('won');
        check(career.report.buyer===cipher,'buyer');
        brief(3);reset();mode('live');check(job.story.buyer===cipher,'handoff')
      }
      for(const fault of ['radio','power','destroy']){
        const b=arm(true);
        if(fault==='radio')cutSecurity();
        if(fault==='power')switchBreaker(circuits[room(targets[0])].panel);
        if(fault==='destroy'){step(6);consoleDesk.ruined=true}
        step(1);check(!b.armed&&!b.tape&&!exitZone,'loss '+fault);
        step(26);check(exitZone&&!b.used,'local fallback')
      }
      return 'Two outcomes, desk outage, interrupted intercept and manual fallback'
    }"""))
    browser.close()
