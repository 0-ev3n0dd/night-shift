"""Step 65 door recovery, task windows, map navigation and local survey."""
import json
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

game = Path(__file__).resolve().parents[1] / 'index.html'
with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = browser.new_page(viewport={'width': 1000, 'height': 600})
    errors = []
    requests = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('request', lambda req: requests.append(req.url))
    page.add_init_script('window.requestAnimationFrame=()=>0')
    page.route('http://localhost/**', lambda route: route.fulfill(path=game))
    page.goto('http://localhost/?playtest=1', timeout=120000)
    run = page.evaluate
    run("""()=>{
      muted=true;
      window.check=(ok,msg)=>{if(!ok)throw Error(msg)};
      window.deployTest=i=>{op=i;reset();mode('live')};
      // Positions at which the old driver waited for the incoming leaf.
      for(const [x,y] of [[4608.21,694.81],[4758.15,1248.42],[7515.72,3020.39],[8753.98,2969.95]]){
        deployTest(0);enemies=[];civilians=[];
        const d=doors.find(o=>hypot(o.cx-x,o.cy-y)<115);
        check(d,'door '+x);
        Object.assign(p,{x,y,a:atan2(d.cx-x,y-d.cy)});
        d.access=null;
        interact(d,false,{x:2*d.cx-x,y:2*d.cy-y});
        for(let i=0;i<35;i++)update(1/30);
        check(d.blocked&&d.playerBlocks&&trial.blocks[0]?.operator,'self obstruction '+x);
        check(interactionList().some(a=>a.title==='Step clear of swing'),'prompt '+x);
        keys.KeyS=true;
        for(let i=0;i<18;i++)update(1/30);
        keys.KeyS=false;
        for(let i=0;i<30;i++)update(1/30);
        check(!d.moving&&d.open&&!d.blocked&&!touches(p.x,p.y,d,15),'backstep '+x)
      }
      deployTest(0);enemies=[];civilians=[];
      Object.assign(p,{x:1624,y:2002,a:0});
      update(1/120);
      const door=near;
      door.access=null;
      const hold=()=>{
        keys.KeyH=true;gripDoor();
        for(let i=0;i<270;i++){time+=1/120;animateDoors(1/120)}
        keys.KeyH=false
      };
      const guard={x:1610,y:1906,hp:1};
      enemies=[guard];hold();
      check(trial.blocks.length===1&&trial.blocks[0].reason==='open'&&!trial.blocks[0].operator,'opening stop');
      enemies=[];hold();hold();
      check(door.open&&trial.blocks.length===1,'unobstructed manual swing');
      enemies=[guard];hold();
      check(trial.blocks.length===2&&trial.blocks[1].reason==='shut','closing stop');
      guard.action={bracing:true};guard.stun=0;guard.doorDuty={};door.defender=guard;
      hold();
      check(trial.blocks.length===3&&trial.blocks[2].reason==='braced','contested latch');
      for(const [i,id] of [[0,'trace'],[1,'tools'],[1,'timer'],[1,'isolate'],[2,'key'],[2,'mirror'],[2,'jam']]){
        deployTest(i);job.id=id;
        const take=t=>{Object.assign(p,pos(t));keys.KeyF=true;tickOps(2.7);keys.KeyF=false};
        take(targets[0]);
        if(!i){
          check(!job.expired&&!exitZone,'unverified case expired the lead');
          take(stats.branch.inquiry.stub);
          check(exitZone&&stats.receipt.match,'missing verification')
        }
        if(i===1&&id!=='isolate'){
          check(!job.expired,'premature expiry');take(targets[1])
        }
        Object.assign(p,pos(job));job.started=true;job.progress=5.9;jobStep(.2);
        check(job.expired&&!job.done&&!nearTask(),'late credit '+id);
        frame(last)
      }
      deployTest(0);
      window.oldPlan=layoutPlan;
      window.oldEntry=entryIndex;
      const badges=[],save=label;
      label=(s,...args)=>{badges.push(s);save(s,...args)};
      atlas={u:1,v:1,scale:4};keys.Tab=true;
      mapBearings([{x:600,y:600,id:'A'}]);label=save;
      check(badges.includes('A')&&badges.includes('●'),'bearings');
      frame(last);time+=1;trialTick(1,0);
      recordFrame(last+16);
      const storm=squall,location=pos(p);
      Object.assign(p,{x:1830,y:2560});goggles=true;
      squall={start:time-12,speed:700,duration:30,westbound:false};
      shots.push({});
      frameLog.updated=frameLog.render=performance.now();
      finishFrameSample(frameLog,'mission');shots.pop();
      Object.assign(p,location);squall=storm;goggles=false;
      recordFrame(last+66);
      mode('paused');frame(last+3000);mode('live');frame(last+6000);
      mode('paused');frame(last)
    }""")
    page.keyboard.press('ArrowUp')
    page.keyboard.press('Enter')
    assert page.locator('#trial').is_visible()
    page.locator('textarea').fill('Room test')
    page.keyboard.press('Space')
    assert run("state==='paused'&&trial.mapSeconds===1")
    page.keyboard.press('Escape')
    assert run("state==='paused'")
    run("""()=>{
      mode('live');Object.assign(p,pos(job));keys.KeyF=true;tickOps(1.41);
      if(job.kind==='plant')p.x+=190;
      jobStep(6);check(trial.completed!==null,'task time');
      extract();extracted=true;mode('won');frame(last);showTrial()
    }""")
    page.locator('[name=pace]').select_option(label='About right')
    with page.expect_download() as result:
        page.locator('#saveTrial').click()
    report = json.loads(result.value.path().read_text())
    assert report['version'] == 95
    assert report['investigation']['assigned'] == report['exit'].upper()
    route = report['route']
    assert len(route['rooms']) == 101 and 'open' not in route
    assert route['rooms'] == run("rooms.map(r=>r.slice(0,5))")
    assert route['opens'] == 1 and route['checks'][0][3] == 1
    assert route['actions'][-1][3] == '+' and route['points'][-1][0] == report['elapsed']
    start = report['start']
    assert len(start['access']) == 7 and len(start['cameras']) == 5 and min(start['cameras']) >= 0
    assert len(start['kit']) == 9 and start['access'] == sorted(start['access'])
    assert start['holding'] is not None
    assert report['stalls']['first'][0]['returnFrom'] == 'map'
    assert report['frameMs']['afterMap'] == report['frameMs']['resume']
    assert 'afterCCTV' not in report['frameMs']
    assert len(route['returns']) == 1 and route['returns'][0][3:] == ['map', 50]
    assert report['frameMs']['map'] == dict(samples=1, median=16, p95=16)
    assert report['frameMs']['mission'] == report['frameMs']['resume'] == dict(samples=1, median=50, p95=50)
    assert report['frameMs']['first'] == report['frameMs']['all']
    assert 'later' not in report['frameMs']
    assert report['resources']['worstMs'] == 50
    assert 311 < report['resources']['canvasMiB'] < 320
    assert report['resources']['stoppedFrames'] == report['resources']['audioFrames'] == 0
    assert report['frameMs']['all'] == dict(samples=2, median=16, p95=50)
    for group in ['rain', 'night', 'gunfire']:
        assert report['frameMs'][group] == dict(samples=1, median=50, p95=50)
    assert report['rank'] == 'S' and report['extracted']
    assert report['feedback']['notes'].strip() == 'Room test'
    assert report['feedback']['pace'] == 'About right'
    assert report['mapSeconds'] == 1 and report['completed'] is not None
    assert requests == ['http://localhost/?playtest=1'], requests
    page.locator('#samePlan').click()
    assert run("layoutPlan===oldPlan&&oldEntry===entryIndex&&!job.started&&!trial.blocks.length&&!frameReport().all")
    assert run('trial.start') == start
    assert not page.locator('textarea').input_value()
    run("""()=>{
      frameLog.elapsed=59999;
      recordFrame(100);recordFrame(116);recordFrame(740);
      check(frameReport().first.median===16&&frameReport().later.p95===500&&
        resourceReport().worstMs===624,'active minute rollover or unclamped longest gap')
    }""")
    # The next refresh accounts for the previous frame. Switch views
    # before the tick to verify the recorded view stays attached to it.
    run("""()=>{
      deployTest(0);
      keys.Tab=true;frame(last+16);
      keys.Tab=false;frame(last+52);
      const row=frameLog.stalls.first[0];
      check(row.view==='map'&&row.gapMs===52&&row.activeMs===0,'wrong side of view switch');
      check(row.callbackMs>=row.simulationMs+row.sceneMs-.01&&row.betweenMs>=0,'timers');
      mode('paused');frame(last+7000);mode('live');frame(last+10000);
      check(frameLog.stalls.first.length===1,'pause leaked into stalls');
      check(!frameReport().resume&&!trial.route.returns.length,'pause counted as map return');
      frameLog.elapsed=59990;
      frame(last+123);
      check(frameLog.stalls.first[0].gapMs===123,'first minute boundary');
      for(const ms of [624,54,88,70,93,105,64,88])frame(last+ms);
      check(frameLog.stalls.later.map(r=>r.gapMs).join()==='624,105,93,88,88','bounded slow frames');
      check(frameLog.stalls.first.length===2,'late frame replaced early frame');
      mode('paused');showTrial()
    }""")
    with page.expect_download() as result:
        page.locator('#saveTrial').click()
    slow = json.loads(result.value.path().read_text())
    assert slow['stalls']['later'][0]['gapMs'] == 624
    assert slow['stalls']['first'][1]['view'] == 'map'
    run('''()=>{
      deployTest(0);
      Object.assign(p,pos(security.desk));
      keys.KeyV=true;frame(last+16);
      check(frameLog.view==='CCTV','feed');
      keys.Tab=true;frame(last+19);
      keys.Tab=false;frame(last+21);
      keys.KeyV=false;frame(last+24);
      const back=routePoint(time);
      frame(last+78);frame(last+42);
      const totals=frameReport();
      check(totals.CCTV.samples===2&&totals.map.samples===1&&totals.mission.samples===2&&
        totals.resume.samples===1&&totals.resume.median===78&&totals.all.samples===5,'view counts');
      check(frameLog.stalls.first[0].returnFrom==='CCTV','first frame after camera');
      check(totals.afterCCTV.samples===1&&!totals.afterMap,'wrong display source');
      check(trial.route.returns.length===1&&trial.route.returns[0].join()===[...back,'CCTV',78].join(),'return event');
      for(let i=0;i<4;i++){
        deployTest(i);
        check(!frameLog.stalls.first.length&&!frameLog.stalls.later.length,'new trial');
        const initial=JSON.stringify(trial.start);
        check(trial.start.cameras.length===5&&trial.start.cameras.every(m=>m>=0),'camera IDs');
        check((trial.start.holding==null)===(i!==0),'hostage location');
        check(trial.start.access.every(([id,kind])=>doors[id].access===kind),'initial lock');
        togglePocket(0);
        layoutPlan.cams.reverse();
        layoutPlan.zones.reverse();
        layoutPlan.access.clear();
        check(JSON.stringify(trial.start)===initial,'starting equipment or layout mutated');
        togglePocket(0)
      }
    }''')
    assert requests == ['http://localhost/?playtest=1'], requests
    page.goto('http://localhost/', timeout=120000)
    assert run("()=>{reset();mode('paused');frame(last);return !playtesting&&!trial&&!frameLog}")
    assert not errors, errors
    # Serve the local comparison file through the same test origin. Keep report text inert.
    page.route('http://localhost/playtest.html', lambda r: r.fulfill(path=game.with_name('playtest.html')))
    page.goto('http://localhost/playtest.html')
    assert page.locator('.launch').get_attribute('href') == 'index.html?playtest=1'
    def file(name):
        return dict(name=name, mimeType='application/json', buffer=json.dumps(report).encode())
    one = file('one.json')
    report['version'] = 89
    del report['route']
    page.locator('input[type=file]').set_input_files([one, file('v89.json')])
    page.locator('table').wait_for()
    assert 'Map checks' in page.locator('table').inner_text()
    report['version'] = 85
    for k in ['mission', 'resume', 'map']:
        del report['frameMs'][k]
    page.locator('input[type=file]').set_input_files([one, file('v85.json')])
    page.locator('table').wait_for()
    assert 'Older reports' not in page.locator('#status').inner_text()
    assert 'First frame back' in page.locator('table').inner_text()
    assert 'back from map' in page.locator('table').inner_text()
    report['version'] = 82
    del report['start']
    page.locator('input[type=file]').set_input_files([one, file('v82.json')])
    page.locator('table').wait_for()
    assert 'Older reports' in page.locator('#status').inner_text()
    report['version'] = 70
    del report['stalls']
    legacy = file('legacy.json')
    page.locator('input[type=file]').set_input_files([dict(name='slow.json', mimeType='application/json',
                                               buffer=json.dumps(slow).encode()), legacy])
    page.locator('table').wait_for()
    assert '624 ms at' in page.locator('table').inner_text()
    assert 'Between callbacks' in page.locator('table').inner_text()
    del report['resources']
    report['version'] = 67
    page.locator('input[type=file]').set_input_files([one, file('old.json')])
    page.locator('table').wait_for()
    assert 'Canvas pixels' in page.locator('table').inner_text()
    report['version'] = 65
    del report['frameMs']
    report['feedback']['notes'] = '<img src=x>'
    report['elapsed'] += 8
    page.locator('input[type=file]').set_input_files([one, file('two.json')])
    page.locator('table').wait_for()
    assert '16 / 50 ms · 2 frames' in page.locator('table').inner_text()
    assert '8.00 seconds longer' in page.locator('#status').inner_text()
    assert not page.locator('img').count()
    report = json.loads(one['buffer'])
    def compare(changes):
        # Compare the downloaded report against a controlled variation.
        other = dict(report, **changes)
        if 'elapsed' in changes:
            route = report['route']
            endpoint = [other['elapsed'], *route['points'][-1][1:]]
            other['route'] = dict(route, points=route['points']+[endpoint])
        page.locator('input[type=file]').set_input_files([one, dict(name='other.json', mimeType='application/json',
                                                        buffer=json.dumps(other).encode())])
        page.locator('table').wait_for()
        return page.locator('#status').inner_text(), page.locator('table').inner_text()

    # The marine annex added three rooms. Keep older local reports readable
    # while preventing a false match across floor plans.
    old = dict(route, rooms=route['rooms'][:98])
    status, _ = compare(dict(route=old))
    assert 'Different facility layouts' in status and not page.locator('#review').is_visible()
    for count in [97, 99, 100, 102]:
        invalid = dict(route, rooms=(route['rooms']*2)[:count])
        assert not run('r=>validRoute(r)', dict(report, route=invalid))
    status, table = compare({})
    assert page.get_by_label('Compare return paths').is_visible()
    assert 'same time as run 1' in status and 'Both returns' in status
    assert 'Witness' in table and 'Detection' in table
    altered = dict(report['investigation'], diverted=True, match='Carbon copy')
    status, table = compare(dict(exit='Other gate', investigation=altered))
    assert 'same time as run 1' in status and 'Moved from' in table and 'Carbon copy' in table
    assert 'Rank time target' in table and 'met by' in table and 'Sprinting' in table
    status, table = compare(dict(elapsed=report['elapsed']+10, extractionStart=report['extractionStart']+3,
                                 criteria=dict(pace=False), limit=report['elapsed']+10))
    assert '10.00 seconds longer' in status and 'return took 7.00 seconds longer' in status
    assert 'missed' in table and 'missed by 0.00' not in table
    for changes in [dict(extracted=False), dict(extractionStart=None), dict(extractionStart=-1)]:
        status, _ = compare(changes)
        assert not page.get_by_label('Compare return paths').is_visible()
        assert 'return' not in status
        assert page.locator('tr').filter(has_text='Return time').locator('td').last.inner_text() == '—'
    for key, label in [('access', 'door restrictions'), ('cameras', 'camera positions'),
                       ('kit', 'starting kit'), ('zones', 'objective rooms'), ('holding', 'hostage location')]:
        changed = dict(start)
        if key == 'holding':
            changed[key] += 1
        elif key == 'access':
            changed[key] = start[key][1:]
        else:
            changed[key] = [start[key][0]+1, *start[key][1:]]
        status, _ = compare(dict(start=changed))
        assert label in status and 'Run 2 took' not in status
        assert not page.get_by_label('Compare return paths').is_visible()
    assert 'plans differ' in compare(dict(entry='Different'))[0]
    assert 'incomplete' in compare(dict(outcome='in progress'))[0]
    assert not page.get_by_label('Compare return paths').is_visible()
    page.locator('input[type=file]').set_input_files([one])
    assert not page.locator('table').is_visible()
    assert not errors, errors
    browser.close()
    print('Door recovery, time windows, map bearings and opt-in download passed.')
