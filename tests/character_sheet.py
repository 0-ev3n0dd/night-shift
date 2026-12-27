"""Render the actual character painter in isolation at a fixed pose and scale."""
import argparse
import base64
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright
from replayability import GAME

SHEET = """({size, rows})=>{
 op=0;reset();mode('live');muted=true;time=12;solid=[];
 const g=enemies[0],w=civilians.find(a=>!a.hostage),host=civilians.find(a=>a.hostage)||w;
 const page=document.createElement('canvas'),real=c;
 const labels=['Ready','Focus','Crouch','Left peek','Right peek','Sprint','Reload','Sidearm'];
 const directions=['Rear','45°','Profile','135°','Front','225°','270°','315°'];
 const width=size*110,height=size*112;
 page.width=width*8;page.height=height*rows.length;
 c=page.getContext('2d');
 try{
  for(const [r,group] of rows.entries())for(let i=0;i<8;i++){
   const role=group==='Guard'?g:group==='Worker'?w:group==='Hostage'?host:p;
   const actor=Object.assign({},role,{x:1600,y:2300,a:0,peek:0,duck:0,phase:0,forward:0,right:0,gait:null,
    fall:0,action:null,loadX:0,loadY:0,wind:0,respiration:0,shield:0,hands:0,wrists:0,freight:null});
   kit=[0,0,0,1,0,1,0,0];issueKit();swap=reload=0;
   Object.assign(gun,{ready:0,steady:0,tuck:0,transfer:0,carryRoom:1});
   p.a=0;
   if(role===p){
    Object.assign(p,actor);
    if(i===1)gun.steady=1;
    if(i===2)p.duck=1;
    if(i===3||i===4)p.peek=i===3?-30:30;
    if(i===5){gun.ready=-1;p.forward=1.4;p.phase=1.2}
    if(i===6)reload=weapon.load*.67;
    if(i===7){switchTo(1);tickGear(2)}
   }else{
    actor.a=i*PI/4;
    if(actor.civilian){actor.hostage=group==='Hostage';actor.wrists=Number(actor.hostage)}
    else actor.loadout=guardKits[0]
   }
   c.save();c.translate(width*i,height*r);
   c.fillStyle=(r+i)%2?'#33444e':'#394a54';c.fillRect(0,0,width,height);
   c.fillStyle='#bed0d7';c.font='bold '+Math.max(11,size*4.4)+'px monospace';c.textAlign='center';
   c.fillText((role===p?labels:directions)[i],width*.5,height-6*size);
   c.translate(width/2-(role===p?p.peek*.55:0)*size,size*87);c.scale(size,size*pitch());c.translate(-actor.x,-actor.y);
   if(role===p)operator(p,weaponOrigin());else operator(actor);
   c.restore()
  }
  return page.toDataURL().split(',')[1]
 }finally{c=real}
}"""


def render(browser, game, output, size=2):
    page = browser.new_page()
    page.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.42')
    page.route('http://localhost/', lambda route: route.fulfill(path=game))
    page.goto('http://localhost/', timeout=90000)
    rows = ['Operator', 'Guard', 'Worker', 'Hostage']
    raw = page.evaluate(SHEET, dict(size=size, rows=rows))
    output.write_bytes(base64.b64decode(raw))
    page.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--game', type=Path, default=GAME)
    parser.add_argument('--size', type=float, default=2)
    args = parser.parse_args()
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        render(browser, args.game, args.output, args.size)
        browser.close()
