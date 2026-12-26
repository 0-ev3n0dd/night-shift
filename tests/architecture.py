"""Compare projected faces and roofs with unfiltered painting at viewport edges."""
import argparse
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

from rendering import GAME, SETUP, open_build

CHECK = """()=>{
 lamp=false;
 const samples=[];
 for(const type of ['wall','crate','rack','cargo','desk','plant','locker']){
  const row=blocks.find(r=>r.type===type&&!r.panel&&r.x>100&&r.y>100);
  if(!row)throw Error('No '+type+' in facility');
  samples.push(row)
 }
 samples.push(blocks.find(r=>r.panel),blocks.find(r=>r.type==='wall'&&r.y+r.h===1977),doors[0]);
 // Offscreen doors and trucks still cast light or leave marks at the edge.
 for(const turn of [-1.04,.62,1.52]){
  const door={...doors[0],shattered:turn<0,access:'lock',wedge:{side:-1}};
  orient(door,turn);samples.push(door)
 }
 if(!traffic.truck)truckAtGate();
 const truck=traffic.truck;
 truck.brake=truck.priority=true;
 truck.y=truck.lane.stop;
 for(const part of truck.parts){
  part.y=truck.y+(part.cab?132:0);
  samples.push(part)
 }
 const view=document.createElement('canvas'),w=view.width=128,h=view.height=96;
 c=view.getContext('2d',{willReadFrequently:true});
 const original=box;
 let calls=0,full=0,trimmed=0,checked=0;
 box=(...args)=>{calls++;original(...args)};
 for(const r of samples){
  const cx=r.cx??r.x+r.w/2,cy=r.cy??r.y+r.h/2;
  for(let turn=0;turn<12;turn++){
   p.a=turn*tau/12;
   const scale=turn%2?1.6:.83;
   const lift=coverHeight(r)*Math.SQRT2*pitch()*scale;
   for(const [x,y] of [[-42,70],[w+42,70],[65,-18],[65,h+17],[65,h+lift-7],
                        [65,h+lift+35],[-120,70],[w+120,70],[44,56]]){
    const paint=bounded=>{
     c.resetTransform();c.clearRect(0,0,w,h);
     c.translate(x+.25,y+.75);c.scale(scale,scale*pitch());c.rotate(-p.a);
     c.translate(-cx,-cy);
     calls=0;
     const part={...r,depth:350,opacity:.84,drawTime:weather};
     structure(part,null,bounded?screenBounds():null);
     if(bounded)trimmed+=calls;else full+=calls;
     return c.getImageData(0,0,w,h).data
    };
    const a=paint(false),b=paint(true);
    for(let i=0;i<a.length;i++)if(a[i]!==b[i])
     throw Error([r.type,turn,x,y,'pixel',i>>2]);
    checked++
   }
  }
 }
 box=original;c=ctx;
 if(!trimmed||trimmed>=full)throw Error('No drawing work saved');
 return {checked,full,trimmed}
}"""

# Clip projected quadrilaterals directly as an independent oracle for the
# two screen and two world axes used by the production roof filter.
ROOFS = """()=>{
 const view=document.createElement('canvas');
 c=view.getContext('2d');
 let checked=0,old=0,kept=0,visible=0;
 for(const [w,h] of [[640,720],[1280,720],[1536,640]]){
  view.width=w;view.height=h;
  const edges=[q=>q.x,q=>w-q.x,q=>q.y,q=>h-q.y];
  for(let turn=0;turn<72;turn++)for(const scale of [.83,1.6]){
   c.setTransform(scale,0,0,.72*scale,w*.51,h*.71);
   c.rotate(-turn*tau/72);
   c.translate(-6320,-3480);
   const test=screenBounds(),{a,b,c:u,d,e,f}=c.getTransform();
   const project=(x,y)=>({x:a*x+u*y+e,y:b*x+d*y+f});
   for(let i=0;i<800;i++){
    const x=6320+(i*54.728%2700)-1350,y=3480+(i*134.325%2700)-1350;
    const rx=i%3?12:75,ry=i%4?52:124;
    checked++;
    if(test(x,y,rx+12,ry+12))old++;
    const hit=test.roof(x,y,rx,ry);
    if(hit)kept++;
    let q=[project(x-rx,y-ry),project(x+rx,y-ry),project(x+rx,y+ry),project(x-rx,y+ry)];
    for(const dist of edges){
     const out=[];
     for(let j=0;j<q.length;j++){
      const p=q[j],r=q[(j+1)%q.length],s=dist(p),t=dist(r);
      if(s>=0)out.push(p);
      if(s*t<0)out.push({x:p.x+(r.x-p.x)*s/(s-t),y:p.y+(r.y-p.y)*s/(s-t)})
     }
     q=out;
     if(!q.length)break
    }
    if(q.length){
     visible++;
     if(!hit)throw Error('Visible roof rejected '+[w,h,turn,scale,i])
    }
   }
  }
 }
 c=ctx;
 if(!visible||kept>=old)throw Error('Missing roof coverage or savings');
 return {checked,old,kept,visible}
}"""


# Count drawing submissions separately from timings. Unchanged random
# state keeps the camera shake, actors and shots aligned between builds.
COUNT = """()=>{
 const paint=structure,fill=box,image=c.drawImage,gradient=c.createLinearGradient;
 let gradients=0;
 c.createLinearGradient=function(...args){
  if(painting)gradients++;
  return gradient.call(this,...args)
 };
 let painting=false,boxes=0,tops=0,wear=0;
 structure=(...args)=>{
  painting=true;
  try{paint(...args)}finally{painting=false}
 };
 box=(...args)=>{if(painting)boxes++;fill(...args)};
 c.drawImage=function(src,...args){
  if(painting){
   if(src===map)tops++;
   if(src===grit)wear++
  }
  image.call(this,src,...args)
 };
 for(let i=0;i<36;i++){
  if(i===8)focus=true;
  if(i===24)focus=false;
  renderStep(i)
 }
 return {boxes,tops,wear,gradients,state:sceneState()}
}"""


def counts(browser, path):
    page = open_build(browser, path)
    page.evaluate(SETUP, 'firefight')
    result = page.evaluate(COUNT)
    page.close()
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path)
    parser.add_argument('--allocations', action='store_true',
                        help='Require fewer gradients with identical drawing counts')
    args = parser.parse_args()
    if args.allocations and not args.compare:
        parser.error('--allocations requires --compare')
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        page = open_build(browser, GAME)
        page.evaluate(SETUP, 'yard')
        print(page.evaluate(CHECK))
        print(page.evaluate(ROOFS))
        page.close()
        if args.compare:
            old, new = (counts(browser, path) for path in (args.compare, GAME))
            assert old.pop('state') == new.pop('state')
            print('Structure drawing calls', old, new)
            assert all(new[k] <= old[k] for k in old)
            if args.allocations:
                assert new.pop('gradients') < old.pop('gradients')
                assert new == old
            else:
                assert new['boxes'] < old['boxes']
        browser.close()
