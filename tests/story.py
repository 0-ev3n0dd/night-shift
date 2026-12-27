"""Check both branches of the four linked chapters with actual objective holds."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    errors = []
    page.on('pageerror', lambda err: errors.append(err.stack))
    page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      op=0;reset();mode('live');check(!job.story,'unrestricted campaign');
      mode('operators');switchOperator(1);
      const send=signal;
      let alarms=0;
      signal=(at,kind)=>{if(kind==='relay')alarms++};
      function go(i){
       brief(i);frame(last+10);
       const fixed=job.zone;
       reset();mode('live');muted=true;
       check(fixed===job.zone&&job.story,'accepted briefing');
      }
      function use(t,seconds){
       Object.assign(p,pos(t));keys.KeyF=true;tickOps(seconds);keys.KeyF=false
      }
      for(const ending of [3,2,1]){
       const lead=ending===3;
       go(0);hostage.safe=lead;mode('won');
       check(career.report.witness===lead&&stats.invoice.line,'witness');
       brief(3);check(!job.story,'independent operation');
       go(1);check(job.field==='second','log objective');
       use(targets[Number(lead)],2.61);use(targets[Number(!lead)],2.61);
       check(exitZone&&job.fieldDone===lead,'charge order');
       mode('won');check(career.report.cipher===lead,'cipher record');
       go(2);alarms=0;
       if(!lead){
        check(job.id==='key'&&job.zone!==layoutPlan.zones[0],'recovery route');
        use(job,1.41);check(earned('key')&&relaySeconds()===17,'backup');
       }
       use(targets[0],1.11);check(linkTime>0&&alarms===Number(!lead),'relay initial alert');
       if(!lead){p.x+=255;tickOps(.1);Object.assign(p,pos(targets[0]))}
       for(let i=0;i<26;i++)tickOps(1);
       check(exitZone&&job.fieldDone===lead,'interrupted line');
       mode('won');check(career.report.buyer===lead,'voice match');
       go(3);const buyer=security.inspector;
       check(job.field==='buyer'&&!!buyer.postKnown===lead,'identified supervisor');
       for(const e of enemies){e.hp=0;e.fall=1}
       if(ending>1)Object.assign(buyer,{hp:1,task:'surrender',crisis:{yielded:-2}});
       check(tickOps(.01),'clearance');mode('won');frame(last+10);
       check(career.ending===ending&&!career.report&&career.next===0,'ending '+ending)
      }
      signal=send;
    }""")
    page.reload()
    assert page.evaluate('career.ending===1&&career.cycles===3')
    assert not errors, errors
    browser.close()
