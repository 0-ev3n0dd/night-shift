"""Recovery and equipment loss on career profiles only."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      mode('operators');switchOperator(2);
      enterHub();mode('ready');openGear(true);
      kit[6]=4;kit[2]=1;selectPreset(1);closeArmory(true);
      op=1;reset();mode('live');time=40;
      p.injuries={leg:48,arm:12,torso:25};p.hp=0;
      mode('lost');uiDraw(80);
      check(stats.invoice.lost==='Night vision'&&kit[6]===0&&kit[2]===1,'single lost item');
      check(stockCost(6,4)===650&&!stockCost(2,1)&&presets.every(s=>!s||!s[6]),'issued fallback');
      finish(false);check(kit[2]===1,'double loss');
      enterHub();check(p.hp===100&&!p.injuries,'safe hub')
    }""")
    page.reload()
    page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      check(activeOperator===2&&stockCost(6,4)===650&&!stockCost(2,1),'stored loss');
      op=0;reset();mode('live');hud();
      check(p.hp===82&&!p.bleed&&mobility(p)<.9&&p.injuries.leg===18,'stable leg wound');
      mode('won');reset();mode('live');
      check(p.hp===92&&p.injuries.leg===8,'recovery');
      restoreHealth(p,40);mode('lost');reset();mode('live');
      check(p.hp===100&&!p.injuries&&kit[2]===1,'treatment and failed extraction');
      p.injuries={leg:0,arm:70,torso:8};p.hp=22;mode('won');
      reset();mode('live');check(severity(p,'arm')===.45,'arm carryover');
      mode('operators');switchOperator(0);reset();mode('live');
      p.injuries={arm:0,leg:60,torso:0};p.hp=0;mode('lost');
      reset();check(!p.injuries&&p.hp===100,'unrestricted profile')
    }""")
    browser.close()
