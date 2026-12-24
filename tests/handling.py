"""Exercise turn inertia, muzzle clearance and firing from ready positions."""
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
      function setup(index=0){
        kit[0]=index;op=0;reset();mode('live');enemies=[];
        Object.assign(p,{x:1600,y:2300,a:0})
      }
      function ticks(n){
        for(let i=0;i<n;i++){update(1/120);frameAim(1/120)}
      }
      const delays=[],lag=[];
      for(const index of [1,0,3]){
        setup(index);
        turnOperator(.25);
        check(p.a===.25&&gun.trail<0,'turn response');
        ticks(6);lag.push(-gun.trail);
        const a=bearing(),origin=weaponOrigin();
        check(nearValue(lampBearing(),a),'flashlight');
        shoot();
        const s=shots[0];
        check(nearValue(s.dx,sin(a))&&nearValue(s.dy,-cos(a))&&
          nearValue(s.slope,origin.slope),'shot alignment');
        ticks(120);
        check(gun.trail===0,'settled');
        gun.steady=1;turnOperator(-.25);
        check(gun.trail>0&&gun.trail<.25*.32*swingWeight()*.5,'focus control');

        setup(index);
        keys={KeyW:true,ShiftLeft:true};ticks(66);
        check(gun.ready===-1&&lampReach()<throwDist/4,'low ready '+weapon.name);
        const cross=lampBearing()-bearing();
        check(cross<0&&shoulderOffset()+sin(cross)*weapon.len*cos(.61)<0,'support side');
        gun.transfer=1;
        check(nearValue(lampBearing()-bearing(),-cross),'mirrored carry');
        gun.transfer=0;
        shoot();
        check(!stats.fired&&gun.pending,'buffer tap');
        let delay=0;
        while(!stats.fired&&delay<35){ticks(1);delay++}
        check(stats.fired===1&&!gun.pending&&gun.ready===0,'first shot');
        delays.push(delay);ticks(60);
        check(stats.fired===1,'duplicate shot');

        setup(index);
        Object.assign(p,{x:1680,y:1994});ticks(45);
        check(gun.ready>.9,'high ready '+weapon.name+' '+gun.ready);
        focus=true;ticks(25);
        const wall=weaponOrigin();
        check(!gun.ready&&wall.tuck>.5&&wall.reach<wall.clearance,'wall retention');
        shoot();check(shots[0].y>=wall.y-wall.clearance,'wall bypass');
        ticks(1);check(!shots.length,'wall impact')
      }
      for(const list of [lag,delays])check(list[0]<list[1]&&list[1]<list[2],'weight '+list);
      for(const action of ['swap','pause','hold']){
        setup();keys={KeyD:true,ShiftLeft:true};ticks(66);shoot();
        check(gun.pending,'tap before '+action);
        if(action==='swap')switchTo(1);
        if(action==='pause'){mode('paused');mode('live')}
        if(action==='hold')fire=true;
        ticks(120);
        check(!gun.pending&&(action==='hold'?stats.fired>1:!stats.fired),action);
        if(action==='swap')check(!swap&&slot===1&&gun.ready<0,'sidearm sprint')
      }
    }""")
    browser.close()
print("Turn inertia, ready positions, wall clearance and trigger transitions passed.")
