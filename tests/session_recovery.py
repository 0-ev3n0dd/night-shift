"""Exercise real Web Audio context recovery, replay scaling and world cleanup."""
from shutil import which

from playwright.sync_api import sync_playwright

from firefight import GAME, load


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = load(browser, GAME)
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.evaluate("""async ()=>{
      window.check=(ok,msg)=>{if(!ok)throw Error(msg)};
      muted=false;enterHub();beginAudio();await ac.resume();
      const old=seed,random=Math.random;
      let draws=0;
      Math.random=()=>{draws++;return .5};
      for(const id of ['caseStep','caseRoll','shatter','smokeVent','breath','bolt'])play(id,.3);
      Math.random=random;
      check(old===seed&&!draws,'audio consumed gameplay random draws');
      stopAudio();
      await ac.suspend();
      for(let i=0;i<150;i++)play('bolt',.2);
      check(!activeSounds.size,'queued while suspended');
      window.firstDevice=ac
    }""")
    page.keyboard.press('F9')
    page.wait_for_function("ac.state==='running'", polling=50)
    page.evaluate("""async ()=>{
      check(ac===firstDevice&&bed.length===6,'unnecessary mixer replacement');
      for(let i=0;i<150;i++)play('bolt',.2,null,{delay:1});
      check(activeSounds.size===120,'voice cap');
      mixAt=bedAt=nextBeat=5000;
      await ac.close()
    }""")
    page.keyboard.press('F9')
    page.wait_for_function("ac!==firstDevice&&ac.state==='running'", polling=50)
    page.evaluate("""()=>{
      check(master&&bed.length===6&&activeSounds.size<4,'stale mixer');
      check(max(mixAt,bedAt,nextBeat)<5,'stale device clock');
      play('bolt',.3);check(activeSounds.size,'failed to play after recovery');
      stopAudio();muted=true;
      reset();mode('live');update(.01);mode('lost');review();freezeReplay=true;
      const direct=replayGround;
      window.compareReplay=()=>{
       const pixels=()=>ctx.getImageData(0,0,canvas.width,canvas.height).data;
       frame(last+16);
       const cached=pixels();
       replayGround=()=>c.drawImage(map,0,0);
       frame(last+16);
       replayGround=direct;
       const raw=pixels();
       let changed=0,maxError=0;
       for(let i=0;i<raw.length;i++)if(cached[i]!==raw[i]){
        changed++;maxError=max(maxError,Math.abs(cached[i]-raw[i]))
       }
       return [changed,maxError]
      }
    }""")
    for w, h in [(1280, 720), (999, 613), (2048, 1400)]:
        page.set_viewport_size(dict(width=w, height=h))
        page.evaluate("resize()")
        delta = page.evaluate("compareReplay()")
        print(w, h, 'changed channels and max error', delta, flush=True)
        assert delta == [0, 0], delta
        assert page.evaluate('!!replayFloor') == (w != 2048)
    page.evaluate("""()=>{
      Z=1.25;W=839;H=535;canvas.width=W*Z;canvas.height=H*Z;
      frame(last+16);const held=replayFloor;
      frame(last+16);check(held&&replayFloor===held,'recreated floor');
      replayKey('Escape');check(!replayFloor&&!held.width,'replay backing store');
      enterHub();check(!track.length&&!activeSounds.size,'unclean hub')
    }""")
    page.set_viewport_size(dict(width=1280, height=720))
    # Fast turnover stress: schedule a burst and a delayed reload cue,
    # leave before they finish, then retire the review and hub surfaces.
    page.evaluate("""async ()=>{
      resize();muted=false;
      const device=ac,loops=bed.map(b=>b.src);
      window.retired=[];
      const deck=annex.floor;
      for(let i=0;i<24;i++){
       retired.push(new WeakRef(annex));
       op=i%4;reset();mode('live');update(.01);
       check(parkedFloor===deck,'lost parked artwork');
       for(let j=0;j<20;j++)play('caseTap',.05);
       play('bolt',.15,null,{delay:.5});
       retired.push(new WeakRef([...activeSounds][0]));
       mode('lost');review();frame(last+8);
       const held=replayFloor;
       retired.push(new WeakRef(held));
       replayKey('Escape');enterHub();
       check(!parkedFloor&&annex.floor===deck,'rebaked static floor');
       check(!(held?.width||activeSounds.size||track.length),'state retained '+i);
       check(device===ac&&loops.every((src,k)=>bed[k].src===src),'replaced loops');
       await new Promise(resolve=>setTimeout(resolve,55))
      }
      check(ac.state==='running'&&bed.length===6,'output stopped');
      reset();retired.push(new WeakRef(deck));
      Object.defineProperty(document,'hidden',{value:true,configurable:true});
      document.dispatchEvent(new Event('visibilitychange'));
      delete document.hidden;
      check(!parkedFloor&&!deck.width,'parked surface not released');
      enterHub();check(annex.floor!==deck&&annex.floor.width,'failed to rebuild');
      play('caseTap',.2);
      check(activeSounds.size===1,'voice missing')
    }""")
    page.wait_for_function("!activeSounds.size", polling=50)
    cdp = page.context.new_cdp_session(page)
    cdp.send('HeapProfiler.collectGarbage')
    counts = page.evaluate('[retired.length,retired.filter(r=>r.deref()).length]')
    print('Retired annexes, canvases and voice objects, still reachable', counts, flush=True)
    assert counts == [73, 0], counts
    assert not errors, errors
    browser.close()
    print('Audio recovery, voice limits, random streams, replay sizing and cleanup passed.')
