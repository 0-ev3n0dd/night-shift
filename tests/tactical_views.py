"""Compare live tactical displays and the first world draws after each release."""
import argparse
import csv
from hashlib import sha256
from math import ceil
from pathlib import Path
from shutil import which
from statistics import median

from playwright.sync_api import sync_playwright

from transitions import GAME, INIT, SETUP, graphics, open_build


SEQUENCE = """async ({frames,pixels})=>{
 const setup=""" + SETUP + """;
 setup('firefight');muted=false;fire=false;
 const rows=[],hashes=[],states=[];
 const capture=async (tag,x=0,y=0,w=canvas.width,h=canvas.height)=>{
  const data=ctx.getImageData(x,y,w,h).data;
  const id=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',data)));
  hashes.push([tag,id])
 };
 const part=async(name,count)=>{
  await startSample();
  const start=time;
  for(let i=0;i<count;i++){
   p.a+=.018;
   if(atlas)atlas.u+=.002;
   await presentFrame(1000/30);
   if(state!=='live'||(name==='feeds'&&!atConsole()))throw Error('Invalid '+name)
  }
  const {gaps}=endSample();
  if(time<=start||gaps.length!==count)throw Error('Clock stopped');
  rows.push({name,gaps});
  states.push([name,sceneState(),p.x,p.y,zoom,panX,panY,aimDepth,track.length,
   security.cameras.map(a=>[a.x,a.y,a.a]),doors.map(d=>[d.turn,d.opacity,d.drawTime]),
   blocks.map(r=>r.opacity),casings.map(b=>[b.x,b.y,b.h])]);
  if(!pixels)return;
  if(name==='map'||name==='zoom'||name==='map over feeds'){
   const {x,y,w,h}=mapBox(null);
   await capture(name,Math.ceil(x)+1,Math.ceil(y)+1,Math.floor(w)-3,Math.floor(h)-3)
  }else if(name==='feeds'){
   const z=Math.min(W/1120,H/700);
   for(let i=0;i<5;i++)await capture('feed'+i,Math.ceil(W/2+z*(-516+348*(i%3)))+1,
    Math.ceil(H/2+z*(-245+250*Math.floor(i/3)))+1,Math.floor(z*332)-3,Math.floor(z*235)-3)
  }else await capture(name)
 };
 await part('world',4);
 keys.Tab=true;keys.KeyW=true;
 await part('map',frames);
 keys.KeyW=false;
 atlas={u:.12,v:.19,scale:3.375};
 await part('zoom',frames);
 atlas=null;keys.Tab=false;
 await part('map release',1);
 Object.assign(p,{x:477,y:1730,a:.3,vx:0,vy:0});
 keys.KeyV=true;
 await part('feeds',frames);
 keys.Tab=true;
 await part('map over feeds',2);
 keys.KeyV=keys.Tab=false;
 await part('feed release',1);
 return {rows,hashes,states}
}"""


def compare(browser, args, pixels, reverse=False):
    pair = []
    errors = []
    for build in ([GAME, args.compare] if reverse else [args.compare, GAME]):
        page = open_build(browser, build)
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.bring_to_front()
        page.evaluate(INIT, False)
        data = page.evaluate(SEQUENCE, dict(frames=6 if pixels else 36, pixels=pixels))
        assert not errors, errors
        page.close()
        pair.append(data)
    if reverse:
        pair.reverse()
    a, b = pair
    for old, new in zip(a['states'], b['states'], strict=True):
        for i, (x, y) in enumerate(zip(old, new, strict=True)):
            assert x == y, ('simulation or fade changed', old[0], i)
    for old, new in zip(a['hashes'], b['hashes'], strict=True):
        if args.map_changed and old[0] in ('map', 'zoom', 'map over feeds'):
            continue
        assert old == new, ('pixels changed', old[0])
    print('Matched simulation and fade states', 'and sampled pixels' if pixels else '', flush=True)
    return pair


def run(args):
    print('Builds', [sha256(path.read_bytes()).hexdigest()[:12] for path in [args.compare, GAME]])
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=args.browser or which('chromium'),
                                         headless=not (args.output or args.require_hardware))
        graphics(browser, browser.new_browser_cdp_session(), args.require_hardware)
        compare(browser, args, True)
        if args.output:
            with args.output.open('w', newline='') as out:
                writer = csv.writer(out, lineterminator='\n')
                writer.writerow(['pair', 'view', 'frame', 'release_ms', 'candidate_ms'])
                for n in (1, 2):
                    a, b = compare(browser, args, False, n == 2)
                    for old, new in zip(a['rows'], b['rows'], strict=True):
                        x, y = old['gaps'], new['gaps']
                        print(n, old['name'], [[round(median(g), 2), round(sorted(g)[ceil(.95*len(g))-1], 2)]
                                              for g in (x, y)], flush=True)
                        for i, (one, two) in enumerate(zip(x, y, strict=True), 1):
                            writer.writerow([n, old['name'], i, round(one, 2), round(two, 2)])
        browser.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path, required=True)
    parser.add_argument('--output', type=Path, help='Also time two pairs in a focused window')
    parser.add_argument('--browser')
    parser.add_argument('--require-hardware', action='store_true')
    parser.add_argument('--map-changed', action='store_true', help='Check only world and CCTV pixels')
    run(parser.parse_args())
