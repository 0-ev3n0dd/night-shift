"""Paper Trail workers, local perception, escape routes and non-hostile contacts."""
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
      let seed=43;
      Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
      function check(ok,msg){if(!ok)throw Error(msg)}
      op=0;muted=true;
      const starts=new Set();
      for(let i=0;i<50;i++){
        entryIndex=i%9;reset();
        check(civilians.filter(w=>!w.hostage).length===18&&civilians.length===19&&enemies.length===40,'staffing');
        for(const w of civilians){
          check(!w.loadout&&!enemies.includes(w)&&w.task===(w.hostage?'captive':'work')&&w.hp,'worker');
          check(room(w)===w.zone&&!solid.some(r=>touches(w.x,w.y,r,15)),'spawn in wall');
          check(!enemies.some(e=>dist(e,w)<32)&&dist(p,w)>100,'spawn overlap')
        }
        starts.add(civilians.map(w=>w.x+','+w.y).join('/'))
      }
      check(starts.size>10,'same shift every time');
      function sceneSetup(){
        op=0;entryIndex=2;reset();mode('live');
        const w=civilians[2];
        Object.assign(w,{x:1600,y:1660,a:PI,nextLook:0});
        Object.assign(p,{x:1600,y:1830,a:0});
        enemies=[];civilians=[w];
        return w
      }
      function tick(w,n){
        for(let i=0;i<n;i++){
          time+=1/60;workerStep(w,1/60);
          check(!solid.some(r=>touches(w.x,w.y,r,14.99)),'walked into structure')
        }
      }
      let w=sceneSetup();
      w.a=0;tick(w,12);check(!w.danger,'rear sight');
      w.a=PI;tick(w,12);
      check(w.task==='startled'&&w.shield>0&&w.danger.y===1830,'startle');
      check(!detected&&!report&&!intel.contacts,'worker sent guard report');
      const initial=dist(w,p);
      tick(w,35);check(w.task==='flee'&&dist(w,p)>initial,'failed to flee');
      const last=pos(w.danger);
      Object.assign(p,{x:1600,y:2200});
      tick(w,15);check(!workerSees(w)&&!dist(last,w.danger),'tracking through door');
      tick(w,360);check(!w.danger&&w.task==='work','threat never faded');

      w=sceneSetup();
      clouds.push({x:1600,y:1740,elapsed:0,opacity:0,radius:0,refresh:0,rim:[]});
      for(let i=0;i<120;i++)tickSmoke(1/60);
      check(!workerSees(w),'saw through smoke');
      signal(pos(p),'shot',p);check(w.danger,'smoke blocked gunshot');
      w=sceneSetup();
      const far={...w,x:450,y:380};civilians.push(far);signal(pos(p),'shot',p);
      check(!far.danger,'global shot alert');
      w=sceneSetup();signal(pos(p),'flash',p);check(w.danger,'flash ignored');
      w=sceneSetup();w.a=0;
      const shooter={...pos(p),loadout:guardKits[0]};
      emitNoise(shooter,'shot',shooter);
      check(w.danger,'guard shot ignored');
      w=sceneSetup();w.a=0;
      const pass={x:1638,y:1810,dx:0,dy:-1};
      nearMiss(pass,200,null,civilians);
      check(w.danger.x===1638&&w.danger.y===1660,'near miss leaked shooter');

      // Close the actual receiving leaf on a path that was clear.
      w=sceneSetup();p.y=2220;
      const d=entries[2].d;
      d.access=null;orient(d,PI/2);d.open=true;
      const gap=closestCell({x:1600,y:1960});
      check(!workerBlocked(gap),'open door blocked');
      Object.assign(w,{x:gap.x,y:1910,a:PI,path:[gap],nextPlan:time+5});
      orient(d,0);d.open=false;
      check(workerBlocked(gap),'closed leaf passable');
      tick(w,14);check(!w.path.includes(gap)&&w.y<1920,'stale path');
      alarmWorker(w,{x:1600,y:2100},'kick');
      tick(w,72);check(w.task==='shelter'&&w.duck>.95&&w.shield>.95,'did not shelter');
      d.ruined=true;check(!workerBlocked(gap),'ruined leaf blocked');
      tick(w,55);check(w.task==='flee'&&w.y<1900,'no replan after breach');

      w=sceneSetup();
      const g=rollSquad()[0];enemies=[g];prepareGuards();
      Object.assign(g,{x:1600,y:1490,a:PI,memory:pos(p),nextCover:100});
      guardFire(g,340);check(!shots.length,'guard shot through worker');
      check(contact(viewpoint(g),0,1,400,false).body===w,'guard round missed worker');
      check(frameAim(.01).body===w&&shadowActors().includes(w),'aim or shadow');
      capture(true);scene(frameAim(.01));
      launch(p,0,true);advanceRounds(.04);
      check(!w.hp&&w.task==='down'&&!stats.hits&&!groundKits.length&&g.hp,'hostile credit or loot');
      tick(w,36);scene(frameAim(.01));capture(true);
      check(track[0].workers[0][2]===1&&!track.at(-1).workers[0][2],'replay mutation');
      review();replayFrame(0);
      reset();check(civilians.every(o=>o.hp&&!o.danger)&&!track.length,'reset');
      op=1;reset();check(civilians.length===1&&civilians[0].electrician,'workshop specialist');
      for(op=2;op<4;op++){reset();check(!civilians.length,'other operation')}
      op=0;reset('hub');check(!civilians.length,'hub');
      reset('range');check(!civilians.length,'training')
    }""")
    assert not errors, errors
    browser.close()
    print("50 shifts, sight, smoke, sound, flight, shelter, doors, crossfire, replay and resets passed.")
