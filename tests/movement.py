"""Exercise player momentum, cover and collision in the packed game."""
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
      function check(ok,message){if(!ok)throw Error(message)}
      function nearValue(a,b,tol=.001){return Math.abs(a-b)<tol}
      function frames(hz,count){
        const steps=Math.ceil(120/hz);
        for(let i=0;i<count*steps;i++)update(1/(hz*steps))
      }
      function setup(place){
        course=false;op=0;reset(place);mode(place==='hub'?'hub':'live');
        if(place==='hub')Object.assign(p,{x:0,y:238,a:0});
        if(place==='range')Object.assign(p,{x:bay.x,y:bay.y+50,a:0});
        if(place==='mission'){enemies=[];Object.assign(p,{x:1600,y:2237,a:0})}
      }
      const steps=[];
      play=(name,level,actor)=>{if(actor===p&&['wet','grid'].includes(name))steps.push(pos(p))};
      for(const place of ['hub','range','mission']){
        for(const [gait,top] of [['walk',177],['sprint',265],['focus',91],['duck',177*.56]]){
          setup(place);
          for(const hz of [30,60,120,144]){
            const start=pos(p);
            steps.length=0;step=p.phase=0;
            keys={KeyD:true,ShiftLeft:gait==='sprint'};focus=gait==='focus';p.crouch=gait==='duck';
            frames(hz,1);
            check(p.vx>0&&p.vx<top&&p.loadX>0,'acceleration '+place+gait);
            frames(hz,hz/2-1);
            check(nearValue(p.vx,top),'cruise '+place+gait);
            const moving=p.x;
            keys={};frames(hz,hz/6);
            check(nearValue(p.x-moving,top*top/7200)&&p.vx===0,'braking '+place+gait+hz);
            check(nearValue(p.x-start.x,top*(.5-top/3500+top/7200)),'frame rate '+hz);
            check(steps.length===Math.floor((p.x-start.x)*.06/PI),'step count '+gait);
            if(steps.length)check(nearValue(steps[0].x-start.x,PI/.06,2.3),'foot timing');
            Object.assign(p,start);stopMovement()
          }
        }
      }
      setup('mission');
      keys={KeyW:true,KeyD:true};frames(120,30);
      check(nearValue(hypot(p.vx,p.vy),177)&&nearValue(p.vx,-p.vy),'diagonal boost');
      keys={KeyD:true};frames(120,30);
      keys={KeyA:true};frames(120,2);
      check(p.vx>0&&p.vx<177&&p.loadX<0,'counter-step');
      frames(120,22);check(nearValue(p.vx,-177),'reverse');
      p.a=PI/2;frames(120,1);
      check(p.vx<0&&p.vy<0,'turn teleported velocity');
      mode('paused');mode('live');const still=pos(p);frames(120,20);
      check(dist(p,still)===0&&p.vx===0&&p.vy===0,'pause drift');
      setup('mission');Object.assign(p,{x:1680,y:2070});
      keys={KeyW:true};frames(120,100);
      check(p.brace&&p.y===1994&&p.vy===0,'wall attachment');
      keys={KeyA:true};frames(120,70);
      check(p.brace&&p.x===1661&&!p.vx,'corner stop');
      focus=true;frames(120,60);
      check(!p.peek,'peek through closed door');
      const door=entries[2].d;door.open=true;orient(door,-PI/2);frames(120,60);
      check(p.peek<0&&!solid.some(r=>touches(viewpoint().x,viewpoint().y,r,1)),'corner peek');
      keys={KeyS:true};frames(120,1);check(!p.brace&&p.vy>0,'immediate detach');
      setup('mission');Object.assign(p,{x:1600,y:2000});
      keys={KeyW:true,ShiftLeft:true};frames(120,50);
      check(p.y>=1983&&p.y<1986&&p.vy===0,'closed door');
      keys={};const blocked=pos(p);frames(120,20);
      check(dist(p,blocked)===0,'stored collision velocity');
      setup('hub');Object.assign(p,{x:bay.x,y:bay.door+36});
      keys={KeyW:true};frames(120,50);
      check(state==='live'&&p.vy===-177,'range transition');
      frames(120,180);
      check(p.y===bay.y-38&&!p.vy,'range boundary');
      keys={KeyS:true};frames(120,180);
      check(state==='hub'&&p.vy===177,'hub transition');
      // Strafe at the line and compare the live reticle to actual paper hits.
      setup('range');p.y=bay.y;keys={KeyD:true};
      for(const n of [5,4]){
        frames(120,n);
        const {origin,distance,body}=frameAim(1/120);
        check(body===enemies[2],'plate missed during movement');
        const z=origin.z+distance*origin.slope;
        const x=origin.x+distance*sin(bearing());
        cool=0;shoot();advanceRounds(.04);
        const [u,v]=body.holes.at(-1);
        check(nearValue(v,-z*Math.sqrt(2/3))&&nearValue(u,(x-body.x)*cos(bearing())),'moving laser');
        keys={}
      }
      course=true;reset('range');mode('live');run.stage=1;
      Object.assign(p,{x:gates[1].x,y:gates[1].y+75});
      keys={KeyW:true};frames(120,90);
      check(run.start!==null&&run.stage===1&&p.vy===0,'course beam');
      p.crouch=true;frames(120,100);check(run.stage===2,'crouch through gate')
    }""")
    browser.close()
    print("Movement, footfalls, cover, pause, thresholds and course checks passed.")
