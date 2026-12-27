"""Replay real mission controls, then stress navigation after history rollover."""
import json
from shutil import which

from playwright.sync_api import sync_playwright

from rendering import open_build
from replayability import DRIVER, GAME
from timing import LOG


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    errors = []
    page.on('pageerror', lambda e: errors.append(e.stack))
    evaluate = page.evaluate
    site = json.loads(LOG.read_text().split('const trials = ')[1].strip().rstrip(';'))[40]['site']
    result = evaluate(DRIVER, dict(operation=0, site=site, plan='assignment', hz=30, recover=True))
    assert result['outcome'] == 'won' and result['time'] == 130.87
    evaluate("""()=>{
      window.expect=(ok,msg)=>{if(!ok)throw Error(msg)};
      expect(!trial&&!frameLog,'optional recorder ran');
      review();freezeReplay=true;replayAt=15;frame(last+16);
      window.first=canvas.toDataURL();window.stream=seed
    }""")
    page.keyboard.press('Tab')
    evaluate("""()=>{
      frame(last+16);
      expect(replayAt===15&&freezeReplay&&canvas.toDataURL()!==first,'toggle');
      expect(routeReview.events.map(e=>e.title).join()==='Insertion,Detected,First shot,Site complete,Case recovered,Extracted','event log')
    }""")
    page.keyboard.press('Tab')
    assert evaluate("()=>{frame(last+16);return first===canvas.toDataURL()&&seed===stream}")
    page.keyboard.press('Tab')
    page.keyboard.press('PageDown')
    assert evaluate("Math.abs(replayAt-36.03)<.16&&freezeReplay")
    page.keyboard.press('PageUp')
    assert evaluate("replayAt<2")
    x, y = evaluate("""()=>{
      const l=reviewLayout();
      return [l.left+25,l.top+30+4.5*l.row]
    }""")
    page.mouse.click(x, y)
    assert evaluate('Math.abs(replayAt-79.4)<.16')
    x, y = evaluate("""()=>{
      const l=reviewLayout(),e=routeReview.events[3];
      return [l.x+e.x*l.z,l.y+e.y*l.z]
    }""")
    page.mouse.click(x, y)
    assert evaluate('Math.abs(replayAt-36)<2')
    page.mouse.wheel(0, -100)
    page.wait_for_function('atlas?.scale===1.5', polling=50, timeout=3000)
    zoom, seek = evaluate('[atlas.u,replayAt]')
    page.mouse.down()
    page.mouse.move(x-50, y, steps=3)
    page.mouse.up()
    assert evaluate('atlas.u') > zoom and evaluate('replayAt') == seek
    # Switching modes retains the same fraction of the world, despite
    # the field log changing the viewport. Panning must never toggle pause.
    pose = evaluate('[atlas,replayAt,freezeReplay]')
    page.keyboard.press('Tab')
    assert evaluate('[atlas,replayAt,freezeReplay]') == pose
    evaluate("""()=>{
      expect(!routeReview,'actor view');
      window.fitCache=replayFloor;
      frame(last+16);
      expect(fitCache===replayFloor,'allocated zoom surface');
      const g=reviewLayout(),s=mapView(g);
      window.atCursor=[(640-s.x)/s.z,(360-s.y)/s.z]
    }""")
    page.mouse.move(640, 360)
    page.mouse.wheel(0, -100)
    page.wait_for_function('atlas?.scale===2.25', polling=50, timeout=3000)
    evaluate("""()=>{
      const s=mapView(reviewLayout());
      expect(hypot((640-s.x)/s.z-atCursor[0],(360-s.y)/s.z-atCursor[1])<.001,'cursor anchor')
    }""")
    x0 = evaluate('atlas.u')
    page.mouse.down()
    page.mouse.move(695, 360, steps=4)
    page.mouse.up()
    assert evaluate('atlas.u') < x0 and evaluate('freezeReplay')
    pose = evaluate('[atlas,replayAt,freezeReplay]')
    page.keyboard.press('Tab')
    assert evaluate('[atlas,replayAt,freezeReplay]') == pose
    page.mouse.click(640, 665)
    assert evaluate('Math.abs(replayAt-65.435)<.01')
    page.keyboard.press('ArrowRight')
    assert evaluate('Math.abs(replayAt-70.435)<.01')
    for width, height in [(768, 480), (1280, 720), (1920, 1080)]:
        page.set_viewport_size(dict(width=width, height=height))
        evaluate('()=>{resize();frame(last+16)}')
    page.keyboard.press('Escape')
    assert evaluate("state==='won'&&!routeReview&&!atlas&&!replayFloor")
    evaluate("""()=>{
      reset();mode('live');
      for(let i=0;i<7350;i++){
       time=i/8;p.x=1600+i%600;
       keys.Tab=i%160===1;near=keys.Tab?{blocked:true}:null;
       capture(true)
      }
      mode('lost');review();replayKey('Tab');freezeReplay=true;
      expect(routeReview.events[0].title==='Recording starts','retained start');
      expect(routeReview.events.some(e=>e.title==='Door blocked')&&routeReview.events.some(e=>e.title==='Map check'),'navigation');
      replayKey('PageUp');expect(replayAt===track[0].time,'rewind');
      const l=reviewLayout();
      canvas.onwheel({clientX:l.left+10,clientY:200,deltaY:20,preventDefault(){}});
      expect(routeOffset(l)===1,'log scroll');
      seekRoute(track.at(-1).time);frame(last+16);
      expect(routeReview.events.at(-1).title==='Operator down','end');
      replayKey('Escape');enterHub();
      expect(!routeReview&&!track.length&&!atlas,'hub cleanup');
      reset();mode('live');mode('lost');review();replayKey('Tab');frame(last+16);
      expect(track.length===1&&Number.isFinite(replayAt),'one frame')
    }""")
    assert not errors, errors
    print('Completed run, log, pointer and keyboard seeks, zoom, drag, rollover and one-frame replay passed.')
    browser.close()
