"""Weapon inspection poses, live feed ownership and interruptions."""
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
      function check(v,msg){if(!v)throw Error(msg)}
      function key(code,down=true){
        window.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code}))
      }
      function setup(index=0){
        kit=[index%4,index>=4?index-4:0,1,2,1,1,0,0];reset();mode('live');muted=true;
        enemies=[];solid=[];Object.assign(p,{x:1600,y:2300,a:0});
        if(index>=4){switchTo(1);tickGear(2)}
      }
      function render(){
        const labels=[],old=label;
        label=(s,...args)=>{labels.push(s);old(s,...args)};
        try{operator(p,weaponOrigin());weaponHUD(1200,720)}finally{label=old}
        return labels
      }
      function inspect(hz){
        const before=JSON.stringify(weapon.feed),count=ammo,mass=carriedMass();
        const mag=weapon.feed.inserted,job=weapon.feed.job;
        key('KeyI');
        for(let i=0;i<hz*2;i++){
          tickGear(1/hz);
          if(i%Math.floor(hz/4)===0)render()
        }
        check(p.checkLift===1&&p.checkAge===1.45,'held pose');
        const labels=render();
        check(labels.includes(slot?weapon.kind.toUpperCase():'SUPPRESSOR  ·  SCOPE  ·  VERTICAL'),'weapon details');
        key('KeyI',false);tickGear(.12);check(p.checkLift>0&&p.checkLift<1,'return');
        tickGear(.15);
        check(!p.checkLift&&!p.checkAge&&count===ammo&&mass===carriedMass(),'lower and preserve mass');
        check(JSON.stringify(weapon.feed)===before&&mag===weapon.feed.inserted&&job===weapon.feed.job,'feed changed')
      }
      for(let i=0;i<arsenal.length;i++){
        setup(i);expend(p);
        for(const hz of [30,60,144])inspect(hz);
        if(i<4){gun.transfer=1;inspect(60)}
      }
      setup();expend(p);loadGun();
      reload=tickReload(p,reload,weapon.load*.31);
      switchTo(1);tickGear(2);switchTo(0);tickGear(2);
      check(!weapon.feed.inserted&&weapon.feed.chamber&&weapon.feed.job,'paused reload');
      inspect(60);loadGun();reload=tickReload(p,reload,2);
      check(ammo===31&&!weapon.feed.job,'resumed reload');
      setup();
      check(inspectionClear(10,20,-1.2),'open space');
      solid.push({x:p.x-26,y:p.y-55,w:8,h:50,type:'wall'});
      check(!inspectionClear(10,20,-1.2),'side wall');
      inspect(60);
      setup();
      for(const code of ['Mouse0','Mouse2','ShiftLeft']){
        key('KeyI');tickGear(.8);gameplayInput({preventDefault(){}},code);
        check(!keys.KeyI&&!p.checkLift,'interruption '+code);
        releaseInput(code);key('KeyI',false)
      }
      check(stats.fired===1&&ammo===weapon.cap-1,'single shot');
      setup();bindings.KeyI='KeyJ';key('KeyJ');tickGear(.75);
      check(p.checkLift===1,'remap');mode('paused');check(!p.checkLift&&!keys.KeyI,'pause');
      mode('live');key('KeyF');updateUse(.31);
      check(wheel&&choice.id==='inspect','personal wheel');
      key('KeyF',false);tickGear(.8);check(p.checkLift===1,'wheel activation');
      key('KeyF');key('KeyF',false);tickGear(.3);
      check(!p.checkLift&&!keys.KeyI&&!using,'wheel cancel')
    }""")
    assert not errors, errors
    browser.close()
    print("All seven inspections, paused reload, clearance, input and feed checks passed.")
