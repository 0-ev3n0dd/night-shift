"""Armor, blood loss, stabilization, severe injury and mission lifecycle."""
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
      let g;
      function setup(gear=1){
        kit[6]=gear;op=0;reset();mode('live');muted=true;
        g=enemies[0];enemies=[g];solid=[];fixtures=[];
        Object.assign(p,{x:1600,y:2200,a:0});
        Object.assign(g,{x:1600,y:1900,a:PI});
        armor=0
      }
      function hitActor(o,amount,z=36){
        const dy=o===p?1:-1;
        shots=[{x:o.x,y:o.y-dy*60,z,dy,dx:0,speed:16000,travel:0,own:o!==p,damage:amount}];
        advanceRounds(dt);
      }
      function ticks(n,hz=120){
        for(let i=0;i<n;i++){time+=1/hz;traumaStep(1/hz)}
      }
      setup();armor=30;hitActor(p,20);
      check(p.shock>0&&p.earLoad>0&&!p.injuries&&!p.bleed&&p.hp===100,'plate only');
      time=.05;weaponMotion(dt,0,0);const stagger=gun.sway;
      ticks(180);time=.05;weaponMotion(dt,0,0);
      check(!p.shock&&Math.abs(stagger-gun.sway)>.01,'aim settles');
      hitActor(p,15);check(!armor&&p.hp===95&&!p.bleed,'small residual');
      hitActor(p,7);check(p.bleed>0,'cluster of hits');
      function trial(hz){
        setup();hitActor(p,25);hitActor(g,1);ticks(hz*12,hz);
        return [p.hp,g.hp,p.bloodDebt,g.bloodDebt]
      }
      const base=trial(30);
      check(base[0]<75&&base[1]<1,'ongoing loss');
      for(const rate of [60,120,144])check(trial(rate).every((v,i)=>Math.abs(v-base[i])<1e-7),'rate '+rate);
      setup();hitActor(p,24);key('KeyG');ticks(90);key('KeyG',false);
      check(!p.dressing&&charges===2&&p.bleed,'early release');
      key('KeyG');ticks(30);hitActor(p,1);
      check(!p.dressing&&p.bleed&&charges===2,'damage interrupt');
      key('KeyG',false);key('KeyG');ticks(10);key('KeyW');
      check(!p.dressing&&p.bleed&&charges===2,'movement interrupt');
      key('KeyW',false);key('KeyG',false);key('KeyG');ticks(120);
      const paused=p.hp,owed=p.bloodDebt;mode('paused');traumaStep(60);
      check(!p.dressing&&p.hp===paused&&p.bloodDebt===owed&&charges===2,'pause');
      mode('live');key('KeyG');ticks(198);
      check(!p.dressing&&!p.bleed&&!p.bloodDebt&&charges===1&&p.hp===100,'medkit completion');
      setup(0);hitActor(p,75);const count=charges;
      check(trauma(p)>0&&mobility(p)<1&&tickReload(p,1,.1)>.9,'critical injury');
      bindings.KeyT='KeyJ';key('KeyJ');ticks(180);hud();
      check(p.dressing?.held>1,'bound pressure control');
      ticks(252);key('KeyJ',false);
      const stabilized=p.hp;ticks(1200);
      check(!p.bleed&&p.hp===stabilized&&p.hp<=25&&charges===count&&trauma(p)>0,'pressure only');
      hitActor(p,13);check(p.bleed,'new injury');
      p.hp=1;p.bloodDebt=.99999;update(dt);
      check(state==='lost'&&failure==='Blood loss','bleed out before mission completion');
      setup();hitActor(g,1.7);
      check(trauma(g)>0&&mobility(g)<1&&tickReload(g,1,.1)>.9,'guard impairment');
      ticks(2400);check(!g.hp&&!g.bleed,'guard bleed out');
      setup();hitActor(g,1);g.stun=g.pressure=g.flinch=0;
      const helper=security.operator;
      Object.assign(helper,{x:g.x,y:g.y+39,a:0,task:'guard',stun:0});
      enemies.push(helper);helper.aid=g.aid={helper,patient:g,start:time,held:0};
      aidStep(.1);helper.stun=1;aidStep(dt);
      check(g.bleed&&!g.aid&&!helper.spentAid,'guard interruption');
      helper.stun=0;helper.aid=g.aid={helper,patient:g,start:time,held:0};
      for(let i=0;i<300;i++){ticks(1);aidStep(dt)}
      check(g.treated&&!g.bleed&&!g.bloodDebt&&helper.spentAid,'guard stabilization');
      hitActor(p,36);reset('hub');check(!p.bleed&&!p.shock&&!p.dressing,'hub');
      reset();check(!p.bleed&&!p.shock&&enemies.every(e=>!e.bleed),'reset');
    }""")
    browser.close()
    print("Armor, trauma, frame rates, pressure, medical interruptions and bleed out passed.")
