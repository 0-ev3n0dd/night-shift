"""Exercise a rebound interact key, the wheel, retries and fresh missions."""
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
      const desk=()=>Object.assign(p,pos(security.desk));
      const press=i=>{uiDraw(0);buttons[i].fn(1)};
      lockView=beginAudio=()=>{};
      bindings=defaultBindings();bindings.KeyF='KeyK';
      function key(down){
        window.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code:'KeyK'}))
      }
      function reach(t,seconds){
        Object.assign(p,pos(t));keys.KeyF=true;time+=seconds;tickOps(seconds);keys.KeyF=false
      }
      reach(targets[0],1.4);reach(targets[1],2.62);
      takeBadge(security.operator);desk();
      key(true);updateUse(.5);check(wheel&&choice.target===stats.branch,'missing option');
      drawWheel();key(false);tickOps(.6);check(held>0,'no progress');
      key(true);key(false);tickOps(.1);
      check(!using&&!held&&!exitZone,'cancel');
      key(true);key(false);tickOps(2);updateUse(.05);
      check(exitZone&&!security.offline&&!using,'repeat choice');
      for(const i of [0,1,2,3]){
        brief(i);entryIndex=4;reset();mode('live');
        const same=layoutPlan,old=stats.branch;
        old.used='test';old.events.push({title:'test'});time=6;
        mode('lost');press(0);
        check(state==='live'&&layoutPlan===same&&entryIndex===4,'retry '+i);
        check(stats.branch!==old&&!stats.branch.used&&!stats.branch.events.length,'stale '+i);
        mode('paused');press(1);check(layoutPlan===same&&state==='brief','replan '+i);
        back();brief(i);check(layoutPlan!==same,'fresh '+i)
      }
      reset('hub');check(!stats.branch&&!branchTask(),'hub');
      reset('range');check(!stats.branch&&!branchTask(),'range');
      return 'wheel, cancel, repeat, mission table, hub and range'
    }"""))
    browser.close()
