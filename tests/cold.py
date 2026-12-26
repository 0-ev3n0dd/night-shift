"""Start each mission in a new Chromium process and measure the first live refresh."""
import argparse
import json
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from shutil import which
from statistics import median
from threading import Thread

from playwright.sync_api import sync_playwright

from loading import GAME, INIT, PROFILE, graphics


# Run the real menu while the bake runs. Pause its loop only after both
# builds have a complete ground so a fast menu cannot hide deferred work.
MENU = """()=>{
 const paint=requestAnimationFrame.bind(window);
 window.nextPaint=paint;
 Math.random=()=>.42;
 window.boot={menu:0,ready:0,longest:0,frames:0};
 // Observe timer callbacks without forcing a pixel readback or changing
 // when the next batch is scheduled. Chromium can rasterize after return.
 const timer=window.setTimeout.bind(window);
 Object.assign(boot,{batches:0,firstBatch:0,longestBatch:0,laterBatch:0,work:0});
 window.setTimeout=(fn,ms,...args)=>{
  if(fn.name!=='scheduleGround')return timer(fn,ms,...args);
  return timer(()=>{
   const start=performance.now();
   fn(...args);
   const duration=performance.now()-start;
   if(!boot.batches++)boot.firstBatch=duration;
   else boot.laterBatch=Math.max(boot.laterBatch,duration);
   boot.longestBatch=Math.max(boot.longestBatch,duration);
   boot.work+=duration
  },ms)
 };
 // Measure the first request for the full facility surface and the first
 // opaque draw separately. Neither timer forces a graphics synchronization.
 const context=HTMLCanvasElement.prototype.getContext;
 HTMLCanvasElement.prototype.getContext=function(kind,...args){
  if(kind!=='2d'||this.width!==12000||this.height!==6800||boot.contextAt!==undefined)
   return context.call(this,kind,...args);
  boot.contextAt=performance.now();
  const g=context.call(this,kind,...args),fill=g.fillRect;
  boot.context=performance.now()-boot.contextAt;
  g.fillRect=function(x,y,w,h){
   delete g.fillRect;
   if(x||y||w!==12000||h!==6800)throw Error('Unexpected first map draw');
   const start=performance.now();
   fill.call(this,x,y,w,h);
   boot.fill=performance.now()-start
  };
  return g
 };
 let previous;
 window.requestAnimationFrame=fn=>{
   if(fn.name!=='frame')return paint(fn);
   if(boot.ready)return 0;
   return paint(now=>{
    if(boot.ready)return;
    const start=performance.now();
    fn(now);
    const end=performance.now();
    if(!boot.menu){boot.menu=end;boot.menuDraw=end-start}
    if(previous)boot.longest=Math.max(boot.longest,end-previous);
    previous=end;boot.frames++;
    if(typeof groundJob==='undefined'||!groundJob)boot.ready=end
   })
 }
}"""


def measure(runner, args, url, index):
    browser = runner.chromium.launch(executable_path=args.browser or which('chromium'), headless=False)
    try:
        info = graphics(browser, browser.new_browser_cdp_session(), args.require_hardware)
        page = browser.new_page(viewport={'width': 1280, 'height': 720})
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.add_init_script('('+MENU+')()')
        page.goto(url, timeout=90000)
        page.bring_to_front()
        page.wait_for_function('boot.ready', polling=50, timeout=60000)
        startup = page.evaluate('boot')
        assert 'fill' in startup and startup['batches'], startup
        page.evaluate('last=weather=0')
        page.evaluate(PROFILE)
        page.evaluate(INIT, False)
        result = page.evaluate('i=>launchTrial(i,0)', index)
        assert not errors, errors
        return info, dict(**startup, **result['row']), result['stateKey']
    finally:
        browser.close()


def run(args):
    builds = [args.compare.read_bytes(), GAME.read_bytes()]

    # Only serve the two packed HTML documents on an ephemeral loopback port.
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path not in ('/0', '/1'):
                self.send_error(404)
                return
            content = builds[int(self.path[-1])]
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(content)))
            self.end_headers()
            self.wfile.write(content)

        def log_message(self, *args):
            pass

    rows = []
    report = dict(builds=[sha256(data).hexdigest() for data in builds], rows=rows)
    with ThreadingHTTPServer(('127.0.0.1', 0), Handler) as server, sync_playwright() as runner:
        Thread(target=server.serve_forever, daemon=True).start()
        for turn in range(args.runs):
            for index in range(4):
                states = []
                for build in ((0, 1) if (turn+index) % 2 == 0 else (1, 0)):
                    url = f'http://127.0.0.1:{server.server_port}/{build}'
                    info, row, state = measure(runner, args, url, index)
                    assert report.setdefault('device', info) == info
                    rows.append(dict(build=build, pair=turn+1, **row))
                    states.append(state)
                    print(build, row['mission'], [round(row[k], 1) for k in
                          ('menu', 'ready', 'longest', 'setup', 'simulation', 'frame', 'wait', 'total')], flush=True)
                assert states[0] == states[1], ('deployment diverged', index)
                args.output.write_text(json.dumps(report, indent=2))
        server.shutdown()
    for key in ('menu', 'menuDraw', 'ready', 'longest', 'context', 'fill',
                'firstBatch', 'laterBatch', 'setup', 'simulation', 'frame', 'wait', 'total'):
        print(key, [round(median(row[key] for row in rows if row['build'] == b), 2) for b in (0, 1)])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path, required=True)
    parser.add_argument('--browser')
    parser.add_argument('--require-hardware', action='store_true')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--runs', type=int, default=1)
    args = parser.parse_args()
    if args.runs < 1:
        parser.error('Use at least one run')
    run(args)
