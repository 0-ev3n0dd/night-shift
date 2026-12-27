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
          const lifted=new Set(),previous=[false,false];
          for(let i=0;i<hz;i++){
            const before=[floor(o,-1),floor(o,1)];
            travel(o,vx,vy,hz);
            const drift=o.gait.feet.map((f,j)=>dist(floor(o,f.k),before[j]));
            for(const [j,f] of o.gait.feet.entries()){
              if(f.planted&&previous[j]){
                check(drift[j]<.001,'support slipped '+[vx,vy,i,j,drift[j],f.x-o.x,f.y-o.y]);locked++
              }
              previous[j]=f.planted
            }
            for(const f of o.gait.feet)if(f.lift>.3)lifted.add(f.k);
            peak=max(peak,hypot(o.gait.side,o.gait.push));
            check(o.gait.feet.some(f=>!f.lift),'no support')
          }
          check(lifted.size===2&&peak>.05,'stride and equipment');
          check(locked>hz*.05,'midstance contact '+[vx,vy,locked,hz])
        }
        o.a=PI/2;
        for(let i=0;i<hz;i++)travel(o,0,0,hz);
        check(!o.gait.pivot&&hypot(o.gait.side,o.gait.push)<.002,'settled');
        const feet=[floor(o,-1),floor(o,1)];
        for(let i=0;i<hz;i++)travel(o,0,0,hz);
        check(o.gait.feet.every((f,j)=>dist(feet[j],floor(o,f.k))<.001),'idle drift');
        o.x+=300;travel(o,0,0,hz);
        check(o.gait.feet.every(f=>dist(o,f)<12),'relocation')
      }
      // A loaded support foot keeps its toe direction as the sight line
      // changes. Balance should follow that foot and return to neutral.
      for(const o of [p,guard])for(const hz of [30,60,120,144]){
        Object.assign(o,{x:1600,y:2300,a:0,phase:0,gait:null,peek:0,right:0,forward:0});
        let samples=0;
        for(let i=0;i<2*hz;i++){
          const old=o.gait?.feet.map(f=>f.planted?o.a+bootPose(o,f.k).yaw:null);
          o.a=.15*sin(i/hz*5);travel(o,0,-177,hz);
          const g=o.gait;
          check(Math.abs(g.balance)<=1.85&&g.compression>=0&&g.compression<2.37,'weight limits');
          for(const [j,f] of g.feet.entries()){
            if(f.planted&&old?.[j]!=null){
              check(nearValue(o.a+bootPose(o,f.k).yaw,old[j]),'toe swivel');
              check(g.balance*f.k>0,'loaded wrong leg');
              samples++
            }
          }
        }
        check(samples>hz*.12,'missing load transfers');
        for(let i=0;i<hz;i++)travel(o,0,0,hz);
        check(Math.abs(o.gait.balance)<.01&&o.gait.compression<.01,'unsettled hips')
      }
      // Count actual lift cycles and compare them with audible landings.
      const hits=[];
      play=(name,level,actor,opts)=>{if(opts?.wet===.38)hits.push(actor)};
      for(const o of [p,guard])for(const hz of [120,144]){
        for(const [speed,rate] of [[91,1.62],[177,2.394],[265,3.45]]){
          for(const angle of [0,PI/4,PI/2]){
            Object.assign(o,{x:1600,y:2300,a:0,phase:0,gait:null,right:0,forward:0});
            hits.length=0;
            let lifted=0,last=0,count=0,contact=0,plants=0;
            for(let i=0;i<4*hz;i++){
              // Keep the guard within audible range of the listener.
              if(o===guard){p.x=o.x+100;p.y=o.y}
              travel(o,speed*sin(angle),-speed*cos(angle),hz);
              // Every complete step must contain a consecutive locked
              // interval, including the shorter sideways support phase.
              if(o.gait.feet.some(f=>f.planted))contact++;
              else if(contact){
                const minTime=(angle===0?16:angle===PI/4?12:7)/Math.max(speed,130);
                check(contact>=Math.floor(hz*minTime),'plant too short '+[contact,hz,speed,angle]);
                plants++;contact=0
              }
              const now=o.gait.feet.find(f=>f.lift>.12)?.k||0;
              if(now&&!lifted){
                check(last!==now,'feet failed to alternate');
                last=now;count++
              }
              lifted=now;
              check(count>=hits.length&&count-hits.length<=1,'sound out of sync')
            }
            check(plants>=Math.floor(4*rate),'skipped plant');
            check(Math.abs(count-4*rate)<1,'cadence '+[speed,angle,count]);
            check(hits.length===Math.floor(4*rate),'audible landings')
          }
        }
      }
      reset();mode('live');enemies=[];
      Object.assign(p,{x:1710,y:1994,a:0});
      keys={KeyW:true};for(let i=0;i<24;i++)update(1/120);
      keys={KeyA:true};for(let i=0;i<40;i++)update(1/120);
      check(p.brace&&p.x<1700&&p.gait,'cover slide');
      keys={};for(let i=0;i<120;i++)update(1/120);
      check(!p.gait.pivot&&p.gait.feet.every(f=>!f.lift),'cover stop');
    }""")
    browser.close()
print("Player and guard support, reversal, pivot, cover, equipment and idle checks passed.")
