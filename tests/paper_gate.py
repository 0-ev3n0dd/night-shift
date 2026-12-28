"""Test freight pad loss mid-hold, fallback, rescue and saved leads through Short Fuse."""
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
      function start(){
        brief(0);reset();mode('live');time=5;
        return stats.branch
      }
      function use(sec){keys.KeyF=true;time+=sec;const out=tickOps(sec);keys.KeyF=false;return out}
      function book(){
        const b=start();
        p.badges.add('Freight');
        Object.assign(p,pos(b.clearance.at));p.y+=46;
        check(nearTask().key==='pass','no booking');use(2);
        check(b.pass&&!freightExit(),'premature');
        Object.assign(p,pos(targets[0]));use(1.12);manifestStep(.1);
        check(p.shipment&&!exitZone&&!freightExit(),'booking authenticated blind pickup');
        Object.assign(p,pos(b.inquiry.stub));use(2);
        check(exitZone&&freightExit()===b.gate&&missionMarkers().length===2&&b.gate.index!==layoutPlan.exit,'pads');
        Object.assign(p,pos(b.gate));floorPlan();drawDevices();return b
      }
      let b=book(),assigned=exitZone;
      use(1.7);check(held>.5,'short hold');
      const feed=circuits[b.gate.zone].panel;
      switchBreaker(feed);check(!use(2)&&!held&&exitZone===assigned&&!freightExit(),'power loss');
      switchBreaker(feed);check(freightExit(),'restoration');
      lockdown={until:time+1};check(!use(.5)&&!held,'lockdown');lockdown=null;
      time=b.departure-2;use(1.7);check(!use(.4)&&!held&&!freightExit()&&b.closed,'missed departure');
      Object.assign(p,pos(assigned));check(use(1.4)&&!stats.receipt.out,'X fallback');
      b=book();
      Object.assign(hostage,pos(p));escortOrder(hostage,true);time+=1;
      check(handoffPrompt(b.gate)==='EXTRACT WITH VALE','gate warning');
      check(use(3.1)&&hostage.safe&&extracted&&exitZone===b.gate,'rescue at gate');
      check(stats.receipt.out===entryNames[b.gate.index].toUpperCase()&&layoutPlan.exit!==b.gate.index,'receipt');
      b=start();
      fileProof('BACKUP','Backup',p);
      mode('lost');check(career.next===0&&!career.report,'failed run');
      b=start();check(!b.departure&&!b.pass,'retry');
      fileProof('BACKUP','Backup',p);Object.assign(p,pos(exitZone));check(use(1.4),'exit');
      mode('won');uiDraw(0);
      check(career.report.marked&&!career.report.early&&!career.report.card&&career.next===1,'bad lead');
      const saved=serviceRecord(JSON.parse(JSON.stringify(career)));
      check(saved.report.marked&&!saved.report.card,'storage');
      brief(1);reset();mode('live');
      check(enemies.some(e=>e.postKnown)&&!p.badges.has('Security'),'post intel');
      mode('operators');switchOperator(2);
      b=start();Object.assign(p,{x:918,y:461,a:0});readOrder();
      p.badges.add('Terminal');Object.assign(p,pos(b.admin.at));p.y+=46;
      use(3.3);check(b.audit&&!detected,'quiet trace');
      Object.assign(p,pos(exitZone));check(use(1.4),'digital handoff');
      mode('won');check(career.report.early&&!career.report.card,'patrol trace');
      return 'Timed exit, outage, lockdown, fallback, rescue, storage and patrols'
    }"""))
    browser.close()
