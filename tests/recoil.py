"""Check vertical movement and shot placement in the packed game."""
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    game = Path(__file__).resolve().parents[1] / "index.html"
    page.route("http://localhost/", lambda route: route.fulfill(path=game))
    page.goto("http://localhost/")
    page.on("console", lambda message: print(message.text))
    page.evaluate("""()=>{
      function check(ok,message){if(!ok)throw Error(message)}
      kit[0]=0;
      reset('range');mode('live');
      p.x=bay.x+120;
      const plate=enemies[3];
      time=1;weaponMotion(1/120,0,0);
      const idle=gun.bob;
      focus=true;gun.steady=1;weaponMotion(1/120,0,0);
      check(idle>0&&gun.bob>0&&gun.bob<idle,'focused breath');
      function tap(){
        const aim=frameAim(1/60);
        check(aim.body===plate,'missing plate');
        const z=aim.origin.z+aim.distance*aim.origin.slope;
        shoot();
        for(let i=0;i<30;i++)advanceRounds(1/120);
        check(Math.abs(plate.holes.at(-1)[1]+z*Math.sqrt(2/3))<.001,'laser / impact mismatch')
      }
      tap();
      const half=recoilDuration()/2;
      weaponMotion(half,0,0);
      check(weaponOrigin().slope>gun.bob+gun.rise+.005,'missing muzzle kick');
      weaponMotion(weapon.interval-half,0,0);cool=0;
      check(gun.liftTime===0,'uncompensated kick at next shot');
      tap();
      check(plate.holes.length===2,'lost follow-up shot');
      weaponMotion(1,0,0);
      check(Math.abs(gun.rise)<.0001&&Math.abs(gun.yaw)<.0001,'recovery');
      const o=weaponOrigin();
      check(!contact(o,0,-1,490,true,.08).body,'overhead hit');
      check(contact(o,0,-1,490,true,-.2).distance===o.z/.2,'ground collision');
      kit[0]=2;reset('range');shoot();
      check(shots.length===8&&shots.some(b=>b.slope>0)&&shots.some(b=>b.slope<0),'pellet cone')
      // Measure all rays at 10 m, including misses outside the paper plate.
      // Each pair of runs uses the same random stream and breathing phases.
      const random=Math.random;
      function pattern(index,focused){
        let seed=217;
        Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223)>>>0)/4294967296;
        kit[0]=index;reset('range');mode('live');focus=focused;
        const initial={...gun,steady:Number(focused)},early=[],late=[];
        for(let j=0;j<80;j++){
          gun={...initial};weapon.feed=issueFeed(weapon);ammo=weapon.cap;cool=0;time=j*2.41;
          weaponMotion(1/120,0,0);
          for(let i=0;i<weapon.cap;i++){
            shoot();
            const b=shots.pop();
            const sample=[360*b.dx/-b.dy,360*b.slope/-b.dy];
            if(i<4)early.push(sample);
            if(i>=12)late.push(sample);
            effects=[];particles=[];clearCases();
            time+=weapon.interval;weaponMotion(weapon.interval,0,0);cool=0
          }
        }
        const rms=a=>Math.sqrt(a.reduce((sum,[x,y])=>sum+x*x+y*y,0)/a.length);
        const mean=k=>late.reduce((sum,v)=>sum+v[k],0)/late.length;
        return {early:rms(early),late:rms(late),x:mean(0),y:mean(1)}
      }
      for(const i of [0,1]){
        const hip=pattern(i,false),focused=pattern(i,true);
        console.log(arsenal[i].name,JSON.stringify({hip,focused}));
        for(const group of [hip,focused]){
          check(hypot(group.x,group.y)<group.late*.1,'directional bias');
          check(group.late>group.early*1.6,'sustained fire did not open group')
        }
        check(hip.late>focused.late*2,'focus did not tighten group')
      }
      Math.random=random;
    }""")
    browser.close()
    print("Breathing, recoil, recovery, impact height and pellet spread passed.")
