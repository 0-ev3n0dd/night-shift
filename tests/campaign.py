"""Follow a career shift across reloads, detours, retries and a second cycle."""
from shutil import which
from playwright.sync_api import sync_playwright
from rendering import GAME, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = open_build(browser, GAME)
    page.evaluate("""()=>{
      mode('operators');switchOperator(1);op=0;reset();mode('live');
      detected=false;job.done=true;hostage.safe=true;time=95;mode('won');
      finish(true);
      if(career.next!==1||career.log.join()!=='1+')throw Error('first win')
    }""")
    page.reload()
    page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      function run(i,first=1.8,marked=false){
       op=i;reset();mode('live');
       const g=enemies.find(e=>e.round);
       check(Math.abs(g.round.depart-first)<.001&&g.until===g.round.depart,'departure '+i);
       check(Math.abs(g.roll.due-first-1)<.001,'check in');
       check(enemies.filter(e=>e.postKnown).length===Number(marked),'post');
       check(p.badges.has('Security')===marked,'card');
       detected=true;time=93
      }
      brief(2);check(briefCampaign().includes('SIDE CONTRACT'),'detour');
      run(2);mode('won');check(career.next===1,'detour advancement');
      brief(1);check(briefCampaign().includes('SECURITY CARD'),'brief');
      run(1,3.8,true);mode('lost');check(career.next===1,'retry advancement');
      run(1,3.8,true);mode('won');
      run(2,.8);mode('won');
      run(3,.8);mode('won');
      check(stats.invoice.completed&&career.cycles===1&&!career.next&&!career.report,'shift');
      run(0);mode('lost');
      check(career.log.join()==='3+,2-,2+,3+,4+,1-','log');
      mode('operators');switchOperator(2);check(!career.log.length&&!career.cycles,'isolation');
      mode('operators');switchOperator(1);
      check(!serviceRecord({next:-1,cycles:-2,report:{early:true}}).report,'invalid state')
    }""")
    page.reload()
    assert page.evaluate("career.cycles===1&&!career.next&&career.log.length===6")
    browser.close()
