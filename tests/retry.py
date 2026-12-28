"""Exercise actual retry, replan and fresh table choices across campaign and contracts."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    print(page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      let stream=117;
      Math.random=()=>((stream=Math.imul(1664525,stream)+1013904223>>>0)/4294967296);
      op=0;muted=true;reset();mode('live');
      lockView=beginAudio=()=>{};
      const snapshot=()=>JSON.stringify([manifest.bill,manifest.stops,manifest.next,squall,
        stats.branch.inquiry.kind,stats.branch.inquiry.stub,stats.branch.inquiry.falseBay,layoutPlan.zones,job.id,job.field,layoutPlan.holding,layoutPlan.exit]);
      for(const i of [0,1,2]){
        mode('operators');switchOperator(i);
        for(const contract of [false,true]){
          const offer=contract?generateDispatch((3-i)%3):null;
          brief(0,offer);entryIndex=2;reset();mode('live');
          const plan=layoutPlan,before=snapshot(),roll=career.runs,other=pending[0];
          manifest.next=450;manifest.stops[0].x=1;squall.start=-200;
          time=35;p.hp=0;mode('lost');uiDraw(0);
          buttons[0].fn(1);
          check(state==='live'&&entryIndex===2&&p.hp>0&&time===0,'retry');
          check(layoutPlan===plan&&snapshot()===before&&!tagAlarm&&!p.shipment,'scenario drift');
          check(career.runs===roll+1&&!stats.recorded&&!stats.receipt.events.length,'settled twice');
          time=13;mode('lost');uiDraw(0);buttons[2].fn(1);
          check(state==='brief'&&layoutPlan===plan,'replan');
          uiDraw(0);buttons[0].fn(1);entryIndex=5;
          check(state==='ready','entry selection');reset();mode('live');
          check(entryIndex===5&&snapshot()===before,'changed entry');
          mode('paused');uiDraw(0);buttons[1].fn(1);
          check(state==='brief'&&layoutPlan===plan,'pause');
          back();check(state==='missions','table');
          if(contract){
            check(pending[0]===other,'contract polluted campaign');
            brief(0,offer);reset();check(snapshot()===before,'contract drift')
          }else{
            brief(0);check(layoutPlan!==plan&&siteNames(layoutPlan)!==siteNames(plan),'fresh draw')
          }
        }
      }
      return 'six plans'
    }"""))
    browser.close()
