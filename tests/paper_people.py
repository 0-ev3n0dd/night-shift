"""Verify testimony requires cooperation, custody, proof and a clean conduct record."""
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
      op=0;kit[6]=cuffKit;
      function start(){
        reset();mode('live');time=15;
        Object.assign(p,{x:918,y:461,a:0});readOrder();
        return stats.branch
      }
      function question(){
        const g=security.inspector;
        Object.assign(p,{x:390,y:370,a:PI/2});
        Object.assign(g,{x:429,y:370,a:-PI/2,stun:2,task:'guard',until:100});
        startCuff(g);cuffStep(1);
        check(!paperOptions().length,'stunned');
        g.stun=0;return g
      }
      function use(dt){time+=dt;keys.KeyF=true;tickOps(dt);keys.KeyF=false}
      let b=start(),g=question();
      check(paperOptions()[0].key==='interview','no question');
      use(1);g.crisis.secured=false;use(2);
      check(!held&&!b.statement,'lost custody');
      g.crisis.secured=true;use(3);
      check(!exitZone&&b.statement===g,'single record');
      Object.assign(p,pos(b.clearance.at));p.y+=46;
      use(1);g.hp=0;use(2);check(!exitZone,'dead source');
      b=start();g=question();b.snapshot=true;use(3);
      check(stats.receipt.proof==='SUPERVISOR'&&!p.shipment,'two sources');
      b=start();g=question();recordHarm(hostage,'operator');use(3);
      check(!b.statement,'ignored misconduct');
      b=start();const w=civilians.find(c=>c.zone===11);
      Object.assign(w,{x:1600,y:1730});Object.assign(p,{x:1600,y:1770,a:0});
      escortOrder(w,true);time+=1;
      w.task='restrained';check(!paperOptions().length,'coercion');
      w.task='following';w.panicUntil=time+2;check(!paperOptions().length,'panic');
      time+=3;const act=interactionList().find(a=>a.target.person===w);
      check(act&&act.hold==='COUNTERSIGN','worker');
      useInteraction(act,true);tickOps(1);w.x+=180;updateUse(.01);
      check(!using&&!held,'range');w.x-=180;
      useInteraction(act,true);tickOps(2.5);updateUse(.01);
      check(b.signer===w&&stats.receipt.proof==='FREIGHT'&&!hostage.safe,'worker proof');
      Object.assign(p,pos(exitZone));Object.assign(w,pos(exitZone));evacuateWorkers();
      check(!b.signer&&evacuated===1,'signer left without credit');
      Object.assign(p,pos(b.at));use(1.3);
      check(extracted&&stats.receipt.proof==='FREIGHT','safe signer invalidated proof');
      return 'Two source types, independent corroboration, interruption and refusal'
    }"""))
    browser.close()
