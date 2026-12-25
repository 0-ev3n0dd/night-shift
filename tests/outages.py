"""Standby lighting, disabled circuits and local guard response in the packed game."""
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
      function step(n){for(let i=0;i<n;i++)update(1/120)}
      reset();mode('live');lamp=false;enemies=[];
      const gen=circuits[4].panel,cam=security.cameras.find(v=>v.zone!==4);
      const grid=circuits[cam.zone],other=circuits[cam.zone===11?5:11];
      switchBreaker(grid.panel);
      step(420);check(!emergencyLamp(grid)&&darkness(grid.zone)===1,'cold start');
      step(80);
      check(emergencyLamp(grid)===grid.lamps[0]&&darkness(grid.zone)===.68,'backup lighting');
      check(!powered(grid.zone)&&!connected(cam)&&!lockPowered({rooms:[grid.zone]}),'lighting only');
      switchBreaker(other.panel);step(1);
      check(emergencyLamp(other)&&emergencyLamp(grid),'shared standby supply');
      grid.lamps[0].broken=true;
      check(emergencyLamp(grid)===grid.lamps[1],'surviving fixture');
      grid.lamps[1].broken=true;
      check(!emergencyLamp(grid)&&darkness(grid.zone)===1,'no usable lights');
      switchBreaker(gen);step(10);
      check(!standby&&darkness(other.zone)===1,'generator isolation');
      switchBreaker(gen);step(120);
      check(!emergencyLamp(other),'cold restart');
      step(380);check(emergencyLamp(other),'generator recovered');
      switchBreaker(grid.panel);step(1);
      check(connected(cam)&&darkness(grid.zone)===1&&emergencyLamp(other),'partial restoration');
      switchBreaker(other.panel);step(1);check(!standby,'shutdown');
      gen.broken=true;switchBreaker(other.panel);step(550);
      check(!standby&&!powered(4)&&!emergencyLamp(other),'destroyed generator control');
      reset();mode('live');lamp=false;
      check(!standby&&circuits.every(c=>powered(c.zone)&&!c.outage),'mission reset');
      for(const grid of circuits){
        const a=closestCell(grid.panel);
        check(room(a)===grid.panel.house&&dist(a,grid.panel)<40&&clearView(a,grid.panel),'service access')
      }
      const [g,far,second]=enemies.filter(e=>e!==security.operator);
      enemies=[g,far,second];
      const f=circuits[11].panel;
      Object.assign(p,{x:450,y:2320});
      for(const [e,x,y] of [[g,1650,1850],[far,1590,1320],[second,1540,1680]]){
        Object.assign(e,{x,y,a:0});changeTask(e,'guard',null,20)
      }
      switchBreaker(f);step(100);check(!g.service,'reaction delay');
      step(75);check(g.service&&!second.service&&!far.service&&!report&&!detected,'one local witness');
      check(dist(g.memory,f)<1&&dist(g.memory,p)>500,'panel location only');
      let reached=false;
      for(let i=0;i<4800&&!powered(11);i++){
        update(1/120);
        if(g.action?.service&&!reached){
          reached=true;check(dist(g,f)<=40&&!powered(11),'physical inspection');
          operator(g)
        }
      }
      check(reached&&powered(11)&&!report&&!detected,'local reset');
      step(120);changeTask(g,'guard',null,20);enemies=[g];
      switchBreaker(f);step(175);
      check(g.service,'repeat outage while scanning');
      g.stun=2;step(180);check(!powered(11)&&!g.service.held,'stun interrupts');
      changeTask(g,'investigate',pos(p),10);step(140);
      check(!powered(11)&&!g.service,'higher priority task');
      f.broken=true;step(500);
      check(!powered(11),'permanent damage');
      reset('hub');check(!standby&&!circuits.length,'hub cleanup')
    }""")
    browser.close()
print("Generator transfer, circuit isolation, lamp damage, local response and resets passed.")
