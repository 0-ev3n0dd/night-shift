"""Accelerated 30-minute training session, with a real Web Audio clock."""
from shutil import which
from playwright.sync_api import sync_playwright

from firefight import GAME, load


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = load(browser, GAME)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.evaluate("""async ()=>{
      muted=false;mixVolume=.1;reset('range');mode('live');beginAudio();
      await ac.resume();window.device=ac;
      let random=70;
      Math.random=()=>((random=Math.imul(random,1664525)+1013904223>>>0)/4294967296);
      window.sampleMinute=async ()=>{
       let peak=0;
       for(let i=0;i<60;i++){
        for(let j=0;j<60;j++){
         fire=i%5===0&&j<22;
         if(!ammo&&!reload)loadGun();
         update(1/60)
        }
        peak=max(peak,activeSounds.size);
        if(i%5===4){
         frame(last);await new Promise(resolve=>setTimeout(resolve,30))
        }
        if(state!=='live'||!training||ac!==device||ac.state!=='running'||bed.length!==6||
           peak>120||casings.length>caseLimit||marks.length>140||
           enemies.some(o=>o.holes.length>18))throw Error('Unstable range')
       }
       return [Math.round(time/60),stats.fired,casings.length,marks.length,peak,audioCache.size]
      }
    }""")
    last = 0
    for minute in range(1, 31):
        row = page.evaluate('sampleMinute()')
        assert row[0] == minute and row[1] > last and not errors, (row, errors)
        last = row[1]
        print(*row, flush=True)
    page.evaluate("()=>{mode('paused');enterHub()}")
    assert page.evaluate("!activeSounds.size&&!casings.length&&!marks.length&&ac===device")
    browser.close()
