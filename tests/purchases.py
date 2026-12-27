"""Armory checkout, independent budgets, cancelled and unaffordable orders."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      const shop=()=>{mode('ready');openGear(true)};
      shop();kit[0]=3;kit[2]=1;kit[6]=4;check(!orderCost().total,'classic charge');
      closeArmory(false);
      mode('operators');switchOperator(1);enterHub();shop();
      check(balance()===1200&&!orderCost().total,'initial issue');
      kit[0]=3;kit[6]=4;
      check(orderCost().total===1600&&stockLabel().includes('SHORT'),'over budget');
      closeArmory(true);
      check(armory&&balance()===1200&&!purchases.owned.size&&!localStorage.getItem(operatorKey(presetKey)),'rejected order');
      closeArmory(false);
      check(kit[0]===0&&balance()===1200&&!purchases.owned.size,'cancel');
      shop();kit[0]=1;selectPreset(1);kit[6]=4;drawGear();
      check(orderCost().total===1130&&button.textContent.includes('1130'),'shared unlock');
      selectPreset(0);closeArmory(true);
      check(balance()===70&&stockCost(0,1)===0&&stockCost(6,4)===0&&stockCost(0,3)===950,'issued');
      shop();selectPreset(1);closeArmory(true);check(balance()===70,'double charge')
    }""")
    page.reload()
    assert page.evaluate("balance()===70&&activeOperator===1&&kit[0]===1&&kit[6]===4&&stockCost(0,1)===0")
    page.evaluate("mode('operators');switchOperator(2)")
    assert page.evaluate("balance()===1200&&kit[0]===0&&stockCost(0,1)===480")
    page.evaluate("mode('operators');switchOperator(1)")
    assert page.evaluate("balance()===70&&kit[6]===4&&stockCost(6,4)===0")
    browser.close()
