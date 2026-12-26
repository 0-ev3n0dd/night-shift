"""Walk through each destroyed timber partition and check the guard navigation grid."""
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
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      muted=true;op=0;
      const panels=props.filter(r=>r.panel);
      check(panels.length===8,'mission spans');
      for(const r of panels){
        reset();mode('live');enemies=[];
        const x=r.x+r.w/2,y=r.y+r.h/2;
        const transmission=()=>acousticField(point(x-40,y))(point(x+40,y));
        check(transmission()>80,'sealed acoustic path');
        const cell=closestCell({x:x-40,y});
        check(!fixtures.some(f=>overlap(f.x,f.y,r,6)),'fixture on breakable span');
        check(circuits.every(grid=>grid.lamps.length===2&&grid.panel),'intact fixtures');
        const across=()=>route({x:x-40,y},{x:x+40,y}).some(a=>overlap(a.x,a.y,r,0));
        check(!across()&&solid.includes(r),'initial collision');
        Object.assign(p,{x:x-44,y,a:PI/2});
        for(let i=1;i<=8;i++){
          shots=[{x:x-35,y,z:48,dx:1,dy:0,slope:0,speed:12000,damage:1,force:1,energy:2,travel:0,own:true}];
          advanceRounds(.01);
          check(r.ruined===(i===8),'failure threshold '+i)
        }
        check(!solid.includes(r)&&across()&&clearView(p,{x:x+40,y}),'navigation '+x+','+y);
        check(transmission()===80,'audible through opening');
        check(casings.some(b=>b.board&&b.h>50),'falling beams');
        for(const dir of [1,-1]){
          stopMovement();releaseCover();
          Object.assign(p,{x:x-dir*43,y,a:dir*PI/2});keys.KeyW=true;
          for(let n=0;n<100&&(p.x-x)*dir<32;n++)update(1/120);
          keys.KeyW=false;
          check((p.x-x)*dir>=32&&!p.brace,'walk both ways '+x+','+y+' dir '+dir)
        }
        for(let n=0;n<300;n++)tickCases(1/120);
        check(casings.some(b=>b.board&&b.asleep&&!b.h),'settled wood');
        reset();
        check(!across()&&solid.includes(r)&&!r.ruined&&!r.wear,'reset');
        check(cell.links.every(a=>a.links.includes(cell)),'reciprocal links')
      }
    }""")
    browser.close()
    print("All eight timber openings, movement both ways, debris and navigation passed.")
