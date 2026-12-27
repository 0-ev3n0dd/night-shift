"""Drive four pairs with voluntary reporting, and check the long-run storage budget."""
import argparse
import csv
import json
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

from playtest_routes import door_cases
from replayability import DRIVER, GAME
from timing import LOG

STRESS = """()=>{
 op=0;reset();mode('live');
 const first=trial.route.points[0].slice(),dt=.125;
 keys.Tab=true;
 for(let i=0;i<24570;i++){
  time+=dt;p.x=10000+i%1500;p.y=5600+i%999;
  keys.Tab=i%2===0;
  trialTick(dt,0)
 }
 const {points,opens,checks,interval}=trial.route;
 if(interval!==2||points.length!==1536||opens!==12285||checks.length!==128)throw Error('limits');
 if(points.some(([t],i)=>t!==i*interval)||points[0].join()!==first.join())throw Error('decimation');
 for(let i=0;i<150;i++){
  frameLog.last=0;frameLog.end=1;frameLog.view='mission';
  frameLog.returnFrom=i%2?'map':'CCTV';
  recordFrame(16)
 }
 if(trial.route.returns.length!==128||frameReport().afterMap.samples!==75||
    frameReport().afterCCTV.samples!==75)throw Error('bounded display returns');
 const form=document.querySelector('#trial form');
 form.querySelector('textarea').value='界'.repeat(900);
 const r=trialReport(form);
 if(r.route.points.at(-1)[0]!==time||points.length!==1536)throw Error('incomplete endpoint');
 if(JSON.stringify(r.route)!==JSON.stringify(routeReport()))throw Error('mutating snapshot');
 const size=new Blob([JSON.stringify(r)]).size;
 reset();
 if(trial.route.returns.length||trial.route.opens||trial.route.points.length!==1||trial.route.actions.length)throw Error('stale path');
 reset('hub');if(trial)throw Error('hub tracking');
 return size
}"""

REPORT = """()=>{
 const r=trialReport(document.querySelector('#trial form'));
 return JSON.stringify(r,(k,v)=>typeof v==='number'?+v.toFixed(2):v)
}"""


def run(folder):
    folder.mkdir(parents=True, exist_ok=True)
    base = json.loads(LOG.read_text().split('const trials = ')[1].strip().rstrip(';'))
    site = base[40]['site']
    with (GAME.parent / 'docs/step65.csv').open() as file:
        previous = {r['run']: r for r in csv.DictReader(file)}
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page()
        page.add_init_script('window.requestAnimationFrame=()=>0')
        page.route('http://localhost/**', lambda route: route.fulfill(path=GAME))
        page.goto('http://localhost/?playtest=1', timeout=120000)
        size = page.evaluate(STRESS)
        assert size < 80000, size
        print('Long route size', size, flush=True)
        for op in range(4):
            for plan in ['direct', 'assignment']:
                name = str(op)+plan
                result = page.evaluate(DRIVER, dict(operation=op, site=site, plan=plan, hz=30, recover=True))
                text = page.evaluate(REPORT)
                r = json.loads(text)
                assert len(text.encode()) < 100000
                assert r['elapsed'] == result['time'] == float(previous[name]['time']), name
                assert result['outcome'] == previous[name]['outcome']
                assert r['outcome'] == ('Blood loss' if result['outcome'] == 'lost' else 'won'), r['outcome']
                route = r['route']
                assert route['points'][0][0] == 0 and route['points'][-1] == result['trace'][-1]
                assert all(a[0] < b[0] for a, b in zip(route['points'], route['points'][1:]))
                actions = [a[-1] for a in route['actions']]
                assert ('+' in actions) == (plan == 'assignment')
                assert ('X' in actions) == r['extracted'] == (op != 3)
                assert set(actions) == set(('AX', 'ABX', 'AX', '')[op]+('+' if plan == 'assignment' else ''))
                (folder / (name+'.json')).write_text(text)
                print(name, r['outcome'], r['elapsed'], len(route['points']), actions, flush=True)
        # Revisit the real door approaches. A stop and a recovery can occur
        # on adjacent ticks, so compare the door identity and room first.
        for name, case in door_cases(base):
            result = page.evaluate(DRIVER, dict(case, recover=True))
            text = page.evaluate(REPORT)
            report = json.loads(text)
            assert report['elapsed'] == float(previous[name]['time']) and report['extracted']
            assert result['backsteps'] == json.loads(previous[name]['backsteps'])
            for when, room, door in result['backsteps']:
                assert any(b['door'] == door and b['room'] == room and b['operator']
                           and abs(b['start']-when) < .1 for b in report['blocks']), (name, report['blocks'])
            (folder / (name+'.json')).write_text(text)
            print(name, report['elapsed'], report['blocks'], flush=True)
        browser.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    run(parser.parse_args().folder)
