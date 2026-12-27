"""Vale shares a lead, never an intel reward or a live track. Verify the handoff boundary."""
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
      Object.assign(p,{x:1600,y:1770,a:0});
      Object.assign(hostage,{x:1600,y:1730,a:PI});
      const m=manifest;
      startRelease(hostage);cuffStep(1);
      check(!m.tip,'premature disclosure');cuffStep(.2);
      check(m.tip&&!m.fix&&!m.copy&&m.tip.destination===m.sheet.destination,'intel');
      check(m.tip.at!==m.sheet.path.at(-1)&&!m.tip.path,'contact leak');
      const lines=[],draw=label;
      label=(s,...args)=>{lines.push(String(s));draw(s,...args)};
      floorPlan();check(lines.some(s=>s.startsWith('VALE   /')),'lead missing');
      m.copy=m.sheet;lines.length=0;floorPlan();
      check(!lines.some(s=>s.startsWith('VALE   /')),'old lead');
      label=draw;
      layoutPlan.exit=2;extract();Object.assign(p,pos(exitZone));
      Object.assign(hostage,pos(p));
      const prompt=()=>interactionList().find(a=>a.id==='task').hold;
      check(prompt()==='LEAVE VALE BEHIND','early');
      time+=.2;check(prompt()==='EXTRACT WITH VALE','ready');
      hostage.y+=95;check(prompt()==='LEAVE VALE BEHIND','out of range');
      waitBehind(hostage,'LOST');Object.assign(hostage,pos(p));
      check(prompt()==='LEAVE VALE BEHIND','waiting');
      escortOrder(hostage,true);time+=.2;evacuateWorkers();
      check(hostage.safe,'lost at exit');
      return m.tip.destination
    }"""))
    browser.close()
