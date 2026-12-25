"""Guard lighting, visibility, room power and recovery in the packed game."""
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
      const tick=n=>{for(let i=0;i<n;i++)lightingStep(1/120)};
      reset();mode('live');lamp=false;
      const g=enemies[0];enemies=[g];
      const panel=circuits[11].panel;
      const tap=()=>{for(const type of ['keydown','keyup'])
        window.dispatchEvent(new KeyboardEvent(type,{code:'KeyF'}))};
      Object.assign(p,{x:panel.x,y:panel.y+25});
      check(reachableBreaker()===panel,'reach panel');
      tap();check(!powered(11),'switch off');
      tap();check(powered(11),'restore power');
      Object.assign(p,{x:1600,y:1790,a:0});
      Object.assign(g,{x:1610,y:1475,a:PI,cd:10,until:12,stun:0});
      check(sightLine(g,p),'clear lane');
      tick(100);check(!torchStrength(g)&&!adaptation,'lit room');
      switchBreaker(panel);tick(20);
      check(!torchStrength(g)&&concealment()===1,'activation delay');
      const early=adaptation;
      guardThink(g,1/120);check(!g.glimpse&&!g.alert,'darkness hides player');
      tick(110);check(beamExposure>.9&&adaptation>early&&adaptation<1,'beam and adaptation');
      guardThink(g,1/120);check(g.glimpse>0&&!g.alert,'gradual recognition');
      g.a=PI+.55;tick(1);check(!beamExposure,'peripheral concealment');
      g.a=PI;tick(1);
      clouds.push({x:1605,y:1630,elapsed:2,refresh:0});tickSmoke(.01);tick(1);
      check(!beamExposure&&!sightLine(g,p),'smoke blocks beam');
      clouds=[];g.stun=1;tick(1);check(!beamExposure&&!torchStrength(g),'stun');
      g.stun=0;tick(80);g.hp=0;tick(1);check(!beamExposure,'downed guard');
      g.hp=1;tick(80);
      switchBreaker(panel);tick(90);
      check(!torchStrength(g)&&adaptation<.1,'light recovery');
      panel.broken=true;check(!powered(11),'destroyed panel');
      Object.assign(p,{x:panel.x,y:panel.y+25});
      check(!reachableBreaker(),'cannot reset shot breaker');
      // Isolate the operator shadow before putting a worker in the beam.
      // A random Receiving spawn can otherwise shade the edge sample.
      const worker=civilians[2];civilians=[];
      const d={type:'door',hx:1555,hy:1630,base:0};
      solid=[d];Object.assign(p,{x:1600,y:1790});g.x=1600;g.a=PI;
      function sample(){
        const prev=c;
        const patch=document.createElement('canvas');
        patch.width=200;patch.height=400;
        c=patch.getContext('2d');
        c.translate(-1500,-1450);
        patrolLights();
        c=prev;
        const pixel=(x,y)=>patch.getContext('2d').getImageData(x,y,1,1).data[3];
        check(pixel(100,110)>0,'beam missing on guard side');
        return [pixel(100,300),pixel(100,363),pixel(134,363)]
      }
      function beam(angle,expected){
        orient(d,angle);tick(80);
        const center=beamPath(viewpoint(g),g.a,patrolReach,patrolCone,32)
          .find(r=>Math.abs(r.dx)<.000001);
        check((center.d>315)===expected&&!!beamExposure===expected&&sightLine(g,p)===expected,
          'render and perception through door '+angle);
        const [lane,shadow,edge]=sample();
        check(!!lane===expected,'light painted through obstruction');
        if(expected)check(!shadow&&edge,'operator shadow')
      }
      beam(0,false);beam(.35,false);beam(1.23,true);beam(PI/2,true);
      civilians=[Object.assign(worker,{x:1626,y:1720})];
      check(!sample()[2],'worker shadow');
      civilians=[];
      d.shattered=true;beam(0,true);
      solid=[{type:'desk',x:1560,y:1630,w:80,h:34}];
      g.duck=1;tick(1);check(!beamExposure,'low beam blocked');
      g.duck=0;tick(1);check(beamExposure>.9,'standing beam clears desk');
      reset();check(!adaptation&&!beamExposure&&powered(11),'mission reset');
      const cam=security.cameras[0],f=circuits[cam.zone].panel;
      switchBreaker(f);check(!connected(cam),'local feed dark');
      switchBreaker(f);check(connected(cam),'local feed restored');
      cam.broken=true;switchBreaker(f);switchBreaker(f);
      check(!connected(cam),'broken feed stays offline')
    }""")
    browser.close()
print("Power, lighting, perception, smoke, cover, door geometry and feed recovery passed.")
