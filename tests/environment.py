"""Play through mission damage, broken sightlines, devices and mission resets."""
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
      reset();mode('live');
      const sounds=[];
      play=(name)=>sounds.push(name);
      check(circuits.length===101&&circuits.every(c=>c.panel&&c.lamps.length===2),'missing fixtures');
      const guard=enemies[0],far=enemies[1];
      // Keep randomized worker spawns out of the scripted firing lanes.
      civilians=[];enemies=[guard,far];
      Object.assign(guard,{x:1590,y:1870,task:'guard',role:null});
      Object.assign(far,{x:470,y:380,task:'guard',role:null});
      const d=entries[2].d;
      const lineOfFire=z=>ray({x:1600,y:2030},0,-1,130,z);
      check(lineOfFire(47)<130,'intact window');
      const fireAt=(x,y,z=47,gun=0,dt=.008)=>{
        weapon=arsenal[gun];shots=[];
        Object.assign(p,{x:x-10.5,y,a:0,duck:(47-z)/22});
        launch(p,0,true);
        const round=shots[0];
        advanceRounds(dt);
        return round
      };
      // Isolate the sound of breaking glass from the muzzle report.
      const emit=emitNoise;emitNoise=()=>{};
      const b=fireAt(1600,2100,47,0,.003);
      check(d.shattered&&lineOfFire(47)===130&&lineOfFire(25)<130,'window aperture');
      check(sounds.includes('shatter')&&guard.task==='investigate'&&far.task==='guard','local hearing');
      check(guard.memory.y===1968&&touches(d.cx,d.cy,d,15),'noise location and solid threshold');
      check(b.damage<1&&b.damage>0&&b.speed<weapon.speed,'glass attenuation');
      advanceRounds(.009);
      check(guard.hp<2&&guard.hp>1,'shot continued to guard');
      enemies=[];emitNoise=emit;
      for(let i=0;i<420;i++)tickCases(1/120);
      check(casings.some(c=>c.fragment==='glass'&&c.asleep),'settled glass');
      for(let i=0;i<4;i++)fireAt(1600,2100,25);
      check(d.wear===4&&!d.ruined,'progressive damage');
      fireAt(1600,2100,25);
      check(d.ruined&&!solid.includes(d)&&!touches(d.cx,d.cy,d,15)&&lineOfFire(25)===130,'destroyed leaf');
      const crate=props.find(r=>r.type==='crate'&&r.x===1214);
      const pistol=fireAt(1240,2380,25,4,.02);
      check(!shots.length&&pistol.y===2267,'pistol stopped by crate');
      const rifle=fireAt(1240,2380,25,3,.005);
      check(shots.length&&rifle.y<2267&&rifle.y>2200,'ends step within wood');
      advanceRounds(.005);
      check(rifle.y<2200&&crate.wear===2.8,'no second entry cost');
      fireAt(1240,2380,25,3);fireAt(1240,2380,25,3);
      check(coverHeight(crate)<25&&crate.ruined,'collapsed pallet');
      focus=true;
      const grid=circuits[11],light=grid.lamps[0];
      fireAt(light.x,1680,47,0,.012);
      check(light.broken&&darkness(11)===.5,'focused light');
      fireAt(grid.panel.x,grid.panel.y+115,47,0,.015);
      check(!powered(11)&&darkness(11)===1,'power cut');
      Object.assign(p,{x:1600,y:1770});
      const observer=guard;
      Object.assign(observer,{x:p.x,y:p.y-320,a:PI,task:'guard',alert:false,stun:0});
      enemies=[observer];lamp=false;
      guardThink(observer,1/120);
      check(!observer.alert,'unlit sight distance');
      lamp=true;
      guardThink(observer,1/120);
      check(observer.alert,'flashlight reveals player');
      reset();mode('live');enemies=[];civilians=[];focus=true;
      check(!d.shattered&&!d.ruined&&!crate.ruined&&powered(11)&&!casings.length,'reset');
      const cam=security.cameras[0];
      fireAt(cam.screen.x,1890,47,0,.01);
      check(cam.screen.broken&&!connected(cam)&&connected(security.cameras[1]),'individual monitor');
      const second=security.cameras[1];
      Object.assign(second,{x:1600,y:1700});
      fireAt(1600,1860);
      check(second.broken&&!connected(second),'elevated camera');
      reset();mode('live');enemies=[];
      const sealed=doors.find(d=>d.access==='sealed');
      for(let i=0;i<7;i++){
        shots=[{x:sealed.cx-sealed.v*60,y:sealed.cy+sealed.u*60,z:47,dx:sealed.v,dy:-sealed.u,
          energy:140,force:2,travel:0,speed:26000,own:true,damage:2}];
        advanceRounds(.005)
      }
      check(!sealed.shattered&&!sealed.ruined&&sealed.access==='sealed','barricade protection');
      reset('range');check(!fixtures.length&&!circuits.length,'training isolation')
    }""")
    browser.close()
    print("Penetration, debris, hearing, devices, circuits and resets passed.")
