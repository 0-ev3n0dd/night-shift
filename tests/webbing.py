"""Loose kit follows movement and guard reloads reach their visible pouch."""
from shutil import which
from playwright.sync_api import sync_playwright
from replayability import GAME

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = browser.new_page()
    page.add_init_script('window.requestAnimationFrame=()=>0; Math.random=()=>.42')
    page.route('http://localhost/', lambda route: route.fulfill(path=GAME))
    page.goto('http://localhost/')
    page.evaluate("""()=>{
      function check(value,msg){if(!value)throw Error(msg)}
      op=0;reset();mode('live');muted=true;solid=[];
      const sample=(hz,mass)=>{
        const g={side:0,balance:0,facing:0};
        p.beltMotion=mass;
        for(let i=0;i<hz/4;i++){
          p.a=(i+1)*4/hz;webbingStep(g,p,1/hz);
          check(Math.abs(g.swing)<=2,'unbounded equipment')
        }
        const turn=g.swing;
        for(let i=0;i<hz;i++)webbingStep(g,p,1/hz);
        check(turn<-.6&&Math.abs(g.swing)<.001,'sling settle');
        return turn
      };
      const reference=sample(120,1);
      for(const hz of [60,144,240])check(Math.abs(sample(hz,1)-reference)<1e-6,'frame-rate response');
      check(sample(120,1.3)>sample(120,.8),'inertia');
      p.a=0;
      const g=enemies[0],draw=oval;
      let pouches,hands;
      oval=(x,y,w,h,color)=>{
        if(color==='#948971')pouches.push([x,y]);
        if(color==='#303a38'&&w===3.5)hands.push([x,y]);
        draw(x,y,w,h,color)
      };
      for(const loadout of guardKits){
        const arm=loadout.gun;
        Object.assign(g,{loadout,x:1600,y:2300,feed:null,forward:.65,right:.3,phase:1,
          gait:{swing:.85,balance:-1,side:.7,push:.5,feet:[{x:1592,y:2298},{x:1608,y:2302}]},
          reload:arm.load*(arm.pellets?3-.29:1-.38)});
        for(const duck of [0,1])for(let j=0;j<8;j++){
          g.a=j*PI/4;g.duck=duck;pouches=[];hands=[];
          const saved=JSON.stringify(g.gait);
          operator(g);
          check(JSON.stringify(g.gait)===saved,'draw mutated state');
          check(pouches.length===2&&hands.length===2,'missing rig');
          const [x,y]=pouches[0];
          check(hands.some(([u,v])=>hypot(x-u,y-v)<.01),'magazine pickup '+arm.name)
        }
      }
    }""")
    browser.close()
print('Sling response, inertia, settling and moving pouch contacts passed.')
