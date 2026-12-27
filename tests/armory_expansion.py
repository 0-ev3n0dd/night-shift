"""Step 118 sidearm, optics and hearing protection in the packed game."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = open_build(browser, GAME)
    errors = []
    page.on('pageerror', lambda e: errors.append(e.stack))
    page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      mode('operators');switchOperator(1);enterHub();useStation(1);
      kit[1]=2;kit[3]=3;kit[6]=earKit;
      check(orderCost().total===700,'order '+orderCost().total);
      drawGear();previewSlot=1;drawGear();
      closeArmory(true);
      check(balance()===500,'purchase')
    }""")
    page.reload()
    page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      op=0;reset();mode('live');muted=true;
      check(kit[1]===2&&kit[3]===3&&kit[6]===earKit&&balance()===500,'save');
      const grams=issueDistribution();
      check(grams.sidearm===680&&grams.helmet===310&&grams.belt===414&&
        loadDistribution().total===grams.total,'mass '+JSON.stringify(grams));
      check(weapon.zoom===1.34&&weapon.aim===10&&weaponProfile(weapon).lens.length===4,'prism');
      useGear();check(charges===1&&!primed&&!goggles,'passive');
      const at=pos(p),g=enemies[0];
      Object.assign(g,at);exposeEars(at,.8,250,50);
      check(Math.abs(p.earLoad-.28)<.001&&g.earLoad===.8,'hearing protection');
      enemies=[];civilians=[];switchTo(1);tickGear(2);
      check(weapon.name==='Finch'&&ammo===12&&reserve(weapon.feed)===24,'belt mags');
      check(weaponProfile(weapon).end<weaponProfile(arsenal[4]).end,'slide length');
      cool=gun.ready=0;shoot();check(shots.length===1&&ammo===11&&casings.length,'shot');
      check(grams.total-loadDistribution().total===12,'spent mass');
      loadGun();check(reload>0,'starts reload');
      for(let i=0;i<30;i++){
       reload=tickReload(p,reload,.04);
       operator(p,weaponOrigin());drawWeapon(weapon,120,120,100)
      }
      check(ammo===13&&reserve(weapon.feed)===22&&!reload,'chamber and retained mag');
      check(Number.isFinite(weaponGrams(weapon.index,weapon)),'finite mass')
    }""")
    assert not errors, errors
    browser.close()
