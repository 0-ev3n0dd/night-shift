"""Step 121. Check timing, equipment affordability, enrollment and payout boundaries."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    print(page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      let seed121=121;
      Math.random=()=>((seed121=Math.imul(1664525,seed121)+1013904223>>>0)/4294967296);
      const spans=[];
      for(const i of [0,1,2,3]){
        const samples=[];
        for(let n=0;n<50;n++){
          pending[i]=null;brief(i);
          const par=parTime();
          check(par>0&&par%15===0,'invalid par');
          if(i===0)check(parTime(layoutPlan,true)===par+60,'rescue allowance');
          if(i===1||i===2)check(par>=150&&par<=300,'intermediate par');
          if(i===3)check(par===1200,'clearance');
          for(entryIndex=0;entryIndex<9;entryIndex++)check(parTime()===par,'entry exploit');
          entryIndex=2;samples.push(par)
        }
        spans.push([Math.min(...samples),Math.max(...samples)]);
        if(i!==3)check(new Set(samples).size>1,'flat time');
        const preview=parTime();reset();mode('live');check(parTime()===preview,'rerolled');
        time=preview;check(!rankCriteria().pace,'inclusive');
        time-=.01;check(rankCriteria().pace,'exclusive')
      }
      for(const [i,rate] of [300,420,560].entries()){
        difficulty=i;
        for(op=0;op<4;op++)check(contractFee()===[rate,rate+50,rate+50,rate*2][op],'fee')
      }
      mode('operators');switchOperator(1);
      check(balance()===1200&&orderCost().total===0,'issue');
      for(const [row,prices] of costs.entries())for(const [item,price] of prices.entries()){
        const test=initialKit.slice();test[row]=item;
        check(price<=balance()&&orderCost([test,test]).total===price,'affordability')
      }
      const bills=[];
      for(difficulty=0;difficulty<3;difficulty++){
        for(op=0;op<4;op++){
          const before=balance();
          reset();mode('live');time=90;stats.fired=30;detected=true;
          job.done=job.fieldDone=false;
          mode('won');
          const due=contractFee()-10;
          check(stats.invoice.net===due&&balance()===before+due,'net '+[difficulty,op]);
          bills.push(due)
        }
      }
      check(career.cycles===3&&career.wins===12,'campaign');
      return {spans,bills}
    }"""))
    browser.close()
