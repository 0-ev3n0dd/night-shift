"""Freight, real pickup, door lockdown, live loss and alternative evidence paths."""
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
      function start(){
        pending[0]=null;reset();mode('live');time=8;
        Object.assign(p,{x:918,y:461,a:0});readOrder();
        return stats.branch
      }
      function stand(s){Object.assign(p,{...s.at,y:s.at.y+46,a:0})}
      function take(key,dt){
        const a=interactionList().find(a=>a.target.key===key);
        check(a,'missing '+key);
        useInteraction(a,true);time+=dt;tickOps(dt);stopUse()
      }
      function use(dt){keys.KeyF=true;time+=dt;const out=tickOps(dt);keys.KeyF=false;return out}
      let b=start(),m=manifest;
      stand(b.customs);check(!paperOptions().length,'no card');p.badges.add('Freight');
      const sheet=JSON.stringify(m.sheet),stops=JSON.stringify(m.stops);
      take('divert',2.4);
      check(m.redirect&&m.copy.destination===rooms[room(m.redirect)][4],'no reroute');
      check(JSON.stringify(m.sheet)===sheet&&JSON.stringify(m.stops)===stops&&!m.fix,'stale paper');
      const panel=circuits[room(m.redirect)].panel;panel.off=true;
      check(transferLeg(m,m.origin)?.at!==m.redirect,'unpowered destination');
      panel.off=false;check(transferLeg(m,m.origin).at===m.redirect,'route not honored');
      const g=enemies.find(e=>e.round&&e!==security.inspector&&e.round.breakAt>time+60);
      Object.assign(p,{x:100,y:2420});Object.assign(g,pos(m.site),{a:0});
      g.roll.confirmed=time;time=m.next;manifestStep();
      check(m.guard===g,'no courier');
      for(let i=0;i<80&&!m.carrying;i++){time+=1/60;guardThink(g,1/60);manifestStep(1/60)}
      check(m.carrying&&m.to===m.redirect&&g.path.length,'no handoff');
      Object.assign(p,pos(security.desk));takeBadge(security.operator);
      const old=pos(g);
      take('lock',2.2);
      check(lockdown&&!m.carrying&&!m.guard&&dist(m.site,old)<60&&m.forced,'no drop');
      time+=3.1;lockdownTick();check(lockdown?.active,'locks');
      switchBreaker(circuits[7].panel);lockdownTick();check(!lockdown,'dead network');
      Object.assign(p,pos(m.site));use(1.2);
      check(p.shipment&&b.used.includes('LOCKDOWN'),'seizure');
      b=start();stand(b.admin);detected=true;p.badges.add('Terminal');
      take('ledger',3.3);check(!exitZone&&b.partial&&b.audit,'quarantine');
      stand(b.customs);take('backup',3);check(exitZone&&stats.receipt.proof==='AUDIT','customs verification');
      b=start();stand(b.admin);detected=true;p.badges.add('Terminal');
      take('ledger',3.3);cutSecurity();take('ledger',3.3);
      check(exitZone&&stats.receipt.proof==='LEDGER'&&b.audit,'quiet recovery');
      b=start();const w=civilians.find(c=>c.zone===11);
      Object.assign(w,{x:1600,y:1730});Object.assign(p,{x:1600,y:1770,a:0});
      escortOrder(w,true);time+=1;take('sign',2.5);
      Object.assign(p,pos(exitZone));use(1);
      w.hp=0;check(!use(.4)&&!exitZone&&!extracted&&!b.used&&!held,'dead signer');
      Object.assign(p,pos(targets[0]));use(1.2);check(p.shipment,'case gone');
      return 'Live pickup, lock failure, quarantine, fallback and witness loss'
    }"""))
    browser.close()
