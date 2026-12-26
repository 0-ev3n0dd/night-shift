"""Trace Chromium surface creation and renderer drawing across refresh boundaries."""
import argparse
import json
from bisect import bisect_right
from hashlib import sha256
from pathlib import Path
from shutil import which
from statistics import median
from time import monotonic

from playwright.sync_api import sync_playwright

from transitions import CYCLE, GAME, INIT, graphics

# Keep these measurements separate from the untraced paired timing runs.
CATEGORIES = ('blink.user_timing,blink,cc,blink.graphics,disabled-by-default-skia,'
              'disabled-by-default-devtools.timeline')
MARKS = """()=>{
 const context=HTMLCanvasElement.prototype.getContext;
 let first=true;
 HTMLCanvasElement.prototype.getContext=function(kind,...args){
  const g=context.call(this,kind,...args);
  if(first&&this.width===12000&&this.height===6800&&kind==='2d'){
   first=false;
   const fill=g.fillRect;
   g.fillRect=function(...dims){
    delete g.fillRect;
    performance.mark('ns-allocation');
    fill.call(g,...dims);
    performance.mark('ns-filled')
   }
  }else if(first&&this.width===12000&&this.height===6800&&kind==='bitmaprenderer'&&g){
   first=false;
   const transfer=g.transferFromImageBitmap;
   g.transferFromImageBitmap=function(image){
    delete g.transferFromImageBitmap;
    performance.mark('ns-transfer');
    transfer.call(g,image);
    performance.mark('ns-transferred')
   }
  }
  return g
 };
 window.nextPaint=requestAnimationFrame.bind(window);
 window.requestAnimationFrame=()=>0;
 Math.random=()=>.42
}"""
FRAMES = """()=>{
 const raw=frame,present=presentFrame;
 frame=now=>{
  performance.mark('ns-start');
  raw(now);
  performance.mark('ns-end')
 };
 window.presentFrame=async dt=>{
  await present(dt);
  performance.mark('ns-refresh')
 }
}"""


def trace(page, action):
    session = page.context.new_cdp_session(page)
    events, complete = [], []

    def receive(batch):
        for e in batch['value']:
            name = e['name']
            if name.startswith('ns-') or ('dur' in e and (
                    name.startswith(('void SkCanvas::draw', 'Canvas2DResourceProvider::'))
                    or name in ('Commit', 'CanvasRenderingContext2D::FinalizeFrame'))):
                events.append((e['pid'], e['tid'], name, e['ts'], e.get('dur', 0)))

    session.on('Tracing.dataCollected', receive)
    session.on('Tracing.tracingComplete', lambda event: complete.append(event))
    session.send('Tracing.start', {'categories': CATEGORIES, 'transferMode': 'ReportEvents'})
    try:
        result = action()
    finally:
        session.send('Tracing.end')
        deadline = monotonic() + 30
        while not complete and monotonic() < deadline:
            page.wait_for_timeout(50)
        session.detach()
    assert complete and not complete[0].get('dataLossOccurred'), 'Incomplete trace'
    thread = next(e[:2] for e in events if e[2].startswith('ns-'))
    return result, sorted((ts, name, duration) for pid, tid, name, ts, duration in events
                          if (pid, tid) == thread)


def summarize(events, frames=60):
    starts = [ts for ts, name, _ in events if name == 'ns-start']
    ends = [ts for ts, name, _ in events if name == 'ns-end']
    refresh = [ts for ts, name, _ in events if name == 'ns-refresh']
    # First frame is deployment. Replay and hub frames follow combat.
    assert len(starts) == len(ends) == len(refresh) and len(starts) > frames+1
    rows = []
    for i in range(1, frames+1):
        assert starts[i] <= ends[i] <= refresh[i]
        rows.append(dict(callback=(ends[i]-starts[i])/1000, remainder=(refresh[i]-ends[i])/1000,
                         drawing=0, deferred=0, commit=0, finalize=0))
    # Count the union of Skia draw spans, excluding nested primitives.
    last = 0
    for ts, name, duration in events:
        i = bisect_right(starts, ts)-1
        if i < 1 or i > frames or ts >= refresh[i]:
            continue
        row = rows[i-1]
        stop = min(ts+duration, refresh[i])
        if name.startswith('void SkCanvas::draw'):
            start = max(ts, last)
            row['drawing'] += max(0, min(stop, ends[i])-start)/1000
            row['deferred'] += max(0, stop-max(start, ends[i]))/1000
            last = max(last, stop)
        if name in ('Commit', 'CanvasRenderingContext2D::FinalizeFrame'):
            row['commit' if name == 'Commit' else 'finalize'] += max(0, stop-max(ts, ends[i]))/1000
    return rows


def sample(browser, path):
    page = browser.new_page(viewport={'width': 1280, 'height': 720})
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.add_init_script('('+MARKS+')()')
    page.route('http://localhost/', lambda route: route.fulfill(path=path))

    def startup():
        page.goto('http://localhost/', timeout=120000)
        page.wait_for_function('!groundJob', polling=50, timeout=90000)

    _, boot = trace(page, startup)
    step, first, last = ('fill', 'ns-allocation', 'ns-filled')
    if any(name == 'ns-transferred' for _, name, _ in boot):
        step, first, last = ('transfer', 'ns-transfer', 'ns-transferred')
    start = next(t for t, name, d in boot if name == first)
    end = next(t for t, name, d in boot if name == last)
    surfaces = [d/1000 for t, name, d in boot
                if name.endswith('::CreateSkSurface') and start <= t <= end]
    page.bring_to_front()
    page.evaluate(INIT, False)
    page.evaluate(FRAMES)
    cycle, events = trace(page, lambda: page.evaluate(CYCLE, 60))
    rows = summarize(events)
    assert not errors, errors
    page.close()
    print(path.name, step, 'surface creation, median stages', (end-start)/1000, surfaces,
          {k: round(median(row[k] for row in rows), 3) for k in rows[0]}, flush=True)
    return dict(build=sha256(path.read_bytes()).hexdigest(), **{step: (end-start)/1000},
                surfaces=surfaces, frames=rows), cycle['scene']


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--browser')
    parser.add_argument('--require-hardware', action='store_true')
    args = parser.parse_args()
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=args.browser or which('chromium'), headless=False)
        device = graphics(browser, browser.new_browser_cdp_session(), args.require_hardware)
        old, state = sample(browser, args.compare)
        new, other = sample(browser, GAME)
        assert state == other, 'combat state diverged'
        args.output.write_text(json.dumps(dict(device=device, pair=[old, new]), indent=2))
        browser.close()
