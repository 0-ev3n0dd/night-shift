"""Duty changes, interrupted handovers and new patrol deadlines in the packed game."""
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
      let seed,g,out,post,spare,dt;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      function deploy(i){
        seed=415+i;op=i;pending[i]=null;
        reset();mode('live');muted=true;lamp=false;
        Object.assign(p,{x:90,y:2480})
      }
      function setup(desk=true,hz=30){
        deploy(1);dt=1/hz;
        g=enemies.find(e=>e.round&&e!==security.inspector);
        [post,spare]=enemies.filter(readyPost);
        enemies=[g,post,spare,security.operator];
        Object.assign(post,{x:1590,y:1770});
        Object.assign(spare,{x:390,y:370});
        post.home=post.station=pos(post);spare.home=spare.station=pos(spare);
        out=desk?security.operator:post;
        security.rota=desk?[out,post,spare]:[post,spare,security.operator];
        Object.assign(g,desk?point(550,1570):point(1590,1510));
        g.home=pos(g);g.loop=[pos(g),desk?point(450,1570):point(1590,1650)];
        g.round.check=0;g.postKnown=true;
        security.nextShift=0;
        rollCall();
        check(shiftJob?.g===g&&shiftJob.out===out,'assigned');
      }
      function until(test,limit,why){
        const end=time+limit;
        while(time<end&&!test()){
          update(dt);
          check(onDesk()&&staffed(),'desk vacant');
        }
        check(test(),why+' '+[time,g.task,g.x,g.y,out.task,shiftJob?.held])
      }
      for(const hz of [30,60,120])for(const desk of [true,false]){
        setup(desk,hz);
        const origin=pos(g),at=pos(out),loop=g.loop,roll=g.roll;
        const audit=security.inspector.audit={b:desk?g:out,posts:!desk};
        const kit=g.loadout,traits=out.traits,feed=out.feed;
        roll.due=.1;
        until(()=>shiftJob?.held>.2,10,'meet');
        check(dist(g,origin)>60&&!dist(out,at)&&g.roll===roll&&!roll.late&&
              (desk?security.operator===out:readyPost(out)),'physical approach before transfer');
        capture(true);const frame=track.at(-1).shift;
        check(frame.arrived&&!dist(frame.from,g)&&!dist(frame.at,at),'record exchange');
        const started=time-shiftJob.held;
        until(()=>!shiftJob,2,'handover');
        check(time-started>=1.199&&time-started<1.201+dt,'handover duration');
        check((desk?security.operator===g:readyPost(g))&&readyPost(spare),'new owner');
        check(audit.b===(desk?out:g),'inspector follows the assignment');
        check(g.loadout===kit&&out.traits===traits&&out.feed===feed,'identity and kit');
        check(!g.roll&&!g.round&&out.roll===roll&&out.loop===loop&&out.postKnown&&
              !g.postKnown&&!dist(out.home,origin)&&!dist(g.home,at),'assignment and map intelligence');
        check(!dist(roll.at,at)&&roll.confirmed===time&&roll.due>=out.until+4&&
              !roll.sent&&!roll.late&&security.rota.at(-1)===g,'fresh physical check-in');
        capture(true);check(track.at(-1).shift.desk===desk,'record completed handover');
        until(()=>out.task==='guard'&&atCheckpoint(out),12,'walk back around replacement');
        until(()=>dist(roll.at,origin)<16,2,'new checkpoint report');
        check(!dist(frame.at,at)&&dist(out,at)>60&&!roll.late&&!report&&!detected,'clean return');
        mode('lost');review();replayAt=track.at(-1).time;freezeReplay=true;replayFrame(0)
      }
      setup();until(()=>shiftJob?.held>.4,10,'start exchange');
      clouds=[{...pos(g),elapsed:2,refresh:0}];
      for(let i=0;i<50;i++)update(dt);
      check(shiftJob?.held===0&&onDesk()&&security.operator===out,'smoke resets exchange');
      clouds=[];until(()=>!shiftJob,3,'clear sight restored');
      check(security.operator===g,'completed after smoke');

      setup();until(()=>shiftJob?.held>.2,10,'desk approach');
      circuits[7].panel.off=true;update(dt);
      check(!shiftJob&&security.operator===out&&out.task==='monitor'&&g.round,'power interruption');
      circuits[7].panel.off=false;check(onDesk(),'desk staffed on restoration');
      setup(false);security.alarm=time+6;update(dt);
      check(!shiftJob&&readyPost(post)&&g.roll&&!g.changing,'alarm recall');
      setup(false);check(dispatchPost(out.station,'backup'),'reserve can still be dispatched');
      update(dt);check(!shiftJob&&g.roll&&out.station,'dispatch preempts handover');
      until(()=>out.receipt,1,'old post holder responds');
      check(out.receipt.kind==='backup'&&!g.station,'assignment unchanged');
      setup(false);g.path=[];update(dt);
      check(!shiftJob&&readyPost(post)&&!g.station&&g.roll,'partial path');
      setup(false);disturb(pos(g),75);update(dt);
      check(!shiftJob&&readyPost(post)&&['investigate','scan'].includes(g.task),'preserve investigation');
      setup(false);until(()=>shiftJob?.held>.2,10,'reserve approach');
      g.stun=2;update(dt);
      check(!shiftJob&&readyPost(post)&&g.roll&&!g.roll.late,'stun interrupts transfer');
      setup(false);const fix=pos(g.roll.at);g.hp=0;update(dt);
      check(!shiftJob&&!g.changing&&readyPost(post),'casualty cancels shift');
      time=g.roll.due;rollCall();check(g.roll.late&&!dist(fix,g.roll.at),'real absence still counts');
      setup();reset('hub');check(!shiftJob&&!enemies.some(b=>b.changing),'hub cleanup');

      for(let i=0;i<4;i++){
        deploy(i);
        const first=security.operator,lead=security.inspector;
        for(let j=0;j<30*200&&first===security.operator;j++){
          update(1/30);
          check(onDesk()&&staffed()&&!(shiftJob&&relief),'coverage and no double booking');
          if(shiftJob)check(time>=schedules[layoutPlan.shift].change&&shiftJob.g!==lead&&!shiftJob.g.roll.late,'scheduled arrival')
        }
        check(security.operator!==first&&first.roll&&!first.roll.late&&!detected&&
          enemies.length===38&&enemies.filter(e=>e.station).length===2&&
          enemies.filter(e=>e.round).length===35,'roster on operation '+i)
      }
    }""")
    browser.close()
    print("Desk and reserve transfers, interruption, patrol deadlines, replay and four missions passed.")
