"""Both orders, synced reader assignment, panic, outages and deadline priority."""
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
      function hold(t,dt){
        Object.assign(p,pos(t));time+=dt;keys.KeyF=true;const end=tickOps(dt);keys.KeyF=false;
        return end
      }
      function setup(i=0){
        pending[1]=null;reset();mode('live');time=8;
        const b=stats.branch,w=b.tech,u=targets[i],other=targets[1-i];
        check(w?.hp&&room(w)===13&&civilians.includes(w),'missing specialist');
        Object.assign(w,pos(u));Object.assign(p,pos(u));w.y+=25;
        escortOrder(w,true);time+=.25;
        check(!fieldOptions().length,'unprepared reader');
        hold(u,1.34);tickOps(.01);check(u.synced&&!u.done,'sync');
        const pick=()=>interactionList(true).find(a=>a.target.at===u);
        check(pick()&&interactionList(true).some(a=>a.target===u),'no assignment choice');
        useInteraction(pick(),true);tickOps(.85);
        w.x+=200;updateUse(.01);check(!held&&!b.assigned,'assignment range');w.x-=200;
        useInteraction(pick(),true);tickOps(1.51);updateUse(.01);
        check(b.assigned===u&&!w.escort.moving&&!fuse,'not stationed');
        hold(other,2.61);
        check(fuse===90&&other.done&&!u.done,'countdown');
        return {u,b,w,other}
      }
      for(const i of [0,1]){
        const {u,b,w,other}=setup(i);
        time+=2;tickOps(2);check(b.work===2&&!exitZone,'progress');
        const feed=circuits[room(u)].panel;
        switchBreaker(feed);tickOps(1);check(!b.work&&fuse===87,'power loss');
        switchBreaker(feed);tickOps(2);lockdown={};tickOps(.1);check(!b.work,'lockdown');
        lockdown=null;tickOps(3.9);check(!exitZone,'early completion');
        tickOps(.11);check(exitZone&&b.used.includes('TECHNICIAN')&&stats.pair.safe.join()===[other.id,u.id].join(),'wrong order');
        check(!extracted&&hold(exitZone,1.3)&&extracted,'exit')
      }
      for(const reason of ['panic','recall','death','console']){
        const {u,b,w}=setup();
        if(reason==='panic')alarmWorker(w,p,'pass');
        if(reason==='recall')escortOrder(w,true);
        if(reason==='death')w.hp=0;
        if(reason==='console')cutSecurity();
        time+=6;tickOps(6);
        check(!u.done&&fuse===84&&!exitZone,reason);
        hold(u,1.31);check(exitZone&&!b.used,'local fallback')
      }
      const {u,b}=setup();fuse=4;time+=4;tickOps(4);
      check(state==='lost'&&!u.done&&!exitZone&&!b.used,'timeout race');
      return 'Both orders, duration, outage, panic, recall, local recovery, timeout'
    }"""))
    browser.close()
