"""Clock, terminal race, non-audio feedback and spatial source attribution."""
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
      const context=new OfflineAudioContext(1,24000,24000);
      ac=context;
      for(const name of ['unitTick','unitSeal'])for(let i=0;i<4;i++){
        const buf=caseSample(name,i),data=buf.getChannelData(0);
        check(buf===caseSample(name,i)&&data.every(x=>Number.isFinite(x)&&Math.abs(x)<1)
          &&data.some(x=>Math.abs(x)>.17),'invalid '+name)
      }
      ac=null;
      const events=[];play=(name,level,source)=>events.push([name,source]);
      function startPair(pre){
        reset();mode('live');
        Object.assign(job,{id:'timer',kind:'link'});
        if(pre)completeJob();
        plannedFirst.set(layoutPlan,0);
        check(objective().includes(rooms[layoutPlan.zones[0]][4]),'missing plan');
        Object.assign(p,pos(targets[1]));keys.KeyF=true;tickOps(2.6);keys.KeyF=false;
        check(events.some(([n,t])=>n==='unitSeal'&&t===targets[1]),'seal');
        check(objective().includes(rooms[layoutPlan.zones[0]][4])&&fuse===(pre?120:90),'clock');
        Object.assign(p,pos(job));job.started=true;job.progress=5.9
      }
      startPair(true);tickOps(3);check(fuse===117,'duplicate add');
      startPair(false);job.started=false;tickOps(75.01);
      check(objective().includes('HURRY')&&events.some(([n,t])=>n==='unitTick'&&t===targets[0]),'15s');
      tickOps(10);check(objective().includes('CRITICAL')&&events.some(([n,t])=>n==='unitTick'&&t===p),'5s');
      startPair(false);tickOps(.1);
      check(job.done&&Math.abs(fuse-119.9)<1e-7&&objective().includes('02:00'),'live add');
      startPair(false);fuse=.1;tickOps(.1);
      check(!job.done&&!fuse&&state==='lost'&&objective().includes('00:00'),'late override');
      return 'eight effect buffers, both clock warnings, early, live and expired terminal'
    }"""))
    browser.close()
