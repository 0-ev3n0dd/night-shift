"""Check armory loads, damage, penetration and glancing impacts in the packed game."""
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
      localStorage.setItem('nightshift.gear.v1',JSON.stringify([1,1,2,0,1,2,3]))
    }""")
    page.reload()
    page.evaluate("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      check(kit.join()==='1,1,2,0,1,2,3,0','migrate seven-slot kit');
      reset('hub');mode('hub');useStation(1);gearKey('ArrowUp');gearKey('ArrowUp');gearKey('ArrowRight');
      check(gearRow===7&&kit[7]===1&&previewSlot===0,'keyboard selection');
      drawGear();pickGear(gearAreas.findIndex(a=>a.row===7&&a.option===2));
      check(kit[7]===2,'pointer selection');
      closeArmory(false);check(kit[7]===0,'cancel');
      useStation(1);gearKey('ArrowUp');gearKey('ArrowUp');gearKey('ArrowRight');closeArmory(true)
    }""")
    page.reload()
    page.evaluate("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      check(kit[7]===1,'saved load');
      op=0;reset();mode('live');enemies=[];fixtures=[];solid=[];
      const loads=[];
      for(const option of [0,1,2]){
        kit[0]=0;kit[7]=option;issueKit();
        shots=[];launch(p,0,true);
        loads.push([shots[0].energy,shots[0].force,weapon.recoil]);
        check(!equipped[1].ammunition&&!guardKits[0].gun.ammunition,'primary only')
      }
      const [standard,barrier,frag]=loads;
      check(barrier[0]>standard[0]&&barrier[2]>standard[2],'barrier tradeoff');
      check(frag[0]<standard[0]&&frag[1]>standard[1]&&shots[0].frangible,'frangible tradeoff');
      function fire(x,y,dx,dy,extra={},dt=.01){
        const b={x,y,z:47,dx,dy,slope:0,speed:12000,damage:1,force:1,energy:86,travel:0,own:true,...extra};
        shots=[b];advanceRounds(dt);return b
      }
      const panel=props.find(r=>r.panel&&r.x===808);
      check(panel&&panel.w===24,'Admin panel');solid=[panel];
      const from=point(panel.x-30,panel.y+40),to=point(panel.x+80,from.y);
      const through=(energy,dt)=>fire(from.x,from.y,1,0,{energy},dt);
      check(!sightLine(from,to),'opaque panel');
      through(26);check(!shots.length,'standard Kite stopped');
      const b=through(26*1.65,.003);
      check(b.x>panel.x&&b.x<panel.x+panel.w&&b.energy>0,'barrier enters panel');
      const energy=b.energy;advanceRounds(.01);
      check(b.x>panel.x+panel.w&&b.energy===energy&&panel.wear===2,'single slab cost');
      for(let i=0;i<6;i++)through(86);
      check(panel.ruined&&sightLine(from,to)&&!touches(panel.x+10,from.y,panel,15)&&!solid.includes(panel),'breach clears the whole opening');
      const desk=props.find(r=>r.type==='desk'&&r.x===1000);
      solid=[desk];
      for(let i=0;i<4;i++){
        const shot=fire(1050,700,0,-1,{z:25},.02);
        check(shot.y<desk.y&&shot.damage<1,'desk penetration')
      }
      check(desk.ruined&&coverHeight(desk)===9&&!softCover(consoleDesk),'desk collapse and protected console');
      reset();mode('live');enemies=[];fixtures=[];
      check(!panel.ruined&&!panel.wear&&!desk.ruined&&!desk.wear,'reset');
      const metal={type:'locker',x:50,y:0,w:14,h:750};
      function graze(type,n,extra={}){
        solid=[{...metal,type}];effects=[];
        return fire(25,10,n,Math.sqrt(1-n*n),{tracer:true,...extra},.03)
      }
      const skip=graze('locker',.25);
      check(skip.bounced&&skip.dx<0&&skip.x<50&&skip.speed<12000&&skip.damage<1,'metal reflection');
      check(effects.some(f=>f.trace?.dx>0&&f.trace.x===50),'incoming streak preserved');
      check(!graze('wall',.25).bounced&&graze('wall',.12).bounced,'stone glancing threshold');
      check(!graze('locker',.8).bounced&&!graze('locker',.2,{frangible:true}).bounced,'steep and frangible');
      solid=[metal,{...metal,x:-14}];
      const once=fire(25,10,.25,Math.sqrt(1-.25**2),{},.08);
      check(once.bounced&&!shots.length&&Math.abs(once.x)<.001,'second impact stops');
      solid=[metal];Object.assign(p,{x:25,y:10+200*Math.sqrt(1-.25**2)});
      const hp=p.hp+armor;
      fire(25,10,.25,Math.sqrt(1-.25**2),{own:false,damage:20},.05);
      check(p.hp+armor<hp,'guard rebound reaches player');
      reset('range');mode('live');enemies=[];fixtures=[];
      check(!graze('locker',.25).bounced,'training stays predictable')
    }""")
    browser.close()
print("Saved ammunition, penetration, damaged cover, ricochets, tracers and resets passed.")
