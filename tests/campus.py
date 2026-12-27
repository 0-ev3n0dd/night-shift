"""Exercise all port facilities, physical breaker banks and zoomed maps."""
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
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.evaluate("""()=>{
      function check(ok,why){if(!ok)throw Error(why)}
      let seed=982;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      op=0;entryIndex=2;pending.length=0;reset();mode('live');muted=true;
      check(rooms.length===101&&footprints.length===20,'site coverage');
      check(indoorGroups.every(wing=>wing.length>=3)&&linkedInterior(layoutPlan.access),'indoor routes');
      const reaches=new Set([closestCell(p)]);
      for(const a of reaches)for(const b of a.links)if(!reaches.has(b)&&!blocked(b))reaches.add(b);
      function accessible(o,reason){
        check(!solid.some(r=>touches(o.x,o.y,r,15))&&reaches.has(closestCell(o)),reason+' '+[o.x,o.y])
      }
      for(const [i,g] of entries.entries()){
        check(g.d&&!g.d.access,'entry door '+i);
        accessible(entryPoint(i),'spawn');accessible(entryInside(g),'threshold');
        check(room(entryPoint(i))>=yard&&room(entryInside(g))<yard,'entry orientation')
      }
      for(const [i,r] of rooms.entries()){
        const [x,y,X,Y]=r;
        check(sector((x+X)/2,(y+Y)/2)===i&&patrolPools[i].some(a=>reaches.has(a)),r[4]);
        if(sitePool[i])accessible(point(...sitePool[i]),'site '+r[4]);
        check(circuits[i].lamps.length===2,'lighting '+r[4])
      }
      const bay=marine[2];
      check(marine.every(z=>circuits[z].panel.house===reefer[0]),'marine power');
      check(enemies.filter(e=>marine.includes(room(e))).length===2,'marine patrol');
      check(freightJobs.some(j=>j.load.zone===bay&&j.store.zone===bay),'dive equipment');
      check([0,1,2].every(i=>siteChoices[i].some(list=>list.includes(bay))),'marine objectives');
      for(const j of freightJobs)for(const pad of [j.load,j.store]){
        accessible(pad,'freight');check(dist(pad.stand,pad)===17,'pad offset '+[pad.x,pad.y])
      }
      const panels=fixtures.filter(f=>f.kind==='breaker');
      check(panels.length===31&&new Set(panels.map(f=>f.house)).size===6,'switchboards');
      check(panels.flatMap(f=>f.zones).length===rooms.length,'duplicate feed');
      // Guards 0 and 32 must have separate surrender histories.
      const low=enemies.find(e=>e.id===0),high=enemies.find(e=>e.id===32);
      high.task='surrender';launch(p,0,true);
      const round=shots.at(-1);low.task='surrender';
      check(impactSource(high,round)==='operator'&&impactSource(low,round)==='prior','surrender identity');
      enemies=[];civilians=[];
      for(const f of panels){
        const at=closestCell(f);Object.assign(p,pos(at));
        check(reaches.has(at)&&room(at)===f.house&&reachableBreaker()===f,'unreachable '+f.code);
        check(interactionList().find(a=>a.id==='breaker')?.target===f,'prompt '+f.code);
        switchBreaker(f);powerStep(1.5);
        const ticket=circuits[f.zone].outage;
        check(ticket?.age===1.5,'duplicate dispatch '+f.code);
        for(const c of circuits){
          const affected=f.zones.includes(c.zone);
          check(powered(c.zone)!==affected&&(!affected||ticket===c.outage),'leak '+f.code)
        }
        for(const cam of security.cameras)
          check(connected(cam)===(powered(cam.zone)&&powered(7)),'CCTV '+f.code);
        switchBreaker(f);powerStep(.1);
        check(circuits.every(c=>powered(c.zone)&&!c.outage),'restore '+f.code)
      }
      const off=circuits[17].panel;
      off.broken=true;powerStep(4);
      check(!powered(28)&&emergencyLamp(circuits[28])&&powered(16),'warehouse backup');
      Object.assign(p,pos(closestCell(off)));check(reachableBreaker()!==off,'broken control');
      Object.assign(p,pos(entryPoint(2)));keys.Tab=true;
      function zoomAt(x,y,dy){
        canvas.dispatchEvent(new WheelEvent('wheel',{clientX:x,clientY:y,deltaY:dy,cancelable:true}))
      }
      zoomAt(W*.5,H*.5,-120);check(atlas.scale>1,'map zoom');floorPlan();
      releaseInput(bindings.Tab);check(!atlas,'map release');
      mode('ready');
      const layout=deploymentLayout(),g=entries[6],{dx,dy}=entryNormal(g);
      zoomAt(layout.x+(g.x+78*dx)*layout.z,layout.y+(g.y+78*dy)*layout.z,-120);
      const view=mapView(mapBox(layout));
      check(view.z>layout.z&&hitEntry(view.x+(g.x+78*dx)*view.z,view.y+(g.y+78*dy)*view.z)===6,'deployment selection');
      deployment();mode('live');reset();check(!atlas&&powered(28),'reset');
      reset('hub');check(!circuits.length&&!fixtures.length&&!reachableBreaker(),'hub leak')
    }""")
    assert not errors, errors
    browser.close()
print("All sites, entries, freight pads, breakers, feeds, map zoom and reset passed.")
