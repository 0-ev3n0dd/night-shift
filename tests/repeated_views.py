"""Check opt-in display timing against independent real refresh intervals."""
import argparse
import json
from hashlib import sha256
from math import ceil
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

from transitions import GAME, INIT, SETUP, graphics, open_build


CYCLE = """async ()=>{
 const setup=""" + SETUP + """;
 setup('firefight');muted=false;fire=false;
 Object.assign(p,{x:477,y:1730,a:.3,vx:0,vy:0});
 startTrial();
 const next=()=>new Promise(resolve=>nextPaint(()=>resolve(performance.now())));
 const samples=[];
 let now=await next();
 last=now-16;
 const draw=async (view,phase)=>{
  keys.Tab=view==='map';keys.KeyV=view==='CCTV';
  frame(now);
  if(frameLog.view!==view||state!=='live'||document.hidden||!document.hasFocus()||audioStopped())
   throw Error('Invalid frame '+view);
  const end=await next();
  samples.push({view,phase,gapMs:end-now});now=end
 };
 for(let i=0;i<4;i++)await draw('mission','warmup');
 for(let i=0;i<10;i++){
  for(const view of i%2?['CCTV','map']:['map','CCTV']){
   for(let j=0;j<5;j++)await draw(view,'display');
   await draw('mission',view+' return');
   for(let j=0;j<3;j++)await draw('mission','following')
  }
 }
 // The last interval becomes known only at the next callback.
 frame(now);
 return {samples,frameMs:frameReport(),stalls:frameLog.stalls,returns:trial.route.returns}
}"""


def check(data):
    rows = data['samples']
    events = [(r['phase'].split()[0], int(r['gapMs']+.5)) for r in rows if r['phase'].endswith(' return')]
    assert len(events) == 20 and events == [(view, ms) for _, _, _, view, ms in data['returns']]
    sources = {'afterMap': 'map return', 'afterCCTV': 'CCTV return'}
    for name in ['all', 'mission', 'map', 'CCTV', 'resume', *sources]:
        gaps = sorted(min(500, int(row['gapMs']+.5)) for row in rows
                      if name == 'all' or name == row['view'] or sources.get(name) == row['phase'] or
                      (name == 'resume' and row['phase'].endswith(' return')))
        actual = data['frameMs'][name]
        expected = dict(samples=len(gaps), median=gaps[ceil(len(gaps)*.5)-1],
                        p95=gaps[ceil(len(gaps)*.95)-1])
        assert actual == expected, (name, actual, expected)
        print(name, actual)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--browser')
    parser.add_argument('--require-hardware', action='store_true')
    args = parser.parse_args()
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=args.browser or which('chromium'), headless=False)
        desktop = graphics(browser, browser.new_browser_cdp_session(), args.require_hardware)
        page = open_build(browser, GAME)
        page.bring_to_front()
        page.evaluate(INIT, False)
        data = page.evaluate(CYCLE)
        browser.close()
        check(data)
        data.update(desktop=desktop, build=sha256(GAME.read_bytes()).hexdigest())
        args.output.write_text(json.dumps(data, indent=2)+'\n')
