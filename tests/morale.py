"""Panic, retreat paths, local knowledge, surrender and Last Watch."""
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    page.add_init_script("window.requestAnimationFrame=()=>0")
    game = Path(__file__).resolve().parents[1] / "index.html"
    page.route("http://localhost/", lambda route: route.fulfill(path=game))
    page.goto("http://localhost/")
    page.evaluate("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      const dt=1/120;
      let g,ally;
      function step(n=1){
        for(let i=0;i<n;i++){
          time+=dt;motion(g,dt);guardThink(g,dt);radioTick();teamTick()
        }
      }
      function setup(){
        op=3;reset();mode('live');time=10;lamp=true;muted=true;
        [g,ally]=enemies.filter(e=>e!==security.operator);
        enemies=[g];
        Object.assign(p,{x:390,y:370,a:PI/2});
        Object.assign(g,{x:550,y:370,a:-PI/2,task:'guard',until:100,cd:10,
          traits:{confidence:.1,experience:.2,aggression:.5},morale:.606,resolve:.606});
      }
      function scare(){
        step();check(g.alert&&g.call&&!report,'personal contact');
        pressureGuard(g,.6);pressureGuard(g,.6);pressureGuard(g,.6);step();
        check(g.task==='panic'&&!g.call&&!g.role&&!g.alert&&!report&&intel.interrupted===1,
          'panic interrupts report before broadcast')
      }
      setup();pressureGuard(g,1);pressureGuard(g,1);
      p.y=900;step();
      check(!g.crisis&&!g.memory&&!detected&&!report,'unknown shots cannot locate player');
      setup();scare();
      const seen=pos(p);p.y=900;step(90);
      check(g.task==='retreat'&&g.path?.length&&dist(g.crisis.at,seen)===0,'retreat from known location');
      const start=dist(g,seen);
      for(let i=0;i<450&&g.task==='retreat';i++){
        step();check(!solid.some(r=>touches(g.x,g.y,r,14))&&dist(g,seen)>=start-14,'safe escape')
      }
      check(g.task==='rally'&&dist(g,seen)>start+32&&!shots.length,'regroup away from danger');
      step(600);
      check(!g.crisis&&g.morale>.29&&!report&&!g.memory,'recover without tracking');
      setup();scare();g.morale=.05;
      clouds=[{x:465,y:370,elapsed:2,refresh:0}];tickSmoke(dt);step(100);
      check(!surrendered(g)&&!shots.length,'no surrender through smoke');
      setup();scare();g.morale=.05;
      Object.assign(ally,{x:610,y:370,alert:true,task:'fight'});enemies.push(ally);
      step(100);check(!surrendered(g),'nearby visible support');
      setup();scare();g.morale=.05;
      step(93);
      check(surrendered(g)&&g.hp===2&&!g.rounds&&!g.role&&!g.torch,'living disarmed guard');
      check(!tickOps(dt),'wait for hands up');
      const remaining=loaded(g.feed||groundKits[0].arm.feed);
      step(65);capture(true);
      check(g.disarmed&&groundKits.length===1&&remaining>0&&
        loaded(groundKits[0].arm.feed)===remaining,'surrender preserves ammunition');
      check(tickOps(dt)&&objective().endsWith('1/1')&&track.at(-1).agents[1][5]==='surrender',
        'surrender counts for Last Watch and replay');
      signal(p,'shot',p);disturb(p,500);hearStep(2);lightingStep(dt);step(300);
      check(surrendered(g)&&!g.alert&&!g.role&&!report&&!shots.length,'no reactivation');
      scene(frameAim(dt));floorPlan();mode('won');uiDraw(0);review();replayFrame(dt);
      g.hp=0;motion(g,.5);
      check(groundKits.length===1,'no second drop after surrender');
      setup();scare();
      // Three sides blocked. The only remaining exit runs toward the threat.
      solid.push({type:'wall',x:580,y:305,w:20,h:180},
        {type:'wall',x:330,y:407,w:260,h:20});
      check(!withdrawal(g,g.crisis.at),'no safe lane');
      step(160);check(surrendered(g),'cornered guard gives up');
      setup();step();
      for(let i=0;i<5;i++){
        nearGuards({x:400,y:380,dx:1,dy:0,group:{}},210,null);
        step(9)
      }
      step(130);check(surrendered(g),'actual near misses cause surrender');
      setup();scare();g.hp=1;
      step(160);check(surrendered(g),'wounded isolate yields');
      enemies.push(ally);check(!tickOps(dt),'one hostile left');
      ally.hp=0;ally.fall=.5;check(!tickOps(dt),'wait for falling guard');
      ally.fall=1;check(tickOps(dt),'mixed clearance');
      reset();check(enemies.every(e=>!e.crisis&&e.morale===e.resolve),'new deployment');
    }""")
    browser.close()
    print("Panic, retreat, rally, support, smoke, surrender, replay and clearance passed.")
