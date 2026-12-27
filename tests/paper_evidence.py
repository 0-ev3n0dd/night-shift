"""Proof, stale leads, control cancellation, power changes and physical recovery."""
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
      op=0;
      const start=()=>{reset();mode('live');return stats.branch};
      const stand=s=>Object.assign(p,{...s.at,y:s.at.y+46,a:0});
      function use(dt){
        time+=dt;keys.KeyF=true;const result=tickOps(dt);keys.KeyF=false;return result
      }
      function order(){Object.assign(p,{x:918,y:461,a:0});readOrder()}
      function end(kind){
        check(exitZone&&!extracted&&stats.receipt.proof===kind,kind+' proof');
        check(!targets[0].done&&!p.shipment&&!tagAlarm,'false custody');
        manifestStep(.1);floorPlan();drawDevices();
        Object.assign(p,pos(exitZone));check(use(1.3)&&extracted,'cannot leave')
      }
      let b=start();
      for(const s of b.stations.values()){
        stand(s);
        check(!interactionList().some(a=>a.id==='tipBench'||a.id==='rollBench'),'wired station left behind');
        check(!solid.some(o=>touches(p.x,p.y,o,14)),rooms[s.zone][4]+' blocked')
      }
      stand(b.admin);p.badges.add('Terminal');manifest.fix=pos(p);use(4);
      check(!exitZone,'tag used as evidence');
      order();check(b.paper,'paper missing');stand(b.admin);
      const action=interactionList().find(a=>a.target.key==='ledger');
      check(action,'missing export');useInteraction(action,true);tickOps(1);check(held>0,'hold');
      switchBreaker(circuits[0].panel);updateUse(.1);tickOps(3);
      check(!using&&!held&&!exitZone,'power lost');
      switchBreaker(circuits[0].panel);use(3.3);check(b.audit,'export trace');end('LEDGER');
      b=start();check(!b.paper&&!b.snapshot&&!b.audit,'state leaked');
      Object.assign(p,pos(security.desk));keys.KeyV=true;syncTransferOrder(manifest);keys.KeyV=false;
      check(b.snapshot&&!b.paper,'snapshot not slip');
      cutSecurity();p.badges.add('Security');stand(b.admin);use(3.3);check(!b.audit,'radio down');end('LEDGER');
      b=start();stand(b.archive);use(4);check(!b.drive,'powered drive');
      const feed=circuits[b.archive.zone].panel;
      switchBreaker(feed);use(1.6);switchBreaker(feed);use(1);check(!b.drive&&!held,'maintenance');
      switchBreaker(feed);use(2.5);check(b.drive&&!exitZone,'missing drive');
      switchBreaker(feed);stand(b.customs);use(3);end('BACKUP');
      b=start();const m=manifest,g=security.inspector;
      Object.assign(p,{x:500,y:550,a:0});m.guard=g;m.carrying=true;focus=true;
      Object.assign(g,{x:500,y:340,alert:false});watchTransfer(m,true,2);
      check(!b.trail,'stationary');watchTransfer(m,false,.1);
      watchTransfer(m,true,.9);g.y+=70;watchTransfer(m,true,1);
      check(b.trail,'observation');stand(b.clearance);use(2);end('SURVEILLANCE');
      b=start();order();p.badges.add('Security');stand(b.admin);use(2);
      b.admin.desk.ruined=true;use(2);check(!held&&!exitZone,'desk destroyed');
      Object.assign(p,pos(targets[0]));use(1.2);check(p.shipment&&exitZone,'lost case fallback');
      return 'Three proofs, alarms, retry, interruption and fallback'
    }"""))
    browser.close()
