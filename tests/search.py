"""Personal search memory, wounded allies and damaged equipment in the packed game."""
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
      let g,buddy,other;
      function setup(){
        reset();mode('live');muted=true;time=10;lamp=false;
        [g,buddy,other]=enemies.filter(e=>e!==security.operator);
        enemies=[g,buddy,other];
        Object.assign(p,{x:390,y:370});
        Object.assign(g,{x:1600,y:1510,a:PI,task:'guard',checkAt:0,until:100});
        Object.assign(buddy,{x:1600,y:1680,a:PI,task:'guard',hp:1});
        Object.assign(other,{x:1510,y:1550,a:PI,task:'guard'});
      }
      function step(n){
        for(let i=0;i<n;i++){time+=dt;guardThink(g,dt);radioTick()}
      }
      function scan(){
        g.memory=pos(g);g.search=2;changeTask(g,'investigate',g.memory,5);
        step(1);check(g.task==='scan','arrival');
      }
      setup();enemies=[g];
      scan();step(202);
      check(g.checked.length===1&&!other.checked.length,'completed sweep stays personal');
      const origin=pos(g);
      Object.assign(g,{x:1600,y:1660,memory:point(1600,1660),search:1});
      const history=g.checked;g.checked=[];
      const first=searchArea(g);
      g.checked=history;
      check(checkedNear(history[0],origin),'nearby search');
      g.checked.push({...pos(first),until:time+20});
      const next=searchArea(g);
      check(next&&dist(first,next)>=82,'choose a new search sector');
      disturb(first,400);
      check(!g.checked.some(s=>checkedNear(s,first))&&dist(g.goal,first)<1,'fresh sound reopens sector');
      time+=40;
      check(!checkedNear(history[0],origin),'expiry');
      setup();enemies=[g];scan();g.stun=1.2;step(205);
      check(!g.checked.length,'stun interrupted sweep');
      setup();enemies=[g];scan();
      clouds=[{...pos(g),elapsed:2,refresh:0}];tickSmoke(dt);step(205);
      check(!g.checked.length,'smoke prevents clearance');
      setup();enemies=[g];g.memory=point(1600,1850);g.search=2;
      changeTask(g,'investigate',g.memory,.01);step(208);
      check(!g.checked.length,'timed out route');
      setup();inspectScene(g);
      check(g.call?.kind==='wounded'&&g.stress>0&&g.morale<g.resolve&&!report&&!other.role,'personal discovery');
      const at=pos(buddy),stress=g.stress;
      check(dist(g.goal,at)>=38&&dist(g.goal,at)<95,'stand clear of casualty');
      g.stun=1;radioTick();
      check(!g.call&&!report&&!buddy.reported&&intel.interrupted===1,'interrupted call');
      g.stun=0;g.checkAt=g.listenUntil=0;inspectScene(g);
      check(g.call&&g.stress===stress,'retry without repeated shock');
      buddy.x+=200;time+=2;radioTick();
      check(report&&dist(report.at,at)===0&&report.lead.kind==='wounded'&&
        !detected&&!buddy.reported&&intel.discoveries===1,'frozen wound report');
      check(!buddy.role&&other.role,'send a responder, not the casualty');
      report=null;release(g);g.a=PI;g.checkAt=0;
      Object.assign(buddy,{...at,hp:0,fall:1});inspectScene(g);
      check(g.call?.kind==='body','wound does not suppress later body discovery');
      setup();clouds=[{x:1600,y:1590,elapsed:2,refresh:0}];tickSmoke(dt);inspectScene(g);
      check(!g.call&&!g.stress,'smoke blocks wounded sighting');
      setup();buddy.task='surrender';inspectScene(g);check(!g.call,'surrendered guard excluded');
      setup();buddy.hp=2;
      const cam={x:1600,y:1680,z:74,a:PI,kind:'camera',broken:true};
      fixtures.push(cam);inspectScene(g);
      check(g.call?.clue===cam&&g.lead.angle===PI&&dist(g.goal,cam)>36,'check camera from nearby');
      cam.a=0;time+=2;radioTick();
      const scout=enemies.find(e=>e.role==='scout');
      check(scout.lead.angle===PI&&searchArea(scout).y>cam.y&&!detected,'sweep last camera lane');
      setup();buddy.hp=2;
      const monitor=security.cameras[0].screen;
      monitor.broken=true;
      Object.assign(g,{x:monitor.x,y:1660,a:PI});
      inspectScene(g);
      check(g.call?.clue===monitor&&room(g.goal)===7,'monitor inspection stays at the desk');
      setup();buddy.hp=2;cutSecurity();
      Object.assign(g,{x:480,y:1660,a:PI});inspectScene(g);
      check(g.call?.kind==='console'&&!report,'local console inspection');
      reset();check(enemies.every(e=>!e.checked.length&&!e.woundNotice),'fresh mission');
    }""")
    browser.close()
    print("Search memory, fresh leads, wound reports, camera and console checks passed.")
