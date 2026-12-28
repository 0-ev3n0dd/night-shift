"""A direct rescue, debrief, route scrub and Short Fuse handoff across a single settlement."""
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
      mode('operators');switchOperator(1);brief(0);reset();mode('live');capture(true);
      const sheet=manifest.bill;
      const lines=[],draw=label;
      label=(s,...args)=>{lines.push(String(s));draw(s,...args)};
      Object.assign(p,{x:1600,y:1770,a:0});
      Object.assign(hostage,{x:1600,y:1730,a:PI});
      time=9;startRelease(hostage);cuffStep(1.2);capture(true);
      time=27;Object.assign(p,pos(targets[0]));keys.KeyF=true;tickOps(1.12);manifestStep();
      capture(true);
      check(!exitZone&&p.shipment,'unverified case');
      time=39;Object.assign(p,pos(stats.branch.inquiry.stub));tickOps(2);capture(true);
      check(exitZone&&stats.receipt.match==='Carbon copy','verification');
      time=59;Object.assign(p,pos(exitZone));Object.assign(hostage,pos(exitZone));
      check(tickOps(1.32)&&extracted&&hostage.safe,'exfil');
      mode('won');uiDraw(0);
      check(lines.includes(sheet.seal)&&lines.includes('RECEIVED')&&
        lines.some(s=>s.includes('DIRECT RECOVERY')),'receipt');
      check(stats.invoice.extra>=120,'missing award');
      const net=balance(),runs=career.runs;
      buttons[1].fn(1);replayKey('Tab');
      const events=routeReview.events.map(e=>e.title);
      check(events.filter(s=>['Insertion','Vale freed','Case recovered','Vale safe','Extracted'].includes(s)).join()===
        'Insertion,Vale freed,Case recovered,Vale safe,Extracted','witness log');
      check(events.includes('Unmatched cargo')&&events.includes('Cargo verified · Carbon copy'),'proof log');
      seekRoute(27);replayFrame(0);replayKey('Escape');uiDraw(0);
      check(balance()===net&&career.runs===runs,'double credit');
      buttons[0].fn(1);check(op===1&&job.story.witness,'campaign handoff');
      reset();check(!stats.receipt&&!p.shipment,'leak');
      label=draw;
      return [net,runs]
    }"""))
    browser.close()
