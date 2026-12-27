"""Check foley buffers, single-fire progress cues and battery strip alignment for all exits."""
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
      ac=new OfflineAudioContext(2,24000,24000);
      const sounds=[];
      for(const sound of ['caseLock','reader']){
        for(let i=0;i<4;i++){
          const take=caseSample(sound,i),data=take.getChannelData(0);
          const peak=data.reduce((a,b)=>Math.max(a,Math.abs(b)),0);
          check(peak>.15&&peak<1&&caseSample(sound,i)===take,'sample '+sound);
          check(data.slice(2500).some(x=>Math.abs(x)>.12),'second impulse');
          sounds.push(peak)
        }
      }
      const events=[];
      play=name=>events.push(name);
      const heldFor=duration=>{
        keys.KeyF=true;
        for(let i=0;i<duration*120;i++)tickOps(1/120);
        keys.KeyF=false;tickOps(0)
      };
      Object.assign(p,pos(targets[0]));heldFor(1.1);manifestStep();
      check(p.shipment&&events.filter(n=>n==='caseLock').length===1,'latch');
      for(let i=0;i<entries.length;i++){
        layoutPlan.exit=i;extract();Object.assign(p,pos(exitZone));
        const seedBefore=seed;
        drawDevices();
        check(seedBefore===seed&&Number.isFinite(exitZone.a),'pad '+i);
        heldFor(.3);check(!held&&!extracted,'cancel');
        heldFor(.88);
        check(!held&&!extracted&&events.filter(n=>n==='reader').length===i+1,'reader '+i)
      }
      return [entries.length,sounds]
    }"""))
    browser.close()
