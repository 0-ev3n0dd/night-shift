"""Package the game and Paper Trail comparisons for current and historical routes."""
from argparse import ArgumentParser
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

project = Path(__file__).resolve().parents[1]
study = project / 'docs/step154'
parser = ArgumentParser(description=__doc__)
parser.add_argument('destination', type=Path)
out = parser.parse_args().destination.resolve()
if out == project:
    parser.error('Choose a separate output directory.')
out.mkdir(exist_ok=True, parents=True)
routes = {
    'direct': ['Original case', 'Cross the port to the Export Terminal and return with the original.'],
    'branch': ['Vale', 'Collect the Dispatch order. Free Vale and bring her to X to sign it.'],
    'ledger': ['Flagged ledger', 'Copy the ledger during an alert. Take the flagged file to Customs for verification.'],
    'offline': ['Offline ledger', 'Cut the Security repeater before using the Admin reader. The export leaves no network trace.'],
    'clerk': ['Freight clerk', 'Bring the Dispatch order to Receiving. Gain the clerk’s cooperation and keep the signer alive.'],
}
for key, info in routes.items():
    info.append(json.loads((study / 'runs' / f'75336-{key}.json').read_text()))
discovery = project / 'docs/step168'
contacts = {
    'loader': ['Take the worker along', 'The worker fled under fire. The operator matched the case at B and reached Distribution.'],
    'rendezvous': ['Arrange a meeting', 'The worker waited in Receiving and identified the seal. Lockdown moved X to Export east.'],
}
for key, info in contacts.items():
    info.append(json.loads((discovery / 'runs' / f'75332-{key}.json').read_text()))
viewer = (project / 'playtest.html').read_text()
header = """<header><strong>NIGHT SHIFT &nbsp; / &nbsp; DOCK 09</strong>FIELD RECORDS &nbsp; / &nbsp; PHASE 12</header>
<section>
<style>
main{padding-top:24px;max-width:1130px}
header{padding-bottom:14px}section{padding-top:18px}
h1{font-size:clamp(27px,4.2vw,45px);margin-top:12px}
.pairs{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:18px 0}
.pairs label{min-width:0;background:#102331;border-top:2px solid currentColor;padding:12px 18px;color:var(--mint)}
.pairs label+label{color:var(--gold)}
.pairs select{background:#091a25;color:inherit;font:bold 18px Arial;padding:8px;border:1px solid #3c5565;width:100%}
.pairs b{display:block;margin-top:12px;font:700 15px/1.5 Consolas,monospace}
.pairs p{font-size:15px;line-height:1.45;margin:5px 0}
@media(max-width:630px){.pairs{grid-template-columns:1fr}}
</style>
<small>01 &nbsp; / &nbsp; PAPER TRAIL</small>
<h1>Five recorded routes · Step 154</h1>
<p id="status">Choose two approaches. Drag the timeline to compare decisions on the same shift.
These historical runs predate the investigation. The current game requires corroboration even on the original case route.</p>
<div class="pairs">
<label><select aria-label="First strategy"></select><b></b><p></p></label>
<label><select aria-label="Second strategy"></select><b></b><p></p></label>
</div>
"""
script = """
const choices=Array.from(document.querySelectorAll('.pairs select'));
function comparePaper(){
 clearRoutes();
 const reports=choices.map((select,i)=>{
  for(const option of select.options)option.disabled=option.value===choices[1-i].value;
  const [,text,r]=catalog[select.value];
  select.nextElementSibling.textContent='0'+(i+1)+'   /   '+r.elapsed.toFixed(2)+' s   ·   '+Math.ceil(r.health)+' HP   ·   Rank '+r.rank;
  select.parentElement.querySelector('p').textContent=text;
  return r
 });
 routeReview(reports)
}
for(const [i,s] of choices.entries()){
 for(const [key,[name]] of Object.entries(catalog))s.add(new Option(name,key));
 s.selectedIndex=i?Object.keys(catalog).length-1:0;
 s.onchange=comparePaper
}
comparePaper();
if(Object.keys(catalog).length===2){
 for(const s of choices){
  const title=document.createElement('strong');
  title.textContent=catalog[s.value][0];s.replaceWith(title)
 }
}
</script>
</html>"""
html = viewer[:viewer.index('<header>')] + header + viewer[viewer.index('<div id="review"'):viewer.index('let selection=0;')]


def comparison(page, catalog, name):
    data = json.dumps(catalog, separators=(',', ':')).replace('<', '\\u003c')
    demo = out / name
    demo.write_text(page.replace('Night Shift · Dock 09 playtest', 'Night Shift · Paper Trail routes')
                    + 'const catalog=' + data + ';' + script)
    return demo


demo = comparison(html, routes, 'Paper-Trail-Routes.html')
meeting = html.replace('Five recorded routes · Step 154', 'One witness, two outcomes')
meeting = meeting.replace('Choose two approaches. Drag the timeline to compare decisions on the same shift.',
                          'Both operators opened at West Transfer. Both heard the same tip at 15.63 seconds.')
meeting = meeting.replace('These historical runs predate the investigation. The current game requires corroboration even on the original case route.',
                          'Drag the time bar to follow the two simulated runs from that decision.')
example = comparison(meeting, contacts, 'Paper-Trail-Witness.html')
(out / 'index.html').write_bytes((project / 'index.html').read_bytes())
with ZipFile(out / 'Paper-Trail-Playtest.zip', 'w', compression=ZIP_DEFLATED) as z:
    campaign = (project / 'docs/step158/README.md').read_text()
    z.writestr('Campaign.md', campaign.replace('../step154/README.md', 'Step154.md'))
    current = project / 'docs/step167'
    z.writestr('README.md', (current / 'README.md').read_text())
    z.write(discovery / 'README.md', 'step168/README.md')
    for path in sorted(discovery.glob('*.csv')):
        z.write(path, 'step168/' + path.name)
    for path in sorted((discovery / 'runs').glob('*.json')):
        z.write(path, 'step168/runs/' + path.name)
    z.writestr('Step154.md', (study / 'README.md').read_text().replace('](runs/)', '](examples/)'))
    z.write(current / 'investigation.csv', 'investigation.csv')
    for path in sorted((current / 'runs').glob('*.json')):
        z.write(path, 'runs/' + path.name)
    z.writestr('START.txt', """NIGHT SHIFT   /   PAPER TRAIL

Extract this folder and open index.html in a desktop browser.
Choose Mission Select, Paper Trail. Tab shows the map and current leads.
F interacts. Hold it to choose from the wheel when several actions overlap.
Operator 01 offers unrestricted practice. Operators 02 and 03 have careers.
Back up your operator before switching builds. Saves belong to each browser.

After your first attempt, open Paper-Trail-Witness.html to see how a
worker's testimony can change the route. See step168/README.md for details.
Open Paper-Trail-Routes.html to compare five historical runs offline.
Open playtest.html to record and compare your own attempts.
To compare two earlier examples, choose both files starting with 75338
in the runs folder. The 75337 pair shows an extraction change.
Read README.md after your first attempt. See investigation.csv for current trials.
Step154.md and paper.csv describe the earlier release.
See Campaign.md for Short Fuse, Open Channel and Last Watch.
""")
    for path in [project / 'index.html', project / 'playtest.html', demo, example, study / 'paper.csv']:
        z.write(path, path.name)
    for path in sorted((study / 'runs').glob('*.json')):
        z.write(path, 'examples/' + path.name)
