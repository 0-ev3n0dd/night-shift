"""Check the packed weapon models at rest and during reloads."""
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    game = Path(__file__).resolve().parents[1] / "index.html"
    page.route("http://localhost/", lambda route: route.fulfill(path=game))
    page.goto("http://localhost/")
    page.evaluate("""()=>{
      reset();
      const guard=enemies[0],original=c,sheet=document.createElement('canvas');
      sheet.width=320;sheet.height=240;c=sheet.getContext('2d');
      function render(actor){
        c.clearRect(0,0,320,240);
        c.save();c.translate(160,180);c.scale(2,2*pitch());c.translate(-actor.x,-actor.y);
        operator(actor,actor===p?weaponOrigin():undefined);
        c.restore();
        return sheet.toDataURL()
      }
      function check(ok,msg){if(!ok)throw Error(msg)}
      try{
        guard.a=p.a+2.2;
        const reference=render(guard);
        for(let i=0;i<4;i++){
          kit[0]=i;
          const variants=new Set();
          for(let m=0;m<3;m++)for(let s=0;s<3;s++)for(let g=0;g<3;g++){
            kit[2]=m;kit[3]=s;kit[4]=g;issueKit();
            const profile=weaponProfile(weapon);
            check(Math.abs(profile.start+profile.end*profile.unit-weaponReach())<1e-6,'muzzle alignment');
            c.clearRect(0,0,320,240);
            drawWeapon(weapon,160,120,280);
            variants.add(sheet.toDataURL());
            c.clearRect(0,0,320,240);
            operator(p,weaponOrigin())
          }
          check(variants.size===27,'missing attachment variant')
        }
        check(render(guard)===reference,'player kit changed guard');
        for(const loadout of guardKits){
          guard.loadout=loadout;
          for(const a of [0,1.4,2.45,PI,-1.4]){guard.a=p.a+a;render(guard)}
        }
        kit[1]=1;issueKit();switchTo(1);swap=0;
        for(const duck of [0,1]){
          p.duck=duck;ammo=0;reload=0;
          const closed=render(p);
          ammo=6;
          check(render(p)===closed,'rounds visible in closed Rook');
          reload=weapon.load*.32;
          check(render(p)!==closed,'missing reload pose')
        }
      }finally{c=original}
    }""")
    browser.close()
    print("108 primary variants, guard equipment, muzzle lengths and Rook poses passed.")
