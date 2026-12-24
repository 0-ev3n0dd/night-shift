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
      // Capture the actual painter order for each arm before the vest
      // hides the far glove. Check both shoulders across a stride.
      function checkArms(sprinting){
        const stroke=line,ellipse=oval,order=[];
        line=(x,y,u,v,color,width)=>{
          if(color==='#596554'&&(width===10||width===8))order.push(width===10?'upper':'fore');
          stroke(x,y,u,v,color,width)
        };
        oval=(x,y,w,h,color)=>{
          if(color==='#303a38'&&w===3.5)order.push('hand');
          ellipse(x,y,w,h,color)
        };
        try{operator(p,weaponOrigin())}finally{line=stroke;oval=ellipse}
        const arm=sprinting?'fore,hand,upper':'upper,fore,hand';
        check(order.join()===arm+','+arm,weapon.name+' arm order '+order)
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
      for(let index=0;index<6;index++){
        if(index>=4)kit[1]=index-4;
        setup(index<4?index:0);
        if(index>=4)switchTo(1);
        keys={KeyW:true,ShiftLeft:true};ticks(120);
        check(!swap&&weapon.index===index&&nearValue(gun.ready,-1),'sprint '+[index,weapon.index,gun.ready,swap,p.y]);
        for(const transfer of [0,1]){
          gun.transfer=transfer;
          for(let i=0;i<8;i++){
            p.phase=i*PI/4;
            for(const ready of [-1,-.65,0]){
              gun.ready=ready;checkArms(ready<0)
            }
          }
        }
      }
    }""")
    browser.close()
print("Sprint arm layers, turn inertia, ready positions, wall clearance and trigger transitions passed.")
