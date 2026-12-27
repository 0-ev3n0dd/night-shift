"""Exercise result buttons, retry isolation, exact route history and chapter consequences."""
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
      op=1;muted=true;reset();mode('live');
      lockView=beginAudio=()=>{};
      const press=i=>{uiDraw(0);buttons[i].fn(1)};
      function work(t,dt){
        Object.assign(p,pos(t));keys.KeyF=true;time+=dt;
        const passed=tickOps(dt);keys.KeyF=false;capture(true);return passed
      }
      for(const i of [0,1,2]){
        mode('operators');switchOperator(i);
        for(const contract of [false,true]){
          const offer=contract?generateDispatch((4-i)%3):null;
          brief(1,offer);entryIndex=2;
          const plan=layoutPlan,other=pending[1];
          plannedFirst.set(plan,1);
          reset();mode('live');capture(true);
          const runs=career.runs;
          work(targets[1],2.61);work(targets[0],1.4);
          time+=89;tickOps(89);
          check(state==='lost'&&targets[0].expired,'timeout');
          openRouteReview();
          check(routeReview.events.some(e=>e.title==='A timed out'),'deadline event');
          press(0);
          check(state==='live'&&layoutPlan===plan&&plannedFirst.get(plan)===1,'retry');
          check(!stats.pair.events.length&&!fuse&&!targets.some(t=>t.synced||t.expired),'old state');
          check(career.runs===runs+1&&entryIndex===2&&!time,'duplicate settlement');
          mode('paused');press(1);check(state==='brief'&&layoutPlan===plan,'pause');
          press(0);entryIndex=6;reset();mode('live');
          check(entryIndex===6&&layoutPlan===plan,'replan');
          mode('lost');press(2);back();
          check(state==='missions','table');
          if(contract)check(pending[1]===other,'contract polluted orders');
          else{brief(1);check(layoutPlan!==plan,'stale plan')}
        }
      }
      for(const first of [0,1]){
        mode('operators');switchOperator(1);career.next=1;career.report={witness:true};
        brief(1);reset();mode('live');capture(true);
        const a=targets[first],b=targets[1-first];
        work(a,1.4);work(a,1.21);
        time+=50;tickOps(50);work(b,2.61);
        check(work(exitZone,1.3),'extraction');mode('won');
        const runs=career.runs;
        check(stats.pair.safe.join('')===a.id+b.id&&Math.abs(stats.pair.margin-37.39)<.001,'order');
        check(career.report.cipher===!!first&&career.next===2,'chapter');
        press(1);replayKey('Tab');
        const events=routeReview.events,clears=events.filter(e=>e.title.endsWith('disarmed'));
        check(clears.length===2&&clears[0].t===a.safeAt&&clears[1].t===b.safeAt,'timestamps');
        check(events.at(-1).title==='Extracted','missing result');
        replayKey('Escape');check(career.runs===runs,'duplicate');
        press(0);
        check(op===2&&job.story.cipher===!!first&&(first||job.id==='key'),'Open Channel')
      }
      return 'six retry paths and both chapter outcomes'
    }"""))
    browser.close()
