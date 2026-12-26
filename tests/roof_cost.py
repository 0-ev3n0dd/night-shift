"""Locate long canvas calls inside structure drawing without reading back pixels."""
import argparse
import json
from pathlib import Path
from shutil import which
from statistics import median

from playwright.sync_api import sync_playwright

from transitions import CYCLE, GAME, INIT, graphics, open_build


# A browser can finish queued work on the next command. Separate the first
# rectangle after a roof sample from all other rectangles in that structure.
PROBE = """()=>{
 const rows={};
 window.skipRoofs=false;
 for(const key of ['roof','nextRect','otherRect'])
  rows[key]={calls:0,over1ms:0,ms:0,max:0};
 let active=false,pending=false;
 const record=(key,start)=>{
  const t=performance.now()-start,row=rows[key];
  row.calls++;row.ms+=t;row.max=Math.max(row.max,t);
  if(t>1)row.over1ms++
 };
 const paint=structure,image=ctx.drawImage,rect=ctx.fillRect;
 structure=(...args)=>{
  active=state==='live';
  try{paint(...args)}finally{active=pending=false}
 };
 ctx.drawImage=function(src,...args){
  if(!active||src!==map)return image.call(this,src,...args);
  const start=performance.now();
  if(!window.skipRoofs)image.call(this,src,...args);
  record('roof',start);pending=true
 };
 ctx.fillRect=function(...args){
  if(!active)return rect.apply(this,args);
  const start=performance.now();
  rect.apply(this,args);
  record(pending?'nextRect':'otherRect',start);pending=false
 };
 window.startRoofSample=omit=>{
  window.skipRoofs=omit;
  for(const row of Object.values(rows))row.calls=row.over1ms=row.ms=row.max=0
 };
 window.roofProbe=rows
}"""


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build', type=Path, default=GAME)
    parser.add_argument('--require-hardware', action='store_true')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'), headless=False)
        device = graphics(browser, browser.new_browser_cdp_session(), args.require_hardware)
        page = open_build(browser, args.build)
        page.evaluate(INIT, False)
        page.evaluate(PROBE)
        results, states = [], []
        # Sandwich a no-roof control between two full draws on the same
        # page. Never change the game on disk or include this in release tests.
        for omit in [False, True, False]:
            page.evaluate('skip=>startRoofSample(skip)', omit)
            sample = page.evaluate(CYCLE, 60)
            states.append(sample['scene'])
            rows = page.evaluate('roofProbe')
            gaps = sample['combat']['gaps']
            print('omit', omit, 'median', round(median(gaps), 1), rows, flush=True)
            assert rows['roof']['calls'] and rows['otherRect']['calls']
            assert rows['roof']['calls'] == rows['nextRect']['calls']
            results.append(dict(omit=omit, rows=rows, gaps=gaps))
        assert states[0] == states[1] == states[2], 'Combat diverged'
        if args.output:
            args.output.write_text(json.dumps(dict(device=device, runs=results), indent=2))
        browser.close()
