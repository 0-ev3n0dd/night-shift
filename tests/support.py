"""Check actual fore-end contact, support cancellation and range groups."""
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    page.add_init_script("window.requestAnimationFrame=()=>0")
    game = Path(__file__).resolve().parents[1] / "index.html"
    page.route("http://localhost/", lambda route: route.fulfill(path=game))
    page.on("console", lambda m: print(m.text[:100]) if "rested" in m.text else None)
    page.goto("http://localhost/")
    page.evaluate("""()=>{
      function check(ok,message){if(!ok)throw Error(message)}
      function nearValue(a,b,tol=.001){return Math.abs(a-b)<tol}
      function ticks(n){
        for(let j=0;j<n;j++){update(1/120);frameAim(1/120)}
      }
      function setup(low=true,edge=1,left=false){
        reset('range');mode('live');
        Object.assign(p,{x:bay.x+(low?-180:180+30*edge),y:bay.y-34,a:0});
        toggleCover();focus=true;gun.left=left;
        check(p.brace&&p.brace.low===low,'range cover')
      }
      for(const index of [0,1,2,3])for(const left of [false,true]){
        kit[0]=index;
        for(const side of [-1,0,1]){
          setup(!side,side,left);
          ticks(8);check(!gun.support,'instant support');
          ticks(130);
          check(gun.support===1&&gun.contact.surface===p.brace.r,'missing contact '+[index,left,side]);
          const o=weaponOrigin(),a=bearing();
          check(o.reach===weapon.len&&Math.sign(o.offset)===(left?-1:1),'clear bore');
          shoot();
          const b=shots[0],d=hypot(b.x-o.x,b.y-o.y);
          check(nearValue(b.x,o.x+d*sin(a))&&nearValue(b.y,o.y-d*cos(a))&&
                nearValue(b.slope,o.slope),'aim alignment')
        }
      }
      kit[0]=0;
      setup();ticks(120);
      keys={KeyD:true};ticks(1);check(!gun.support,'slide');
      keys={};ticks(120);check(gun.support===1,'resettle');
      expend(p);loadGun();check(!gun.contact&&!gun.support,'reload');
      ticks(320);check(gun.support===1,'after reload');
      switchTo(1);focus=true;ticks(150);check(!gun.support,'sidearm');
      setup();ticks(120);
      turnOperator(PI);ticks(60);check(!gun.support,'aim away');
      setup();ticks(120);p.brace.r.ruined=true;ticks(2);
      check(!gun.support,'destroyed surface');
      setup(false);ticks(120);keys={KeyD:true};toggleCover();
      check(p.brace.turn&&!gun.support,'corner transfer');
      setup();ticks(120);focus=false;ticks(1);check(!gun.support,'focus release');
      // Same plate, muzzle position, breathing and recoil sequence.
      function group(supported){
        setup();p.x=bay.x-151;
        const plate=enemies[1],dx=plate.x-p.x,dy=p.y-plate.y;
        p.a=atan2(dx,dy)-Math.asin(10.5/hypot(dx,dy));
        if(!supported)releaseCover();
        ticks(180);
        const random=Math.random;
        try{
          for(let j=0;j<18;j++){
            check(gun.support===Number(supported),'lost support '+j);
            let seed=351+j*124576;
            Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223)>>>0)/4294967296;
            shoot();ticks(13)
          }
        }finally{Math.random=random}
        check(plate.holes.length===18,'missing impacts '+plate.holes.length);
        const mean=k=>plate.holes.reduce((a,v)=>a+v[k],0)/18;
        const x=mean(0),y=mean(1);
        return Math.sqrt(plate.holes.reduce((a,v)=>a+(v[0]-x)**2+1.5*(v[1]-y)**2,0)/18)
      }
      const free=group(false),rested=group(true);
      console.log(JSON.stringify({free,rested}));
      check(rested<free*.85,'support did not tighten the group')
    }""")
    browser.close()
print("Ledge and corner contact, clearance, interruptions and matched 18-shot groups passed.")
