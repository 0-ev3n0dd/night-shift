"""Export an offline desktop timing check using the current packed game."""
import argparse
from hashlib import sha256
from pathlib import Path

from pacing import DRIVE, GAME, SETUP

PANEL = """
<style>
#bench{position:fixed;inset:0;display:grid;place-items:center;background:#041019bd;
 font:16px/1.5 system-ui,sans-serif;letter-spacing:0;overflow:auto;user-select:text}
#bench[hidden]{display:none}
#bench article{width:min(620px,96vw);padding:32px;background:#091620;border:1px solid #364952;
 border-top:3px solid #68e5cc;box-shadow:0 25px 80px #0009}
#bench small{font:bold 13px monospace;letter-spacing:2px;color:#68e5cc}
#bench h2{font:bold 34px/1.1 system-ui;margin:16px 0}
#bench section{color:#c2d2da;margin:14px 0}
#bench table{width:100%;text-align:right;border-collapse:collapse;font:14px monospace}
#bench td,#bench th{border-bottom:1px solid #394b54;padding:12px 3px}
#bench tr>:first-child{text-align:left}
#bench button{position:static;display:inline-block;transform:none;border:0;background:#ffc355;
 color:#061018;cursor:pointer;padding:14px 22px;margin:10px 12px 0 0;font:bold 15px system-ui}
#bench button[hidden]{display:none}
#bench #repeat{color:#d4e7ea;background:#1b3140}
</style>
<div id="bench" hidden><article>
<small>NIGHT SHIFT &nbsp; / &nbsp; DOCK 09</small>
<h2>Desktop frame check</h2>
<section id="instructions">Three automatic scenes test rain, night vision and a ten-guard firefight.
Keep this window active and the same size until the results appear. The test is muted, runs offline and leaves your saves untouched.</section>
<section id="resolution"></section>
<table hidden><thead><tr><th>Scene</th><th>Median</th><th>p95</th><th>Longest</th></tr></thead><tbody></tbody></table>
<button id="begin">Run check</button><button id="saveBench" hidden>Save results</button>
<button id="repeat" hidden>Run again</button>
</article></div>
"""

START = """
// The exported test runs in its own memory-only profile.
const profileData=new Map();
const benchmarkStore={
 getItem:key=>profileData.get(key)??null,
 setItem:(key,value)=>profileData.set(key,String(value)),
 clear:()=>profileData.clear()
};
window.nextPaint=requestAnimationFrame.bind(window);
window.requestAnimationFrame=()=>0;
Math.random=()=>.42;
"""

RUN = """
(async()=>{
 const panel=document.getElementById('bench'),select=id=>panel.querySelector(id);
 const heading=select('h2'),message=select('#instructions'),size=select('#resolution');
 const table=select('table'),startButton=select('#begin'),save=select('#saveBench'),repeat=select('#repeat');
 const dimensions=()=>canvas.width+' × '+canvas.height+' px';
 onkeydown=onkeyup=onmousemove=onmouseup=canvas.onmousedown=null;
 panel.hidden=false;
 size.textContent=dimensions();
 addEventListener('resize',()=>{if(!startButton.hidden)size.textContent=dimensions()});
 repeat.onclick=()=>location.reload();
 startButton.onclick=async()=>{
  const resolution=dimensions(),results={resolution,unit:'ms',scenes:[]};
  panel.hidden=startButton.hidden=true;
  const check=()=>{if(resolution!==dimensions())throw Error('Window resized')};
  try{
   SCENES_FN
   table.hidden=save.hidden=false;
   save.onclick=()=>{
    const a=document.createElement('a');
    a.href=URL.createObjectURL(new Blob([JSON.stringify(results,null,2)],{type:'application/json'}));
    a.download='night-shift-frames.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)
   }
  }catch(error){
   heading.textContent='Check interrupted';
   message.textContent=error.message+'. Keep the game in the foreground at the same size and try again.'
  }
  if(ac)releaseMixer();
  panel.hidden=repeat.hidden=false
 };
})()
"""


SCENES = """
   const setup=SETUP_FN,drive=DRIVE_FN;
   for(const [name,title] of [['rain','Rain'],['night','Night vision'],['firefight','Firefight']]){
    setup(name);
    const {samples,shots,peak}=await drive(name);
    check();
    const gaps=samples.map(s=>s[0]).sort((a,b)=>a-b),n=gaps.length;
    const metrics=[(gaps[n/2-1]+gaps[n/2])/2,gaps[Math.ceil(n*.95)-1],gaps[n-1]];
    const row=table.tBodies[0].insertRow();
    for(const text of [title,...metrics.map(t=>t.toFixed(1))])row.insertCell().textContent=text;
    results.scenes.push({name,shots,peakCases:peak,median:metrics[0],p95:metrics[1],max:metrics[2],
      intervals:samples.map(s=>+s[0].toFixed(2))})
   }
   heading.textContent='Frame intervals in ms';
   message.textContent='Lower is smoother. The median is a typical interval. Five percent of intervals lasted at least as long as the p95 value.';
"""

TRANSITION_RUN = """
   lockView=()=>{};
   const init=INIT_FN,cycle=CYCLE_FN;
   results.build='BUILD_HASH';
   results.browser=navigator.userAgent;
   results.cycles=[];
   await init(false);
   while(groundJob)await new Promise(nextPaint);
   for(let i=0;i<3;i++){
    const sample=await cycle();
    check();
    results.cycles.push(sample);
    const gaps=sample.combat.gaps.slice().sort((a,b)=>a-b);
    const row=table.tBodies[0].insertRow();
    for(const value of [i+1,gaps[56].toFixed(1),sample.hubMs.toFixed(1),
                        sample.arrival.gaps[0].toFixed(1)])row.insertCell().textContent=value
   }
   heading.textContent='Transition times in ms';
   message.textContent='Combat p95 is the slowest five percent boundary. Arrival includes hub setup and the first frame. Save the report for individual intervals and canvas memory estimates.';
"""


MISSION_RUN = """
   const instrument=PROFILE_FN,init=INIT_FN,cycle=CYCLE_FN;
   results.build='BUILD_HASH';
   results.browser=navigator.userAgent;
   results.startup=boot;
   results.deployments=[];
   instrument();
   await init(false);
   while(groundJob)await new Promise(nextPaint);
   for(let index=0;index<4;index++){
    const {row}=await launchTrial(index,0);
    check();
    results.deployments.push(row);
    const line=table.tBodies[0].insertRow();
    for(const value of [row.mission,row.setup.toFixed(1),row.frame.toFixed(1),row.total.toFixed(1)])
     line.insertCell().textContent=value
   }
   // Return the briefing to the same mission and entry as the paired test.
   op=0;entryIndex=2;
   const trackStages=STAGES_FN;
   trackStages();
   results.sustained=await cycle(240);
   check();
   const gaps=results.sustained.combat.gaps.slice().sort((a,b)=>a-b);
   const typical=(gaps[119]+gaps[120])/2;
   heading.textContent='Deployment times in ms';
   message.textContent='Total includes the wait for the next refresh. The median interval over 240 combat frames was '
    +typical.toFixed(1)+' ms. Five percent of intervals took longer than '+gaps[227].toFixed(1)+' ms.';
"""


# Use the browser's animation timestamps. The fixed-delta combat tests
# cannot measure the first-minute boundary at actual wall-clock speed.
LONG_RUN = """
   lockView=()=>{};
   const init=INIT_FN,setup=SETUP_FN;
   results.build='BUILD_HASH';
   await init(false);
   while(groundJob)await new Promise(nextPaint);
   setup('firefight');muted=false;
   squall.duration=120;
   startTrial();
   const next=()=>new Promise(nextPaint);
   const begin=await next();
   let now=begin;
   last=begin;
   for(;;){
    check();
    if(state!=='live'||document.hidden||!document.hasFocus())throw Error('Window inactive');
    const elapsed=now-begin;
    goggles=elapsed%30000>=15000;lamp=!goggles;
    fire=elapsed%3000<220;
    if(!ammo&&!reload)loadGun();
    p.a=.31*sin(elapsed*.00134);
    frame(now);
    if(elapsed>=90000)break;
    now=await next()
   }
   if(!frameLog||stats.fired<10||!rainAt(p.x)||!frameLog.running)
    throw Error('Incomplete combat or audio');
   results.durationMs=frameLog.elapsed;
   results.shots=stats.fired;
   results.frameMs=frameReport();
   results.stalls=frameLog.stalls;
   results.resources=resourceReport();
   for(const [id,label] of [['first','First minute'],['later','Last 30 s'],['night','Night vision'],['gunfire','Gunfire']]){
    const data=results.frameMs[id];
    if(!data)throw Error('No samples for '+label);
    const row=table.tBodies[0].insertRow();
    for(const value of [label,data.samples,data.median,data.p95])
     row.insertCell().textContent=value
   }
   heading.textContent='90-second frame check';
   message.textContent='Intervals are in milliseconds. Lower is smoother. A value of 500 covers 500 ms or longer. Save the report for the five longest intervals of at least 50 ms in each period.';
"""


# The mission timings are finalized before a fresh Security desk scenario.
# The exported file and windowed test use the same display sequence.
DISPLAY_RUN = """
   const displays=DISPLAY_FN;
   results.displays=await displays();
   check();
   for(const [id,label] of [['mission','Desk view'],['afterMap','Back from map'],['afterCCTV','Back from CCTV']]){
    const data=results.displays.frameMs[id];
    if(!data||data.samples!==(id==='mission'?84:10))throw Error('Missing '+label+' frames');
    const row=table.tBodies[0].insertRow();
    for(const value of [label,data.samples,data.median,data.p95])
     row.insertCell().textContent=value
   }
   heading.textContent='Combat and display check';
   message.textContent='The first four rows cover 90 seconds of combat. The last three measure mission frames at Security, including the first frame after each map and camera check. Times are in milliseconds. A value of 500 means 500 ms or longer.';
"""


def transition_script(missions, long_session=False, displays=False):
    from session import INIT
    from transitions import CYCLE, STAGES

    script = LONG_RUN.replace('SETUP_FN', SETUP) if long_session else TRANSITION_RUN
    if missions:
        from loading import PROFILE
        script = MISSION_RUN.replace('PROFILE_FN', PROFILE).replace('STAGES_FN', STAGES)
    if displays:
        from repeated_views import CYCLE as DISPLAY_CYCLE
        script += DISPLAY_RUN.replace('DISPLAY_FN', DISPLAY_CYCLE)
    code = script.replace('INIT_FN', INIT).replace('CYCLE_FN', CYCLE)
    return code.replace('BUILD_HASH', sha256(GAME.read_bytes()).hexdigest())


def export(path, transitions=False, missions=False, long_session=False, displays=False):
    if displays:
        long_session = True
    if path.exists():
        raise FileExistsError(path)
    html = GAME.read_text()
    marker = 'requestAnimationFrame(frame);\n'
    before, found, after = html.rpartition(marker)
    if not found or '<script>\n\'use strict\';' not in before:
        raise ValueError('Game bootstrap changed')
    panel = PANEL
    if transitions or missions or long_session:
        if long_session:
            title = '90-second frame check'
            details = 'Compare the first minute with the last 30 seconds in a rainy firefight. Night vision switches every 15 seconds.'
            if displays:
                title = 'Combat and display check'
                details += ' Then the game checks 20 returns from the map and CCTV at Security.'
            columns = ['Period', 'Frames', 'Median', 'p95']
        elif missions:
            title = 'Mission and combat check'
            details = 'Test all four deployments and 240 frames of sustained combat.'
            columns = ['Mission', 'Setup', 'Frame', 'Total']
        else:
            title = 'Combat and hub check'
            details = 'Three runs cover combat, night vision, replay and hub returns.'
            columns = ['Run', 'Combat p95', 'Hub setup', 'Arrival']
        panel = panel.replace('Desktop frame check', title)
        panel = panel.replace('Three automatic scenes test rain, night vision and a ten-guard firefight.', details)
        panel = panel.replace('is muted', 'plays gunfire at reduced volume')
        panel = panel.replace('Scene</th><th>Median</th><th>p95</th><th>Longest', '</th><th>'.join(columns))
    startup, run = START, RUN
    if missions:
        from cold import MENU

        startup = START[:START.index('window.nextPaint')] + '(' + MENU + ')();\n'
        run = RUN.replace(' panel.hidden=false;', ''' panel.hidden=false;
 startButton.disabled=true;
 startButton.textContent='Preparing site…';
 requestAnimationFrame(frame);
 while(!boot.ready)await new Promise(nextPaint);
 message.textContent+=' Map ready in '+Math.round(boot.ready)+' ms via '+
  ('transfer' in boot?'worker':'main thread')+'. Longest menu interval '+Math.round(boot.longest)+' ms.';
 startButton.textContent='Run check';
 startButton.disabled=false;
 last=weather=0;''')
    before = before.replace("<script>\n'use strict';", panel + "<script>\n'use strict';" + startup)
    # Insert after the game markup so its original button remains first.
    script = (transition_script(missions, long_session, displays) if transitions or missions or long_session else
              SCENES.replace('SETUP_FN', SETUP).replace('DRIVE_FN', DRIVE))
    code = run.replace('SCENES_FN', script)
    html = (before + code + after).replace('localStorage.', 'benchmarkStore.')
    path.write_text(html)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--missions', action='store_true', help='Measure four deployments and sustained combat')
    modes.add_argument('--transitions', action='store_true', help='Run three audio-enabled combat and hub loops')
    modes.add_argument('--long-session', action='store_true', help='Measure 90 seconds of real refresh intervals')
    modes.add_argument('--displays', action='store_true', help='Run 90 seconds of combat then 20 display returns')
    args = parser.parse_args()
    export(args.output, args.transitions, args.missions, args.long_session, args.displays)
