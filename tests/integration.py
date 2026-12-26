"""Exercise the connected hub, training and all four missions in one browser session."""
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
      function tick(n){
        for(let i=0;i<n;i++)update(1/120);
        frame(last+8);
        for(const k of [-1,1]){
          const f=bootPose(p,k);
          check(Number.isFinite(f.x+f.y+f.liftFoot),'invalid boot pose')
        }
        check(!solid.some(r=>touches(p.x,p.y,r,14.9)),'operator inside scenery')
      }
      function checkIndex(){
        spawnCase(p,weapon,p.a,weaponOrigin());tickCases(1/120);clearCases();
        check(caseWorld===solid,'stale collision index');
        for(const r of solid){
          // Moving trucks are checked at their live position since Step 66.
          if(r.vehicle){
            check(traffic.truck===r.vehicle&&traffic.truck.parts.includes(r),'untracked truck');
            check(![...caseCells.values()].some(bucket=>bucket.includes(r)),'stale static truck');
            continue
          }
          const door=r.type==='door';
          const x=door?r.hx:r.x+r.w/2,y=door?r.hy:r.y+r.h/2;
          const w=door?91:r.w/2,h=door?91:r.h/2;
          for(const dx of [-w,0,w])for(const dy of [-h,0,h]){
            const key=Math.floor((x+dx)/128)+1024*Math.floor((y+dy)/128);
            check(caseCells.get(key)?.includes(r),'missing collision candidate')
          }
        }
      }
      beginAudio=()=>{};
      enterHub(true);useStation(1);kit[7]=1;closeArmory(true);
      const actor=p,world=solid;
      check(state==='hub'&&weapon.ammunition===1,'armory save');
      keys.KeyW=true;tick(320);keys.KeyW=false;tick(36);
      check(state==='live'&&p===actor&&world===solid,'walk into range');
      checkIndex();
      shoot();tick(3);
      check(stats.fired===1&&particles.length,'range shot');
      const remaining=ammo;
      resetPlates();
      check(!particles.length&&!casings.length&&!shots.length&&!effects.length,'range cleanup');
      keys.KeyS=true;tick(175);keys.KeyS=false;tick(32);
      check(state==='hub'&&p===actor&&ammo===remaining,'walk back with magazine');
      useStation(2);startRange(true);keys.KeyW=true;tick(48);
      check(course&&run.start!==null&&solid!==world,'timed run');
      checkIndex();
      mode('paused');startRange(true);
      check(run.start===null&&!run.stage&&!stats.fired,'course restart');
      for(op=0;op<ops.length;op++){
        enterHub();tick(2);useStation(0);
        check(state==='missions'&&!course,'mission table');
        mode('ready');openGear(false);chooseEntry(op*2);start();
        check(!training&&weapon.ammunition===1&&ammo===weapon.cap,'deployment kit');
        check(!track.length&&!casings.length&&!p.action&&!p.brace,'clean deployment');
        if(op===0&&!traffic.truck)truckAtGate(true);
        checkIndex();keys.KeyW=true;tick(30);
        keys.KeyW=false;keys.ArrowLeft=true;p.crouch=true;tick(32);
        keys.ArrowLeft=false;check(p.duck>.5,'crouching turn');
        switchTo(1);tick(125);check(slot===1&&!swap,'draw sidearm');
        mode('paused');start();tick(4);
        check(track.length&&state==='live','resume');
        mode('lost');review();frame(last+16);
        enterHub();tick(4);
        check(!track.length&&!shots.length&&!enemies.some(e=>e.loadout),'mission cleanup')
      }
    }""")
    browser.close()
print("Hub, armory, range, course, collision bounds, deployments and replay passed.")
