"""Check physical wedge placement, recovery, destruction and guard navigation."""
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
      const down=code=>window.dispatchEvent(new KeyboardEvent('keydown',{code}));
      const up=code=>window.dispatchEvent(new KeyboardEvent('keyup',{code}));
      function tick(n,hz=120){while(n--)update(1/hz)}
      kit[6]=5;muted=true;
      function setup(side){
        op=0;reset();mode('live');enemies=[];
        Object.assign(p,{x:1624,y:1960+side*42,a:side===1?0:PI});
        tick(1);check(near?.hx===1555&&near.hy===1960,'Receiving entrance');
        return near
      }
      function hold(){down('KeyG');tick(110);up('KeyG')}
      for(const side of [-1,1]){
        const d=setup(side),mass=loadDistribution().total;
        down('KeyG');tick(40);
        check(wedgeDrawn()&&loadDistribution().transfer===180&&loadDistribution().total===mass,'in transit');
        operator(p,weaponOrigin());hud();
        up('KeyG');check(!d.wedge&&!p.action&&charges===2,'cancel');
        down('KeyG');tick(30);down('KeyA');up('KeyA');up('KeyG');
        check(!d.wedge&&!p.action&&charges===2,'movement cancels');
        hold();check(d.wedge?.side===side&&charges===1&&!primed&&loadDistribution().total===mass-180,'deployed');
        const guard={path:[p],x:d.cx,y:d.cy-42*side},other={};
        const cell={x:d.cx,y:d.cy};
        check(!blocked(cell,guard),'guard does not know yet');
        interact(d,false,guard);
        check(!d.moving&&guard.path===null&&blocked(cell,guard)&&!blocked(cell,other),'local knowledge');
        check(!route(guard,p).some(c=>touches(c.x,c.y,d,16)),'replan');
        down('KeyH');tick(50);up('KeyH');down('KeyF');up('KeyF');tick(50);
        check(!d.turn&&!d.open&&!d.moving,'no normal opening');
        down('KeyW');tick(50);up('KeyW');tick(15);
        check((p.y-d.cy)*side>20&&!d.turn,'body blocked');
        releaseCover();p.y=d.cy-42*side;tick(2);hold();
        check(d.wedge&&charges===1,'far side');
        p.y=d.cy+42*side;tick(2);
        down('KeyG');tick(32);
        check(loadDistribution().transfer===180&&loadDistribution().total===mass,'lift from floor');
        up('KeyG');check(d.wedge&&charges===1&&loadDistribution().total===mass-180,'cancel removal');
        hold();check(!d.wedge&&charges===2&&loadDistribution().total===mass&&!blocked(cell,guard),'recover');
        hold();check(!blocked(cell,guard),'replacement is new');
        interact(d,true);tick(100);
        check(!d.wedge&&d.open&&charges===1,'kick destroys wedge')
      }
      const first=setup(1);hold();
      Object.assign(p,{x:278,y:900,a:PI/2});tick(2);
      const second=near;
      check(second&&second!==first&&second.w===16,'vertical door');
      hold();check(first.wedge&&second.wedge&&charges===0,'both deployed');
      keys.Tab=true;hud();keys.Tab=false;
      hold();check(!second.wedge&&charges===1,'recover with empty belt');
      down('KeyG');tick(45);mode('paused');up('KeyG');
      check(!p.action&&!second.wedge&&charges===1,'pause cancels');
      // An actual patrol must discover the stop, abandon its old path
      // and keep moving along a different route.
      reset();mode('live');
      const e=enemies[0];enemies=[];
      Object.assign(p,{x:1600,y:2002,a:0});tick(1);hold();
      const gate=near;check(gate.wedge,'patrol fixture');
      Object.assign(p,{x:500,y:2220});enemies=[e];
      Object.assign(e,{x:1600,y:2100,a:0,role:null});
      changeTask(e,'patrol',{x:1600,y:1680},20);
      tick(300);
      check(wedgeKnown(gate,e)&&!gate.open&&!e.alert&&!report,'guard probes without player fix');
      // Slower patrols can still be turning at 2.5s. Allow up to half a
      // second more for lateral progress, keeping the discovery deadline.
      for(let i=0;i<60&&Math.abs(e.x-1600)<=50;i++)tick(1);
      check(!gate.open&&!e.alert&&!report,'guard forced the door or found the player');
      check(Math.abs(e.x-1600)>50,'guard detour '+[e.x,e.y]);
      const d=setup(1);
      d.access='lock';hold();check(!d.wedge&&charges===2,'lock');
      d.access=null;orient(d,.12);hold();check(!d.wedge,'partial opening');
      orient(d,0);hold();check(d.wedge,'closed');
      down('KeyG');tick(15);
      strikeCover({x:d.cx,y:d.cy,z:25,dx:0,dy:-1,force:6,energy:0},{surface:d,thickness:16});
      up('KeyG');check(d.ruined&&!d.wedge&&!p.action&&charges===1,'door destruction during recovery');
      setup(-1);check(!d.wedge&&charges===2,'new mission')
    }""")
    browser.close()
    print("Door wedges, transfers, guard response and destruction passed.")
