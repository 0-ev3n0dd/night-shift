"""Spoken handoffs, search separation and offline voice rendering."""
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
      let a,b,c,order;
      const dt=1/120,events=[],original=play;
      play=(name,...args)=>events.push(name);
      function setup(){
        reset();mode('live');time=10;muted=true;
        [a,b,c]=enemies.filter(g=>g!==security.operator);enemies=[a,b,c];
        Object.assign(p,{x:590,y:165});
        const at=closestCell(point(600,500));
        order=newOrder(at,'sight');
        for(const [i,g] of enemies.entries()){
          Object.assign(g,pos(closestCell(point(at.x+i*80,at.y))),{
            order,role:i?'anchor':'scout',orderUntil:27,memory:pos(at),checkAt:100,
            task:'watch',watch:pos(at),post:pos(at),stun:0,alert:false});
        }
        c.order=newOrder(at,'sight');
        changeTask(a,'investigate',at,8);
        events.length=0;
        guardThink(a,dt);
      }
      function tick(n){
        for(let i=0;i<n;i++){
          time+=dt;
          for(const g of [a,b])guardThink(g,dt);
          radioTick()
        }
      }
      setup();
      check(a.handoff?.b===b&&!order.pair,'request before acknowledgement');
      b.stun=2;tick(150);
      check(!order.pair&&!a.handoff&&b.task==='watch','stunned partner');
      setup();a.hp=0;radioTick();
      check(!a.handoff&&!order.pair,'lost caller');
      setup();b.order=c.order;tick(150);
      check(!order.pair&&!a.handoff,'different report even at same position');
      setup();b.x=1550;radioTick();
      check(!a.handoff&&!order.pair,'out of earshot');
      setup();tick(150);
      check(order.pair&&b.task==='investigate'&&room(b.goal)===room(a)&&
            dist(b.goal,a)>120&&c.task==='watch','one partner, same room');
      const far=pos(b.goal);
      tick(60);
      check(a.goal&&dist(a.goal,far)>=96&&a.checked.length===1&&!b.checked.length,
            'split destinations, private histories');
      tick(750);
      check(b.checked.some(s=>dist(s,far)<24)&&!c.checked.length,'partner completed sweep');
      check(events.some(n=>n.startsWith('say_clear')),'completed sweep spoken');
      capture(true);
      setup();
      // Deliver a real sighting with Security down. A distant guard who
      // missed the call cannot join just by walking into the same room.
      for(const g of enemies){g.order=g.role=g.handoff=null;g.speaking=0;g.task='guard'}
      c.x=1600;
      cutSecurity();signal(pos(a),'sight',a);
      time+=.3;radioTick();
      check(b.receipt?.local&&!c.receipt&&a.order===b.order,'local dispatch');
      time+=2;Object.assign(c,{x:a.x-65,y:a.y});
      // Keep the recipient free of any independent door assignment.
      if(b.lockJob)finishLockJob(b);
      guardThink(a,dt);
      check(a.handoff?.b===b&&!c.order,'missed report excludes closer guard');
      play=original;
    }""")
    page.reload()
    page.evaluate("""async()=>{
      reset();mode('live');muted=false;solid=[];p.a=0;
      ac=new OfflineAudioContext(2,96000,48000);mixer();
      const g=enemies[0];
      Object.assign(g,{x:p.x+150,y:p.y,stun:0});
      speakGuard(g,'split');
      const out=await ac.startRendering();
      const energy=i=>out.getChannelData(i).reduce((v,x)=>v+x*x,0);
      if(!(energy(1)>1&&energy(1)>energy(0)*2))throw Error('speech stereo');
    }""")
    browser.close()
    print("Search handoffs, separation, private memory and stereo speech passed.")
