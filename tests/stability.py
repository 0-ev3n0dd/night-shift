"""Exercise the packed game repeatedly in one tab. Use --compare with Step 68."""
import argparse
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

from firefight import GAME, load
from replayability import DRIVER


# Synthetic 15-minute history. Only the recorder runs during this fill.
# Move every third sentry, open a door, destroy another and remove a worker.
FILL = """([start,end])=>{
 for(let i=start;i<end;i++){
  time=i/8;
  for(let j=0;j<enemies.length;j+=3)enemies[j].a=i*.01+j;
  if(i===301)doors[0].angle+=.25;
  if(i===401)doors[1].ruined=true;
  if(i===501)civilians.shift();
  if(i===601)enemies[1].hp=0;
  capture(true)
 }
 return track.length
}"""

DEPLOY = """index=>{
 seed=78;
 let random=index+12345;
 Math.random=()=>((random=Math.imul(random,1664525)+1013904223>>>0)/4294967296);
 op=index%4;pending[op]=null;entryIndex=2;
 window.oldFloor=new WeakRef(annex.floor);window.oldAnnex=new WeakRef(annex);
 reset();mode('live');
 Object.assign(p,{x:390,y:370,a:Math.PI/2,hp:100000});
 signal(pos(p),'sight',enemies[0]);
 if(time||track.length||casings.length||particles.length||marks.length||shots.length)
  throw Error('Mission started dirty')
}"""

FIGHT = """seconds=>{
 let peak=0,scuffs=0;
 for(let i=0;i<seconds*120;i++){
  if(i%30===0){
   fragments({x:p.x+70,y:p.y,z:40},i%60?'glass':'wood',12);
   debris(p.x+70,p.y,1,0,22,'grit')
  }
  fire=i%240<100;
  if(!ammo&&!reload)loadGun();
  update(1/120);
  peak=max(peak,casings.length);scuffs=max(scuffs,marks.length);
  if(peak>caseLimit||scuffs>140||state!=='live')throw Error('Unstable firefight')
 }
 fire=false;
 frame(last+8);
 return [stats.fired,peak,scuffs,track.length,sweepBuckets.size]
}"""

# Serialize in chunks so comparison itself doesn't require a second full replay.
DIGEST = """async ()=>{
 const hashes=[];
 for(let i=0;i<track.length;i+=256){
  const block=new TextEncoder().encode(JSON.stringify(track.slice(i,i+256)));
  const hash=await crypto.subtle.digest('SHA-256',block);
  hashes.push(Array.from(new Uint8Array(hash)))
 }
 return hashes
}"""

SWEEP = """()=>{
 const initial=localSolids(0,0,15);
 for(let x=0;x<MW;x+=320)for(let y=0;y<MH;y+=320)
  for(const r of [15,360,950])localSolids(x,y,r);
 const next=localSolids(0,0,15);
 if(sweepBuckets.size>640||initial===next||!initial.length||initial.length!==next.length||
    initial.some((v,i)=>next[i]!==v))throw Error('Collision cache eviction')
}"""

REVIEW = """check=>{
 const outcome=state;
 review();replayKey('Space');
 const start=track[0].time,end=track.at(-1).time;
 for(const t of [start,(start+end)/2,end,start]){
  replayAt=t;frame(last+16);
  if(check&&replayIndexAt(t)!==track.findLastIndex(a=>a.time<=t))throw Error('Wrong sample');
  if(replayAt!==t||state!=='review')throw Error('Replay seek')
 }
 replayKey('ArrowLeft');if(replayAt!==start)throw Error('Rewind');
 replayKey('Space');frame(last+16);
 if(!(replayAt>start))throw Error('Replay stalled');
 replayKey('Escape');
 if(state!==outcome)throw Error('Return from review');
 window.retired=Object.entries({player:p,operator:security.operator,roster:security.rota,
  world:solid,history:track,pose:track[0].agents[0],case:casings[0],job,crew:civilians})
  .filter(([,value])=>value).map(([name,value])=>[name,new WeakRef(value)]);
 enterHub();frame(last+16);
 if(check&&(sweepBuckets.size||caseCells.size||caseGroups.length||caseActors.length))
  throw Error('Old collision data');
 if(state!=='hub'||track.length||casings.length||particles.length||marks.length||
    shots.length||pendingShells.length||clouds.length||civilians.length||!training)
  throw Error('Mission carried into hub')
}"""


def heap(session):
    session.send('HeapProfiler.collectGarbage')
    return round(session.send('Runtime.getHeapUsage')['usedSize']/1048576, 2)


def exercise(browser, build, check):
    page = load(browser, build)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    session = page.context.new_cdp_session(page)
    page.evaluate("()=>{muted=true;enterHub();frame(last+16)}")
    print(build.name, 'post-GC heap in MiB, hub', heap(session), flush=True)
    rows, hubs, peaks = [], [], []
    for i in range(10):
        if i < 8:
            page.evaluate(DEPLOY, i)
        if i >= 8:
            # Pair 21 from the route suite, with and without the optional assignment.
            plan = 'direct' if i == 8 else 'assignment'
            trial = page.evaluate(DRIVER, dict(site=22, plan=plan, hz=30, recover=True))
            assert trial['outcome'] == 'won', trial['outcome']
            row = [plan, trial['time'], trial['rank'], page.evaluate("track.length")]
        elif i % 4 == 0:
            assert page.evaluate(FILL, [0, 7200]) == 7200
            peaks.append(heap(session))
            if check:
                assert page.evaluate("!oldAnnex.deref()&&oldFloor.deref()===parkedFloor")
            assert page.evaluate(FILL, [7200, 7440]) == 7200
            assert page.evaluate("""()=>{
             const [a,b,c,d,e]=[60,61,161,261,361].map(i=>track[i]);
             return track[0].time===30&&a.doors[0]!==b.doors[0]&&b.doors[1]!==null&&
               c.doors[1]===null&&c.workers.length===d.workers.length+1&&
               d.agents[2][3]>0&&e.agents[2][3]===0
            }""")
            row = page.evaluate("()=>[track.length,track[0].time,track.at(-1).time]")
            print('Full replay', peaks[-1], 'after rollover', heap(session), flush=True)
        else:
            row = page.evaluate(FIGHT, 36 if i == 1 else 4)
            assert row[0] and row[1:3] == [144, 140], row
        if i == 0 and check:
            page.evaluate(SWEEP)
        if i < 8:
            page.evaluate("mode('lost')")
        rows.append((row, page.evaluate(DIGEST)))
        page.evaluate(REVIEW, check)
        hubs.append(heap(session))
        roots = page.evaluate("()=>retired.filter(([,r])=>r.deref()).map(([k])=>k)")
        print('Cycle', i+1, row, 'hub', hubs[-1], 'retained', roots, flush=True)
        if check:
            assert not roots, roots
        assert not errors, errors
    if check:
        # Allow compilation and initial cache warmup, then reject persistent growth.
        assert max(hubs[2:8]) - min(hubs[2:8]) < 3, hubs
    page.close()
    return rows, peaks, hubs


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path)
    args = parser.parse_args()
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        print('Chromium', browser.version)
        if args.compare:
            old = exercise(browser, args.compare.resolve(), False)
        new = exercise(browser, GAME, True)
        if args.compare:
            for i, (a, b) in enumerate(zip(old[0], new[0])):
                assert a == b, f'Cycle {i+1} changed replay data or simulation outcome'
            print('Matched all replay blocks and outcomes.')
            assert max(new[1]) < min(old[1])
        browser.close()
