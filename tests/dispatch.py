"""Procedural contracts, deterministic briefing, stable retries, settlement and profile isolation."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    errors = []
    page.on('pageerror', lambda err: errors.append(err.stack))
    page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      window.summary=d=>JSON.stringify([d.id,d.name,d.index,d.term[0],d.plan.zones,d.plan.holding,
        d.plan.exit,d.plan.cams,d.plan.orders,[...d.plan.access].map(([door,t])=>[doors.indexOf(door),t])]);
      const variants=new Set(),terms=new Set(),types=new Set();
      const random=Math.random;
      Math.random=()=>{throw Error('global draw')};
      for(let i=0;i<60;i++){
       const d=generateDispatch(i,1);
       check(summary(d)===summary(generateDispatch(i,1)),'changed plan');
       const {access,orders,zones}=d.plan;
       check(access.size===7&&linkedInterior(access),'access');
       check(!zones.includes(orders.zone)&&orders.field!=='arrest','overlap or unavailable tool');
       variants.add(JSON.stringify([d.name,zones,orders.id]));terms.add(d.term[0]);types.add(d.index)
      }
      Math.random=random;
      check(variants.size>50&&terms.size===5&&types.size===3,'variation');
      mode('operators');switchOperator(1);mode('missions');
      const plan=previewFor(1),initial=summary(nextDispatch());
      selection=4;uiDraw(100);buttons[4].fn();
      check(state==='brief'&&dispatch&&summary(dispatch)===initial&&!job.story,'offer');
      mode('ready');back();check(dispatch&&job.zone===dispatch.plan.orders.zone,'back');
      reset();mode('live');check(layoutPlan===dispatch.plan&&pending[1]===plan,'campaign layout');
      mode('lost');check(!career.contracts&&!career.next,'retry');
      reset();mode('live');check(summary(dispatch)===initial,'offer changed');
      job.fieldDone=job.done=true;stats.fired=0;detected=false;time=40;
      const premium=dispatch.term[1];
      mode('won');uiDraw(300);
      check(stats.premium===premium&&stats.invoice.extra===220+premium,'payout');
      const cash=balance();finish(true);
      check(balance()===cash&&career.contracts===1&&career.premiums===1&&!career.next&&!career.report,'settled once');
      check(!Object.keys(records).length&&pending[1]===plan,'campaign untouched');
      check(summary(nextDispatch())!==initial,'next contract');
    }""")
    saved = page.evaluate('summary(nextDispatch())')
    page.reload()
    assert page.evaluate('career.contracts===1&&career.premiums===1&&activeOperator===1')
    page.evaluate("""expected=>{
      if(JSON.stringify([nextDispatch().id,nextDispatch().name])!==JSON.stringify(JSON.parse(expected).slice(0,2)))
        throw Error('persisted offer');
      acceptDispatch();reset();mode('live');time=550;stats.fired=17;detected=true;p.hp=60;
      mode('won');uiDraw(400);
      if(stats.premium||career.contracts!==2||career.premiums!==1)throw Error('missed conditions');
      enterHub();if(dispatch)throw Error('leaked contract');
      mode('operators');switchOperator(0);acceptDispatch();reset();mode('live');mode('won');uiDraw(500);
      if(stats.invoice||career.contracts!==1||Object.keys(records).length)throw Error('unrestricted')
    }""", saved)
    assert not errors, errors
    browser.close()
