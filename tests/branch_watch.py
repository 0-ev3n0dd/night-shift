"""Verify live restraint, morale, delayed receipt, outage, fallback and one-shot cleanup."""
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
      op=1;muted=true;reset();mode('live');
      op=3;kit[6]=cuffKit;
      function setup(){
        reset();mode('live');time=10;
        const lead=security.inspector;
        Object.assign(p,{x:390,y:370,a:PI/2});
        Object.assign(lead,{x:429,y:370,a:-PI/2,stun:2,task:'guard',until:100});
        return lead
      }
      const desk=()=>Object.assign(p,pos(security.desk));
      function send(){
        desk();check(branchTask()===stats.branch,'desk');
        keys.KeyF=true;time+=3;tickOps(3);keys.KeyF=false;
        check(stats.branch.pending.length&&!stats.branch.accepted,'instant surrender')
      }
      function restrain(lead){
        startCuff(lead);cuffStep(1);
        check(lead.crisis.secured&&recallAuthority()==='Supervisor','cuff')
      }
      let lead=setup();
      takeBadge(lead);desk();check(!branchTask(),'badge alone');
      lead=setup();restrain(lead);
      const [low,high,contact,blind]=enemies.filter(g=>g!==lead&&g!==security.operator);
      for(const g of [low,high,contact,blind]){
        Object.assign(g,{morale:.3,traits:{confidence:.2,experience:.2,aggression:.2}})
      }
      Object.assign(high,{morale:.96,traits:{confidence:.98,experience:.98,aggression:.98}});
      send();contact.alert=true;blind.stun=2;
      time+=3;tickOps(3);
      check(surrendered(low)&&low.crisis.recall&&!surrendered(high),'traits');
      check(!surrendered(contact)&&!surrendered(blind),'contact');
      check(!stats.branch.pending&&!branchTask(),'repeat');
      const accepted=stats.branch.accepted;
      for(let i=0;i<120&&state==='live';i++)update(1/60);
      check(surrendered(low)&&low.disarmed&&enemies.some(g=>!cleared(g)),'live cleanup');
      lead=setup();restrain(lead);send();
      const panel=circuits[7].panel;switchBreaker(panel);time+=3;tickOps(3);
      check(!stats.branch.accepted&&!stats.branch.pending,'delivered during outage');
      switchBreaker(panel);check(!branchTask(),'second broadcast');
      lead=setup();lead.hp=0;desk();
      check(!branchTask(),'dead supervisor');
      Object.assign(job,{id:'roster',done:true});
      takeBadge(security.operator);check(recallAuthority()==='Roster','roster fallback');
      send();time+=3;tickOps(3);
      const roster=stats.branch.accepted;
      check(roster>0&&roster<enemies.length-1,'roster count');
      lead=setup();restrain(lead);desk();cutSecurity();
      check(!branchTask()&&!stats.branch.used,'disabled console');
      return {accepted,roster}
    }"""))
    browser.close()
