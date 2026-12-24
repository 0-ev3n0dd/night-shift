"""Validate live HUD counters and inspection detail in the packed game."""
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
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      const original=label;
      function labels(render){
        const out=[];
        label=(text,...args)=>{out.push(String(text));original(text,...args)};
        try{render()}finally{label=original}
        check(!out.some(s=>/STANDING|CROUCHED|SHOULDER|PAUSE|ARMOR  |CHAMBER/.test(s)),out.join(' '));
        return out
      }
      kit=[0,0,0,1,0,1,0,0];reset();mode('live');muted=true;enemies=[];
      let out=labels(hud);
      check(out.includes('100')&&out.includes('20')&&out.includes('30')&&out.includes('×3'),'patrol HUD');
      check(!out.some(s=>s.includes('M1 ')||s.includes('M2 ')),'mag detail hidden');
      keys.KeyI=true;out=labels(hud);keys.KeyI=false;
      check(out.includes('M1 29 + 1')&&out.includes('M2 · 30'),'inspection details');
      p.bleed=1;bindings.KeyF='KeyJ';
      out=labels(hud);
      check(out.filter(t=>t.includes('BLEED')).length===1,'one bleed warning');
      check(out.filter(t=>t.includes('PRESSURE')).join()==='HOLD J  PRESSURE','only Interact binding is prompted');
      window.dispatchEvent(new KeyboardEvent('keydown',{code:'KeyJ'}));
      out=labels(hud);
      check(out.filter(t=>/BLEED|PRESSURE/.test(t)).join()==='APPLYING PRESSURE','single treatment indicator');
      releaseInput('KeyJ');
      Object.assign(p,{x:1600,y:2002,a:0});update(.01);
      out=labels(hud);
      check(near&&out.includes('BLEEDING')&&!out.some(t=>t.includes('PRESSURE')),'do not advertise pressure when F opens door');
      p.bleed=0;bindings.KeyF='KeyF';
      function sample(x,y){return Array.from(c.getImageData(x,y,1,1).data).slice(0,3).join(',')}
      function health(hp,plate,maxPlate){
        p.hp=hp;armor=plate;armorMax=maxPlate;
        c.save();c.resetTransform();vitalsHUD(154);c.restore()
      }
      health(50,10,20);
      check(sample(110,121)==='142,214,255'&&sample(114,121)==='66,80,90','half armor');
      check(sample(110,129)==='244,246,244'&&sample(114,129)==='66,80,90','half HP');
      health(100,0,0);check(sample(110,121)==='244,246,244','unarmored HP');
      health(100,0,60);check(sample(31,121)==='66,80,90','depleted armor');
      for(let i=0;i<6;i++){
        kit[0]=i%4;kit[1]=i%2;issueKit();
        if(i>=4){switchTo(1);tickGear(2)}
        const f=weapon.feed,total=[3,3,18,3,2,12][i];
        check(reserveCount(f)===total&&loaded(f)===weapon.cap,'fresh '+weapon.name);
        expend(p);expend(p);loadGun();
        function advance(n){reload=tickReload(p,reload,n*f.job.duration);labels(hud)}
        if(f.cylinder||f.tube){
          advance(.48);check(reserveCount(f)===total-(f.tube?1:2),'loose transfer');
          advance(.6);check(reserveCount(f)===f.loose,'loose seated')
        }else{
          advance(.23);check(reserveCount(f)===total,'outgoing hand');
          advance(.82);check(reserveCount(f)===total&&loaded(f)===weapon.cap+1,'partial mag and chamber');
          while(ammo)expend(p);
          loadGun();advance(1);
          check(reserveCount(f)===total-1,'empty spare excluded')
        }
      }
      reset('hub');mode('hub');labels(()=>drawHub(.01));
      reset('range');mode('live');labels(rangeHUD)
    }""")
    browser.close()
    print("HUD, armor, all six feeds, transfers and inspection passed.")
