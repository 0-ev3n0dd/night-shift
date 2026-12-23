"""Check contact geometry, armor, injury penalties and treatment in the packed game."""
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
      let g;
      function setup(){
        kit=[0,0,0,1,0,1,1,0];reset();mode('live');muted=true;time=4;
        g=enemies[0];enemies=[g];
        Object.assign(p,{x:1600,y:2200,a:0});
        Object.assign(g,{x:1600,y:1900,a:PI});
        solid=[];fixtures=[];
      }
      function shootAt(o,offset,z,damage){
        const aim=viewpoint(o),dy=o===p?1:-1;
        shots=[{x:aim.x+offset,y:aim.y-dy*80,z,dx:0,dy,speed:24000,travel:0,damage,own:o!==p}];
        advanceRounds(dt);
      }
      setup();shootAt(p,0,47,12);
      check(armor===8&&p.hp===100&&!p.injuries,'full absorption');
      shootAt(p,12,46,18);
      check(!armor&&p.hp===90&&p.injuries.arm===10,'partial armor, arm graze');
      shootAt(p,0,25,14);
      check(p.injuries.leg===14,'low entry');
      p.duck=1;p.peek=23;
      shootAt(p,0,25,16);
      check(p.injuries.torso===16,'crouched leaning center');
      p.action={lift:12};shootAt(p,0,20,10);p.action=null;
      check(p.injuries.leg===24,'vault height');
      hud();keys.KeyG=true;useGear();
      check(p.dressing&&charges===2,"medkit held while bleeding");
      for(let i=0;i<198;i++)dressingStep(dt);keys.KeyG=false;
      check(p.hp===90&&Math.abs(p.injuries.arm-2)<.001,'medkit proportional relief');
      gearDelay=0;useGear();
      check(p.hp===100&&!p.injuries&&!charges,'full recovery');
      for(const [offset,z,zone] of [[12,44,'arm'],[0,16,'leg'],[0,47,'torso']]){
        setup();shootAt(g,offset,z,1);
        check(g.hp===1&&g.injuries[zone]===1,'guard '+zone);
      }
      setup();
      function walk(){
        keys={KeyD:true};stopMovement();p.x=1600;
        for(let i=0;i<60;i++)movePlayer(dt);
        return p.x-1600
      }
      const healthy=walk();armor=0;shootAt(p,0,15,30);
      check(walk()<healthy*.83,'leg limits player mobility');
      function travel(){
        Object.assign(g,{x:1600,y:1850,a:0});
        changeTask(g,'investigate',point(1600,1650),5);
        for(let i=0;i<45;i++){time+=dt;walkRoute(g,dt,109,false)}
        return 1850-g.y
      }
      const full=travel();shootAt(g,0,15,1);
      check(travel()<full*.85,'leg limits guard travel');
      setup();weaponMotion(dt,0,0);
      const steady=hypot(gun.sway,gun.bob);
      armor=0;shootAt(p,12,42,30);weaponMotion(dt,0,0);
      check(hypot(gun.sway,gun.bob)>steady*1.5,'arm instability');
      function run(){
        p.fatigue=p.wind=0;p.mx=220*dt;p.my=0;
        for(let i=0;i<360;i++)exertionStep(dt,true,11.4);
        return p.fatigue
      }
      const base=run();shootAt(p,0,40,30);
      check(run()>base*1.45&&p.wind>.25,'torso exertion');
      shootAt(g,0,40,1);
      for(let i=0;i<480;i++){g.mx=110*dt;motion(g,dt)}
      check(g.wind>.5&&g.fatigue>.6,'guard exertion');
      const tired=g.fatigue;
      for(let i=0;i<180;i++)motion(g,dt);
      check(g.fatigue<tired,'guard rest');
      setup();g.loadout=guardKits[0];g.track=pos(p);
      const random=Math.random;
      function volley(arm,roll){
        g.injuries={arm};g.recoil=g.shots=0;g.rounds=10;shots=[];
        let values=[roll,.65];Math.random=()=>values.shift()??.5;
        try{guardFire(g,300);return shots[0]}finally{Math.random=random}
      }
      const normal=volley(0,.5),shaky=volley(1,.5);
      check(Math.abs(shaky.dx)>Math.abs(normal.dx)*1.4,'injured guard dispersion');
      check(normal.slope<0&&volley(0,0).slope<-.08,'vertical dispersion');
      solid=[{type:'crate',x:1520,y:2150,w:160,h:24}];
      check(volley(0,.5).slope===0,'aim over low cover');
      reset('hub');check(!p.injuries,'hub reset');
      reset();check(!p.injuries&&enemies.every(e=>!e.injuries),'mission reset');
    }""")
    browser.close()
    print("Impact zones, armor, posture, exertion, movement and healing passed.")
