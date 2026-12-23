"""Radio latency, isolation, interruption and per-guard knowledge."""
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
      const dt=1/120;
      let caller,near,far;
      const first=point(1160,500),second=point(1320,670);
      function setup(){
        reset();mode('live');muted=true;time=10;
        [caller,near,far]=enemies.filter(e=>e!==security.operator);
        enemies=[caller,near,far];
        Object.assign(caller,{x:390,y:370,task:'fight',alert:true});
        Object.assign(near,{x:550,y:370,task:'guard'});
        Object.assign(far,{x:1620,y:1640,task:'guard'});
      }
      function tick(seconds){
        for(let i=0;i<Math.round(seconds/dt);i++){time+=dt;teamTick();radioTick()}
      }
      setup();
      const saved={x:600,y:500,until:time+30};near.checked.push(saved);
      signal(first,'sight',caller);
      check(!near.memory&&!far.memory&&transmissions.length===2,'no instant radio knowledge');
      tick(.15);
      check(near.receipt.local&&near.role&&!far.role,'direct arrives first');
      check(near.checked.includes(saved)&&!far.checked.length,'personal history');
      tick(.55);
      check(!far.receipt.local&&far.receipt.received>near.receipt.received&&
        far.receipt.from===caller.id&&dist(far.memory,first)===0,'relayed snapshot');
      capture(true);
      check(track.at(-1).links.length===2&&intel.received===2,'replay receipts');
      const old=far.order,expiry=far.orderUntil;
      circuits[7].panel.off=true;powerStep(4.1);
      check(!repeaterOnline(),'standby leaves relay down');
      signal(second,'sight',caller);tick(.7);
      check(dist(near.memory,second)===0&&far.order===old&&far.orderUntil===expiry&&
        dist(far.memory,first)===0&&intel.dropped===1,'isolated responder keeps previous plan');
      duties(far);check(dist(far.memory,first)===0,'replanning cannot leak a new position');
      time=expiry+.1;teamTick();check(!far.role&&!far.order&&!far.memory,'stale plan expires');
      circuits[7].panel.off=false;powerStep(dt);tick(.7);
      check(!far.role,'no backfill after power returns');
      signal(second,'sight',caller);tick(.7);check(dist(far.memory,second)===0,'fresh update');
      floorPlan();mode('lost');review();replayFrame(dt);
      setup();signal(first,'sight',caller);
      tick(.05);cutSecurity();tick(.7);
      check(near.receipt.local&&!far.receipt&&intel.dropped===1,'console cuts in-flight relay only');
      setup();signal(first,'sight',caller);
      far.stun=1;tick(.7);
      check(!far.role&&!far.receipt&&near.receipt,'stunned receiver');
      setup();beginCall(caller,'contact',first);
      caller.stun=1;tick(1.4);
      check(!report&&!transmissions.length&&!near.receipt&&intel.interrupted===1,'interrupted sender');
      setup();signal(first,'sight',caller);
      tick(.05);far.lastSeen=time;far.memory=pos(second);tick(.7);
      check(!far.receipt&&dist(far.memory,second)===0,'newer personal sighting wins');
      setup();signal(first,'sight',caller);
      tick(.04);
      Object.assign(near,{x:1570,y:1640,alert:true,task:'fight'});
      signal(second,'sight',near);tick(.7);
      check(far.receipt.from===near.id&&dist(far.memory,second)===0,'late old packet discarded');
      setup();signal(first,'camera',caller);
      check(!near.role&&!far.role&&report,'camera dispatch deferred');
      circuits[7].panel.off=true;tick(.7);
      check(!near.role&&!far.role&&!report,'CCTV needs the relay');
      setup();signal(first,'sight',caller);reset();
      check(!transmissions.length&&!intel.received&&!intel.dropped&&
        enemies.every(g=>!g.order&&!g.receipt),'clean restart');
    }""")
    browser.close()
    print("Radio delivery, snapshots, outage, interruption, replay and expiry passed.")
