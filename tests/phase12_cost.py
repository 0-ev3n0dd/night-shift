"""Sample mission logic and interaction discovery in the packed browser build."""
from argparse import ArgumentParser
from pathlib import Path
from shutil import which
from statistics import median

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build

SAMPLE = """([i,roll])=>{
 let stream=seed=15800+i*100+roll;
 Math.random=()=>((stream=Math.imul(1664525,stream)+1013904223>>>0)/4294967296);
 muted=true;op=i;pending.length=lastSites.length=lastOrders.length=0;
 entryIndex=7;reset();mode('live');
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
args = parser.parse_args()
with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    pages = [open_build(browser, path) for path in (args.compare.resolve(), GAME)]
    print('Chromium', browser.version, 'median milliseconds per idle update, release then candidate')
    for i, name in enumerate(['Paper Trail', 'Short Fuse', 'Open Channel', 'Last Watch']):
        samples = [[], []]
        for roll in range(5):
            order = [0, 1] if roll % 2 == 0 else [1, 0]
            rows = [pages[j].evaluate(SAMPLE, [i, roll]) for j in order]
            assert rows[0]['fingerprint'] == rows[1]['fingerprint'], name
            for j, row in zip(order, rows):
                samples[j].append(row['elapsed'])
        print(name, *(round(median(a), 3) for a in samples), flush=True)
    browser.close()
