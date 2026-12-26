"""Rotate the first mission on fresh pages and measure work inside the live frame."""
import argparse
import json
from hashlib import sha256
from pathlib import Path
from shutil import which
from statistics import median

from playwright.sync_api import sync_playwright

from loading import GAME, INIT, PROFILE, graphics, open_build


# Separate diagnostic run. These timers are nested in loading.PROFILE's
# existing categories. In particular, guards include their own sight rays
# and HUD text is also counted in HUD. Do not add the columns together.
DETAIL = """()=>{
 const clock=()=>performance.now();
 let row,live=false,inHud=false;
 const wrap=(key,fn)=>(...args)=>{
  if(!live)return fn(...args);
  const start=clock(),value=fn(...args);
  row[key]+=clock()-start;
  return value
 };
 guardThink=wrap('guards',guardThink);
 operator=wrap('actors',operator);
 const originalHud=hud;
 hud=wrap('hud',(...args)=>{
  inHud=true;
  try{return originalHud(...args)}finally{inHud=false}
 });
 const text=ctx.fillText;
 ctx.fillText=function(...args){
  if(!inHud)return text.apply(this,args);
  const start=clock();text.apply(this,args);row.hudText+=clock()-start
 };
 const originalRay=ray;
 ray=(...args)=>{
  if(!live)return originalRay(...args);
  const start=clock(),value=originalRay(...args);
  row.rays+=clock()-start;
  row.count++;
  return value
 };
 const frameRaw=frame;
 frame=now=>{
  if(state!=='live')return frameRaw(now);
  live=true;
  row={guards:0,actors:0,hud:0,hudText:0,rays:0,count:0};
  try{return frameRaw(now)}finally{live=false}
 };
 window.entryDetail=async index=>{
  const sample=await launchTrial(index,0);
  return {...sample,detail:row}
 }
}"""


def sample(browser, path, start):
    page = open_build(browser, path)
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.bring_to_front()
    page.evaluate(PROFILE)
    page.evaluate(DETAIL)
    page.evaluate(INIT, False)
    rows, keys = [], []
    for slot in range(4):
        result = page.evaluate('i=>entryDetail(i)', (start+slot) % 4)
        assert not errors, errors
        rows.append(dict(rotation=start, slot=slot, **result['row'], **result['detail']))
        keys.append(result['stateKey'])
    page.close()
    return rows, keys


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path)
    parser.add_argument('--build', type=Path, default=GAME)
    parser.add_argument('--require-hardware', action='store_true')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    paths = [args.compare, args.build] if args.compare else [args.build]
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'), headless=False)
        device = graphics(browser, browser.new_browser_cdp_session(), args.require_hardware)
        report = dict(device=device, builds=[sha256(p.read_bytes()).hexdigest() for p in paths], rows=[])
        for start in range(4):
            keys = []
            for i in (range(len(paths)) if start%2 == 0 else reversed(range(len(paths)))):
                rows, states = sample(browser, paths[i], start)
                print(i, rows[0]['mission'], [round(row['total'], 1) for row in rows], flush=True)
                report['rows'].extend(dict(build=i, **row) for row in rows)
                keys.append(states)
            assert keys[0] == keys[-1], 'Deployment state diverged'
            args.output.write_text(json.dumps(report, indent=2))
        for i in range(len(paths)):
            for first in (True, False):
                rows = [r for r in report['rows'] if r['build']==i and (r['slot']==0)==first]
                print(i, 'first' if first else 'later',
                      {k: round(median(r[k] for r in rows), 2) for k in
                       ('guards', 'rays', 'actors', 'hud', 'hudText', 'architecture', 'frame', 'total')})
        browser.close()
