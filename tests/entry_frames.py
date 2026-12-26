"""Compare the first live image and drawing work for every mission and entrance."""
import argparse
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

from rendering import GAME, open_build

CAPTURE = """async ()=>{
 muted=true;beginAudio=lockView=()=>{};
 // Count only commands submitted to the display canvas. Readback and
 // hashing run outside of the cold and repeat timing benchmarks.
 let calls=0,active=false;
 for(const key of ['fillRect','strokeRect','fillText','fill','stroke','clip','drawImage']){
  const draw=ctx[key];
  ctx[key]=function(...args){
   if(active)calls++;
   return draw.apply(this,args)
  }
 }
 const rows=[];
 for(let mission=0;mission<4;mission++)for(let entry=0;entry<entries.length;entry++){
  let rng=153+entry;
  Math.random=()=>((rng=Math.imul(rng,1664525)+1013904223>>>0)/4294967296);
  localStorage.clear();lastOrders.length=lastSites.length=0;
  seed=78;pending[mission]=null;last=weather=0;
  brief(mission);mode('ready');openGear(false);chooseEntry(entry);frame(16);
  button.click();calls=0;active=true;
  frame(66);
  active=false;
  if(state!=='live'||op!==mission||entryIndex!==entry||!calls)throw Error('Entry failed');
  const image=ctx.getImageData(0,0,canvas.width,canvas.height).data;
  const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',image)));
  rows.push({mission,entry,calls,hash,state:[time,rng,seed,p.x,p.y,p.a,targets,
   enemies.map(g=>[g.x,g.y,g.a,g.task]),civilians.map(w=>[w.x,w.y,w.task])]})
 }
 return rows
}"""


def capture(browser, path):
    page = open_build(browser, path)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    rows = page.evaluate(CAPTURE)
    assert not errors, errors
    page.close()
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path, required=True)
    args = parser.parse_args()
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        old, new = [capture(browser, path) for path in (args.compare, GAME)]
        assert len(old) == len(new) == 36
        for a, b in zip(old, new):
            for key in ('mission', 'entry', 'state', 'hash'):
                assert a[key] == b[key], (a['mission'], a['entry'], key)
        print('Matched 36 first frames and states. Display calls by build',
              [sum(row['calls'] for row in rows) for rows in (old, new)])
        print('Fewer calls at', sum(b['calls'] < a['calls'] for a, b in zip(old, new)), 'entries')
        browser.close()
