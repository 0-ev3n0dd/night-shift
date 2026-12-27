"""Compare local acoustic range, location privacy, alert refusal and campaign trust."""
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
      op=3;kit[6]=cuffKit;
      function stage(strong){
        reset();mode('live');time=17;
        const b=stats.branch,g=security.inspector;
        job.story={buyer:strong,witness:strong};
        Object.assign(p,{x:390,y:370,a:PI/2});
        Object.assign(g,{x:429,y:370,a:-PI/2,stun:2,task:'guard',until:100});
        startCuff(g);cuffStep(1);check(!fieldOptions().length,'stun');g.stun=0;
        const [near,border,high,combat,far]=enemies.filter(w=>w!==g&&w!==security.operator);
        function move(e,x,y,resolve){
          Object.assign(e,{x,y,morale:resolve,traits:{aggression:resolve,experience:resolve},alert:false,task:'guard',lastSeen:-5})
        }
        move(near,475,362,.1);move(border,525,362,.62);move(high,560,362,.96);
        move(combat,595,362,.18);combat.alert=true;move(far,2500,1200,.1);
        return {b,g,near,border,high,combat,far}
      }
      function start(g){
        const a=interactionList().find(a=>a.target.person===g);
        check(a,'missing appeal');useInteraction(a,true)
      }
      for(const strong of [false,true]){
        const {b,g,near,border,high,combat,far}=stage(strong);
        cutSecurity();start(g);tickOps(1);
        p.x-=100;updateUse(.1);check(!using&&!held&&!b.calls,'range cancellation');
        p.x+=100;start(g);tickOps(2);updateUse(.1);
        check(b.calls===1&&g.crisis.appealed&&!fieldOptions().length,'repeat');
        check(surrendered(near)&&surrendered(border)===strong,'trust');
        check(!surrendered(high)&&high.clues.sound&&dist(high.clues.sound.at,g)<1,'unconvinced');
        check(!surrendered(combat)&&!surrendered(far)&&!far.clues.sound,'range or combat');
        check(!b.used&&!b.pending&&commandResult(b).includes('LOCAL'),'radio spent');
        near.crisis.secured=true;Object.assign(p,pos(near));start(near);tickOps(2);updateUse(.1);
        check(b.calls===2&&!fieldOptions().length,'two appeals');
        capture(true);floorPlan()
      }
      const {b,g,near}=stage(true);
      recordHarm(g,'operator');check(!fieldOptions().length,'conduct');
      check(!b.calls&&!b.events.length,'restart leak');
      return 'Local compliance, refusal, isolation, cancellation, evidence, conduct'
    }"""))
    browser.close()
