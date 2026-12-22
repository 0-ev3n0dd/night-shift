"""Check shoulder switching, profile migration and cover on both sides."""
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
      const tap=()=>{window.dispatchEvent(new KeyboardEvent('keydown',{code:'KeyZ'}));
        window.dispatchEvent(new KeyboardEvent('keyup',{code:'KeyZ'}))};
      function ticks(n){
        for(let i=0;i<n;i++){update(1/120);frameAim(1/120)}
      }
      function setup(){
        reset();mode('live');enemies=[];
        Object.assign(p,{x:1600,y:2300,a:0})
      }
      setup();tap();ticks(14);
      check(gun.left&&Math.abs(shoulderOffset())<7,'animated transfer');
      ticks(45);
      check(shoulderOffset()===-10.5,'left ready');
      const a=bearing(),aim=frameAim(0);
      check(nearValue(lampBearing(),a)&&nearValue(aim.origin.x,p.x-10.5),'lamp and sight');
      shoot();
      const s=shots[0],d=hypot(s.x-aim.origin.x,s.y-aim.origin.y);
      check(nearValue(s.x,aim.origin.x+d*sin(a))&&nearValue(s.y,aim.origin.y-d*cos(a))
        &&nearValue(s.slope,aim.origin.slope),'muzzle and projectile');
      loadGun();tap();check(reload&&gun.left,'reload lock');ticks(260);
      switchTo(1);tap();ticks(140);tap();
      check(gun.left&&shoulderOffset()===10.5,'sidearm isolation');
      switchTo(0);ticks(160);check(shoulderOffset()===-10.5,'primary restored');
      for(const side of [-1,1]){
        setup();
        const wall={type:'wall',x:side>0?p.x-144:p.x-16,y:p.y-37,w:160,h:20};
        props.push(wall);solid=[wall];keys={KeyW:true};ticks(30);keys={};focus=true;
        check(p.brace,'auto cover');
        for(const left of [false,true]){
          if(left)tap();
          ticks(120);
          const target=side*(side===(left?-1:1)?18:28.5);
          check(nearValue(p.peek,target,.02),'minimum lean '+[p.peek,target]);
          const g=weaponOrigin();
          check(g.reach>weapon.len-1&&side*(g.x-p.x)>17,'clear bore');
        }
        focus=false;ticks(90);
        check(weaponOrigin().reach<16,'wall retention');
        props.pop();solid=[{type:'wall',x:p.x-15,y:p.y-30,w:7,h:60}];
        const leftOrigin=weaponOrigin();
        check(leftOrigin.offset>=-5&&leftOrigin.offset<=0,'left side collision')
      }
      const old=defaultBindings();delete old.KeyZ;old.KeyQ='KeyZ';
      localStorage.setItem(bindingStore,JSON.stringify(old))
    }""")
    page.reload()
    assert page.evaluate("bindings.KeyQ==='KeyZ'&&bindings.KeyZ!=='KeyZ'&&new Set(Object.values(bindings)).size===actions.length")
    page.evaluate("()=>{reset('hub');mode('hub');capturing='KeyZ';captureBinding('KeyH')}")
    page.keyboard.press("h")
    assert page.evaluate("gun.left")
    browser.close()
print("Transfers, mirrored cover, alignment, swaps, saved bindings and hub input passed.")
