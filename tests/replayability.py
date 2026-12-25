"""Run the Phase 5C matched trials against a packed build in headless Chromium."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

# Fixed room IDs span the west terminal and each remote district. No outcome filters.
PAIRS = {
    "west": [0, 16, 51, 84, 96],
    "power": [8, 14, 18, 20, 65],
    "late": [10, 17, 47, 72, 92],
    "walk": [6, 15, 44, 64, 90],
    "rescue": [22, 19, 53, 68, 77],
}
GAME = Path(__file__).resolve().parents[1] / "index.html"
DRIVER = Path(__file__).with_suffix(".js").read_text()


def batch(jobs, out, hz):
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which("chromium"))
        page = browser.new_page()
        page.add_init_script("window.requestAnimationFrame=()=>0")
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.route("http://localhost/", lambda route: route.fulfill(path=GAME))
        page.goto("http://localhost/")
        if jobs[0][0] == 1:
            port = page.evaluate("""()=>({
              rooms,footprints,props:props.map(a=>[a.x,a.y,a.w,a.h,+(a.type==='wall')]),
              doors:doors.map(a=>[a.x,a.y,a.w,a.h]),
              entries:Object.fromEntries(entryNames.map((name,i)=>[name,pos(entryPoint(i))])),
              sites:sitePool,districts:districts.map(a=>[a.title,...a.bounds])
            })""")
            (out / 'port.json').write_text(json.dumps(port))
        for i, case, variant in jobs:
            pair = []
            for plan in ["direct", variant]:
                run = page.evaluate(DRIVER, {"site": case, "plan": plan, "hz": hz})
                if errors:
                    raise RuntimeError(errors)
                pair.append(dict(pair=i, **run))
                print(i, case, plan, run["outcome"], run["time"], run["hp"], flush=True)
            if pair[0]["fingerprint"] != pair[1]["fingerprint"]:
                raise ValueError(f"Unmatched start at site {case}")
            (out / f"pair-{i:02}.json").write_text(json.dumps(pair))
        browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--jobs", type=int, choices=range(1, 9), default=3)
    parser.add_argument("--hz", type=int, choices=[30, 60, 120], default=30)
    parser.add_argument("--pair", type=int, choices=range(1, 26), help="Run a single pair")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    jobs = [(i*5+j+1, site, plan) for i, (plan, sites) in enumerate(PAIRS.items())
            for j, site in enumerate(sites)]
    if args.pair:
        jobs = [jobs[args.pair-1]]
    build = sha256(GAME.read_bytes()).hexdigest()
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        futures = [pool.submit(batch, jobs[k::args.jobs], args.output, args.hz)
                   for k in range(min(len(jobs), args.jobs))]
        for future in futures:
            future.result()
    runs = [r for i, _, _ in jobs
            for r in json.loads((args.output / f"pair-{i:02}.json").read_text())]
    if build != sha256(GAME.read_bytes()).hexdigest():
        raise ValueError("Build changed during assessment")
    data = dict(build=build, runs=runs)
    if args.pair:
        print("Validated one matched pair.")
    else:
        data['port'] = json.loads((args.output / 'port.json').read_text())
        (args.output / "runs.json").write_text(json.dumps(data))
