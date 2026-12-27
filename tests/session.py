"""Run a windowed, audio-enabled session and record refresh gaps and resource counts."""
import argparse
import json
from hashlib import sha256
from pathlib import Path
from shutil import which
from statistics import median
from time import monotonic

from playwright.sync_api import sync_playwright

from rendering import GAME, SETUP, open_build
from replayability import DRIVER


INIT = """async baseline=>{
 muted=false;mixVolume=.15;enterHub();beginAudio();await ac.resume();
 const meter=ac.createAnalyser(),samples=new Float32Array(1024);
 master.connect(meter);
 // Keep the Step 69 sound generator from changing the route driver's random stream.
 if(baseline){
  const original=playVoice;
  let stream=771;
  playVoice=(...args)=>{
   const previous=Math.random,old=seed;
   Math.random=()=>((stream=Math.imul(stream,1664525)+1013904223>>>0)/4294967296);
   try{original(...args)}finally{Math.random=previous;seed=old}
  }
 }
 const next=()=>new Promise(resolve=>nextPaint(()=>resolve(performance.now())));
 let gaps,prev,high,voices,started;
 window.startSample=async()=>{
  gaps=[];high=voices=0;started=ac.currentTime;prev=await next()
 };
 window.presentFrame=async dt=>{
  // Camera shake must not consume the route driver's random draws.
  const random=Math.random,old=seed;
  if(!dt)Math.random=()=>.5;
  frame(last+dt);
  if(!dt){Math.random=random;seed=old}
  const now=await next();
  gaps.push(now-prev);prev=now;
  voices=max(voices,activeSounds.size);
  meter.getFloatTimeDomainData(samples);
  for(const v of samples)high=max(high,Math.abs(v));
  if(ac?.state!=='running'||muted||!master||document.hidden||!document.hasFocus())
   throw Error('Inactive audio or window')
 };
 window.endSample=()=>{
  if(!(ac.currentTime>started&&high>0&&bed.length===6&&voices<=120))
   throw Error('Audio clock, signal, ambient loops or voice limit');
  const buffers=new Set([...audioCache.values(),...bed.map(b=>b.src.buffer),
                         ...Object.values(verb).map(v=>v.buffer)]);
  const surfaces=[canvas,map,grit,annex?.floor,mist,timberSkin];
  if(typeof grain!=='undefined')surfaces.push(grain);
  if(typeof freightSkin!=='undefined')surfaces.push(freightSkin);
  if(typeof beamSkins!=='undefined')surfaces.push(...beamSkins.filter(Boolean));
  if(typeof replayFloor!=='undefined')surfaces.push(replayFloor);
  if(typeof parkedFloor!=='undefined')surfaces.push(parkedFloor);
  return {gaps,voices,peak:high,elapsed:ac.currentTime-started,
   canvasMiB:surfaces.reduce((n,v)=>v?n+v.width*v.height*4:n,0)/1048576,
   pcmMiB:[...buffers].reduce((n,b)=>n+b.length*b.numberOfChannels*4,0)/1048576,
   cache:audioCache.size,active:activeSounds.size}
 }
}"""

MISSION = """async ()=>{
 await startSample();
 const out=await (""" + DRIVER + """)({site:22,plan:'direct',hz:30,recover:true,
    present:()=>presentFrame(0)});
 if(out.outcome!=='won'||out.time!==51.73)throw Error('Mission diverged '+out.time);
 return {...endSample(),rank:out.rank,mission:time}
}"""

COMBAT = """async ()=>{
 (""" + SETUP + """)('firefight');
 muted=false;await startSample();
 for(let i=0;i<120;i++){
  fire=i%24<17;
  if(!ammo&&!reload)loadGun();
  if(i===40||i===80){goggles=!goggles;lamp=!goggles}
  p.a=.31*sin(i*.067);
  await presentFrame(50)
 }
 if(state!=='live'||stats.fired<20)throw Error('No firefight');
 const data={...endSample(),shots:stats.fired,casings:casings.length};
 mode('lost');
 return data
}"""

REVIEW = """async ()=>{
 review();await startSample();
 for(let i=0;i<45;i++)await presentFrame(40);
 const data=endSample();
 replayKey('Escape');
 if(data.active)throw Error('Mission sounds in replay');
 return data
}"""

HUB = """async ()=>{
 enterHub();await startSample();
 for(let i=0;i<20;i++)await presentFrame(32);
 if(track.length||state!=='hub')throw Error('Dirty hub');
 return endSample()
}"""


def memory(cdp):
    # Linux process residency includes unrelated resources. This is not a VRAM reading.
    totals = {}
    for process in cdp.send('SystemInfo.getProcessInfo')['processInfo']:
        kind = process['type'].lower()
        if kind not in ('renderer', 'gpu'):
            continue
        try:
            status = Path(f"/proc/{process['id']}/status").read_text()
            kb = int(status.split('VmRSS:')[1].split()[0])
            totals[kind] = totals.get(kind, 0) + kb / 1024
        except (OSError, IndexError):
            pass
    return totals


def run(args):
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'), headless=False)
        cdp = browser.new_browser_cdp_session()
        gpu = cdp.send('SystemInfo.getInfo')['gpu']
        build = args.baseline or GAME
        result = dict(build=sha256(build.read_bytes()).hexdigest(), browser=browser.version,
                      device=gpu['devices'][0]['deviceString'],
                      canvas=gpu['featureStatus']['2d_canvas'], samples=[])
        print(result, flush=True)
        page = open_build(browser, build)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.bring_to_front()
        page.evaluate(INIT, bool(args.baseline))
        start = monotonic()
        for cycle in range(args.cycles):
            for scene, script in [('combat', COMBAT), ('replay', REVIEW), ('hub', HUB),
                                  ('mission', MISSION), ('review', REVIEW), ('return', HUB)]:
                data = page.evaluate(script)
                assert not errors, errors
                if scene in ('return', 'hub'):
                    assert not data['active'], 'retained mission sounds'
                gaps = sorted(data.pop('gaps'))
                data.update(scene=scene, cycle=cycle+1, frames=len(gaps), median=median(gaps),
                            p95=gaps[(len(gaps)*95-1)//100], worst=gaps[-1],
                            rss=memory(cdp), seconds=round(monotonic()-start, 2))
                result['samples'].append(data)
                args.output.write_text(json.dumps(result, indent=2))
                print(cycle+1, scene, [round(data[k], 2) for k in
                      ('seconds','median','p95','worst','pcmMiB','canvasMiB','voices')], flush=True)
        browser.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline', type=Path, help='Previous packed Step 69 HTML')
    parser.add_argument('--cycles', type=int, default=3)
    parser.add_argument('--output', type=Path, required=True)
    options = parser.parse_args()
    if options.cycles < 1:
        parser.error('Provide at least one cycle')
    run(options)
