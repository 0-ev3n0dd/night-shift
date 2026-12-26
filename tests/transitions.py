"""Measure combat, deployment, and the actual cost of entering the hub on one device."""
import argparse
import json
from hashlib import sha256
from pathlib import Path
from shutil import which
from statistics import median

from playwright.sync_api import sync_playwright

from rendering import GAME, SETUP, open_build
from session import INIT, memory


# The browser defers some drawing to presentation. Time CPU callbacks
# without pixel readback, then account separately for the remaining gap.
STAGES = """()=>{
 const clock=()=>performance.now();
 const frameRaw=frame;
 let row;
 const timed=(name,raw)=>(...args)=>{
  const start=clock(),out=raw(...args);
  row[name]+=clock()-start;
  return out
 };
 update=timed('simulation',update);
 updateAudio=timed('audio',updateAudio);
 scene=timed('scene',scene);
 // Restrict object and mask timers to the architecture pass. Guards
 // and devices use the same clipper later in the scene.
 let inside=false;
 const architecture=drawArchitecture;
 drawArchitecture=timed('architecture',(...args)=>{
  inside=true;
  try{return architecture(...args)}finally{inside=false}
 });
 const within=(name,raw)=>{
  const measure=timed(name,raw);
  return (...args)=>inside?measure(...args):raw(...args)
 };
 structure=within('structures',structure);
 const clip=drawOccluded;
 drawOccluded=(...args)=>{
  if(!inside)return clip(...args);
  const start=clock(),rendered=row.objects;
  clip(...args);
  row.clipping+=clock()-start-(row.objects-rendered)
 };
 drawCase=within('objects',drawCase);
 drawMag=within('objects',drawMag);
 patrolLights=timed('patrol',patrolLights);
 yardRain=timed('rain',yardRain);
 intensify=timed('optics',intensify);
 window.stages=[];
 frame=now=>{
  const start=clock();
  row={simulation:0,audio:0,scene:0,architecture:0,structures:0,clipping:0,objects:0,patrol:0,rain:0,optics:0};
  frameRaw(now);
  row.callback=clock()-start;
  row.draw=row.callback-row.simulation-row.audio;
  stages.push(row)
 }
}"""


# Reuse the audio and refresh monitor. Start the timer BEFORE the world switch.
CYCLE = """async (frames=60)=>{
 const setup=""" + SETUP + """;
 await startSample();
 const start=performance.now();
 setup('firefight');muted=false;
 const resetMs=performance.now()-start;
 await presentFrame(50);
 const deployment=endSample();
 await startSample();
 const checks=[];
 if(window.stages)stages.length=0;
 for(let i=1;i<=frames;i++){
  fire=i%24<17;
  if(!ammo&&!reload)loadGun();
  if(i===frames/3||i===frames*2/3){goggles=!goggles;lamp=!goggles}
  p.a=.31*sin(i*.067);
  await presentFrame(50)
  if(frames>60&&i%60===0)checks.push([...sceneState(),casings.length])
 }
 const combat=endSample();
 if(window.stages){
  combat.stages=stages.splice(0);
  if(combat.stages.length!==frames)throw Error('Missing frame timings');
  combat.stages.forEach((row,i)=>row.remaining=combat.gaps[i]-row.callback)
 }
 if(state!=='live'||stats.fired<frames/5||!casings.length||!rainAt(p.x))throw Error('Invalid combat');
 const scene=checks.length?checks:[...sceneState(),casings.length];
 mode('lost');review();
 await startSample();
 for(let i=0;i<8;i++)await presentFrame(40);
 replayKey('Escape');
 await startSample();
 const back=performance.now();
 enterHub();
 const hubMs=performance.now()-back;
 await presentFrame(32);
 const arrival=endSample();
 await startSample();
 for(let i=0;i<24;i++){
  if(i>=12)p.a=.04*(i-11);
  await presentFrame(32)
 }
 const hub=endSample();
 if(state!=='hub'||track.length||hub.active||casings.length)throw Error('Dirty hub');
 return {scene,resetMs,hubMs,deployment,combat,arrival,hub}
}"""


def checkpoint(cdp, session):
    heap = session.send('Runtime.getHeapUsage')
    result = memory(cdp)
    result['heap'] = heap['usedSize'] / 1048576
    result['backing'] = heap['backingStorageSize'] / 1048576
    result['nodes'] = session.send('Memory.getDOMCounters')['nodes']
    return result


def sample(browser, cdp, path, cycles, frames):
    page = open_build(browser, path)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.bring_to_front()
    session = page.context.new_cdp_session(page)
    page.evaluate(INIT, False)
    data = dict(build=sha256(path.read_bytes()).hexdigest(), cycles=[])
    for i in range(cycles):
        row = page.evaluate(CYCLE, frames)
        row['memory'] = checkpoint(cdp, session)
        assert not errors, errors
        data['cycles'].append(row)
        print(path.name, i+1, 'combat p95, hub setup, first hub frame, renderer, heap',
              [round(x, 1) for x in (sorted(row['combat']['gaps'])[frames*95//100-1], row['hubMs'],
               row['arrival']['gaps'][0], row['memory'].get('renderer', 0),
               row['memory']['heap'])], flush=True)
    # No artificial collections or pressure during measurement. Trim only the
    # isolated test browser after the final hub sample to probe recoverability.
    session.send('HeapProfiler.collectGarbage')
    data['afterGC'] = checkpoint(cdp, session)
    session.send('Memory.simulatePressureNotification', {'level': 'critical'})
    page.wait_for_timeout(1000)
    data['afterPressure'] = checkpoint(cdp, session)
    page.evaluate("async ()=>{await presentFrame(32);if(state!=='hub')throw Error('Pressure')}")
    # Only in this disposable profile, after gameplay and audio checks.
    # Test how much process residency follows the full-site canvas.
    page.evaluate("async ()=>{await presentFrame(32);releaseMixer()}")
    session.send('HeapProfiler.collectGarbage')
    page.wait_for_timeout(750)
    data['beforeMapRelease'] = checkpoint(cdp, session)
    data['mapMiB'] = page.evaluate("()=>{const size=map.width*map.height/262144;map.width=0;return size}")
    session.send('HeapProfiler.collectGarbage')
    page.wait_for_timeout(750)
    data['afterMapRelease'] = checkpoint(cdp, session)
    assert not errors, errors
    page.close()
    return data


def paired(browser, args):
    paths = [args.compare, args.build]
    pages = [open_build(browser, path) for path in paths]
    results = [dict(build=sha256(path.read_bytes()).hexdigest(), cycles=[]) for path in paths]
    errors = []
    for page in pages:
        page.on('pageerror', lambda error: errors.append(str(error)))
    for turn in range(args.cycles):
        for i in ([0, 1] if turn % 2 == 0 else [1, 0]):
            page = pages[i]
            page.bring_to_front()
            if not turn:
                page.evaluate(INIT, False)
                if args.stages:
                    page.evaluate(STAGES)
            row = page.evaluate(CYCLE, args.frames)
            assert not errors, errors
            results[i]['cycles'].append(row)
            gaps = sorted(row['combat']['gaps'])
            print(turn+1, paths[i].name, 'combat median/p95, hub setup, arrival',
                  [round(x, 1) for x in (median(gaps), gaps[args.frames*95//100-1], row['hubMs'],
                   row['arrival']['gaps'][0])], flush=True)
        assert results[0]['cycles'][-1]['scene'] == results[1]['cycles'][-1]['scene'], turn
    return results


def graphics(browser, cdp, require_hardware):
    gpu = cdp.send('SystemInfo.getInfo')['gpu']
    device = gpu['devices'][0]
    renderer = (gpu.get('auxAttributes') or {}).get('glRenderer', '')
    result = dict(browser=browser.version, device=device.get('deviceString', ''),
                  driver=device.get('driverVersion', ''), renderer=renderer,
                  canvas=gpu['featureStatus'].get('2d_canvas', 'unknown'))
    identity = (renderer or result['device']).lower().strip()
    software = ('swiftshader', 'llvmpipe', 'softpipe', 'software', 'basic render driver')
    result['hardware'] = bool(identity and result['canvas'] in ('enabled', 'enabled_on')
                              and not any(name in identity for name in software))
    print(result, flush=True)
    if require_hardware and not result['hardware']:
        raise SystemExit('Hardware Canvas 2D unavailable or unconfirmed')
    return result


def run(args):
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=args.browser or which('chromium'), headless=False)
        cdp = browser.new_browser_cdp_session()
        result = graphics(browser, cdp, args.require_hardware)
        if args.compare:
            result['pair'] = paired(browser, args)
        else:
            result.update(sample(browser, cdp, args.build, args.cycles, args.frames))
            print(result['afterGC'], result['afterPressure'], flush=True)
        args.output.write_text(json.dumps(result, indent=2))
        browser.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build', type=Path, default=GAME)
    parser.add_argument('--browser', help='Path to the desktop Chrome or Chromium executable')
    parser.add_argument('--frames', type=int, choices=[60, 240], default=60,
                        help='Use 240 for twelve seconds of sustained combat')
    parser.add_argument('--cycles', type=int, default=6)
    parser.add_argument('--stages', action='store_true', help='Time individual stages in paired combat runs')
    parser.add_argument('--require-hardware', action='store_true')
    parser.add_argument('--compare', type=Path, help='Alternate with a previous build instead of measuring RSS')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if args.stages and not args.compare:
        parser.error('--stages needs a comparison build')
    if args.cycles < 1:
        parser.error('Use at least one cycle')
    run(args)
