"""Compare guard patrols, first simulation ticks and repeated deployment costs without drawing."""
import argparse
import json
from hashlib import sha256
from pathlib import Path
from shutil import which
from statistics import median

from playwright.sync_api import sync_playwright

from rendering import GAME, open_build

INIT = """()=>{
 muted=true;
 const squad=rollSquad;
 let squadMs=0;
 rollSquad=()=>{
  const start=performance.now(),guards=squad();
  squadMs=performance.now()-start;
  return guards
 };
 window.cpuTrial=async ([index,turn])=>{
  let rng=67+turn,calls=0;
  Math.random=()=>{calls++;return (rng=Math.imul(rng,1664525)+1013904223>>>0)/4294967296};
  localStorage.clear();lastOrders.length=lastSites.length=0;
  seed=78;op=index;pending[op]=null;chooseEntry((turn+2)%entries.length);
  brief(index);mode('ready');openGear(false);
  const start=performance.now();
  reset();mode('live');
  const ready=performance.now();
  for(let tick=0;tick<6;tick++)update(1/120);
  const end=performance.now();
  if(!enemies.length||state!=='live'||!calls)throw Error('Empty mission');
  const key=JSON.stringify([rng,calls,seed,layoutPlan.zones,targets,job.id,p.x,p.y,p.a,near?.x,near?.y,
   enemies.map(g=>[g.x,g.y,g.a,g.loop,g.home,g.task,g.traits,g.loadout.gun.name,g.rounds,g.alert,g.duck]),
   doors.map(d=>d.access),civilians.map(w=>[w.x,w.y,w.task]),
   fixtures.map(f=>[f.kind,f.zone,f.x,f.y,f.mount,f.code]),
   circuits.map(c=>[c.panel.code,c.lamps.map(f=>fixtures.indexOf(f))])]);
  const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(key))));
  return {hash,mission:ops[index][0],turn,calls,guards:enemies.length,squad:squadMs,
    setup:ready-start,simulation:end-ready,total:end-start}
 }
}"""


def compare(browser, paths, runs):
    pages = [open_build(browser, path) for path in paths]
    errors = []
    for page in pages:
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.evaluate(INIT)
    rows = []
    for turn in range(runs):
        for slot in range(4):
            mission = (turn + slot) % 4
            states = []
            for i in ([0, 1] if (slot+turn//4) % 2 == 0 else [1, 0]):
                data = pages[i].evaluate('args=>cpuTrial(args)', [mission, turn])
                states.append(data.pop('hash'))
                rows.append(dict(build=i, **data))
            assert not errors, errors
            assert states[0] == states[1], (mission, turn, 'deployment diverged')
    for page in pages:
        page.close()
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path, required=True)
    parser.add_argument('--build', type=Path, default=GAME)
    parser.add_argument('--runs', type=int, default=24)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if args.runs < 1:
        parser.error('Use at least one round')
    paths = [args.compare, args.build]
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        rows = compare(browser, paths, args.runs)
        report = dict(browser=browser.version, builds=[sha256(p.read_bytes()).hexdigest() for p in paths], rows=rows)
        args.output.write_text(json.dumps(report, indent=2))
        print(len(rows)//2, 'matched pairs')
        for field in ('squad', 'setup', 'simulation', 'total'):
            print(field, [round(median(r[field] for r in rows if r['build']==i), 2) for i in (0, 1)])
        browser.close()
