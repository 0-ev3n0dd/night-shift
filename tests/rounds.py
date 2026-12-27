"""Scheduled patrols and the Security desk in the packed game."""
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
      let seed=491;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      // Discard the mission preview rolled at boot before the test seeded the RNG.
      pending.length=0;
      const far=point(90,2480);
      let g,desk,r,dt;
      function start(hz=60){
        reset();mode('live');muted=true;lamp=false;dt=1/hz;
        Object.assign(p,far);
        desk=security.operator;
        g=enemies.find(e=>e.round);r=g.roll;
        enemies=[g,desk];
        Object.assign(g,{x:1590,y:1510,a:PI,cd:30});
        g.loop=[pos(g),point(1590,1790),point(1590,1650)];
        g.home=pos(g);r.at=pos(g)
      }
      function until(test,limit,why){
        const end=time+limit;
        while(time<end&&!test())update(dt);
        check(test(),why+' '+[time,g.task,g.index,g.x,g.y,r.confirmed])
      }

      // Use early shift so scheduled handovers do not replace patrollers
      // during the first 30 seconds. shifts.py tests changes of duty.
      for(op=0;op<4;op++){
        seed=491;previewFor(op).shift=0;
        reset();mode('live');muted=true;Object.assign(p,far);
        const roster=enemies.filter(e=>e.round);
        check(roster.length===37&&new Set(roster.map(e=>e.until)).size===37,'staggered roster');
        check(enemies.filter(readyPost).length===2&&onDesk(),'staffing');
        const visited=new Set();
        for(let i=0;i<30*30;i++){
          update(1/30);
          for(const e of roster){
            const roll=e.roll;
            if(roll.confirmed===time){
              check(e.task==='guard'&&atCheckpoint(e)&&!dist(roll.at,e),'physical report');
              if(e.index!==0)visited.add(e.id)
            }
          }
        }
        check(visited.size===37&&onDesk()&&enemies.filter(readyPost).length===2,
              'first round and staffing '+[op,...visited]);
        check(!report&&!detected&&!intel.contacts,'routine checks preserve Ghost')
      }

      op=1;
      for(const hz of [30,60,120]){
        start(hz);
        const depart=g.until;
        until(()=>r.confirmed,2,'muster');
        check(Math.abs(time-(depart-.7))<=dt+.001,'slot timing');
        capture(true);
        const fix=track.at(-1).checks[0];
        const due=r.due,confirmed=r.confirmed;
        until(()=>g.task==='patrol',1,'departure');
        check(time>=depart&&time-depart<=dt+.001&&g.index===1,'scheduled departure');
        until(()=>g.task==='guard',8,'arrival');
        check(atCheckpoint(g)&&dist(g,fix)>240&&dist(fix,g.home)===0,'snapshot and arrival');
        check(r.confirmed===confirmed&&r.due===due,'no report in transit');
        const stopped=time,facing=g.a;
        until(()=>r.confirmed!==confirmed,1,'settled report');
        check(time>=stopped+.69&&g.until>=stopped+1.79&&g.a!==facing,'pause to scan');
        const next=g.until;
        until(()=>g.task==='patrol',6,'second departure');
        check(time>=next&&time-next<=dt+.001&&g.index===2,'second slot');
        until(()=>g.index===0&&g.task==='guard'&&atCheckpoint(g),14,'round wraps')
      }

      start();until(()=>g.y>1550,4,'approach');
      const target=pos(g.goal);
      Object.assign(p,{x:g.x,y:g.y+68});update(dt);
      check(g.alert&&engaged(g)&&g.call,'contact overrides round');
      Object.assign(p,far);g.stun=1;update(dt);
      check(!g.call&&!report,'interrupted radio');
      until(()=>g.task==='patrol',26,'return from search');
      check(!dist(g.goal,target)&&g.index===1,'unfinished leg after threat');

      start();until(()=>g.y>1550,4,'approach');
      circuits[11].panel.off=true;
      until(()=>g.task==='breaker',2,'outage overrides round');
      until(()=>powered(11)&&g.task==='patrol',52,'repair and resume');
      check(g.index===1&&!dist(g.goal,target)&&!detected,'outage keeps route');
      until(()=>dist(r.at,target)<16,60,'physical return after outage');

      start();until(()=>g.y>1550,4,'approach');
      // Block all entrances to Admin and force a partial path on rejoining.
      g.loop[1]=pos(patrolPools[0][0]);
      for(const gate of portals)if(gate.rooms.includes(0))gate.d.access='lock';
      const before=pos(g),last=r.confirmed;
      release(g);
      check(!dist(g,before)&&g.index===2&&dist(g.goal,g.loop[2])===0,'skip unreachable stop');
      check(r.confirmed===last&&dist(r.at,g.loop[1])>500,'no invented arrival');
      until(()=>r.confirmed!==last,5,'fallback check-in');
      check(dist(r.at,g.loop[2])<16,'reachable stop');

      start();until(()=>g.y>1550,4,'approach');
      const known=pos(r.at);
      time=r.due;rollCall();capture(true);
      check(r.late&&dist(g,known)>30&&!dist(r.at,known),'traveler overdue at old fix');
      const mark=track.at(-1).checks[0];
      check(mark.late&&!dist(mark,known)&&!report&&!detected,'no intelligence leak');
      mode('lost');review();replayAt=time;replayFrame(0);
      circuits[7].panel.off=true;rollCall();
      check(!r.late&&!dist(r.at,known)&&mark.late,'outage clears live alarm only');

      start();until(()=>g.y>1550,4,'approach');
      const caller=pos(g),contact=point(1590,1700);
      signal(contact,'sight',g);
      check(!dist(report.at,contact)&&!dist(r.at,caller)&&dist(r.at,contact)>100,
            'Security accounts for the caller separately from the reported contact');
      check(g.index===1&&r.due===time+20,'field report leaves the leg unfinished');

      start();circuits[7].panel.off=true;
      until(()=>g.index===2&&g.task==='patrol',15,'round continues during blackout');
      check(!r.confirmed&&!r.late&&!dist(r.at,g.home),'no offline check-ins');
      circuits[7].panel.off=false;
      until(()=>r.confirmed,6,'report after reconnection');
      check(g.index===2&&dist(r.at,g.loop[2])<16&&!r.late,'new fix after outage');

      start();
      Object.assign(desk,{x:480,y:1610});release(desk);
      check(!onDesk()&&!desk.round,'operator must return physically');
      until(onDesk,6,'resume Security');
      reset('hub');check(!enemies.some(e=>e.round||e.roll||e.station),'no hub patrols');
      reset();check(enemies.filter(e=>e.round&&!e.roll.confirmed).length===37,'new shift')
    }""")
    browser.close()
    print("Scheduled rounds, reports, interruptions, alternate stops, replay and reset passed.")
