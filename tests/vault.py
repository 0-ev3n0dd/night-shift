"""Exercise vaults, clearance, input and landing in the packed game."""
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
      function check(ok,message){if(!ok)throw Error(message)}
      function nearValue(a,b,tol=.001){return Math.abs(a-b)<tol}
      function tap(code){
        for(const type of ['keydown','keyup'])window.dispatchEvent(new KeyboardEvent(type,{code}))
      }
      function setup(y=2284,a=0){
        op=0;reset();mode('live');enemies=[];
        Object.assign(p,{x:1247,y,a})
      }
      function tick(n,hz=120){
        for(let i=0;i<n;i++){update(1/hz);frameAim(1/hz)}
      }
      setup();toggleCover();focus=keys.Mouse2=true;tick(120);
      check(p.brace?.low&&gun.support>.95,'South Yard ledge support');
      let contacts=0;
      const hear=hearStep;
      hearStep=force=>{contacts++;hear(force)};
      tap('KeyC');
      check(p.action?.vault&&!p.brace&&!gun.support,'release cover and support');
      const guard={x:1280,y:2178,hp:1};
      move(guard,-5,0);
      check(guard.x===1280,'reserve landing');
      tick(50);
      check(p.action.lift>=27&&gunHeight(p)>70&&!contacts,'clear top quietly');
      for(const key of ['KeyR','KeyX','Space','ControlLeft','KeyF'])tap(key);
      check(!reload&&!swap&&!p.brace&&!p.crouch&&!p.doorPress,'no overlapping actions');
      const age=p.action.age;
      mode('paused');check(p.action.age===age,'pause preserves crossing');mode('live');
      tick(80);
      check(!p.action&&!p.crouch&&nearValue(p.y,2178)&&contacts===1,'one standing landing');
      check(!solid.some(r=>touches(p.x,p.y,r,15)),'clear of solids');
      for(const hz of [30,60,144]){
        setup(2183,PI);p.crouch=true;tap('KeyC');
        check(p.action?.vault,'reverse vault');
        for(let i=0;i<hz;i++){
          const y=p.y;tick(1,hz);
          check(p.y>=y&&p.y-y<280/hz,'continuous travel')
        }
        check(!p.action&&p.crouch&&nearValue(p.y,2289),'restore crouch at '+hz)
      }
      for(const [x,a,end] of [[1197,PI/2,1303],[1298,-PI/2,1192]]){
        setup(2233,a);p.x=x;tap('KeyC');tick(120);
        check(nearValue(p.x,end),'side approach '+x)
      }
      setup(661);p.x=1100;tap('KeyC');
      check(p.action?.r.type==='desk','Dispatch desk');
      tick(120);check(nearValue(p.y,556),'clear Dispatch desk');
      for(const block of ['guard','door','wall']){
        setup();toggleCover();
        if(block==='guard')enemies=[{x:1247,y:2178,hp:1}];
        if(block==='door')solid.push({type:'door',cx:1247,cy:2178,u:1,v:0});
        if(block==='wall')solid.push({type:'wall',x:1259,y:2184,w:20,h:10});
        tap('KeyC');
        check(!p.action&&p.brace&&notice==='VAULT BLOCKED','stay attached for '+block)
      }
      setup(2284,PI);tap('KeyC');check(!p.action,'facing away');
      setup();
      const desk={type:'desk',x:1200,y:2203,w:120,h:64};
      solid=[desk];
      check(vaultPlan({low:true,nx:0,ny:1,face:2267})?.r===desk,'desk');
      desk.h=90;desk.y-=26;
      check(!vaultPlan({low:true,nx:0,ny:1,face:2267}),'too deep');
      reset('range');mode('live');tap('KeyC');check(!p.action,'range boundary');
      const old=defaultBindings();delete old.KeyC;old.ControlLeft='KeyC';
      localStorage.setItem(bindingStore,JSON.stringify(old))
    }""")
    page.reload()
    assert page.evaluate("actionFor('KeyC')==='ControlLeft' && bindings.KeyC!=='KeyC'")
    browser.close()
print("Vault clearance, traversal, landing and control migration passed")
