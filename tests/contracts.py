"""Career earnings, supplies, penalties, retries, records and operator isolation."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = open_build(browser, GAME)
    page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      mode('operators');switchOperator(1);op=0;difficulty=1;reset();mode('live');
      stats.fired=19;armor-=10;charges--;time=60;
      job.done=job.fieldDone=true;detected=false;
      const initial=balance();mode('won');
      const bill=stats.invoice;
      check(bill.pay===420&&bill.extra===220&&bill.costs===32,'first statement '+JSON.stringify(bill));
      check(balance()===initial+608,'net pay');
      finish(true);check(balance()===initial+608,'duplicate');
      mode('ready');openGear(true);kit[0]=3;closeArmory(true);
      check(balance()===858,'purchase');
      reset();mode('live');time=33;stats.fired=12;mode('lost');
      check(stats.invoice.net===-4&&balance()===854,'expenses after failure');
      reset();mode('live');time=70;
      civilians[0].harm={operator:'killed'};job.done=true;mode('won');
      check(!stats.invoice.extra&&stats.invoice.fines===125&&balance()===1149,'conduct');
      reset();mode('live');stats.fired=9000;mode('lost');
      check(balance()===0,'debt floor');
      reset();mode('live');detected=true;time=59;mode('won');
      check(balance()===420,'recovery');
      const before=balance();enterHub();startRange();
      check(balance()===before&&!stats.invoice,'range bill')
    }""")
    page.reload()
    assert page.evaluate("balance()===420&&purchases.spent===950&&career.wins===3&&career.runs===5")
    page.evaluate("mode('operators');switchOperator(0);op=0;reset();mode('live');mode('won')")
    assert page.evaluate("!stats.invoice&&!career.income")
    browser.close()
