"""Exercise randomized Dock 09 deployments using Python Playwright and Chromium."""
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    game = Path(__file__).resolve().parents[1] / "index.html"
    page.route("http://localhost/", lambda route: route.fulfill(path=game))
    page.goto("http://localhost/")
    page.evaluate("""()=>{
      function check(ok,message){if(!ok)throw Error(message)}
      const wallAt=(x,y)=>props.some(r=>r.type==='wall'&&overlap(x,y,r,1));
      for(const mount of cameraMounts){
        const [x,y,base,side]=mount,cam=mountCamera(mount,0);
        check(wallAt(x-27*side,y)&&wallAt(x,y+35*Math.sign(Math.cos(base))),'missing corner');
        for(const offset of [-.55,0,.55]){
          aimCamera(cam,base+offset);
          check(!solid.some(r=>touches(cam.x,cam.y,r,6)),'lens clips scenery');
          check(Math.abs(dist(cam,{x,y})-12)<.001,'detached lens')
        }
      }
      const previous=[];
      for(let i=0;i<80;i++){
        op=i%4;
        const plan=previewFor(op);
        entryIndex=i%9;
        reset();
        check(layoutPlan===plan,'deployment changed after briefing');
        if(op!==3)check(previous[op]!==plan.zones.join(),'repeated objective');
        previous[op]=plan.zones.join();
        check(plan.access.size===7&&plan.cams.length===5,'layout counts');
        check(enemies.length===10&&staffed(),'missing guard or operator');
        // Traverse the actual walking grid without using exterior shortcuts.
        const reachable=new Set([closestCell(security.desk)]);
        for(const a of reachable)for(const b of a.links){
          if(!reachable.has(b)&&!blocked(b)&&!outside(b.x,b.y))reachable.add(b)
        }
        for(const g of entries){
          const at=point(g.x+(g.x===320?42:g.x===2880?-42:0),g.y+(g.y===300?42:g.y===1960?-42:0));
          check(reachable.has(closestCell(at)),'trapped entry '+JSON.stringify(at))
        }
        for(const t of [...targets,...enemies,...civilians]){
          check(reachable.has(closestCell(t)),'trapped '+JSON.stringify(pos(t)))
        }
        if(op===3)continue;
        keys.KeyF=true;
        for(const t of targets){
          check(!solid.some(r=>touches(t.x,t.y,r,23)),'objective inside scenery');
          Object.assign(p,pos(t));
          tickOps(3);
          check(t.done,'objective interaction failed');
          if(op===1&&t===targets[0])check(fuse===90,'first charge did not start timer');
          if(op===2){
            const before=linkTime;
            Object.assign(p,pos(security.desk));tickOps(1);
            check(linkTime===before,'relay continued remotely');
            Object.assign(p,pos(t));tickOps(25)
          }
        }
        check(exitZone&&dist(exitZone,entryPoint(plan.exit??entryIndex))===0,'wrong exit');
        Object.assign(p,pos(exitZone));
        check(tickOps(2)&&extracted,'failed extraction')
      }
      reset();
      const guard=security.operator;
      const cam=mountCamera([1388,920,PI/2,1],0);
      security.cameras=[cam];
      check(!cameraSees({...cam,a:0},{x:1400,y:700,z:47}),'camera saw through wall');
      Object.assign(p,{x:1540,y:920});
      guard.stun=1;tickSecurity(2);
      check(!detected&&!security.exposure,'unattended alarm');
      guard.stun=0;tickSecurity(.5);
      check(!detected&&security.exposure>0,'camera warning');
      tickSecurity(.62);
      check(detected&&report&&dist(report.at,p)<50,'camera failed to report');
      const locked=doors.filter(d=>d.access==='lock'),sealed=doors.filter(d=>d.access==='sealed');
      check(locked.length===4&&sealed.length===3,'door counts');
      interact(sealed[0],true);interact(locked[0],false);
      check(!sealed[0].moving&&!locked[0].moving,'invalid access');
      interact(locked[0],true);
      check(!locked[0].access&&locked[0].moving,'breach failed');
      cutSecurity();
      check(!staffed()&&locked.every(d=>!d.access)&&sealed.every(d=>d.access==='sealed'),'override')
    }""")
    browser.close()
    print("Passed 80 deployments, route and objective checks, CCTV and door controls.")
