"""Two-stage holds at three tick rates, with both orders and tool speeds."""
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
      let runs=0;
      for(const hz of [30,60,120])for(const tools of [false,true])for(const first of [0,1]){
        reset();mode('live');
        Object.assign(job,{id:tools?'tools':'isolate',done:true});
        const step=1/hz,half=Math.round(hz*(tools?.65:1.3));
        function work(t,frames,key=true){
          Object.assign(p,pos(t));keys.KeyF=key;
          for(let i=0;i<frames;i++){time+=step;tickOps(step)}
        }
        const a=targets[first],b=targets[1-first];
        check(!a.synced&&!b.synced&&!held&&!fuse,'fresh run');
        work(a,half-1);work(a,1,false);
        check(!held&&!a.synced,'early release');
        work(a,half);work(a,1,false);
        check(a.synced&&!held&&handoffPrompt(a)==='RESUME '+a.id,'checkpoint');
        work(b,2);check(!b.synced&&held<.1,'wrong unit inherited progress');
        work(a,half-2);fire=true;work(a,1);fire=false;
        check(a.synced&&!held&&!a.done,'fire interrupted');
        work(a,half);check(a.done&&fuse===90&&!b.done,'first disarm');
        const start=time;
        work(b,half);mode('paused');check(held===0&&b.synced,'paused');
        mode('live');work(b,half-2);
        Object.assign(p,pos(a));tickOps(step);time+=step;
        check(!held&&!exitZone&&b.synced,'walk away');
        work(b,half-1);
        check(!b.done&&Math.abs(fuse+time-start-90)<1e-6,'clock stalled or early completion');
        work(b,1);check(b.done&&exitZone&&!fuse,'second disarm');runs++
      }
      return {runs}
    }"""))
    # Directly exercise the keyboard listener and key-up cancellation. The
    # browser clock is frozen, so advance the existing task in controlled ticks.
    for first in (0, 1):
        page.evaluate("""first=>{
          reset();mode('live');Object.assign(p,pos(targets[first]))
        }""", first)
        page.keyboard.down('f')
        page.evaluate('tickOps(1.35)')
        page.keyboard.up('f')
        page.evaluate('tickOps(.03)')
        assert page.evaluate("!held&&!keys.KeyF&&channel.synced&&!channel.done&&!fuse")
        page.keyboard.down('f')
        page.evaluate('tickOps(1.31)')
        page.keyboard.up('f')
        assert page.evaluate("!held&&channel.done&&fuse===90")
    print('Both keyboard releases and resumes passed')
    browser.close()
