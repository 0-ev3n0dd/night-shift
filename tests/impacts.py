"""Exercise projectile flight, surface feedback and moving scars in the packed game."""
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
      reset();mode('live');enemies=[];solid=[];
      const sounds=[];
      play=(name)=>sounds.push(name);
      Object.assign(p,{x:1600,y:2237,a:0});
      for(const w of arsenal){
        weapon=w;shots=[];
        launch(p,0,true);
        const b=shots[0],start=b.y;
        advanceRounds(1/120);
        check(shots.length===1&&Math.abs(start-b.y-w.mps*36/120)<.001,w.name+' speed');
        check(b.speed>10000&&b.speed<34000,w.name+' velocity');
      }
      const round=(x,y,z=30,slope=0)=>({x,y,z,slope,dx:0,dy:-1,travel:0,own:true,speed:30600});
      function strike(b){
        particles=[];shots=[b];effects=[];sounds.length=0;
        advanceRounds(1/120);
        check(!shots.length,'skipped cover');
        return effects.at(-1)
      }
      const panel={x:0,y:100,w:100,h:1};
      for(const [type,material,kind] of [['wall','stone','grit'],['locker','metal','spark'],
          ['crate','wood','wood'],['desk','wood','wood'],['cargo','metal','spark']]){
        const r={...panel,type};
        solid=[{...panel,y:99.5,type:'wall'},r];
        const fx=strike(round(50,270));
        check(fx.y===101&&fx.material===material&&sounds[0]===material,'first surface '+type);
        check(particles.some(t=>t.kind===kind)&&particles.every(t=>t.vy>0),'scatter '+type);
        check(scars.get(r)?.length===1,'missing scar');
        tickFX(.016);drawFX();
      }
      const crate={...panel,type:'crate',h:80};
      solid=[crate];
      strike(round(50,270,54,-.1));
      check(scars.get(crate)[0].top,'descending shot missed lid');
      solid=[];
      check(strike(round(50,270,20,-.2)).material==='stone','floor');
      const d={type:'door',hx:0,hy:100,base:0};
      orient(d,0);solid=[d];
      strike(round(25,270));orient(d,PI/4);
      const oldOval=oval,drawn=[];
      oval=(x,y)=>drawn.push([x,y]);
      drawScars(d,d.hx-8*d.v,d.hy+8*d.u,d.u,d.v,90);
      check(drawn.length===3&&Math.abs(drawn[0][0]-25)<.001,'hinge space');
      oval=oldOval;
      for(let i=0;i<40;i++)strike(round(25,270));
      check(scars.get(d).length===32,'scar limit');
      reset();check(!scars.has(d),'scar reset');
      reset('range');p.x=bay.x+120;
      const plate=enemies[3];shoot();
      for(let i=0;i<12;i++)advanceRounds(1/120);
      check(plate.holes.length===1&&effects.some(f=>f.material==='plate'),'range plate');
    }""")
    browser.close()
    print("Projectile travel, surface sounds, particles, door scars and plates passed.")
