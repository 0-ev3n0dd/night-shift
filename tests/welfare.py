"""Missing patrols, reserve travel and interrupted first aid."""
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
      let a,b,g,desk,r;
      const dt=1/120;
      function setup(){
        reset();mode('live');muted=true;time=10;
        desk=security.operator;
        [a,b]=enemies.filter(readyPost);
        g=enemies.find(q=>q.roll);
        check(a&&b&&enemies.length===38&&enemies.filter(q=>q.roll).length===35,'finite roster');
        enemies=[a,b,g,desk];
        Object.assign(p,{x:400,y:380});
        Object.assign(a,{x:1600,y:1510,a:PI});
        Object.assign(b,{x:2600,y:1650});
        a.station=a.home=pos(a);b.station=b.home=pos(b);
        Object.assign(g,{x:1600,y:1680,a:PI,until:100});
        // Keep this isolated roll call local and before the first relief slot.
        g.loop=[pos(g),point(1600,1820)];
        r=g.roll;r.due=time;
        rollCall();
        check(dist(r.at,g)===0,'confirmed check-in');
      }
      function tick(n,actors=[]){
        for(let i=0;i<n;i++){
          time+=dt;teamTick();rollCall();
          for(const q of actors)if(q.hp)guardThink(q,dt);
          aidStep(dt);radioTick()
        }
      }
      setup();g.x=2100;g.hp=0;
      time=r.due;tick(590);
      check(!transmissions.length&&readyPost(a),'grace period');
      tick(20);
      check(transmissions[0]?.to===a&&transmissions[0].roll===r,'closest staffed post');
      circuits[7].panel.off=true;tick(900);
      check(!r.sent&&readyPost(a)&&!transmissions.length,'in-flight loss, desk offline');
      circuits[7].panel.off=false;tick(2400);
      check(!r.sent&&readyPost(a),'allow a full leg after power returns');
      tick(700);
      check(r.sent&&a.receipt.kind==='missing'&&dist(a.goal,r.at)===0&&
            dist(g,a.goal)>400&&dist(a,a.station)===0,'frozen location, no teleport');
      for(let i=0;i<500&&a.task!=='scan';i++)tick(1,[a]);
      check(dist(a,a.station)>80&&dist(a,r.at)<25&&readyPost(b),'physical arrival '+[a.x,a.y,a.task,dist(a,r.at),readyPost(b)]);
      check(!detected&&!report,'welfare check alone preserves stealth');
      capture(true);
      check(track.at(-1).posts.filter(q=>q.ready).length===1,'vacancy recorded');
      check(dispatchPost(r.at,'backup')&&!dispatchPost(r.at,'backup'),'one remaining post');
      tick(90);
      check(!dispatchPost(r.at,'backup')&&enemies.length===4,'no spawned replacements');
      release(a);tick(650,[a]);check(readyPost(a),'walk home and resume duty');
      setup();g.stun=2;time=r.due;rollCall();g.stun=0;tick(720);
      check(!r.sent&&!r.late&&readyPost(a),'late reply cancels welfare check');
      setup();g.stun=1;time=r.due;tick(610);
      check(transmissions.some(m=>m.roll===r),'request in flight');
      g.stun=0;tick(100);
      check(!a.receipt&&readyPost(a),'reply before delivery cancels dispatch');
      setup();desk.hp=0;g.hp=0;tick(4200);
      check(!r.sent&&readyPost(a),'unmanned desk');
      setup();signal(pos(g),'sight',g);tick(90);
      check(a.receipt?.kind==='backup'&&a.task==='investigate'&&readyPost(b),'contact reinforcement');
      setup();g.hp=1;g.stress=.6;g.injuries={arm:0,leg:0,torso:1};
      tick(430,[a,g]);
      check(a.aid?.patient===g&&g.aid===a.aid&&a.duck>.5&&g.hp===1,'one local helper '+[a.x,a.y,a.task,g.task,g.hp,a.aid?.held,a.duck,dist(a,g)]);
      a.stun=1;tick(1,[a,g]);
      check(!a.aid&&!g.aid&&!a.action&&!a.spentAid&&a.aidPacket&&g.hp===1&&g.injuries.torso===1,'interrupted aid');
      tick(520,[a,g]);
      check(g.treated&&g.hp===1.6&&g.injuries.torso===.4&&a.spentAid&&!a.aidPacket&&!a.aid&&!g.aid,'partial recovery');
      g.hp=1;tick(460,[a,g]);check(g.hp===1,'single treatment');
      setup();g.hp=1;tick(430,[a,g]);g.pressure=.95;tick(1,[a,g]);
      check(!a.aid&&!g.aid&&!a.spentAid&&g.hp===1,'patient under fire');
      setup();g.hp=1;tick(430,[a,g]);g.hp=0;tick(400,[a,g]);
      check(!a.aid&&!a.spentAid&&!g.hp,'no revival');
      reset();check(enemies.filter(readyPost).length===2&&!transmissions.length,'restart');
    }""")
    browser.close()
    print("Roll calls, outages, physical reinforcements, depletion, return and aid passed.")
