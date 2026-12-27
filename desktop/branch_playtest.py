"""Build the Phase 11 browser playtest and an offline four-mission comparison."""
from argparse import ArgumentParser
from pathlib import Path
import json
from zipfile import ZipFile, ZIP_DEFLATED

parser = ArgumentParser(description=__doc__)
parser.add_argument('destination', type=Path)
root = parser.parse_args().destination.resolve()
project = Path(__file__).resolve().parents[1]
if root == project:
    parser.error('Choose a separate output directory.')
root.mkdir(exist_ok=True, parents=True)
runs = project / 'docs/step145/runs'
groups=[[json.loads((runs/f'{i}-{plan}.json').read_text()) for plan in ('direct','branch')] for i in range(4)]
html=(project/'playtest.html').read_text()
demo=root/'Mission-Routes.html'
html=html[:html.index('<header>')]+'''<header><strong>NIGHT SHIFT &nbsp; / &nbsp; DOCK 09</strong> FIELD RECORDS &nbsp; / &nbsp; 04 OPERATIONS</header>
<section>
<style>
main{padding-top:24px;max-width:1130px}
header{padding-bottom:15px}section{padding-top:20px}
nav,.routes{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
nav button{font:bold 14px/1.5 Consolas,monospace;padding:13px 5px;border:0;background:#112636;color:#b9cbd4;cursor:pointer}
button:hover,button:focus-visible{background:#214052}
button[aria-pressed=true]{color:#07121a;background:var(--gold)}
h1{font-size:clamp(28px,4vw,44px);margin-top:22px}
.routes{grid-template-columns:1fr 1fr;gap:12px;margin:20px 0 12px}
.routes div{background:#102331;border-top:2px solid currentColor;padding:13px 18px;font:700 14px/1.5 Consolas,monospace}
.routes div:first-child{color:var(--mint)}.routes div:last-child{color:var(--gold)}
.routes b{display:block;font:700 20px/1.65 Arial,sans-serif}
#detail{max-width:850px}
@media(max-width:660px){nav{grid-template-columns:1fr 1fr}.routes{grid-template-columns:1fr}}
</style>
<nav aria-label="Choose a mission"></nav>
<h1 id="heading"></h1>
<p id="detail"></p>
<div class="routes" aria-live="polite"><div></div><div></div></div>
<p id="status">Drag the time bar or jump to a decision to follow the two routes. Each pair uses the same entry, kit, doors and starting roster. These are selected scripted examples.</p>
'''+html[html.index('<div id="review"'):]
html=html[:html.index('let selection=0;')]+'''const runs='''+json.dumps(groups,separators=(',',':')).replace('<','\\u003c')+''';
const notes=[
 ['Who can prove the shipment?', 'The original case is across the port. In the second run the operator collects a paper order at Dispatch, releases Vale and takes her to the exit to verify it. Losing Vale would force a return to the case.'],
 ['Where should the clock start?', 'Run 1 clears A first. Run 2 syncs A, disarms B first and picks up the tools for a remote finish at Security. This preserves the radio log in chapter two, but the detour leaves the operator with just 12 HP.'],
 ['Who stays on the line?', 'Run 1 stays with the relay. Run 2 uses a recovered Terminal card at Dispatch to keep the upload running on the way back. Breaking contact forfeits the uninterrupted voice trace.'],
 ['How many guards will stand down?', 'Run 1 ends in the field. In run 2 the operator searches for a Security card and the duty roster. Nine guards comply with the broadcast. The operator still has to clear the others.']
];
function show(i){
 clearRoutes();
 const selected=runs[i];
 document.querySelectorAll('nav button').forEach((button,j)=>button.setAttribute('aria-pressed',String(i===j)));
 document.querySelector('#heading').textContent=notes[i][0];
 document.querySelector('#detail').textContent=notes[i][1];
 document.querySelectorAll('.routes div').forEach((el,j)=>{
  const r=selected[j],line=document.createElement('b');
  el.textContent='0'+(j+1)+'   /   '+r.approach.toUpperCase();
  line.textContent=(r.rank?'Rank '+r.rank:r.outcome)+'   ·   '+r.elapsed.toFixed(2)+' s   ·   '+Math.ceil(r.health)+' HP';
  el.append(line)
 });
 routeReview(selected)
}
runs.forEach(([r],i)=>{
 const button=document.createElement('button');
 button.textContent='0'+(i+1)+'   '+r.operation;
 button.onclick=()=>show(i);document.querySelector('nav').append(button)
});
show(0)
</script>
</html>'''
demo.write_text(html.replace('Night Shift · Dock 09 playtest','Night Shift · Mission routes'))
guide="""NIGHT SHIFT   /   MISSION BRANCHES   /   PHASE 11

Extract this folder. Open index.html in a desktop browser and use Mission
Select. Operator 01 has immediate access to all four missions. Choose
02 or 03 to carry evidence and consequences through The Salvage List.

WASD moves. Aim with the mouse. Tap F to use the current action, or
hold F for the wheel when there are several choices. Tab shows the map
and the ALT line. Settings lets you change keys.

Paper Trail   /   Witness
Read the paper order at Dispatch and free Vale. Keep her following you
inside X while you file the order. A CCTV snapshot alone is insufficient.
If you lose her, recover the original case.

Short Fuse   /   Remote finish
Hold at A until the reader syncs halfway, then release. Disarm B.
With a Security card or the tools, finish A remotely at Security.
Keep the desk and A powered. Either order works. B first preserves
the radio log for the next chapter when you extract. Cutting power
in the first room before disarming there silences the initial alarm.

Open Channel   /   Forward
Get five seconds of relay data. Use a Terminal or Security card to
forward from Dispatch. You can leave during the upload. If power goes
out, restore it or head back to the relay. To identify the buyer in
chapter three, stay at the original relay without interruption.

Last Watch   /   Stand-down
Bring restraints. Secure the supervisor with double chevrons alive.
Use Security to call a stand-down. A duty roster and Security card
give you a weaker alternative. Keep the repeater online until the
message arrives. You must clear anyone who refuses.

Mission-Routes.html compares four pairs of recorded runs.
To compare your own runs, open playtest.html and choose Start Playtest.
Save a JSON report at debrief and select Repeat plan to change strategy.
The examples folder contains the eight recorded reports.

Use Operators to export a save before changing builds. Keep your backup
because local files, browser profiles and the live site use separate storage.
"""
(root/'index.html').write_bytes((project/'index.html').read_bytes())
archive = root/'Night-Shift-Branches.zip'
with ZipFile(archive, 'w', compression=ZIP_DEFLATED) as z:
    z.writestr('START.txt', guide)
    for path in [project/'index.html', project/'playtest.html', demo]:
        z.write(path, path.name)
    for path in sorted(runs.glob('*.json')):
        z.write(path, 'examples/'+path.name)
print(archive)
