"""Track only consecutive, direct, unmasked polls along a clear aisle."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    print(page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      let stream=117;
      Math.random=()=>((stream=Math.imul(1664525,stream)+1013904223>>>0)/4294967296);
      op=0;muted=true;reset();mode('live');
      const [g,h]=enemies.filter(e=>e!==security.operator&&!e.station);
      const stand=(e,x)=>Object.assign(e,{x,y:2460,task:'guard',alert:false,earLoad:0,
         memory:null,role:null,stun:0,call:null,order:null,lastHeard:-100});
      enemies=[g,h];squall=null;
      extract();tagAlarm={remaining:8};
      stand(g,895);stand(h,1610);
      Object.assign(p,{x:800,y:2460,vx:0,vy:0});
      const pulse=(x,dt=8)=>{p.x=x;time+=dt;tagStep(dt)};
      pulse(800);
      check(g.goal.x===800&&!h.memory,'first poll');
      stand(h,965);pulse(900);
      check(g.goal.x>900&&g.goal.x<=933&&g.memory.x===900&&g.clues.sound,'pursuit');
      check(h.goal.x===900,'shared prediction');
      const prior=g.goal.x;p.x=500;
      check(g.goal.x===prior&&!g.alert,'live tracking');
      circuits[7].panel.off=true;pulse(880,.1);circuits[7].panel.off=false;
      pulse(815);check(g.goal.x===815,'reboot');
      stand(g,1700);pulse(775);stand(g,880);pulse(745);
      check(g.goal.x===745,'missed pulse');
      pulse(825,9);check(g.goal.x===825,'stale');
      solid.push({x:920,y:2390,w:5,h:110,type:'wall'});
      pulse(890);check(g.goal.x<904,'wall crossing');
      const at=pos(p),via={outlet:at},field={listeners:new WeakMap(),previous:tagAlarm.heard};
      check(tagSearch(g,field,{at,via})===at&&!field.listeners.has(g),'duct');
      cutSecurity();check(!tagAlarm,'cut');
      return prior
    }"""))
    browser.close()
