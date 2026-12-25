"""Observe tag sounds synchronously in selected saved trials and verify replay fidelity."""
import json
from pathlib import Path
from shutil import which
import sys

from playwright.sync_api import sync_playwright

from replayability import GAME, DRIVER

# At the end of the tick, a hearing response may already have turned into
# an alert or another task. Record the recipients at the actual sound call.
PROBE = """()=>{
  const original=disturb;
  window.samples=[];
  disturb=function(at,radius,field){
    const rate=typeof tagRate==="function"?tagRate():1;
    if(!tagAlarm||!exitZone||radius!==330+150*(rate-1))return original(at,radius,field);
    const hear=field||acousticField(at);
    const live=enemies.filter(available);
    const reached=live.filter(g=>hear.path(g,radius).cost<=radius);
    const prior=live.map(g=>g.clues.sound);
    const sample={at:time,near:live.filter(g=>dist(at,g)<=radius).length,
      reached:reached.map(g=>[g.task,!!g.role,!!g.call,!!g.alert,g.stun>0])};
    original(at,radius,hear);
    sample.clues=live.filter((g,i)=>g.clues.sound!==prior[i]).length;
    samples.push(sample)
  }
}"""


def audit(path, pairs):
    with sync_playwright() as runner:
        browser=runner.chromium.launch(executable_path=which('chromium'))
        page=browser.new_page()
        page.add_init_script("window.requestAnimationFrame=()=>0")
        page.route("http://localhost/", lambda route:route.fulfill(path=GAME))
        page.goto("http://localhost/")
        page.evaluate(PROBE)
        for i in pairs:
            for r in json.loads((path / f"pair-{i:02}.json").read_text()):
                if not r['pings']:
                    continue
                page.evaluate('samples.length=0')
                replay=page.evaluate(DRIVER, r)
                observed=page.evaluate('samples')
                assert dict(pair=i, **replay)==r and len(observed)==r['pings'], (i,r['plan'])
                print(i,r['plan'],len(observed),'chirps',sum(s['near'] for s in observed),'near',
                      sum(len(s['reached']) for s in observed),'in range',
                      sum(s['clues'] for s in observed),'clues',flush=True)
                (path / f"audit-{i:02}-{r['plan']}.json").write_text(json.dumps(observed))
        browser.close()


if __name__ == '__main__':
    audit(Path(sys.argv[1]), [int(i) for i in sys.argv[2:]])
