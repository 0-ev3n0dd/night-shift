"""Compare packed builds on identical moving scenes, including exact RGBA output."""
import argparse
from math import ceil
from pathlib import Path
from shutil import which
from statistics import median

from playwright.sync_api import sync_playwright

from firefight import GAME

SCENES = ('yard', 'rain', 'night', 'firefight')
SETUP = """name=>{
 let rng=67;
 Math.random=()=>((rng=Math.imul(rng,1664525)+1013904223>>>0)/4294967296);
 localStorage.clear();lastOrders.length=lastSites.length=0;seed=78;
 op=0;pending[op]=null;reset();mode('live');muted=true;
 const combat=name==='firefight',night=name==='night';
 Object.assign(p,{x:1830,y:2560,a:0,hp:100000});
 const group=enemies.slice(0,combat?10:3);
 for(const [i,e] of group.entries()){
  const x=p.x+(i%5-(combat?2:1))*97,y=p.y-185-Math.floor(i/5)*200;
  Object.assign(e,{x,y,a:atan2(p.x-x,y-p.y),torch:.55});
  if(combat)e.memory=pos(p)
 }
 if(combat)signal(pos(p),'sight',group[0]);
 squall=name==='yard'?null:{start:-12,speed:700,westbound:false,duration:30};
 if(night)kit[6]=4;
 goggles=night;lamp=!night;fire=combat;last=0;
 window.renderStep=i=>{
  for(const e of group)e.torch=.55;
  p.a=.31*sin(i*.085);
  frame((i+1)*1000/60)
 };
 window.sceneState=()=>[time,rng,seed,stats.fired,p.hp,shadowActors().length,
   enemies.map(e=>[e.x,e.y,e.hp,e.a,e.task,e.rounds])];
}"""
# Use the browser's actual refresh callbacks, but advance both games with
# identical inputs and deltas. Include presentation delays in callback gaps.
TIMING = """async n=>{
 const tick=()=>new Promise(resolve=>nextPaint(()=>resolve(performance.now())));
 const intervals=[],work=[];
 let t=await tick();
 for(let i=0;i<n+6;i++){
  renderStep(i);
  const end=performance.now(),next=await tick();
  if(i>=6){intervals.push(next-t);work.push(end-t)}
  t=next
 }
 return [intervals,work,sceneState()]
}"""
CHECK = """async ()=>{
 const frames=[];
 for(let i=0;i<36;i++){
  if(i===8)focus=true;
  if(i===24)focus=false;
  renderStep(i);
  if(![0,9,18,27,35].includes(i))continue;
  const pixels=ctx.getImageData(0,0,canvas.width,canvas.height).data;
  const hash=await crypto.subtle.digest('SHA-256',pixels);
  frames.push([Array.from(new Uint8Array(hash)),sceneState()])
 }
 return frames
}"""


def open_build(browser, path):
    page = browser.new_page(viewport={'width': 1280, 'height': 720})
    page.add_init_script("""window.nextPaint=requestAnimationFrame.bind(window);
        window.requestAnimationFrame=()=>0; Math.random=()=>.42""")
    page.route("http://localhost/", lambda route: route.fulfill(path=path))
    page.goto("http://localhost/", timeout=120000)
    page.wait_for_function("typeof groundJob==='undefined'||!groundJob", polling=50, timeout=90000)
    return page


def ground(pages):
    # Hash strips to keep readback scratch much smaller than the map.
    results = []
    for page in pages:
        result = page.evaluate("""async ()=>{
          const part=document.createElement('canvas');
          part.width=MW;part.height=340;
          const g=part.getContext('2d',{willReadFrequently:true});
          const strips=[];
          for(let y=0;y<MH;y+=part.height){
            g.drawImage(map,0,y,MW,part.height,0,0,MW,part.height);
            const pixels=g.getImageData(0,0,MW,part.height).data;
            strips.push(Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',pixels))))
          }
          part.width=0;
          return {strips,seed}
        }""")
        results.append(result)
    assert results[0]['seed'] == results[1]['seed'], 'startup random state'
    for i, (a, b) in enumerate(zip(*(r['strips'] for r in results))):
        assert a == b, ('ground pixels changed', i)
    print('Matched full ground and startup random state', flush=True)


def verify(pages):
    for name in SCENES:
        samples = []
        for page in pages:
            page.evaluate(SETUP, name)
            samples.append(page.evaluate(CHECK))
        for i, ((pixels, sim), (other, result)) in enumerate(zip(*samples)):
            assert sim == result, (name, i, 'simulation changed')
            assert pixels == other, (name, i, 'image changed')
        print(name, 'matched 5 frames, shots and visible casters', sim[3], sim[5], flush=True)
        if name == 'firefight':
            assert sim[3] and sim[5] >= 4


def edges(pages):
    # Test the same world through a narrow and a wide viewport. Move across
    # a cache boundary and into the west terminal, then back out to the yard.
    for width, height in [(640, 720), (1536, 640)]:
        captures = []
        for page in pages:
            page.set_viewport_size(dict(width=width, height=height))
            page.evaluate(SETUP, 'night')
            captures.append(page.evaluate("""async()=>{
              resize();
              const result=[];
              for(const [x,y,a,nvg] of [[2047,2450,1,true],[2049,2450,2,true],
                   [1600,1950,3,false],[1500,1670,4,false],[1900,2380,5,true]]){
                Object.assign(p,{x,y,a});
                goggles=nvg;lamp=!nvg;overload=.32;
                frame(last);
                const data=ctx.getImageData(0,0,canvas.width,canvas.height).data;
                result.push(Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',data))))
              }
              return result
            }"""))
        assert captures[0] == captures[1], (width, height, 'camera edge pixels changed')
        print(width, height, 'matched 5 camera transitions', flush=True)


def annexes(pages):
    # Cover both the first bake and a return from the separate timed course.
    captures = []
    for page in pages:
        page.set_viewport_size(dict(width=1000, height=650))
        captures.append(page.evaluate("""async ()=>{
          resize();muted=true;lockView=()=>{};beginAudio=()=>{};
          const result=[];
          const capture=async (x,y,a)=>{
            Object.assign(p,{x,y,a});frame(last);
            const data=ctx.getImageData(0,0,canvas.width,canvas.height).data;
            result.push(Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',data))))
          };
          for(let i=0;i<2;i++){
            enterHub();
            await capture(0,238,0);await capture(-360,0,1.18);
            await capture(460,-15,-.65);
            startRange();await capture(bay.x,bay.y,.12);
            startRange(true);await capture(0,0,.13);await capture(10,-695,2.7)
          }
          return result
        }"""))
    for i, (a, b) in enumerate(zip(*captures)):
        assert a == b, ('hub or range pixels changed', i)
    print('Matched 12 hub, range and course frames', flush=True)


def measure(pages, runs, frames):
    for name in SCENES:
        rows = [[], []]
        for turn in range(runs):
            states = []
            for build in ([0, 1] if turn % 2 == 0 else [1, 0]):
                page = pages[build]
                page.bring_to_front()
                page.evaluate(SETUP, name)
                gaps, work, sim = page.evaluate(TIMING, frames)
                states.append(sim)
                rows[build].append((median(gaps), sorted(gaps)[ceil(.95*frames)-1], median(work)))
            assert states[0] == states[1], (name, 'timed states differ')
            print(name, turn+1, [[round(x, 2) for x in r[-1]] for r in rows], flush=True)
        print(name, 'median gap, p95 gap, median callback (ms)',
              [[round(median(xs), 2) for xs in zip(*r)] for r in rows], flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path, required=True)
    parser.add_argument('--runs', type=int, default=0, help='Timed pairs before pixel checks')
    parser.add_argument('--frames', type=int, default=30)
    parser.add_argument('--timing-only', action='store_true',
                        help='Compare simulation state and frame times across deliberate art changes')
    parser.add_argument('--browser')
    parser.add_argument('--require-hardware', action='store_true')
    parser.add_argument('--require-worker', action='store_true')
    args = parser.parse_args()
    if args.timing_only and not args.runs:
        parser.error('--timing-only needs at least one run')
    if args.runs < 0 or args.frames < 1:
        parser.error('Use nonnegative runs and a positive frame count')
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=args.browser or which('chromium'),
                                         headless=not args.require_hardware)
        if args.require_hardware:
            from transitions import graphics
            graphics(browser, browser.new_browser_cdp_session(), True)
        pages = [open_build(browser, path) for path in [args.compare, GAME]]
        if args.require_worker:
            assert pages[1].evaluate("!!map.getContext('bitmaprenderer')"), 'Worker fallback used'
        if args.runs:
            measure(pages, args.runs, args.frames)
        if not args.timing_only:
            ground(pages)
            verify(pages)
            edges(pages)
            annexes(pages)
        browser.close()
