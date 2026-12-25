"""Check mission conduct, protected targets, crossfire and existing records."""
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    page.add_init_script("window.requestAnimationFrame=()=>0")
    game = Path(__file__).resolve().parents[1] / "index.html"
    page.route("http://localhost/", lambda route: route.fulfill(path=game))
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.goto("http://localhost/")
    run = page.evaluate
    run("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg+' / '+JSON.stringify(conductReport()))}
      let g,other,w,h;
      function setup(index=0){
        op=index;kit[0]=0;kit[6]=9;reset();mode('live');muted=true;
        solid=[];fixtures=[];[g,other]=enemies;enemies=[g,other];
        w=civilians[0];h=hostage;
        Object.assign(p,{x:1600,y:2050,a:0});
        Object.assign(g,{x:1600,y:1770,a:PI});
        Object.assign(other,{x:1400,y:1770,a:PI});
        if(w){
          civilians=[w,h];Object.assign(w,{x:1200,y:1770});Object.assign(h,{x:1000,y:1770})
        }
      }
      function yieldGuard(o){
        o.crisis={at:pos(p),yielded:time};changeTask(o,'surrender',null)
      }
      function strike(o,damage=1,own=true,extra={}){
        shots=[{x:o.x,y:o.y+60,z:33,dy:-1,dx:0,speed:16000,travel:0,own,damage,...extra}];
        advanceRounds(.01)
      }
      function text(){
        const lines=[],old=label;
        label=(s,...args)=>{lines.push(String(s));old(s,...args)};
        try{uiDraw(0)}finally{label=old}
        return lines.join('|')
      }
      setup();
      check(conductReport().score===100&&!protectedPerson(g),'baseline');
      g.stun=2;check(!protectedPerson(g),'temporary stun');
      for(const task of ['panic','retreat','rally']){
        g.task=task;check(!protectedPerson(g),'active '+task)
      }
      strike(g);check(g.hp===1&&stats.hits===1&&!g.harm,'lawful hit');
      yieldGuard(g);
      check(protectedPerson(g)&&protectedPerson(w)&&protectedPerson(h),'hold fire');
      check(conductReport().score===105&&g.bleed,'living surrender');
      bloodStep(g,100);
      check(!g.hp&&conductReport().score===100&&conductReport().prior===1,'old wounds');
      setup();
      // The target yields between trigger pull and first collision, even within a tick.
      launch(p,0,true);yieldGuard(g);advanceRounds(.05);
      check(g.hp===1&&conductReport().prior===1&&!conductReport().violations,'in flight');
      launch(p,0,true);advanceRounds(.05);
      check(!g.hp&&!stats.hits&&conductReport().killed===1&&conductReport().score===50,'after surrender');
      setup();
      Object.assign(g,{x:p.x,y:p.y-39,stun:2});
      startCuff(g);animateDoors(1);
      check(g.crisis.secured&&conductReport().score===110&&!conductReport().yielded,'stun restraint');
      strike(g,.3);strike(g,.3);
      check(conductReport().score===75&&conductReport().wounded===1&&!stats.hits&&!hit,'multiple pellets');
      bloodStep(g,200);
      check(!g.hp&&conductReport().score===50&&!conductReport().wounded&&
        conductReport().violations===1,'upgrade on bleed out');
      setup();yieldGuard(g);strike(g,.5);stabilize(g);bloodStep(g,100);
      check(g.hp===1.5&&conductReport().score===75,'stabilized');
      strike(g,2,false);
      check(!g.hp&&conductReport().wounded===1&&conductReport().crossfire.guard===1&&
        conductReport().score===75,'guard delivered final hit');
      setup();
      // A missed round can hit someone in a guard's firing lane after launch.
      other.loadout=guardKits[0];Object.assign(other,{x:1600,y:1540,a:PI});
      launch(other,PI,false);yieldGuard(g);advanceRounds(.04);
      check(g.hp===1&&p.hp===100&&!stats.hits&&conductReport().crossfire.guard===1,'crossfire scale');
      bloodStep(g,100);
      check(!g.hp&&conductReport().score===100&&!conductReport().violations,'crossfire bleed');
      setup();yieldGuard(g);
      const drawBox=box;
      let cyan=0;
      box=(x,y,w,h,color)=>{
        if(w===2&&h===8&&color==='#70dfff')cyan++;
        drawBox(x,y,w,h,color)
      };
      const aim=frameAim(.01);
      try{scene(aim)}finally{box=drawBox}
      check(aim.body===g&&cyan===4,'cyan reticle');
      const group={hit:false};
      strike(g,.25,true,{group});strike(g,.25,true,{group});
      check(!group.hit&&conductReport().wounded===1,'protected pellets');
      strike(other,.2,true,{group});strike(other,.2,true,{group});
      check(stats.hits===1&&group.hit,'ordinary pellets count once');
      setup();strike(w,1,false);strike(h,1,true);
      check(!w.hp&&!h.hp&&!stats.hits&&conductReport().crossfire.worker===1&&
        conductReport().hostageKilled===1&&conductReport().score===50,'separate casualties');
      mode('lost');
      check(text().includes('Hostage killed')&&text().includes('Hit by guards    /    1 worker'),'lost debrief');
      setup();w.task='restrained';strike(w);strike(h,1,false);
      check(conductReport().workersKilled===1&&conductReport().crossfire.hostage===1&&
        conductReport().score===50,'restrained worker and crossfire');
      setup();
      // Bank off a locker before hitting a worker. Retain the original shooter.
      solid=[{x:50,y:0,w:14,h:750,type:'locker'}];
      Object.assign(w,{x:23,y:210});
      const shot={x:25,y:10,z:47,dx:.25,dy:Math.sqrt(1-.25**2),speed:12000,damage:1,
        force:1,energy:86,travel:0,own:true};
      shots=[shot];advanceRounds(.03);
      check(shot.bounced&&!w.hp&&conductReport().workersKilled===1,'ricochet');
      setup();yieldGuard(g);
      const panel=props.find(r=>r.panel&&r.x===808);
      solid=[panel];Object.assign(g,{x:panel.x+80,y:panel.y+40});
      shots=[{x:panel.x-30,y:g.y,z:47,dx:1,dy:0,speed:12000,damage:1,force:1,energy:86,travel:0,own:true}];
      advanceRounds(.03);
      check(g.hp<2&&g.hp>1&&conductReport().score===75,'penetration');
      setup();yieldGuard(g);yieldGuard(other);
      other.crisis.secured=true;
      layoutPlan.exit=2;extract();Object.assign(p,pos(exitZone));
      Object.assign(w,{x:p.x-36,y:p.y});Object.assign(h,{x:p.x+36,y:p.y});
      escortOrder(w,true);
      p.a=PI/2;startRelease(h);animateDoors(1.2);
      time+=.5;evacuateWorkers();evacuateWorkers();
      const before=JSON.stringify(conductReport());
      check(h.safe&&evacuated===1&&conductReport().score===140,'rescue and surrender bonuses');
      mode('paused');mode('live');check(JSON.stringify(conductReport())===before,'pause');
      difficulty=1;records={'0-1':{best:19,rank:3,quiet:true}};time=80;detected=true;
      mode('won');
      check(text().includes('140 PTS')&&text().includes('NO VIOLATIONS'),'winning report');
      review();replayFrame(.01);replayKey('Escape');
      check(JSON.stringify(conductReport())===before,'replay mutation');
      const saved=JSON.parse(localStorage.getItem('nightshift.ops.1')).records['0-1'];
      check(saved.best===19&&saved.rank===3&&saved.quiet&&Object.keys(saved).length===3,'original records');
      for(let i=0;i<4;i++){
        setup(i);check(conductReport().score===100,'fresh operation');
        yieldGuard(g);strike(g,2);check(conductReport().score===50,'all operations');
        mode('won');check(medal==='S'&&text().includes('1 VIOLATION'),'separate rank')
      }
      reset('range');check(conductReport().score===100,'range reset');
      reset('hub');check(conductReport().score===100,'hub reset')
    }""")
    assert not errors, errors
    browser.close()
    print("Conduct, attribution, surrender timing, rescues, crossfire, replay and records passed.")
