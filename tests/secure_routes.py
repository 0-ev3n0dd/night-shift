"""Exercise patrol doors and alert locks using the packed mission simulation."""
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
      function tick(n){while(n--)update(1/120)}
      function patrol(){
        op=0;reset();mode('live');Object.assign(p,{x:500,y:2220});
        const [e,buddy]=enemies;enemies=[e];
        Object.assign(e,{x:1600,y:2100,a:0,role:null});
        changeTask(e,'patrol',{x:1600,y:1680},20);
        return [entries[2].d,e,buddy]
      }
      {
        const [d,e]=patrol();
        tick(360);check(d.open&&e.passage,'opened for crossing');
        tick(390);check(!d.open&&!d.turn&&e.y<1820&&!e.action,'shut behind and continued')
      }
      {
        const [d,e,b]=patrol();tick(400);
        Object.assign(b,{x:1600,y:1992,task:'guard',a:0,until:20,role:null});
        enemies.push(b);tick(390);
        check(d.open&&!d.moving&&e.y<1830,'teammate still crossing '+[d.open,d.moving,e.y,b.y])
      }
      function reachable(){
        const seen=new Set([closestCell(security.desk)]);
        for(const a of seen)for(const b of a.links)
          if(!seen.has(b)&&!blocked(b))seen.add(b);
        for(const g of entries){
          const pt=entryInside(g);
          check(seen.has(closestCell(pt)),'isolated entry or exit')
        }
        for(const t of targets)check(seen.has(closestCell(t)),'isolated objective')
      }
      // Exercise every mission and all nine entry choices with additional locks.
      for(let i=0;i<36;i++){
        op=i%4;entryIndex=i%9;reset();mode('live');
        const e=enemies[0];enemies=[e];report={};let count=0;
        for(const g of insideLinks)if(canSecure(g,e)){
          const d=g.d;d.access='lock';d.secured=report;d.lockGate=g;count++
        }
        check(count<=2&&count>0,'lock budget');
        check(entries.every(entry=>!canSecure(portals.find(g=>g.d===entry.d),e)),'exterior protected');
        reachable();
        if(i%2)circuits[7].panel.broken=true;
        else report=null;
        releaseLocks();
        // Deleting a report only releases temporary locks. Cutting power
        // at Security also releases both card readers, leaving physical locks.
        for(const d of doors){
          const reader=layoutPlan.readers.get(d);
          const expected=reader&&i%2?null:layoutPlan.access.get(d)||null;
          check(!d.secured&&d.access===expected,'release by lock type')
        }
      }
      // Stun an anchor during the reach. No unattended latch may complete.
      {
        reset();mode('live');report={};
        const e=enemies[0];enemies=[e];
        const g=insideLinks.find(g=>canSecure(g,e)),d=g.d;
        const at=point(d.hx+72*d.u-30*d.v,d.hy+72*d.v+30*d.u);
        Object.assign(e,at,{a:d.base,role:'anchor',task:'anchor',post:pos(e),
         lockJob:{g,at,until:time+6},lockReport:report});
        secureRoute(e,1/120);check(e.action?.locking,'started latch');
        e.stun=1;guardThink(e,1/120);
        check(!e.action&&!e.lockJob&&!d.access,'interrupted latch')
      }
      // Use actual radio assignments, approach paths and latch animation.
      let secured=0;
      for(let i=0;i<8;i++){
        op=i%4;reset();mode('live');Object.assign(p,{x:60,y:2200});
        signal(point(1600,1450),'relay',p);
        const jobs=enemies.filter(e=>e.lockJob);
        check(jobs.length<=2,'no redundant assignments');
        for(const e of jobs)check(e.role==='anchor'&&e.lockJob.g!==report.gate,'protect lead route');
        const seen=new Set();
        for(let f=0;f<800;f++){
          tick(1);
          for(const e of jobs)if(e.action?.locking){
            const d=e.action.door;
            check(dist(e,point(d.hx+72*d.u,d.hy+72*d.v))<=37,'within reach');
            seen.add(d)
          }
        }
        const locked=doors.filter(d=>d.secured);
        for(const d of locked)check(seen.has(d)&&!d.turn&&d.access==='lock','physical contact before lock');
        if(!locked.length)continue;
        secured+=locked.length;
        const d=locked[0];
        if(i%2){
          interact(d,true);
          check(d.breached&&!d.secured&&!d.access&&d.kick,'breach')
        }
        cutSecurity();
        check(!doors.some(d=>d.secured||d.access==='lock'),'console override')
      }
      check(secured>0,'no alert locks observed')
    }""")
    browser.close()
print("Patrol closure, teammate clearance, radio assignments, locks and 36 mission routes passed.")
