"""Profile seeded simulation CPU time in the packed game, excluding rendering and audio."""
from pathlib import Path
from shutil import which
import argparse
from statistics import median
from playwright.sync_api import sync_playwright


GAME = Path(__file__).resolve().parents[1] / "index.html"
FIGHT = """({index,paired,trace})=>{
  let random=12345+index;
  Math.random=()=>((random=Math.imul(random,1664525)+1013904223>>>0)/4294967296);
  op=Math.max(0,index);pending[op]=null;
  if(paired){
    // Isolated test contexts: remove last-order rotation and seed both streams.
    localStorage.clear();lastOrders.length=lastSites.length=0;seed=78
  }
  reset();mode('live');
  Object.assign(p,{x:390,y:370,a:Math.PI/2,hp:100000});
  [[770,390],[450,670]].forEach(([x,y],i)=>{
    Object.assign(enemies[i],{x,y,a:atan2(p.x-x,y-p.y),memory:pos(p)})
  });
  signal(pos(p),'sight',enemies[0]);
  const times=[],samples=[];
  for(let batch=0;batch<60;batch++){
    const begin=performance.now();
    for(let step=0;step<24;step++){
      fire=batch%5<3;
      if(!ammo&&!reload)loadGun();
      update(1/120)
    }
    times.push(performance.now()-begin);
    if(trace)samples.push(JSON.stringify([
      time,seed,random,p.hp,ammo,stats.fired,stats.hits,detected,tagAlarm?.remaining,
      enemies.map(g=>[g.hp,g.x,g.y,g.a,g.task,g.role,g.rounds,g.path?.length,g.path?.[0]?.i]),
      civilians.map(w=>[w.hp,w.x,w.y,w.task]),doors.map(d=>[d.turn,d.access,d.ruined]),
      traffic.truck?.y,casings.map(b=>[b.x,b.y,b.h,b.asleep]),shots.length
    ]))
  }
  if(state!=='live'||stats.fired<30||!Number.isFinite(p.hp))throw Error('Invalid firefight');
  times.sort((a,b)=>a-b);
  return [ops[op][0],stats.fired,p.hp,times.reduce((a,b)=>a+b),times[56],samples]
}"""


def load(browser, path):
    page = browser.new_page()
    page.add_init_script("window.requestAnimationFrame=()=>0")
    page.route("http://localhost/", lambda route: route.fulfill(path=path))
    page.goto("http://localhost/", timeout=120000)
    return page


def simulate(page, paired=False, trace=False):
    results = []
    for index in range(-1, 4):
        row = page.evaluate(FIGHT, dict(index=index, paired=paired, trace=trace))
        if index >= 0:
            results.append(row)
    return results


def compare(browser, baseline, runs):
    pages = [load(browser, path) for path in [baseline, GAME]]
    # Compare precise state in a separate pass. Keep serialization and its
    # garbage collection out of the measurement runs.
    reference, candidate = [simulate(page, True, True) for page in pages]
    for old, new in zip(reference, candidate):
        for i, (a, b) in enumerate(zip(old[5], new[5])):
            if a != b:
                raise AssertionError(f"{old[0]} diverged after {(i+1)*24} ticks")
    print("Matched 240 simulation snapshots across four missions.", flush=True)
    totals = [[], []]
    for turn in range(runs):
        for build in ([0, 1] if turn % 2 == 0 else [1, 0]):
            rows = simulate(pages[build], True)
            assert [row[:3] for row in rows] == [row[:3] for row in reference]
            totals[build].append(rows)
            print(turn + 1, ['release', 'candidate'][build],
                  [round(r[3], 1) for r in rows], flush=True)
    for i in range(4):
        values = [median(r[i][metric] for r in builds)
                  for metric in (3, 4) for builds in totals]
        print(reference[i][0], "median totals and median batch p95 (ms)",
              [round(x, 1) for x in values])
    print("Median combined (ms)", [round(median(sum(r[3] for r in run) for run in builds), 1)
                                   for builds in totals])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--profile', action='store_true')
    modes.add_argument('--compare', type=Path, help='Path to previous packed HTML')
    parser.add_argument('--runs', type=int, default=3, help='Paired measurement rounds')
    args = parser.parse_args()
    if args.runs < 1:
        parser.error("At least one measurement round is required")
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which("chromium"))
        if args.compare:
            compare(browser, args.compare, args.runs)
        else:
            page = load(browser, GAME)
            if args.profile:
                session = page.context.new_cdp_session(page)
                session.send("Profiler.enable")
                session.send("Profiler.start")
            for result in simulate(page):
                print("%s | %d shots | %d HP | %.1f ms total | %.1f ms p95 per 24 ticks" % tuple(result[:5]))
            if args.profile:
                nodes = session.send("Profiler.stop")["profile"]["nodes"]
                for node in sorted(nodes, key=lambda n: -n["hitCount"])[:15]:
                    print(node["callFrame"]["functionName"], node["hitCount"])
        browser.close()


if __name__ == '__main__':
    main()
