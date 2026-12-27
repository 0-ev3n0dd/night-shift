"""Compare the same 50 Paper Trail routes on a release and an opt-in candidate."""
import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

from replayability import DRIVER, GAME, PAIRS
from replay_report import shared_return, summarize, validate
from route_reports import REPORT


def batch(tasks, baseline, output):
    with sync_playwright() as run:
        browser = run.chromium.launch(executable_path=which("chromium"))
        errors, pages = [], []
        for index, game in enumerate([baseline, GAME]):
            page = browser.new_page()
            page.on('pageerror', lambda e: errors.append(e.stack))
            page.add_init_script("window.requestAnimationFrame=()=>0")
            page.route("http://localhost/**", lambda route, request, path=game: route.fulfill(path=path))
            page.goto("http://localhost/" + ("?playtest=1" if index else ""), timeout=120000)
            pages.append(page)
        for n, site, variant in tasks:
            for plan in ["direct", variant]:
                cfg = dict(site=site, plan=plan, recover=True, hz=30)
                previous, current = [p.evaluate(DRIVER, cfg) for p in pages]
                assert previous == current, (n, plan, [k for k in current if current[k] != previous[k]])
                data = pages[1].evaluate(REPORT)
                report = json.loads(data)
                assert len(data.encode()) < 100000
                assert report['elapsed'] == current['time']
                assert report['route']['points'][-1] == current['trace'][-1]
                assert report['extracted'] == (current['outcome'] == 'won')
                # A stalled driver leaves the mission live. Finish only after comparison.
                events = pages[1].evaluate("""()=>{
                 if(state==='live')mode('lost');
                 review();replayKey('Tab');freezeReplay=true;frame(last+16);
                 const titles=routeReview.events.map(e=>e.title);
                 replayKey('Escape');return titles
                }""")
                assert ('Extracted' in events) == report['extracted']
                assert not errors, errors
                result = dict(current, pair=n, reportBytes=len(data.encode()), points=len(report['route']['points']),
                              doorStops=len(report['blocks']), markers=len(events))
                (output/f'{n:02}-{plan}.json').write_text(json.dumps(result))
                print(n, plan, result['outcome'], result['time'], flush=True)
        browser.close()


def run(args):
    folder = args.output
    folder.mkdir(parents=True, exist_ok=False)
    tasks = [(i*5+j+1, site, plan) for i, (plan, group) in enumerate(PAIRS.items())
             for j, site in enumerate(group)]
    def builds():
        return [sha256(path.read_bytes()).hexdigest() for path in [args.compare, GAME]]
    versions = builds()
    print(versions, flush=True)
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        futures = [pool.submit(batch, tasks[i::args.jobs], args.compare, folder) for i in range(args.jobs)]
        for future in futures:
            future.result()
    assert versions == builds()
    rows = [json.loads((folder/f'{i:02}-{plan}.json').read_text())
            for i, _, variant in tasks for plan in ['direct', variant]]
    validate(rows)
    for a, b in zip(rows[::2], rows[1::2]):
        b['returnOverlapPct'] = shared_return(a, b)
    fields = ('pair', 'scenario', 'origin', 'entry', 'exit', 'plan', 'outcome', 'time', 'pickup',
              'rank', 'hp', 'rescued', 'doorStops', 'markers', 'points', 'reportBytes', 'returnOverlapPct')
    with (folder/'routes.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction='ignore', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    summarize(rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--jobs', type=int, default=3, choices=range(1, 5))
    run(parser.parse_args())
