"""Guard perception, evidence, radio and replay checks for the packed build."""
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
      function setup(){
        reset();mode('live');lamp=false;difficulty=1;
        [g,ally]=enemies.filter(e=>e!==security.operator);enemies=[g,ally];
        Object.assign(p,{x:1600,y:1840,a:0});
        Object.assign(g,{x:1600,y:1510,a:PI,cd:10,nextCover:20,until:12,checkAt:0});
        Object.assign(ally,{x:1500,y:1600,a:0,until:12});
      }
      function step(count){
        for(let j=0;j<count;j++){time+=dt;guardThink(g,dt);radioTick()}
      }
      setup();
      step(45);
      check(g.glimpse>.42&&!detected&&!report&&!g.alert,'brief distant glimpse');
      const last=pos(p);
      p.y=2080;step(1);
      check(!g.alert&&!g.glimpse&&g.task==='investigate'&&dist(g.memory,last)<1&&!report,'lost glimpse');
      setup();
      step(90);
      check(detected&&g.alert&&g.call&&!report&&!ally.role,'personal detection');
      p.y=2080;step(125);
      check(report&&dist(report.at,last)<1&&ally.role&&intel.contacts===1,'last seen only');
      check(intel.event.text==='POSITION REPORTED','replay call');
      capture(true);
      check(track.at(-1).event.at.y===1840,'replay location');
      setup();lamp=true;step(1);
      check(g.call&&g.alert,'lit contact');
      g.stun=.8;step(1);
      check(!report&&!g.call&&intel.interrupted===1,'stun cancels call');
      setup();p.y=g.y+68;step(1);
      check(g.alert&&g.call,'close contact');
      g.hp=0;radioTick();
      check(!report&&!g.call&&intel.interrupted===1,'dead caller');
      setup();lamp=true;step(360);
      check(intel.contacts===1&&g.radioOpen&&!g.call,'single continuous transmission');
      setup();p.y=2100;
      Object.assign(ally,{hp:0,fall:1,x:1600,y:2005});
      step(35);
      check(!g.call,'body outside visual range');
      g.y=1810;step(40);
      check(!g.call,'body behind door');
      ally.y=1890;step(38);
      check(g.call?.kind==='body'&&!detected,'body recognition');
      step(180);
      check(report&&dist(report.at,ally)<1&&!detected&&intel.discoveries===1,'body report preserves ghost');
      report=null;release(g);g.checkAt=0;g.a=PI;inspectScene(g);
      check(!g.call,'same evidence only reported once');
      setup();p.y=2110;
      const panel=circuits[11].panel;
      panel.broken=true;
      Object.assign(g,{x:panel.x,y:panel.y+70,a:0});
      step(2);
      check(g.call?.clue===panel,'broken breaker found');
      step(180);
      check(!detected&&intel.discoveries===1&&dist(report.at,panel)<1,'equipment discovery');
      capture(true);mode('lost');review();replayFrame(0);
      reset();
      check(!intel.event&&!intel.contacts&&!intel.discoveries&&!intel.interrupted&&!report,'reset')
    }""")
    browser.close()
    print("Glimpses, lost contact, interrupted calls, evidence and replay passed.")
