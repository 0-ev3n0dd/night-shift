"""Connected cover transfers in the packed game."""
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
      const tap=code=>{
        window.dispatchEvent(new KeyboardEvent('keydown',{code}));
        window.dispatchEvent(new KeyboardEvent('keyup',{code}))
      };
      function tick(n,hz=120){
        for(let i=0;i<n;i++){
          const start=pos(p);
          update(1/hz);
          check(dist(start,p)<180/hz+.01,'teleport');
          check(!solid.some(r=>touches(p.x,p.y,r,15)),'intersected cover')
        }
      }
      const base=props.length;
      function setup(dir=1,inside=false,low=false){
        props.length=base;reset();mode('live');enemies=[];
        const r={x:1540,y:2170,w:120,h:80,type:low?'crate':'wall'};
        solid=[r];
        if(inside)solid.push({x:dir>0?1660:1510,y:2250,w:30,h:130,type:'wall'});
        props.push(...solid);
        Object.assign(p,{x:1600,y:2267,a:0});
        if(low)tap('Space');
        else{keys={KeyW:true};tick(5)}
        check(p.brace?.r===r,'attachment');
        keys=dir>0?{KeyD:true}:{KeyA:true};tick(100);
        check(p.brace?.r===r&&!p.brace.turn,'ordinary slide should stop')
      }
      for(const dir of [-1,1])for(const hz of [120,144]){
        setup(dir);
        if(dir<0)tap('KeyZ');
        focus=true;tick(hz,hz);
        check(nearValue(p.peek,18*dir,.02),'shoulder peek');
        tap('Space');check(p.brace?.turn,'outside start');
        tick(2*hz,hz);
        check(p.brace?.nx===dir&&p.y===2234&&p.x===1600+77*dir,'outside finish');
        check(!p.peek,'stale lean');
        keys={};tick(1);
        keys={KeyS:true};tick(3);tap('Space');keys={};tick(2*hz,hz);
        check(p.brace?.ny===1&&p.y===2267,'reverse turn');
        keys={KeyS:true};tick(1);check(!p.brace,'back away');
        setup(dir,true);tap('Space');tick(10);
        check(p.brace?.nx===-dir,'inside corner');
        keys={KeyS:true};tick(30);check(p.brace&&p.y>2275,'inside slide');
        setup(dir,false,true);tap('Space');tick(hz,hz);
        check(p.brace?.low&&p.brace.nx===dir&&p.crouch,'low transfer');
        keys={};tap('Space');check(!p.brace&&!p.crouch,'restore stance')
      }
      setup();const start=pos(p);
      solid.push({x:1670,y:2220,w:16,h:12,type:'crate'});
      tap('Space');tick(30);
      check(p.brace&&!p.brace.turn&&!dist(start,p)&&notice==='CORNER BLOCKED','obstruction');
      setup();tap('Space');tick(10);tap('Space');check(!p.brace,'cancel');
      setup();tap('Space');tick(10);keys={KeyS:true};tick(1);check(!p.brace,'abort by backing away');
      setup();tap('Space');tick(8);tap('ShiftLeft');check(!p.brace,'sprint cancel');
      setup();tap('Space');tick(12);
      solid.push({x:1670,y:2220,w:16,h:12,type:'crate'});
      tick(90);check(!p.brace&&notice==='CORNER BLOCKED','dynamic obstruction');
      setup();expend(p);loadGun();tap('Space');
      check(reload&&p.brace&&!p.brace.turn,'busy turn should not detach');
      props.length=base;
      // Follow both exposed ends of the real South Yard container.
      reset();mode('live');enemies=[];
      Object.assign(p,{x:918,y:2320,a:0});
      keys={KeyW:true};tick(76);keys={KeyD:true};tick(108);
      check(p.brace?.r.type==='cargo'&&p.x===969,'cargo setup');
      capturing='Space';captureBinding('KeyH');
      tap('KeyH');tick(130);
      check(p.brace?.nx===1&&p.x===1002,'rebound turn');
      keys={KeyW:true};tick(156);tap('KeyH');tick(125);
      check(p.brace?.ny===-1&&p.y===2093,'second corner');
      keys={};tap('KeyH');check(!p.brace,'plain key detaches')
    }""")
    browser.close()
print("Outside, inside, low cover, obstructions, both shoulders and cancellation passed.")
