"""Verify every eye ray and compare filtered spark tails and smoke at the viewport edge."""
from shutil import which

from playwright.sync_api import sync_playwright

from rendering import GAME, SETUP, open_build


SIGHT = """()=>{
 const full=ray,group=fanSolids;
 let masks=0,rays=0,before=0,after=0;
 fanSolids=(o,a,r,w,candidates,out)=>{
  before+=localSolids(o.x,o.y,950).length;
  after+=candidates.length;
  return group(o,a,r,w,candidates,out)
 };
 ray=(o,dx,dy,r,z,slope,hit,fan)=>{
  const d=full(o,dx,dy,r,z,slope,hit,fan);
  if(d!==full(o,dx,dy,r,z,slope,null,solid))
   throw Error('Sight changed at '+JSON.stringify([o,p.a,dx,dy,r,d]));
  rays++;
  return d
 };
 const check=(x,y,z,a)=>{
  p.a=a;
  sightMask({x,y,z});
  masks++
 };
 // Move the leaf across fan boundaries, with and without intact glass.
 for(const [i,d] of doors.entries()){
  const turn=d.turn,broken=d.shattered;
  for(const angle of [0,1.26]){
   orient(d,angle);d.shattered=!!angle;
   check(d.cx+65,d.cy+63,i%2?48:26,i*.53)
  }
  orient(d,turn);d.shattered=broken
 }
 for(const type of ['crate','desk']){
  const r=solid.find(r=>r.type===type&&!r.ruined);
  for(const z of [coverHeight(r)-1,coverHeight(r),coverHeight(r)+1]){
   check(r.x-12,r.y+r.h/2,z,Math.PI/2);
   check(r.x+r.w+15,r.y+r.h/2,z,0)
  }
 }
 if(!traffic.truck)truckAtGate();
 const t=traffic.truck;
 for(const dy of [0,138,701,1000]){
  for(const part of t.parts)part.y=t.lane.stop+dy+(part.cab?132:0);
  for(const z of [48,80,97])check(t.x-112,t.lane.stop+90,z,2)
 }
 if(rays!==masks*481||after>=before)throw Error('Sight work did not decrease');
 return {masks,rays,before,after}
}"""

FX = """()=>{
 const view=document.createElement('canvas');
 const w=view.width=160,h=view.height=100;
 c=view.getContext('2d',{willReadFrequently:true});
 let considered=0,drawn=0;
 for(let i=0;i<12;i++){
  p.a=i*tau/12;
  particles.length=0;
  for(const kind of ['spark','smoke','dust','wood','grit'])
   for(let x=-270;x<=270;x+=30)for(let y=-240;y<=240;y+=60)
    particles.push({x,y,kind,vx:x*6,vy:y*6,vz:64,h:38,size:2.5,age:.32,life:.5,color:'#ffbb88'});
  const paint=bounded=>{
   c.resetTransform();c.clearRect(0,0,w,h);
   c.translate(w/2,h/2);c.scale(1.12,.85);c.rotate(-p.a);
   const onScreen=screenBounds();
   drawFX((...args)=>{
    if(!bounded)return true;
    considered++;
    if(!onScreen(...args))return false;
    drawn++;return true
   });
   return c.getImageData(0,0,w,h).data
  };
  const full=paint(false),trim=paint(true);
  if(full.every(v=>!v)||full.some((v,j)=>v!==trim[j]))throw Error('Effects changed on turn '+i)
 }
 if(!drawn||drawn>=considered)throw Error('Missing effect bounds');
 c=ctx;
 return {considered,drawn}
}"""


if __name__ == '__main__':
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        page = open_build(browser, GAME)
        page.evaluate(SETUP, 'firefight')
        print(page.evaluate(SIGHT))
        print(page.evaluate(FX))
        browser.close()
