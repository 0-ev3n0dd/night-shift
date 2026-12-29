"""Isolate delivery after a Security alert. Only the courier and doors advance."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    print(page.evaluate("""()=>{
      let stream=921;
      Math.random=()=>((stream=Math.imul(1664525,stream)+1013904223>>>0)/4294967296);
      op=0;muted=true;
      const rows=[];
      for(let n=0;n<5;n++){
        pending[0]=null;brief(0);reset();mode('live');time=1;
        const m=manifest;
        Object.assign(p,{x:918,y:461});readOrder();
        const old=m.copy;
        requestLockdown({kind:'sight',at:pos(p)});
        if(!m.shelter||m.moved||dist(m.site,m.origin))throw Error('instant relocation');
        time+=29;lockdownTick();
        const g=enemies.find(g=>g.round&&g!==security.inspector&&g.round.breakAt>time+60);
        Object.assign(g,pos(m.origin),{a:0});g.roll.confirmed=time;m.next=time;
        Object.assign(p,{x:80,y:2420});manifestStep();
        if(m.guard!==g)throw Error('no guard');
        for(let j=0;j<5400&&m.guard;j++){
          time+=1/30;animateDoors(1/30);guardThink(g,1/30);manifestStep(1/30)
        }
        if(!m.delivered||!m.protected||m.guard||dist(m.site,m.shelter)||m.copy!==old||m.fix)
          throw Error('delivery, slip or visibility at '+m.bill.from);
        Object.assign(p,pos(m.origin));manifestStep();
        if(!m.fix||dist(m.fix,m.shelter))throw Error('no fix from original slip');
        rows.push(m.bill.from+' → '+rooms[room(m.shelter)][4])
      }
      return rows
    }"""))
    browser.close()
