"""Sample separate light contributions and projected actor silhouettes in Chromium."""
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
      reset();mode('live');solid=[];lamp=true;
      const [a,b]=enemies;
      Object.assign(p,{x:200,y:400,a:0});
      Object.assign(a,{x:200,y:230,a:0,torch:0,duck:0});
      Object.assign(b,{x:80,y:130,a:PI/2,torch:.55,duck:0});
      enemies=[a];
      const src=viewpoint(),prev=c;
      const patch=document.createElement('canvas');
      patch.width=500;patch.height=500;c=patch.getContext('2d',{willReadFrequently:true});
      const clear=()=>c.clearRect(0,0,500,500);
      const alpha=(x,y)=>c.getImageData(x,y,1,1).data[3];
      const floor=()=>{clear();lightFloor(src)};
      floor();
      check(!alpha(200,130)&&alpha(234,130)>0,'standing guard in weapon beam');
      check(!alpha(200,80)&&alpha(200,55)>0,'helmet and shadow end');
      a.duck=1;floor();check(alpha(200,105)>0,'crouch shortens silhouette');
      a.duck=0;a.x=245;floor();check(alpha(200,130)>0,'old position cleared');
      a.x=200;a.a=PI/2;floor();
      check(!alpha(222,126),'sideways weapon');
      a.reload=1;floor();check(alpha(222,126)>0,'weapon tucked on reload');
      a.reload=0;a.a=0;
      enemies=[a,b];floor();patrolLights();
      const both=alpha(200,130);
      clear();patrolLights();
      check(both>0&&alpha(200,130)===both,'second beam fills first shadow');
      b.y=230;clear();patrolLights();
      check(!alpha(260,230)&&alpha(260,260)>0,'guard casts across teammate beam');
      b.torch=0;b.x=200;b.y=185;floor();
      check(!alpha(200,130),'overlapping silhouettes remain dark');
      enemies=[a];
      const d={type:'door',hx:155,hy:320,base:0};solid=[d];
      orient(d,0);floor();check(!src.shadows.length&&!alpha(230,130),'closed door');
      orient(d,1.3);floor();check(src.shadows.length===1&&alpha(230,130),'open door');
      solid=[];clouds=[{x:200,y:315,elapsed:2,refresh:0}];tickSmoke(.01);
      floor();check(!src.shadows.length,'smoke prevents hidden silhouettes');
      clouds=[];floor();clear();
      lightFace(100,80,1,0,200,92,src);
      check(!alpha(100,47)&&alpha(150,47)>0,'wall behind guard');
      a.duck=1;floor();clear();lightFace(100,80,1,0,200,92,src);
      check(alpha(100,47)>0,'wall above crouching guard');
      a.duck=0;
      const f={x:200,y:165,z:74,exterior:true,zone:11};
      fixtures=[f];circuits=[];clear();drawLighting();
      check(!alpha(200,269)&&alpha(238,269)>0,'fixed light silhouette');
      f.broken=true;clear();drawLighting();check(!alpha(238,269),'broken source removed');
      // Compare the same floor pixel with and without an intervening guard.
      reset();mode('live');solid=[];enemies=[a];fixtures=[];
      Object.assign(p,{x:1600,y:1800});Object.assign(a,{x:1600,y:1560});
      const grid=circuits[11];
      grid.lamps=[{x:1600,y:1500,z:74,zone:11}];
      function red(actors){
        clear();c.save();c.translate(-1400,-1400);drawLighting(actors);c.restore();
        return c.getImageData(200,195,1,1).data[0]
      }
      check(red([])>red([a]),'room lamp');
      grid.panel.off=true;standby=startupSeconds;
      check(red([])>red([a]),'emergency lamp');
      grid.lamps[0].broken=true;
      check(red([])===red([a]),'no residual shadow in blackout');
      // The cached beam should feather before the hard visibility clip.
      // Three overlapping lamps must preserve detail on a bright surface.
      clear();c.save();c.translate(250,480);
      beamWash(400,.32,true);
      const image=beamSkins[1];
      check(alpha(250,280)>alpha(292,280)&&alpha(292,280)>alpha(315,280),'beam edge');
      box(-20,-220,40,40,'#808080');
      for(let i=0;i<3;i++)beamWash(400,.32,true);
      check(beamSkins[1]===image&&beamSkins.length===2,'light cache');
      const blue=c.getImageData(250,280,1,1).data[2];
      check(blue>128&&blue<255,'clipped white');
      c.restore();
      c=prev;reset();mode('live');goggles=true;lamp=true;
      frame(last);check(goggles&&lamp,'night vision composition')
    }""")
    browser.close()
print("Moving silhouettes, overlap, doors, smoke, walls, fixtures and NVG passed.")
