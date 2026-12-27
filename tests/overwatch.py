"""Local guard handoffs, limits on information and memory of exposed cover."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      op=1;muted=true;reset();mode('live');
      let [e,b,c]=enemies;enemies=[e,b,c];
      Object.assign(p,{x:1620,y:2320,hp:1000});
      time=10;
      for(const [i,g] of enemies.entries()){
        Object.assign(g,{x:1590+i*55,y:2500,stun:0,task:'fight',lastSeen:time,
         alert:true,memory:{x:1622+i*5,y:2320},rounds:12,loadout:guardKits[0]});
      }
      const checkPair=()=>{
        const list=enemies.filter(g=>g.overwatch);
        check(list.length===1&&list[0]===b&&b.overwatch.partner===e,'one local responder')
      };
      const before=JSON.stringify([b.memory,b.track,c.memory,c.track,report]);
      guardReload(e);
      check(e.reload>0,'reload');checkPair();
      check(!coveringPartner(b),'immediate support');
      time+=.4;check(coveringPartner(b),'delayed acknowledgement');
      requestOverwatch(e);checkPair();
      check(before===JSON.stringify([b.memory,b.track,c.memory,c.track,report]),'shared hidden position');
      b.pressure=.7;check(!coveringPartner(b)&&!b.overwatch,'pinned');
      b.pressure=0;
      function attempt(){
        for(const g of enemies){g.nextSupport=0;g.overwatch=null}
        requestOverwatch(e)
      }
      c.crisis={};b.lastSeen=-50;b.alert=false;
      attempt();check(!b.overwatch&&!c.overwatch,'stale or surrendered');
      b.lastSeen=time;b.task='hold';b.memory={x:1739,y:2320};
      attempt();check(!b.overwatch,'different contact');
      b.memory=pos(e.memory);b.x=2000;
      attempt();check(!b.overwatch,'too far');
      b.x=1645;b.rounds=0;attempt();check(!b.overwatch,'empty magazine');
      b.rounds=12;attempt();checkPair();
      e.hp=0;time+=.5;check(!coveringPartner(b),'downed partner');
      e.hp=3;attempt();time+=3;check(!coveringPartner(b),'expired');
      // Treat pellets in the same burst as a single event. The same location
      // becomes less attractive after a separate burst, even at low stress.
      reset();mode('live');const g=enemies[0];enemies=[g];
      Object.assign(p,{x:390,y:370});
      Object.assign(g,{x:770,y:390,a:-1.5,memory:pos(p),task:'fight',loadout:guardKits[0]});
      const first=findCover(g,g.memory);
      check(first,'no cover');g.cover=first;
      markExposure(g);time+=.3;markExposure(g);
      check(!exposedPosition(g,first.hide),'single volley');
      time+=.5;markExposure(g);
      check(exposedPosition(g,first.hide)&&!exposedPosition(g,p),'locality');
      const other=findCover(g,g.memory);
      check(other&&dist(other.hide,first.hide)>=72,'new position');
      time+=6.1;
      check(!exposedPosition(g,first.hide)&&findCover(g,g.memory).hide===first.hide,'forgotten lane');
      reset();check(enemies.every(g=>!g.overwatch&&!g.exposure),'new deployment')
    }""")
    browser.close()
