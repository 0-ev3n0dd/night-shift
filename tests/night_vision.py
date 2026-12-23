"""Exercise reusable goggles, image gain, glare and occlusion in the packed game."""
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
      enterHub();useStation(1);drawGear();
      pickGear(gearAreas.findIndex(a=>a.row===6&&a.option===4));
      closeArmory(true);bindings.KeyG='KeyN';saveBindings()
    }""")
    page.reload()
    page.evaluate("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      function tap(code){
        for(const type of ['keydown','keyup'])window.dispatchEvent(new KeyboardEvent(type,{code}))
      }
      function tick(n){
        for(let i=0;i<n;i++){tickGear(1/120);powerStep(1/120);lightingStep(1/120)}
      }
      check(kit[6]===4&&bindLabel('KeyG')==='N','saved goggles and binding');
      reset();mode('live');lamp=true;reduce=false;
      const g=enemies[0];enemies=[];
      Object.assign(p,{x:1600,y:1790,a:0});
      const grid=circuits[11],mass=carriedMass(charges);
      check(charges===1&&Math.abs(mass-carriedMass(0)-.72)<.001,'persistent weight');
      switchBreaker(grid.panel);tick(30);
      function sample(){
        frame(last);
        const data=ctx.getImageData(W/2-48,H*.42,96,54).data;
        let green=0;
        for(let i=1;i<data.length;i+=4)green+=data[i];
        return green/(data.length/4)
      }
      lamp=false;const dark=sample();lamp=true;
      tap('KeyG');check(!goggles,'old binding');
      tap('KeyN');tick(50);
      check(goggles&&!lamp&&!primed&&!tosses.length,'toggle and extinguish light');
      check(sample()>dark+15&&visualDarkness(11)<.25&&concealment()===1,'gain only affects player');
      const guards=[g];enemies=guards;
      Object.assign(g,{x:1610,y:1475,a:PI,stun:0});
      tick(110);check(overload>.88&&beamExposure>.9,'direct beam');
      tap('KeyN');tap('KeyN');check(!goggles&&overload>.8,'no immediate toggle bypass');
      tick(45);tap('KeyN');tick(60);
      p.a=PI;tick(180);check(overload<.1&&beamExposure>.9,'turn away without hiding');
      p.a=0;
      const wall={type:'wall',x:1510,y:1660,w:180,h:20};solid.push(wall);
      tick(90);check(overload<.18&&!beamExposure,'wall blocks glare');solid.pop();
      clouds.push({x:1600,y:1630,elapsed:2,refresh:0});tick(90);
      check(!beamExposure&&overload<.18&&!sightLine(p,g),'smoke');
      clouds=[];enemies=[];
      tick(160);check(emergencyLamp(grid)&&overload>.1&&overload<.16,'amber backup');
      switchBreaker(grid.panel);tick(90);check(overload>=.37,'mains exposure');
      const light={x:1600,y:1650,z:74,zone:11,kind:'light'};
      fixtures=[light];tick(80);check(overload>.8,'nearby fixture');
      light.broken=true;tick(150);check(overload<.5,'broken fixture recovery');
      tap('KeyL');tick(90);check(lamp&&overload>.8,'own weapon light');
      tap('KeyL');switchBreaker(grid.panel);tick(240);check(overload<.04,'blackout recovery');
      launch(p,0,true);const loud=overload;overload=0;weapon.quiet=true;launch(p,0,true);
      check(loud>.3&&overload<.1,'suppressed bloom');
      reduce=true;overload=0;weapon.quiet=false;launch(p,0,true);
      check(!overload,'reduced motion');
      check(charges===1&&carriedMass(charges)===mass,'no consumption');
      mode('paused');mode('live');check(goggles,'pause');
      reset();check(!goggles&&!overload,'mission reset');
      enterHub();tap('KeyN');check(!goggles,'hub');
      reset('range');mode('live');tap('KeyN');check(!goggles,'training')
    }""")
    browser.close()
print("NVG save, binding, weight, image gain, exposure, recovery and resets passed.")
