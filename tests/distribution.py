"""Check load distribution, movement and physical transfers in the packed game."""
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
      function check(ok,msg){if(!ok)throw Error(msg+' '+kit)}
      function advance(n){reload=tickReload(p,reload,n*weapon.feed.job.duration)}
      function toggle(){switchTo(1-slot);tickGear(2)}
      const patrol=[0,0,0,1,0,1,0,0];
      kit=patrol.slice();reset();mode('live');muted=true;enemies=[];
      const original=c,sheet=document.createElement('canvas');
      sheet.width=sheet.height=3;c=sheet.getContext('2d');
      const combinations=gearOptions.reduce((n,row)=>n*(row.length-1),1);
      keys={KeyD:true};
      try{
        for(let n=0;n<combinations;n++){
          let v=n;
          kit=gearOptions.map(row=>{
            const size=row.length-1,k=v%size;
            v=Math.floor(v/size);return k
          });
          const preview=issueDistribution();
          issueKit();
          const live=loadDistribution();
          const total=kit.slice(0,6).reduce((g,k,i)=>g+Math.round(1000*kitMass[i][k]),0)
            +equipmentCount()*Math.round(1000*kitMass[6][kit[6]])
            +[1440,1611,774,1359][kit[0]]+[568,192][kit[1]];
          check(live.total===total&&live.transfer===0,'fresh mass '+live.total+' vs '+total);
          check(live.helmet===(kit[6]===4?720:0),'helmet');
          check(JSON.stringify(live)===JSON.stringify(preview),'preview');
          if(kit[7]===1)toggle();
          Object.assign(p,{x:1600,y:2237,a:0});
          stopMovement();
          const dt=1/[30,60,144][kit[7]];
          movePlayer(dt);weaponMotion(dt,p.mx,p.my);motion(p,dt);operator(p,weaponOrigin());
          check(p.x>1600&&[p.loadX,p.loadY,p.beltMotion,swingWeight()].every(Number.isFinite),'motion');
          if(kit[6]===4)check(p.beltMotion<1,'lighter belt');
          if(kit[6]===1)check(p.beltMotion>1,'heavier belt')
        }
      }finally{c=original}
      kit=patrol.slice();reset();mode('live');muted=true;enemies=[];
      keys={KeyI:true};
      function stage(expected){
        const load=loadDistribution();
        for(const k in expected)check(load[k]===expected[k],k+' '+JSON.stringify(load));
        hud()
      }
      stage({vest:7440,belt:1468,primary:3600,sidearm:900,total:13408});
      const full=swingWeight();
      expend(p);check(swingWeight()<full,'lighter active weapon');
      loadGun();advance(.22);
      stage({transfer:456,primary:3132,total:13396});
      toggle();stage({transfer:456,total:13396});
      toggle();loadGun();advance(.2);
      stage({transfer:480,vest:7416,total:13396});
      advance(.6);stage({transfer:0,primary:3612,total:13396});
      expend(p);loadGun(false,true);advance(.44);
      stage({transfer:480,total:12916});
      toggle();recoverMag(droppedMags[0]);stage({transfer:480,total:13384});
      kit[0]=2;kit[1]=1;issueKit();
      for(const grams of [43,48]){
        for(let i=0;i<3;i++)expend(p);
        const before=loadDistribution(),where=slot?'belt':'vest';
        loadGun();advance(.45);
        stage({transfer:grams,[where]:before[where]-grams,total:before.total});
        advance(.56);stage({transfer:0,total:before.total});
        toggle()
      }
      kit=patrol.slice();issueKit();primed=true;
      stage({transfer:450,belt:1018,total:13408});
      primed=false;kit[6]=1;issueKit();p.bleed=1;p.hp=60;
      keys={KeyG:true};useGear();dressingStep(.5);keys.KeyI=true;
      stage({transfer:750,belt:1318,total:14008});
      releaseInput('KeyG');stage({transfer:0,belt:2068,total:14008})
    }""")
    browser.close()
    print("Loadout previews, movement, rendering and transfers passed.")
