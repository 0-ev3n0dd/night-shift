"""Exercise player pressure and momentum against real mission doors."""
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
      const down=code=>window.dispatchEvent(new KeyboardEvent('keydown',{code}));
      const up=code=>window.dispatchEvent(new KeyboardEvent('keyup',{code}));
      function tick(n,hz=120){while(n--)update(1/hz)}
      function setup(side=1){
        op=0;reset();mode('live');enemies=[];
        Object.assign(p,{x:1624,y:1960+side*42,a:side===1?0:PI});
        tick(1);check(near?.hx===1555&&near.hy===1960,'Receiving entrance');
        return near
      }
      function crack(side=1,x=1600){
        const d=setup(side);p.x=x;
        down('KeyH');tick(48);up('KeyH');
        const held=d.turn;tick(24);
        check(held&&d.turn===held&&!d.pushRate,'no automatic push');
        return d
      }
      for(const side of [-1,1])for(const x of [1580,1600,1624]){
        const d=crack(side,x);
        down('KeyW');
        for(let i=0;i<180;i++){
          tick(1);
          check(!touches(p.x,p.y,d,14.99),'no clipping');
          check(-d.turn*side>0&&Math.abs(d.turn)<=PI/2,'opening side')
        }
        check((1960-p.y)*side>90,'walk through '+x+' side '+side);
        up('KeyW')
      }
      for(const hz of [30,60,144]){
        const d=crack();
        down('KeyW');tick(hz,hz);up('KeyW');
        check(p.y<1890&&Math.abs(d.turn)>1,'walk-through at '+hz)
      }
      const rates=[];
      for(const speed of ['slow','walk','sprint']){
        const d=crack();
        if(speed==='slow')p.crouch=true;
        if(speed==='sprint')down('ShiftLeft');
        down('KeyW');
        for(let i=0;i<120&&!d.pushRate;i++)tick(1);
        check(d.pushRate>0,'pressure '+speed);rates.push(d.pushRate);
        const angle=Math.abs(d.turn);
        up('KeyW');stopMovement();tick(110);
        check(Math.abs(d.turn)>angle&&!d.pushRate,'coast then stop');
      }
      check(rates[0]<rates[1]&&rates[1]<rates[2],'momentum '+rates);
      for(const access of [null,'lock','sealed']){
        const d=setup();d.access=access;
        down('KeyW');down('ShiftLeft');tick(100);
        check(!d.turn&&p.y>=1983,'latched door '+access)
      }
      const blocked=crack();
      const guard={x:1610,y:1906,hp:1};
      enemies=[guard];down('KeyW');
      for(let i=0;i<150;i++){
        animateDoors(1/120);movePlayer(1/120);
        check(!touches(guard.x,guard.y,blocked,14.99),'guard collision')
      }
      check(p.y>1940&&!blocked.pushRate,'opposing body stops swing');
      enemies=[];tick(170);
      check(p.y<1890,'clear after guard leaves');
      setup();Object.assign(p,{x:278,y:900,a:PI/2});tick(1);
      const west=near;down('KeyH');tick(35);down('KeyW');tick(150);up('KeyH');
      check(p.x>410&&!p.action&&west.turn<-.8,'walk from held grip at West Transfer');
      const grip=crack();
      down('KeyW');tick(30);up('KeyW');stopMovement();
      check(grip.pushRate>0,'coasting before regrip');
      const angle=grip.turn;down('KeyH');tick(1);up('KeyH');tick(30);
      check(!grip.pushRate&&angle===grip.turn,'grip arrests momentum')
    }""")
    browser.close()
print("Door pushes, hinge clearance, momentum, grip takeover and obstructions passed.")
