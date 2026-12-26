"""Paired, windowed Chromium test for long refresh gaps in Dock 09."""
import argparse
import json
from math import ceil
from pathlib import Path
from shutil import which
from statistics import median

from playwright.sync_api import sync_playwright
from rendering import GAME, SETUP, open_build


# Use real browser refresh callbacks and the game's maximum 50 ms delta.
# A fixed input clock keeps both builds at the same point in the firefight.
DRIVE = """async name=>{
 const combat=name==='firefight',total=combat?240:80;
 const group=enemies.slice(0,combat?10:3);
 const next=()=>new Promise(resolve=>nextPaint(()=>resolve(performance.now())));
 const samples=[],states=[];
 let peak=0,prev=await next();
 for(let i=0;i<total;i++){
  const start=performance.now();
  for(const e of group)e.torch=.55;
  if(combat){
   fire=i%24<17;
   if(!ammo&&!reload)loadGun();
   if(i===80||i===160){goggles=!goggles;lamp=!goggles}
  }
  p.a=.31*sin(i*.067);
  frame((i+1)*50);
  const end=performance.now(),now=await next();
  if(state!=='live'||document.hidden||!document.hasFocus())throw Error('inactive window');
  samples.push([now-prev,end-start]);
  peak=max(peak,casings.length);
  if(i%20===19)states.push([sceneState(),casings.length,enemies.map(g=>
    g.cover&&[g.cover.hide.x,g.cover.hide.y,g.cover.peek.x,g.cover.peek.y,g.cover.lean])]);
  prev=now
 }
 if(combat&&(stats.fired<45||peak<60))throw Error('insufficient combat');
 if(!rainAt(p.x)||Math.abs(time-total*.05)>.001)throw Error('wrong conditions');
 return {states,samples,peak,shots:stats.fired,hp:p.hp}
}"""


def summary(samples):
    gaps, work = zip(*samples)
    p95 = sorted(gaps)[ceil(len(gaps)*.95)-1]
    return [round(x, 2) for x in (median(gaps), p95, max(gaps), median(work))]


def run(args):
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'), headless=False)
        gpu = browser.new_browser_cdp_session().send('SystemInfo.getInfo')['gpu']
        report = dict(version=browser.version, device=gpu['devices'][0]['deviceString'],
                      canvas=gpu['featureStatus']['2d_canvas'], runs=[])
        print(report, flush=True)
        pages = [open_build(browser, path) for path in (args.compare, GAME)]
        print('Each row shows median, p95, worst interval and median callback work in ms.')
        for name in ('rain', 'night', 'firefight'):
            combined = [[], []]
            for turn in range(args.runs):
                reference = None
                for index in ((0, 1) if turn % 2 == 0 else (1, 0)):
                    page = pages[index]
                    page.bring_to_front()
                    page.evaluate(SETUP, name)
                    result = page.evaluate(DRIVE, name)
                    states = result.pop('states')
                    if reference is not None and states != reference:
                        raise AssertionError(f'{name} diverged during pair {turn+1}')
                    reference = states
                    samples = result['samples']
                    combined[index].extend(samples)
                    build = ['release', 'candidate'][index]
                    print(name, turn+1, build, summary(samples), 'shots', result['shots'],
                          'peak', result['peak'], flush=True)
                    report['runs'].append(dict(scene=name, pair=turn+1, build=build, **result))
                    if args.output:
                        args.output.write_text(json.dumps(report))
            print(name, 'pooled', *map(summary, combined), flush=True)
        browser.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path, required=True)
    parser.add_argument('--runs', type=int, default=2)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.runs < 1:
        parser.error('Use one or more pairs')
    run(args)
