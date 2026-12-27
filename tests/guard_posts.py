"""Compare alert posts, withdrawals and crowded thresholds against a packed release."""
import argparse
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

from firefight import GAME, load


CHECK = """()=>{
 let roll=851;
 Math.random=()=>((roll=Math.imul(roll,1664525)+1013904223>>>0)/4294967296);
 seed=78;muted=true;
 const posts=[],retreats=[],workers=[];
 let rays=0,occupancy=0,count=false;
 const view=clearView,busy=occupied;
 clearView=(...args)=>{if(count)rays++;return view(...args)};
 occupied=(...args)=>{if(count)occupancy++;return busy(...args)};
 for(let turn=0;turn<16;turn++){
  op=turn%4;pending[op]=null;
  reset();mode('live');
  // Each choice can constrain the next one. Include several guards
  // sharing an order and alternate which end of the port they watch.
  const order={},at=entryPoint(turn%entries.length);
  for(const e of enemies){
   e.order=order;e.role='anchor';e.watch=e.post=null
  }
  for(const e of enemies){
   count=true;sentryPost(e,at);count=false;
   posts.push([e.x,e.y,e.post.x,e.post.y,e.watch.x,e.watch.y]);
   if(e.id%3===0)retreats.push(withdrawal(e,at)?.map(a=>a.i)||[])
  }
  // Include both sides of doors swung beyond the closed footprint,
  // overlaps with no preferred direction and the separation boundary.
  for(let i=turn%4;i<doors.length;i+=4){
   const d=doors[i];
   orient(d,turn%2?-1.4:1.4);
   for(const offset of [-32,-31,-15,0,15,31,32]){
    const w=point(d.cx+22*d.v,d.cy-22*d.u);
    yieldWorker(w,{hp:100,x:w.x+offset,y:w.y},1/120);
    workers.push([w.x,w.y,w.mx,w.my])
   }
  }
 }
 return {posts,retreats,workers,rays,occupancy}
}"""


def run(baseline):
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        results = []
        for build in (baseline, GAME):
            page = load(browser, build)
            results.append(page.evaluate(CHECK))
            page.close()
        browser.close()
    old, new = results
    for key in ['posts', 'retreats', 'workers']:
        assert old[key] == new[key] and any(old[key]), key
        print(key, len(new[key]), 'matched')
    for key in ['rays', 'occupancy']:
        print(key, old[key], 'to', new[key])
        assert 0 < new[key] <= old[key]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path, required=True)
    run(parser.parse_args().compare)
