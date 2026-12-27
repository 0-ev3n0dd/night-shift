"""Check the deployment picker and live map against their rendered positions."""
from shutil import which

from playwright.sync_api import sync_playwright

from map_navigation import GAME, HOOK, SETUP, open_build

DEPLOY = """()=>{
 resize();
 bindings=defaultBindings();bindings.ShiftLeft='KeyJ';bindings.KeyF='KeyK';
 const check=(ok,msg)=>{if(!ok)throw Error(W+' '+op+' '+msg)};
 const key=code=>onkeydown({code,preventDefault(){}});
 for(let mission=0;mission<4;mission++){
  brief(mission);mode('ready');openGear(false);
  const {x,y,z,px,pw,by,bh,compact,top,scale,row}=deploymentLayout();
  check(px+pw<=W&&by+bh<=H,'button outside view');
  check(compact?y+MH*z<by-25:x+MW*z<px-10,'map touches panel');
  const text=readMap(deployment);
  check(text.some(t=>t.s.includes('SCROLL TO ZOOM')),'zoom hint');
  if(!compact){
   check(text.some(t=>t.s.includes('J + K  BREACH')),'binding');
   check(!text.some(t=>t.s.includes('Hold F to breach')),'old shortcut');
   for(let i=0;i<9;i++)check(hitEntry(px+pw/2,top+66*scale+(i+.5)*row)===i,'row '+i)
  }
  const marker=(i,labels=text)=>labels.find(t=>t.s===String(i+1));
  for(let i=0;i<9;i++){
   const m=marker(i);
   check(m&&hitEntry(m.x,m.y)===i,'marker '+i);
   key('Digit'+(i+1));check(entryIndex===i,'number '+i);
   if(mission===0){
    layoutPlan.exit=i;
    const exit=readMap(deployment).find(t=>t.s==='X');
    check(exit&&dist(exit,m)>12,'extraction covers '+i)
   }
  }
  for(let i=0;i<4;i++)canvas.onwheel({clientX:x+5,clientY:y+5,deltaY:-120,preventDefault(){}});
  check(atlas?.scale===5,'zoom');
  for(const i of [8,0,5,1]){
   key('Digit'+(i+1));
   const m=marker(i,readMap(deployment));
   check(atlas.scale===5&&hitEntry(m.x,m.y)===i,'zoomed selection '+i)
  }
 }
}"""

LIVE = """()=>{
 resize();bindings=defaultBindings();bindings.Tab='KeyJ';keys.Tab=true;
 const check=(ok,msg)=>{if(!ok)throw Error(W+' '+msg)};
 manifest.copy={path:[],status:'PLANNED',earliest:120,destination:'EXPORT TERMINAL'};
 lockdown={active:true};tagAlarm={remaining:19};
 const text=readMap();
 check(text.some(t=>t.s==='J  /  RELEASE'),'map binding');
 for(const y of [20,43,64,H-48,H-24]){
  const row=text.filter(t=>Math.abs(t.y-y)<1.1).map(t=>{
   const l=t.x-(t.align==='right'?t.w:t.align==='left'?0:t.w/2);
   return [l,l+t.w,t.s]
  }).sort((a,b)=>a[0]-b[0]);
  check(row.length>0,'empty row '+y);
  for(let i=0;i<row.length;i++){
   const [left,right]=row[i];
   check(left>=0&&right<=W&&(!i||left>row[i-1][1]),'overlap '+JSON.stringify(row))
  }
 }
 canvas.onwheel({clientX:W/2,clientY:H/2,deltaY:-120,preventDefault(){}});
 check(atlas&&readMap().some(t=>t.s.includes('MOVE TO PAN')),'pan hint');
 const u=atlas.u;
 onmousemove({movementX:18,movementY:-8});
 check(atlas.u>u,'mouse motion');
 onkeyup({code:'KeyJ'});check(!atlas&&!keys.Tab,'release')
}"""


def main():
    with sync_playwright() as run:
        browser = run.chromium.launch(executable_path=which("chromium"))
        page = open_build(browser, GAME)
        page.evaluate(HOOK)
        for w, h in [(640, 480), (768, 390), (860, 510), (1280, 720), (1920, 1080)]:
            page.set_viewport_size(dict(width=w, height=h))
            page.evaluate(SETUP, "yard")
            page.evaluate(LIVE)
            page.evaluate(DEPLOY)
            print(w, h, "passed")
        browser.close()
        print("Entry, exit, zoom, pan, rebind and status checks passed.")


if __name__ == "__main__":
    main()
