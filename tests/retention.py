"""Real inputs, dropped magazine ownership, reload interruption and recovery."""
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
    run, key = page.evaluate, page.keyboard
    run("""()=>{
      kit[0]=0;kit[1]=0;reset();mode('live');muted=true;enemies=[];
      Object.assign(p,{x:1600,y:1800,a:0});
      for(let i=0;i<9;i++)expend(p);
      window.original=weapon.feed.inserted;
      window.stepLoad=n=>{reload=tickReload(p,reload,n*weapon.load)};
      window.stock=arm=>{
        const f=arm.feed,all=[...f.spare,...droppedMags.filter(d=>d.arm===arm).map(d=>d.mag)];
        if(f.inserted)all.push(f.inserted);
        if(new Set(all.map(m=>m.id)).size!==all.length)throw Error('duplicate');
        return all.reduce((n,m)=>n+m.rounds,Number(!!f.chamber))
      }
    }""")
    key.down("i")
    assert run("()=>{tickGear(.3);frame(last+1);return checkingMag()&&stock(weapon)===111}")
    key.up("i")
    key.press("y")
    assert run("weapon.feed.job.drop&&reload===weapon.load*.7")
    run("stepLoad(.10)")
    assert run("weapon.feed.inserted===original&&!droppedMags.length")
    key.press("x")
    run("tickGear(2)")
    key.press("x")
    run("tickGear(2)")
    key.press("r")
    run("stepLoad(.10)")
    assert run("ammo===1&&droppedMags[0].mag===original&&stock(weapon)===111")
    key.press("x")
    run("tickGear(2)")
    assert run("nearestMag()?.mag===original")
    key.press("f")
    assert run("!droppedMags.length&&equipped[0].feed.spare.includes(original)&&original.rounds===20")
    key.press("x")
    run("tickGear(2)")
    key.press("r")
    run("stepLoad(1)")
    assert run("ammo===31&&stock(weapon)===111&&!reload")
    run("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      for(const i of [0,1,3,4]){
        kit[0]=i%4;kit[1]=0;reset();mode('live');enemies=[];
        if(i===4){switchTo(1);tickGear(2)}
        const f=weapon.feed,slots=f.spare.length;
        let count=stock(weapon);
        for(let j=0;j<slots;j++){
          expend(p);count--;
          loadGun(false,true);stepLoad(1);tickGear(1);
          check(stock(weapon)===count&&droppedMags.length===j+1,'drop')
        }
        while(ammo){expend(p);count--}
        loadGun();check(!reload&&stock(weapon)===count,'no spare');
        let first=droppedMags[0],x=first.x;
        first.x=p.x+120;check(nearestMag()!==first,'range');
        first.x=x;recoverMag(first);recoverMag(first);
        loadGun();stepLoad(1);
        check(ammo&&f.inserted===first.mag&&stock(weapon)===count,'restore');
        reset('range');mode('live');
        for(let j=0;j<9;j++){
          while(ammo)expend(p);
          loadGun(false,true);stepLoad(1);tickGear(1);
          check(ammo>0&&droppedMags.length<=3,'range recycling')
        }
      }
      kit[0]=2;kit[1]=1;reset();mode('live');
      for(const i of [0,1]){
        if(i){switchTo(1);tickGear(2)}
        expend(p);loadGun(false,true);
        check(!weapon.feed.job.drop&&reload===weapon.load,'internal feed');
        stepLoad(1);check(!droppedMags.length,'no drop')
      }
    }""")
    run("""()=>{
      kit[0]=0;reset();mode('live');enemies=[];muted=true;
      Object.assign(p,{x:1600,y:2002,a:0});update(.01);
      if(!near)throw Error('expected door');
      bindings.KeyI='KeyJ';bindings.KeyY='KeyU';bindings.KeyF='KeyN';
      while(ammo)expend(p)
    }""")
    key.press("u")
    assert run("!keys.KeyR&&!keys.KeyY&&weapon.feed.job.drop")
    run("()=>{stepLoad(1);tickGear(1)}")
    assert run("ammo===30&&nearestMag().mag.rounds===0&&magConflict()")
    assert run("""()=>{
      const d=droppedMags[0],x=d.x,y=d.y;
      d.x=p.x+45;d.y=p.y;
      solid.push({type:'wall',x:p.x+15,y:p.y-12,w:8,h:24});
      const blocked=!nearestMag();
      solid.pop();Object.assign(d,{x,y});return blocked
    }""")
    key.down("j")
    assert run("checkingMag()")
    key.press("n")
    key.up("j")
    assert run("!droppedMags.length&&!near.open&&!p.doorPress&&!keys.KeyF")
    key.press("n")
    assert run("near.open")
    browser.close()
    print("Inspection, emergency reload, interruption, recovery, depletion and recycling passed.")
