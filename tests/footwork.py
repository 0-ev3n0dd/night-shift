"""Check planted boots and equipment settling in the packed game."""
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
      reset();mode('live');
      const guard=enemies[0];
      enemies=[];
      function floor(o,k){
        const b=bootPose(o,k);
        check(Number.isFinite(b.x+b.y+b.liftFoot)&&b.liftFoot>=0&&b.liftFoot<=1,'ankle');
        return {x:o.x+b.x*cos(o.a)+b.y*sin(o.a),y:o.y+b.x*sin(o.a)-b.y*cos(o.a)}
      }
      function travel(o,dx,dy,hz){
        o.mx=dx/hz;o.my=dy/hz;o.x+=o.mx;o.y+=o.my;
        motion(o,1/hz)
      }
      for(const o of [p,guard])for(const hz of [120,144]){
        Object.assign(o,{x:1600,y:2300,a:0,gait:null,peek:0,right:0,forward:0});
        for(const [vx,vy] of [[0,-177],[130,0],[-130,0],[0,210]]){
          let locked=0,peak=0;
          const lifted=new Set();
          for(let i=0;i<hz;i++){
            const before=[floor(o,-1),floor(o,1)];
            travel(o,vx,vy,hz);
            const drift=o.gait.feet.map((f,j)=>dist(floor(o,f.k),before[j]));
            if(min(...drift)<.001)locked++;
            for(const f of o.gait.feet)if(f.lift>.3)lifted.add(f.k);
            peak=max(peak,hypot(o.gait.side,o.gait.push));
            check(o.gait.feet.some(f=>!f.lift),'no support')
          }
          check(lifted.size===2&&peak>.05,'stride and equipment');
          check(locked>hz*.75,'locked frames '+[vx,vy,locked,hz])
        }
        o.a=PI/2;
        for(let i=0;i<hz;i++)travel(o,0,0,hz);
        check(!o.gait.moving&&hypot(o.gait.side,o.gait.push)<.002,'settled');
        const feet=[floor(o,-1),floor(o,1)];
        for(let i=0;i<hz;i++)travel(o,0,0,hz);
        check(o.gait.feet.every((f,j)=>dist(feet[j],floor(o,f.k))<.001),'idle drift');
        o.x+=300;travel(o,0,0,hz);
        check(o.gait.feet.every(f=>dist(o,f)<12),'relocation')
      }
      reset();mode('live');enemies=[];
      Object.assign(p,{x:1710,y:1994,a:0});
      keys={KeyW:true};for(let i=0;i<24;i++)update(1/120);
      keys={KeyA:true};for(let i=0;i<40;i++)update(1/120);
      check(p.brace&&p.x<1700&&p.gait,'cover slide');
      keys={};for(let i=0;i<120;i++)update(1/120);
      check(!p.gait.moving,'cover stop');
    }""")
    browser.close()
print("Player and guard support, reversal, pivot, cover, equipment and idle checks passed.")
