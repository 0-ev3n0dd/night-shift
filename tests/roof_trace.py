"""Trace roof sampling with a no-roof control across the next animation callback."""
import argparse
import json
from hashlib import sha256
from pathlib import Path
from shutil import which
from statistics import median

from playwright.sync_api import sync_playwright

from canvas_trace import FRAMES, summarize, trace
from transitions import CYCLE, GAME, INIT, graphics, open_build

CONTROL = """()=>{
 const draw=structure,image=ctx.drawImage;
 let painting=false;
 structure=(...args)=>{
  painting=true;
  try{draw(...args)}finally{painting=false}
 };
 ctx.drawImage=function(src,...args){
  if(painting&&src===map&&window.omitRoof)return;
  return image.call(this,src,...args)
 }
}"""


def run(browser, path, output, hardware):
    device = graphics(browser, browser.new_browser_cdp_session(), hardware)
    report = dict(build=sha256(path.read_bytes()).hexdigest(), device=device, runs=[])
    page = open_build(browser, path)
    page.evaluate(INIT, False)
    page.evaluate(FRAMES)
    page.evaluate(CONTROL)
    # Bound trace size while retaining both night vision transitions.
    frames = 18
    states = []
    for omit in (False, True, False):
        page.evaluate('omit=>window.omitRoof=omit', omit)
        sample, events = trace(page, lambda: page.evaluate(CYCLE, frames))
        rows = summarize(events, frames)
        states.append(sample['scene'])
        for row, gap in zip(rows, sample['combat']['gaps']):
            row['gap'] = gap
        del events
        report['runs'].append(dict(omit=omit, frames=rows))
        output.write_text(json.dumps(report, indent=2))
        print('omit', omit, {k: round(median(r[k] for r in rows), 2) for k in rows[0]}, flush=True)
    assert states[0] == states[1] == states[2], 'combat state diverged'
    page.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build', type=Path, default=GAME)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--require-hardware', action='store_true')
    args = parser.parse_args()
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'), headless=False)
        run(browser, args.build, args.output, args.require_hardware)
        browser.close()
