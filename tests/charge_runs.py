"""Play each Short Fuse layout in both orders, with a fixed entry and roster per pair."""
from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor
from csv import DictWriter
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright
from replayability import DRIVER, GAME

# Select the first seed for each pair before playing any of them.
SEEDS = """base=>{
  const table=new Map();
  for(let seed=base;seed<base+3000&&table.size<siteChoices[1].length;seed++){
    let value=seed;
    const random=()=>((value=Math.imul(value,1664525)+1013904223>>>0)/4294967296);
    const id=mix(siteChoices[1],random)[0].join();
    if(!table.has(id))table.set(id,seed)
  }
  return siteChoices[1].map(s=>[s.join(),table.get(s.join())])
}"""
SUMMARY = """()=>({
  key:layoutPlan.zones.join(),a:rooms[layoutPlan.zones[0]][4],b:rooms[layoutPlan.zones[1]][4],
  safe:stats.pair.safe.join(''),aTime:targets[0].safeAt?.toFixed(2),bTime:targets[1].safeAt?.toFixed(2),
  remaining:stats.pair.margin?.toFixed(2),failure,extracted
})"""


def batch(job):
    index, workers, base = job
    results = []
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page()
        page.add_init_script("window.requestAnimationFrame=()=>0")
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.route("http://localhost/", lambda route: route.fulfill(path=GAME))
        page.goto("http://localhost/")
        pairs = page.evaluate(SEEDS, base)
        assert len(pairs) == 13
        for i, (key, seed) in enumerate(pairs):
            if i % workers != index:
                continue
            assert seed
            for first, order in enumerate(('AB', 'BA')):
                row = page.evaluate(DRIVER, dict(operation=1, plan='direct', hz=30,
                                                 pairSeed=seed, firstCharge=first))
                data = page.evaluate(SUMMARY)
                assert not errors, errors
                assert data.pop('key') == key and order.startswith(data['safe']), data
                assert (row['outcome'] == 'won') == data['extracted']
                if data['extracted']:
                    assert data['safe'] == order and data['remaining'] is not None
                if first:
                    assert row['fingerprint'] == results[-1]['fingerprint'], 'starting state changed'
                summary = {k: row[k] for k in ('entry', 'fingerprint', 'outcome', 'time', 'leg',
                                                'hp', 'shots', 'violations', 'rank')}
                results.append(dict(pair=i+1, seed=seed, order=order, **data, **summary))
                print(i+1, order, row['outcome'], row['time'], data['safe'], row['leg'], flush=True)
        browser.close()
    return results


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--workers', default=3, type=int, choices=range(1, 14))
    parser.add_argument('--base', type=int, default=65001)
    args = parser.parse_args()
    with ProcessPoolExecutor(args.workers) as pool:
        groups = pool.map(batch, [(i, args.workers, args.base) for i in range(args.workers)])
        results = sorted((r for group in groups for r in group), key=lambda r: (r['pair'], r['order']))
    assert len(results) == 26
    with args.output.open('w', newline='') as out:
        writer = DictWriter(out, fieldnames=results[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(results)
