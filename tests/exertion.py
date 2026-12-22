"""Check the effect of carried mass on sprinting, breathing and recovery."""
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
      const breaths=[];
      play=(name,level)=>{if(name==='breath')breaths.push(level)};
      function setup(armor){
        kit=[0,0,0,1,0,armor,0];op=0;reset();mode('live');enemies=[];
        Object.assign(p,{x:1600,y:2300,a:0});breaths.length=0
      }
      function run(seconds,hz=120){
        for(let i=0;i<seconds*hz;i++)update(1/hz)
      }
      function shuttle(armor,hz){
        setup(armor);
        for(let i=0;i<6;i++){
          keys={ShiftLeft:true,[i%2?'KeyA':'KeyD']:true};run(1,hz);
          check(p.x>1500&&p.x<1950&&nearValue(p.y,2300),'Receiving route')
        }
        check(breaths.length&&p.wind>0,'breathing');
        return p.fatigue
      }
      const light=shuttle(0,120),heavy=shuttle(2,120);
      check(heavy>light+.1&&heavy<1,'kit cost');
      check(nearValue(heavy,shuttle(2,144),.005),'frame rate');
      const mass=carriedMass(charges),tired=sprintSpeed(mass);
      switchTo(1);
      check(carriedMass(charges)===mass&&p.fatigue>0,'swap bypass');
      check(carriedMass(charges-1)<mass,'spent equipment');
      const before=p.fatigue;
      mode('paused');mode('live');
      check(p.fatigue===before,'pause bypass');
      run(1);
      check(p.fatigue<before&&p.wind>p.fatigue,'breathing recovery lag');
      const wind=p.wind;
      p.respiration=PI/2;weaponMotion(1/120,0,0);
      const lifted=gun.bob;
      p.wind=0;weaponMotion(1/120,0,0);
      check(lifted>gun.bob+.005,'vertical breath sway');
      p.wind=wind;run(12);
      check(!p.fatigue&&!p.wind&&sprintSpeed(mass)>tired,'full recovery');
      const n=breaths.length;run(3);check(n===breaths.length,'resting audio');
      setup(1);Object.assign(p,{x:1680,y:1994});
      keys={KeyW:true,ShiftLeft:true};run(1);const blocked=p.y;run(2);
      check(!p.fatigue&&nearValue(p.y,blocked)&&blocked>1991&&blocked<1994,'wall drain '+[p.y,p.fatigue,p.my]);
      setup(1);keys={KeyD:true,ShiftLeft:true};focus=true;run(1);
      check(!p.fatigue,'focus walking');
      ac=new OfflineAudioContext(2,48000,48000);
      for(let i=0;i<4;i++){
        const data=caseSample('breath',i).getChannelData(0);
        const energy=(start,end)=>data.slice(start,end).reduce((a,v)=>a+v*v,0);
        check(energy(0,9600)>1&&energy(11000,24000)>1,'breath audio')
      }
    }""")
    browser.close()
print("Carried kit, exertion, wall contact, recovery, breath audio and sight movement passed.")
