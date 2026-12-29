"""Sample mission logic and interaction discovery in the packed browser build."""
from argparse import ArgumentParser
from pathlib import Path
from shutil import which
from statistics import median

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build

SAMPLE = """([i,roll,pinned])=>{
 let stream=seed=15800+i*100+roll;
 Math.random=()=>((stream=Math.imul(1664525,stream)+1013904223>>>0)/4294967296);
 muted=true;op=i;pending.length=lastSites.length=lastOrders.length=0;
 entryIndex=7;reset();mode('live');
 if(pinned){
  cycleLead(stats.branch);
  if(!pinnedLead(stats.branch))throw Error('No active pin')
 }
 const fingerprint=JSON.stringify([layoutPlan.sites,layoutPlan.exit,enemies.map(pos),job.zone]);
 // One idle second of warm-up, then three seconds of simulation and
 // the same interaction lookup the live HUD performs. No frame drawing.
 const hz=60;
 for(let n=0;n<hz;n++){update(1/hz);interactionList()}
 if(state!=='live')throw Error('Lost before measurement');
 const start=performance.now();
 for(let n=0;n<3*hz;n++){update(1/hz);interactionList()}
 const elapsed=(performance.now()-start)/(3*hz);
 if(state!=='live'||time<3.99)throw Error('Truncated measurement');
 return {elapsed,fingerprint}
}"""

parser = ArgumentParser(description=__doc__)
parser.add_argument('--compare', type=Path, required=True)
parser.add_argument('--discovery', action='store_true',
                    help='Compare Paper Trail alone and include the candidate with a worker pin')
args = parser.parse_args()
with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    pages = [open_build(browser, path) for path in (args.compare.resolve(), GAME)]
    print('Chromium', browser.version, 'median milliseconds per idle update, release then candidate')
    missions = ['Paper Trail', 'Short Fuse', 'Open Channel', 'Last Watch']
    if args.discovery:
        # Reusing a page for both candidates would advance rotation state
        # twice on that page for every single deployment on the release.
        pages.append(open_build(browser, GAME))
        missions = missions[:1]
        print('Third column includes an active worker pin')
    for i, name in enumerate(missions):
        samples = [[], [], []] if args.discovery else [[], []]
        for roll in range(5):
            order = [0, 1] if roll % 2 == 0 else [1, 0]
            if args.discovery:
                order.insert(roll % 3, 2)
            rows = [pages[j].evaluate(SAMPLE, [i, roll, j == 2]) for j in order]
            assert len({row['fingerprint'] for row in rows}) == 1, (name, roll, order)
            for j, row in zip(order, rows):
                samples[j].append(row['elapsed'])
        print(name, *(round(median(a), 3) for a in samples), flush=True)
    browser.close()
