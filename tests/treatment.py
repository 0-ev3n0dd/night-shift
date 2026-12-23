"""Treatment poses, wounded morale, radio triage and physical assistance."""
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
      const key=(code,on=true)=>window.dispatchEvent(new KeyboardEvent(on?'keydown':'keyup',{code}));
      const dt=1/120;
      let g,h;
      function setup(){
        kit[6]=1;reset();mode('live');muted=true;time=10;lamp=true;
        [g,h]=enemies.filter(e=>e.roll);enemies=[g,h];
        Object.assign(p,{x:400,y:385,a:PI/2});
        Object.assign(g,{x:1600,y:1680,hp:.52,task:'guard',until:100,a:PI,
          injuries:{torso:1.48,arm:0,leg:0},bleed:1,stun:0});
        Object.assign(h,{x:1600,y:1510,a:PI,task:'guard',until:100,stun:0});
      }
      function tick(n,actors=[]){
        for(let i=0;i<n;i++){
          time+=dt;teamTick();traumaStep(dt);
          for(const e of actors)guardThink(e,dt);
          aidStep(dt);radioTick()
        }
      }
      setup();guardThink(g,dt);
      check(g.call?.medical&&!h.memory&&!report,'self report');
      g.stun=1;tick(145);
      check(!g.call&&!h.receipt&&intel.interrupted===1,'interrupted caller');
      setup();h.x=2300;askForAid(g);tick(120);
      check(transmissions.length===1&&!h.receipt,'relay delay');
      circuits[7].panel.off=true;tick(90);
      check(!h.receipt&&intel.dropped===1,'relay failed mid-call');
      setup();h.x=2300;circuits[7].panel.off=true;
      askForAid(g);tick(190);check(!h.receipt&&!h.memory,'isolated');
      setup();circuits[7].panel.off=true;tick(160,[g,h]);
      check(h.receipt?.local&&h.receipt.kind==='medic'&&h.lead?.casualty===g.id&&
        !detected&&!intel.contacts&&!report,'direct assistance, no player report');
      tick(650,[g,h]);
      check(g.treated&&!g.bleed&&h.spentAid,'responder reached patient');
      setup();h.spentAid=true;askForAid(g);tick(180);
      check(!h.receipt,'depleted responder');
      setup();askForAid(g);tick(118);g.x+=240;tick(70);
      check(h.memory.x===1600&&h.memory.y===1680,'frozen request point');
      function faceThreat(confidence){
        setup();enemies=[g];
        Object.assign(g,{x:550,y:385,a:-PI/2,task:'fight',memory:pos(p),lastContact:pos(p),
          lastSeen:time,alert:true,nextCover:99,morale:.45,stress:.52,cd:5,
          traits:{confidence,aggression:confidence,experience:confidence}});
        guardThink(g,dt)
      }
      faceThreat(.98);check(!g.crisis&&g.task==='fight','resolute guard fights '+g.task);
      faceThreat(.05);check(g.task==='panic','injury breaks resolve');
      p.y=900;tick(105,[g]);check(g.task==='retreat','withdraw from remembered sighting');
      faceThreat(.05);tick(105,[g]);check(surrendered(g),'isolated and facing threat');
      setup();p.hp=50;p.bleed=1;p.lastWound={zone:'leg'};key('KeyG');tick(95);
      check(treatmentPose(p).press>.9&&p.care.kit,'kit pose');
      key('KeyG',false);tick(10);check(p.care.weight<1&&p.care.weight>0,'blended release');
      tick(20);check(!p.care&&charges===2&&p.bleed,'no free healing');
      key('KeyT');tick(220);check(!p.care.kit&&p.care.zone==='leg','pressure pose');
      tick(240);check(!p.care&&!p.bleed,'return to ready');
      key('KeyT',false);key('KeyG');check(p.care.quick&&charges===1,'quick kit pose');
      tick(150);check(!p.care,'quick recovery');
    }""")
    browser.close()
    print("Treatment poses, morale, interrupted calls, isolation and assistance passed.")
