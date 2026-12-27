"""Unit identity, task selection, medical training and pressure in the packed game."""
from shutil import which
from playwright.sync_api import sync_playwright
from rendering import GAME, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = open_build(browser, GAME)
    page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      let seed=567;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      for(let i=0;i<8;i++){
        op=i%4;pending[op]=null;reset();mode('live');muted=true;
        check(enemies.filter(e=>e.unit===rescueUniform).length===6,'response');
        check(enemies.filter(e=>e.unit===quayUniform).length===13,'quay');
        check(enemies.filter(e=>e.specialty==='medic').length===3,'medics');
        check(enemies.every(e=>e.specialty!=='scout'||e.unit===quayUniform&&e.loadout.reach<200),'scouts');
        check(enemies.every(e=>e.specialty!=='marksman'||e.loadout.reach>=400),'marksmen');
        check(civilians.every(w=>!w.unit&&!w.specialty),'civilian roles')
      }
      const marksman=enemies.find(e=>e.specialty==='marksman');
      Object.assign(marksman,{cover:{},pressure:0,stress:0,composure:1});
      check(marksmanFocus(marksman,415)===1&&!marksmanFocus(marksman,150),'range');
      marksman.pressure=.35;check(!marksmanFocus(marksman,415),'pressure');
      marksman.pressure=0;marksman.cover=null;check(!marksmanFocus(marksman,415),'no cover');
      const medic=enemies.find(e=>e.specialty==='medic');
      const [g,a]=enemies.filter(e=>!e.specialty&&e.round);
      enemies=[g,a,medic];time=3;
      for(const [i,b] of enemies.entries())Object.assign(b,{x:1590,y:1510+i*46,task:'guard',stun:0,alert:false});
      g.hp=1;g.injuries={torso:1,arm:0,leg:0};
      sendMedicRequest(g);check(transmissions[0]?.to===medic,'nearby specialist');
      transmissions=[];medic.y+=120;sendMedicRequest(g);
      check(transmissions[0]?.to===a,'closer regular');
      transmissions=[];security.offline=true;medic.y=2410;a.stun=1;sendMedicRequest(g);
      check(!transmissions.length,'no reports across outage');
      Object.assign(medic,{y:1550,a:0,lead:{casualty:g.id}});a.x=1390;
      tryAid(medic);check(medic.aid?.patient===g,'physical treatment');
      for(let i=0;i<50;i++)aidStep(1/30);
      check(!g.treated&&!medic.spentAid,'early treatment');
      for(let i=0;i<6;i++)aidStep(1/30);
      check(g.treated&&medic.spentAid&&!medic.aidPacket&&aidDuration(a)===2.4,'medical timing');
      const scout=enemies[1];
      scout.loadout=guardKits[1];
      const [x,y]=rooms[works[0]];
      Object.assign(scout,{x:x+100,y:y+100});assignUnit(scout);
      check(scout.specialty==='scout','shipyard scout');
      let speed;
      const walk=walkRoute;
      walkRoute=(e,dt,v)=>{speed=v;return false};
      try{
        Object.assign(scout,{post:point(x+250,y+200),until:20,task:'flank'});
        watchPost(scout,.01);check(speed===139,'flank pace');
        scout.task='anchor';watchPost(scout,.01);check(speed===81,'watch pace')
      }finally{walkRoute=walk}
    }""")
    browser.close()
