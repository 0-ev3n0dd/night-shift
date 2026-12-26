"""Isolate the startup navigation grid and compare routes and retained JS heap."""
import argparse
from pathlib import Path
from shutil import which
from statistics import median
from tempfile import TemporaryDirectory

from playwright.sync_api import sync_playwright

from firefight import GAME


# Hold both floor rendering and the menu. This diagnostic is separate from
# full startup and deployment measurements in cold.py.
PAUSE = """
Math.random=()=>.42;
window.requestAnimationFrame=()=>0;
window.Worker=undefined;
const delay=window.setTimeout.bind(window);
window.setTimeout=(fn,...args)=>fn.name==='scheduleGround'?0:delay(fn,...args);
"""
PATHS = """()=>{
 const paths=()=>entries.map(g=>route(entryInside(g),security.desk,false).map(a=>a.i));
 const closed=paths(),panels=props.filter(r=>r.panel);
 for(const r of panels){r.ruined=true;refreshPanelRoute(r)}
 const open=paths();
 for(const r of panels){r.ruined=false;refreshPanelRoute(r)}
 const restored=paths();
 if(!closed.every(path=>path.length)||JSON.stringify(closed)!==JSON.stringify(restored))
  throw Error('Failed to restore routes');
 return [closed,open]
}"""


def measure(browser, source, destination):
    html = source.read_text()
    start, stop = 'let acousticLinks=fixedLinks;', 'const buildingLinks=fixedLinks.filter'
    assert html.count(start) == html.count(stop) == 1
    html = html.replace(start, start + 'window.gridStart=performance.now();')
    destination.write_text(html.replace(stop, 'window.gridMs=performance.now()-gridStart;' + stop))
    page = browser.new_page()
    page.add_init_script(PAUSE)
    page.route('http://localhost/', lambda route: route.fulfill(path=destination))
    page.goto('http://localhost/', timeout=90000)
    session = page.context.new_cdp_session(page)
    session.send('HeapProfiler.collectGarbage')
    heap = session.send('Runtime.getHeapUsage')['usedSize'] / 1048576
    ms, lists = page.evaluate('[gridMs,new Set(cells.map(a=>a.steps??a.links)).size]')
    paths = page.evaluate(PATHS)
    page.close()
    return (ms, lists, heap), paths


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path, required=True)
    parser.add_argument('--runs', type=int, default=2)
    args = parser.parse_args()
    if args.runs < 1:
        parser.error('Expected a positive number of pairs')
    with TemporaryDirectory() as tmp, sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        rows = [[], []]
        for run in range(args.runs):
            states = []
            for build in ([0, 1] if run % 2 == 0 else [1, 0]):
                source = [args.compare, GAME][build]
                metrics, paths = measure(browser, source, Path(tmp)/'grid.html')
                rows[build].append(metrics)
                states.append(paths)
                print(run+1, source.name, metrics, flush=True)
            assert states[0] == states[1], 'Entry paths changed'
        browser.close()
    print('Median grid ms, distinct lists referenced by cells, JS heap MiB',
          [[round(median(field), 2) for field in zip(*data)] for data in rows])
