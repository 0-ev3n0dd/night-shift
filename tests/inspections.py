"""Scheduled supervisor visits, observed coverage and radio delivery in the packed game."""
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
      let seed,dt,g,post,spare,desk,patrol;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      function deploy(i,hz=30){
        seed=415+i;op=i;pending[i]=null;dt=1/hz;
        reset();mode('live');muted=true;lamp=false;
        Object.assign(p,{x:90,y:2480});
        g=security.inspector;desk=security.operator;
        [post,spare]=enemies.filter(readyPost);
        patrol=enemies.find(e=>e!==g&&e.round)
      }
      function setup(hz=30){
        deploy(1,hz);enemies=[g,post,spare,desk];
        Object.assign(g,{x:1590,y:1510,nextTour:0});
        g.loop=[pos(g),point(1590,1650)];g.home=pos(g);
        g.round.check=0;
        Object.assign(post,{x:1590,y:1770});post.station=post.home=pos(post);
        Object.assign(spare,{x:390,y:370});spare.station=spare.home=pos(spare);
        rollCall();
        check(g.audit?.b===post&&dist(g,g.goal)>100,'assigned fixed post');
      }
      function missing(b){Object.assign(b,{x:2690,y:610,hp:0,fall:1})}
      function until(test,seconds,why){
        const end=time+seconds;
        while(time<end&&!test())update(dt);
        check(test(),why+' '+[time,g.task,g.x,g.y,g.audit?.seen,g.audit?.clear,g.finding?.result])
      }
      for(const hz of [30,60,120]){
        setup(hz);
        const start=pos(g);
        until(()=>g.audit?.arrived,7,'physical arrival');
        check(dist(g,start)>100&&dist(g,post)>32&&dist(g,post)<115&&!g.finding,'approach');
        const arrived=time;
        until(()=>g.finding,3,'observation');
        check(time-arrived>=.6-dt-.00001&&g.finding.result==='STAFFED'&&onDesk(),'staff confirmed '+[hz,time-arrived,g.finding.result,onDesk()]);
        check(!report&&!detected&&readyPost(spare)&&readyPost(post),'quiet visit');
        until(()=>g.task==='guard'&&atCheckpoint(g),9,'rejoin round');
        check(!g.roll.late&&!g.roll.sent&&g.nextTour>=85,'supervisor accounted for');
        setup(hz);missing(post);
        until(()=>g.audit?.calling,8,'local gap');
        check(!transmissions.length&&!report,'no early broadcast');
        const sent=time;
        until(()=>spare.receipt,3,'desk dispatch');
        check(time-sent>=1.8-2*dt&&spare.receipt.kind==='vacancy','call and radio delay');
        check(!dist(spare.goal,post.station)&&dist(spare.goal,post)>500&&
              dist(spare.goal,p)>500&&!detected&&!report,'post only, preserves Ghost');
        capture(true);const record=track.at(-1).inspection;
        check(record.finding.result==='REPORTED','replay result');
        const at=pos(record.from);
        until(()=>dist(g,at)>20,3,'walk back');
        check(!dist(record.from,at),'immutable replay position');
        mode('lost');review();replayAt=track.at(-1).time;freezeReplay=true;replayFrame(0)
      }

      setup();missing(post);
      until(()=>g.audit?.arrived,6,'smoke test');
      clouds=[{...pos(post.station),elapsed:2,refresh:0}];
      for(let i=0;i<100;i++)update(dt);
      check(g.audit&&!g.audit.clear&&!g.audit.calling&&!transmissions.length,'smoke blocks observation');
      clouds=[];until(()=>g.audit?.calling,4,'visibility recovers');
      circuits[7].panel.off=true;update(dt);
      check(g.finding?.result==='NO LINK'&&!transmissions.length&&!report,'loss during call');
      circuits[7].panel.off=false;
      for(let i=0;i<60;i++)update(dt);
      check(readyPost(spare)&&!spare.receipt,'no delayed leak');

      setup();missing(post);until(()=>g.audit?.calling,8,'interruption');
      g.stun=2;update(dt);
      check(!g.audit&&!transmissions.length&&!g.finding,'interrupted call');
      setup();missing(post);g.path=[];update(dt);
      check(!g.audit&&g.finding.result==='BLOCKED'&&!transmissions.length,'partial path');
      setup();missing(post);missing(spare);
      until(()=>g.finding,9,'reserve unavailable');
      check(g.finding.result==='SEARCH'&&g.task==='investigate'&&!dist(g.memory,post.station)&&
            !report&&!detected,'local fallback search');
      setup();enemies.push(patrol);
      Object.assign(patrol,{x:1590,y:1640});
      patrol.loop=[pos(patrol),point(1590,1800)];patrol.round.breakAt=0;
      checkIn(patrol,true);offerBreak(patrol);
      check(relief?.cover===post,'relief assigned while supervisor inbound');
      until(()=>g.finding,9,'active rotation');
      check(g.finding.result==='EXCUSED'&&readyPost(spare)&&!report,'covering a break');
      setup();missing(post);post.excusedUntil=time+45;
      until(()=>g.finding,9,'authorized absence');
      check(g.finding.result==='EXCUSED'&&readyPost(spare)&&!transmissions.length,'no false post gap');
      setup();disturb(pos(g),75);update(dt);
      check(!g.audit&&['investigate','scan'].includes(g.task),'investigation overrides inspection');

      function checkpoint(){
        setup();enemies.push(patrol);
        Object.assign(patrol,{x:1590,y:1630,until:30});
        patrol.loop=[pos(patrol),point(1590,1770)];
        patrol.round.depart=2;
        checkIn(patrol,true);
        check(inspectionLeg(g,false)&&g.audit.b===patrol,'announced checkpoint');
        missing(patrol);missing(post)
      }
      checkpoint();
      const fix=pos(patrol.roll.at);
      until(()=>g.audit?.clear>=1.6,7,'empty checkpoint');
      check(!patrol.roll.late&&!g.finding&&!transmissions.length,'wait for scheduled arrival');
      until(()=>spare.receipt,9,'missing patrol');
      check(spare.receipt.kind==='missing'&&patrol.roll.sent&&!dist(spare.goal,fix)&&
            !transmissions.length&&!detected&&!report,'one dispatch to confirmed fix');
      checkpoint();patrol.roll.confirmed=time+.1;
      until(()=>g.finding,8,'newer radio fix');
      check(g.finding.result==='MOVED ON'&&!transmissions.length,'cleared by a later report');
      setup();reset('hub');check(!security.inspector,'hub cleanup');

      for(let i=0;i<4;i++){
        deploy(i);
        const rounds=enemies.filter(e=>e.round);
        check(rounds.length===35&&rounds.includes(g)&&enemies.length===38&&
              rounds.filter(e=>room(e)<terminalRooms).every(e=>e.traits.experience<=g.traits.experience),'senior terminal patrol');
        until(()=>g.audit,100,'scheduled tour '+i);
        check(time>=schedules[layoutPlan.shift].tour&&g.audit.posts&&!g.rotating&&onDesk(),'post first');
        until(()=>g.finding&&!g.finding.posts,90,'checkpoint visit '+i);
        check(['STAFFED','EXCUSED','MOVED ON'].includes(g.finding.result)&&
              onDesk()&&!g.roll.sent&&!detected&&!report,'normal tour '+i);
        operator(g)
      }
    }""")
    browser.close()
    print("Supervisor tours, physical observation, relief, radio loss, dispatch and replay passed.")
