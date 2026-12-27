"""Render both units throughout the interaction, including after extraction opens."""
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
      const original=drawCharge,seen=new Set(),rng=stream;
      drawCharge=t=>{seen.add(t);original(t)};
      let frames=0;
      for(const t of targets){
        channel=t;fuse=t===targets[1]?29:0;
        for(const a of [0,Math.PI/2,Math.PI,-Math.PI/2]){
          Object.assign(p,{x:t.x-70*sin(a),y:t.y+70*cos(a),a});
          for(const duck of [0,1])for(const fraction of [0,.1,.33,.52,.85,.99]){
            held=fraction;p.duck=duck;seen.clear();
            drawDevices();operator(p,weaponOrigin());frames++;
            check(seen.has(t),'missing unit '+t.id)
          }
        }
        held=0;t.done=true
      }
      fuse=0;exitZone={x:p.x,y:p.y};
      for(const t of targets){
        Object.assign(p,{x:t.x,y:t.y});seen.clear();drawDevices();
        check(seen.has(t),'safe unit disappeared')
      }
      check(stream===rng,'renderer consumed randomness');
      return {frames}
    }"""))
    browser.close()
