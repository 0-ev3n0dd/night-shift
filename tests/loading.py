"""Compare deployment from a prepared briefing through the first live refresh."""
import argparse
import json
from hashlib import sha256
from pathlib import Path
from shutil import which
from statistics import median

from playwright.sync_api import sync_playwright

from rendering import GAME, open_build
from session import INIT
from transitions import graphics


# Install once in a disposable page. Use the normal Deploy handler and real
# audio. Pointer capture would require a new user gesture for each trial.
PROFILE = """()=>{
 lockView=canvas.requestPointerLock=()=>{};
 const now=()=>performance.now();
 const refresh=()=>new Promise(resolve=>nextPaint(()=>resolve(now())));
 let times;
 const wrap=(name,fn)=>(...args)=>{
  if(!times)return fn(...args);
  const t=now(),out=fn(...args);
  times[name]+=now()-t;
  return out
 };
 planOps=wrap('orders',planOps);
 installLayout=wrap('layout',installLayout);
 installFixtures=wrap('fixtures',installFixtures);
 rollSquad=wrap('squad',rollSquad);
 staffFloor=wrap('workers',staffFloor);
 route=wrap('navigation',route);
 update=wrap('simulation',update);
 // Time non-overlapping groups in the first live frame only. A canvas
 // call can flush earlier work, so these measure submission, not GPU cost.
 // Remove the hook on the first map blit. Roof draws that also use
 // the map belong to architecture, and combat runs need no hook.
 const image=ctx.drawImage;
 function firstFloor(source){
  if(source!==map)return image.apply(this,arguments);
  delete ctx.drawImage;
  const t=now();image.apply(this,arguments);times.floor=now()-t
 }
 drawArchitecture=wrap('architecture',drawArchitecture);
 yardRoad=wrap('surfaces',yardRoad);
 drawFreightPads=wrap('surfaces',drawFreightPads);
 drawGrilles=wrap('surfaces',drawGrilles);
 stageLights=wrap('lighting',stageLights);
 drawLighting=wrap('lighting',drawLighting);
 thresholdLights=wrap('lighting',thresholdLights);
 patrolLights=wrap('lighting',patrolLights);
 lightFloor=wrap('lighting',lightFloor);
 rainImpacts=wrap('effects',rainImpacts);
 yardRain=wrap('effects',yardRain);
 drawClouds=wrap('effects',drawClouds);
 intensify=wrap('effects',intensify);
 updateAudio=wrap('audio',updateAudio);
 window.launchTrial=async (index,turn)=>{
  let rng=67+turn;
  Math.random=()=>((rng=Math.imul(rng,1664525)+1013904223>>>0)/4294967296);
  localStorage.clear();lastOrders.length=lastSites.length=0;seed=78;
  op=index;pending[op]=null;chooseEntry(2);
  const preview=now();
  brief(index);
  const previewMs=now()-preview;
  mode('ready');openGear(false);frame(last+16);
  await refresh();
  const row={mission:ops[op][0],previewMs,orders:0,layout:0,fixtures:0,
             squad:0,workers:0,navigation:0,simulation:0,
             floor:0,architecture:0,surfaces:0,lighting:0,effects:0,audio:0};
  times=row;
  const before=await refresh();
  start();
  const ready=now();
  ctx.drawImage=firstFloor;
  frame(last+50);
  const submitted=now();
  if(ctx.drawImage===firstFloor)throw Error('Missing floor draw');
  times=null;
  const done=await refresh();
  Object.assign(row,{setup:ready-before,frame:submitted-ready,
    wait:done-submitted,total:done-before});
  row.other=row.frame-row.simulation-row.floor-row.architecture-row.surfaces-
            row.lighting-row.effects-row.audio;
  if(document.hidden||!document.hasFocus()||state!=='live'||ac.state!=='running')
   throw Error('Inactive deployment');
  if(fixtures.some(f=>f.broken||f.off)||circuits.some(c=>c.lamps.some(f=>!fixtures.includes(f))))
   throw Error('Stale fixture state');
  const stateKey=JSON.stringify([rng,seed,targets,layoutPlan.zones,
   fixtures.map(f=>[f.kind,f.zone,f.x,f.y,f.mount,f.code]),
   circuits.map(c=>[c.panel.code,c.lamps.map(f=>fixtures.indexOf(f))]),
   manifest?.sheet,enemies.map(g=>[g.x,g.y,g.a,g.loop,g.task,g.traits]),
   civilians.map(w=>[w.x,w.y,w.task])]);
  const lamp=circuits[0].lamps[0],panel=circuits[0].panel;
  lamp.broken=panel.off=true;
  enterHub();
  frame(last+16);
  await refresh();
  return {row,stateKey}
 }
}"""


def run(args):
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=args.browser or which('chromium'), headless=False)
        report = graphics(browser, browser.new_browser_cdp_session(), args.require_hardware)
        paths = [args.compare, args.build]
        report['builds'] = [sha256(path.read_bytes()).hexdigest() for path in paths]
        pages = [open_build(browser, path) for path in paths]
        errors = []
        for page in pages:
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.bring_to_front()
            page.evaluate(PROFILE)
            page.evaluate(INIT, False)
        rows = report['rows'] = []
        missions = range(4) if args.mission is None else [args.mission - 1]
        for turn in range(args.runs):
            for index in missions:
                states = []
                for build in ([0, 1] if (turn+index) % 2 == 0 else [1, 0]):
                    page = pages[build]
                    page.bring_to_front()
                    data = page.evaluate('([i,t])=>launchTrial(i,t)', [index, turn])
                    assert not errors, errors
                    states.append(data['stateKey'])
                    rows.append(dict(build=build, pair=turn+1, **data['row']))
                assert states[0] == states[1], (index, turn, 'deployment diverged')
            args.output.write_text(json.dumps(report, indent=2))
            print('Matched', len(missions), 'mission(s) in pair', turn+1, flush=True)
        for field in ('setup', 'simulation', 'floor', 'architecture', 'surfaces', 'lighting',
                      'effects', 'audio', 'other', 'frame', 'wait', 'total'):
            print(field, [round(median(r[field] for r in rows if r['build'] == i), 2) for i in (0, 1)])
        browser.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path, required=True)
    parser.add_argument('--build', type=Path, default=GAME)
    parser.add_argument('--browser')
    parser.add_argument('--require-hardware', action='store_true')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--runs', type=int, default=4)
    parser.add_argument('--mission', type=int, choices=range(1, 5),
                        help='Repeat only this mission number, starting at 1 for Paper Trail')
    args = parser.parse_args()
    if args.runs < 1:
        parser.error('Use at least one run')
    run(args)
