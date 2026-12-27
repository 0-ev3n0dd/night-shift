"""Electronic entry shares existing patrols, doors, interruptions and power."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = open_build(browser, GAME)
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.evaluate("""()=>{
      let rng=107;
      Math.random=()=>((rng=Math.imul(rng,1664525)+1013904223>>>0)/4294967296);
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      const tap=code=>{
        for(const key of ['keydown','keyup'])window.dispatchEvent(new KeyboardEvent(key,{code}))
      };
      const grades=new Set();
      function setup(i){
        op=i%4;entryIndex=i%9;kit[6]=6;muted=true;
        const plan=previewFor(op);
        reset();mode('live');
        check(p.badges.size===0&&layoutPlan===plan,'stale badges or preview changed');
        check(plan.readers.size===2&&doors.filter(pickable).length===2,'mechanical route');
        check(linkedInterior(plan.access)&&entries.every(e=>!e.d.access),'route');
        for(const [d,reader] of plan.readers){
          grades.add(reader.grade);
          check(enemies.some(e=>e.badge===reader.grade),'no matching guard');
          check(doorReader(d)===reader&&!pickable(d)&&!cardFits(d),'reader installed');
          check(reader.gate.d===d&&canScan(d),'gate')
        }
        return [...plan.readers.keys()]
      }
      for(let i=0;i<36;i++)setup(i);
      check(grades.size===3,'missing grades '+[...grades]);
      function approach(d,side=1){
        const at=latchPoint(d,side);
        Object.assign(p,{x:at.x-side*22*d.v,y:at.y+side*22*d.u,a:d.angle+(side<0?PI:0)});
        near=d;
        check(latchInReach(side,at),'reader blocked')
      }
      for(const side of [-1,1]){
        const [local,master]=setup(1);
        const guard=enemies.find(e=>e.badge===local.reader.grade);
        const boss=security.inspector;
        Object.assign(p,{x:1600,y:2300,a:0});
        Object.assign(guard,{x:1600,y:2272,hp:0,fall:1});
        handleBody();releaseBody();bodyStep(.6);
        check(!cardFits(local),'premature search');
        bodyStep(.31);
        check(cardFits(local)&&!cardFits(master)&&!takeBadge(guard),'local permissions');
        approach(master,side);tap('KeyF');
        check(master.access&&!p.action&&!master.breached&&notice.includes('SUPERVISOR'),'wrong card');
        approach(local,side);
        check(interactionList()[0].id==='scan','reader priority');
        tap('KeyF');animateDoors(.3);operator(p,weaponOrigin());hud();
        check(p.action?.scan&&local.access,'early grant');
        tap('KeyW');check(!p.action&&local.access,'walk cancel');
        tap('KeyF');mode('paused');mode('live');check(!p.action&&local.access,'pause cancel');
        approach(local,side);tap('KeyF');near=null;animateDoors(1);
        check(!p.action&&local.access,'hands out of range');
        approach(local,side);tap('KeyF');animateDoors(.6);
        check(!local.access&&!local.breached&&!local.open&&!local.moving&&master.access,'single strike');
        check(security.cameras.length&&!security.offline&&p.badges.size===1,'no system cut');
        kit[6]=cuffKit;issueKit();
        Object.assign(p,{x:1600,y:2300,a:0});
        Object.assign(boss,{x:1600,y:2272,stun:4});
        startCuff(boss);cuffStep(cuffTime);
        check(boss.crisis.secured&&cardFits(master),'nonlethal clearance');
        approach(master,side);tap('KeyF');animateDoors(.6);
        check(!master.access&&!master.open&&!master.breached,'security clearance')
      }
      const [d,other]=setup(2);
      takeBadge(security.operator);
      check(cardFits(d)&&cardFits(other),'operator clearance');
      approach(d);tap('KeyF');animateDoors(.2);
      const panel=circuits[d.reader.gate.rooms[0]].panel;
      panel.off=true;releaseLocks();animateDoors(.5);
      check(!p.action&&!d.access&&!d.open&&!d.breached,'power loss while reading');
      panel.off=false;releaseLocks();check(!d.access,'unsafe relatch');
      const [breach,revoke]=setup(3);
      approach(breach);keys.ShiftLeft=true;tap('KeyF');keys.ShiftLeft=false;
      check(breach.breached&&!breach.access,'sprint breach');
      takeBadge(security.operator);
      revoke.secured={};check(!canScan(revoke)&&!cardFits(revoke),'alert lock override');
      revoke.secured=null;cutSecurity();
      check(!doors.some(d=>d.access==='lock')&&doors.some(d=>d.access==='sealed'),'console cut');
      reset('hub');check(!p.badges&&!doors.some(doorReader),'training leak')
    }""")
    assert not errors, errors
    browser.close()
