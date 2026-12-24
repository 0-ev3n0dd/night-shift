"""Check non-lethal restraint, cancellation, inventory and mission state."""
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
    page.evaluate("()=>{gearRow=6;kit[6]=8;gearKey('ArrowRight');closeArmory(true)}")
    page.reload()
    page.evaluate("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      function key(code,down=true){
        window.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code}))
      }
      function tap(code){key(code);key(code,false)}
      function tick(n,hz=60){for(let i=0;i<n;i++)update(1/hz)}
      function setup(){
        op=0;reset();mode('live');time=10;muted=true;
        const g=enemies.find(e=>e!==security.operator);enemies=[g];
        Object.assign(p,{x:390,y:370,a:PI/2});
        Object.assign(g,{x:429,y:370,a:-PI/2,stun:2,task:'guard',until:100});
        return g
      }
      for(const hz of [30,60,120]){
        const g=setup(),start=loadDistribution(),hp=g.hp;
        check(kit[6]===9&&charges===3&&issueDistribution().total===start.total,'issued cuffs');
        tap('KeyF');tick(hz/2,hz);
        const held=loadDistribution();
        check(p.action?.cuff===g&&held.transfer===90&&held.total===start.total,'in hand');
        operator(p,weaponOrigin());operator(g);hud();
        tick(.4*hz-1,hz);check(charges===3&&!cleared(g),'early consumption');
        tick(1,hz);check(!p.action&&charges===2&&g.crisis?.secured&&g.hp===hp,'secure alive');
        check(loadDistribution().total===start.total-90&&groundKits.length===1,'weight and gun');
        tick(hz*3,hz);operator(g);hud();tap('KeyG');
        check(surrendered(g)&&!g.alert&&!g.role&&!g.call&&!g.rounds&&g.disarmed,'stays disarmed');
        check(!p.action&&charges===2&&groundKits.length===1,'no duplicate');
        op=3;check(tickOps(.01),'Last Watch non-lethal clear')
      }
      const g=setup();
      g.stun=0;check(!cuffTarget(),'alert capable');
      g.stun=.5;check(!cuffTarget(),'insufficient stun');
      g.stun=2;p.a=-PI/2;check(!cuffTarget(),'facing away');p.a=PI/2;
      solid.push({x:405,y:350,w:6,h:40,type:'wall'});
      check(!cuffTarget(),'through wall');solid.pop();
      for(const code of ['KeyF','KeyW','Mouse0','Escape']){
        tap('KeyG');check(p.action?.cuff===g,'start '+code);
        animateDoors(.4);if(code==='Mouse0')canvas.dispatchEvent(new MouseEvent('mousedown',{button:0}));
        else tap(code);
        check(!p.action&&charges===3&&!g.crisis,'cancel '+code);
        if(state!=='live')mode('live')
      }
      tap('KeyG');animateDoors(.3);
      solid.push({x:405,y:350,w:6,h:40,type:'wall'});
      animateDoors(.7);solid.pop();
      check(!p.action&&charges===3,'lost line of sight');
      tap('KeyG');g.stun=0;animateDoors(.1);
      check(!p.action&&charges===3,'recovered');
      g.task='surrender';g.crisis={at:pos(p),yielded:time-1};motion(g,.01);
      groundKits[0].x=p.x;groundKits[0].y=p.y;
      key('KeyF');updateUse(.35);check(wheel&&choice.id==='cuff','wheel with dropped gun');
      hud();key('KeyF',false);tick(60);
      check(g.crisis.secured&&charges===2&&groundKits.length===1,'existing surrender');
      g.hp=0;check(!cuffTarget(),'dead');
      reset();mode('live');near=null;
      Object.assign(p,{x:390,y:370,a:PI/2});
      for(const [i,e] of enemies.slice(0,4).entries()){
        Object.assign(e,{x:429,y:370,stun:2});
        tap('KeyG');animateDoors(1);
        check(charges===Math.max(0,2-i)&&!!e.crisis?.secured===(i<3),'depletion '+i)
      }
      check(!cuffTarget()&&!tosses.length,'empty belt');
      reset();check(charges===3&&!enemies.some(e=>e.crisis?.secured),'reset');
    }""")
    assert not errors, errors
    browser.close()
    print("Cuff supply, interruptions, restraint, disarm and mission checks passed.")
