"""Exercise the actual packed map at fit, at room scale and with stale intel."""
from shutil import which

from playwright.sync_api import sync_playwright

from rendering import GAME, SETUP, open_build

HOOK = """()=>{
 const draw=label;
 window.readMap=(render=floorPlan)=>{
  const text=[];
  label=(s,x,y,size,color,align,font)=>{
   draw(s,x,y,size,color,align,font);
   const m=c.getTransform(), at=m.transformPoint({x,y}), scale=hypot(m.a,m.b);
   text.push({s,x:at.x,y:at.y,size:size*scale,w:c.measureText(s).width*scale,color,align})
  };
  try{render()}finally{label=draw}
  return text
 };
 keys.Tab=true
}"""

OVERVIEW = """()=>{
 resize();atlas=null;
 const text=readMap(), buildings=text.filter(t=>facilityNames.includes(t.s));
 if(footprints.length!==facilityNames.length||new Set(facilityNames).size!==20)throw Error('building index');
 if(buildings.some(t=>t.size<9.99)||text.some(t=>t.s==='ADMIN'||t.s==='V1'))throw Error('detail level');
 for(const marker of [...missionMarkers(),job]){
  const name=facilityNames[facilityAt(marker.x,marker.y)];
  if(!buildings.some(t=>t.s===name&&t.color===(marker===job?jobInk:'#ff9966')))throw Error(name)
 }
 const absent=facilityNames.filter(s=>!buildings.some(t=>s===t.s));
 if(absent.length)throw Error(W+' missing '+absent);
 const exit=layoutPlan.exit;
 try{
  for(let i=0;i<entries.length;i++){
   layoutPlan.exit=i;
   const marks=readMap();
   if(!marks.some(t=>t.s==='X'))throw Error('exit');
   const {z}=mapBox(null);
   if((dist(entries[i],entryPoint(i))-78)*z<17&&marks.some(t=>t.s===String(i+1)))throw Error('exit overlap')
  }
 }finally{layoutPlan.exit=exit}
 return buildings.length
}"""

ROOMS = """()=>{
 const missing=[];
 for(const [i,[x,y,X,Y,name]] of rooms.entries()){
  const center=q=>max(0,min(1,(q*5-.5)/4));
  atlas={u:center((x+X)/(2*MW)),v:center((y+Y)/(2*MH)),scale:5};
  const text=readMap();
  const bank=banks.some(([house])=>i===house);
  if(!text.some(t=>t.s===name)||!text.some(t=>bank?t.s.startsWith('ϟ '):t.s===circuits[i].panel.code))
   missing.push(name)
 }
 if(missing.length)throw Error('missing room or breaker '+missing);
 return rooms.length
}"""

INTEL = """()=>{
 atlas=null;manifest.moved=true;manifest.fix=null;
 const snapshot=()=>{floorPlan();return canvas.toDataURL()};
 const first=snapshot();
 Object.assign(manifest.site,pos(job));
 if(snapshot()!==first)throw Error('unknown position leaked');
 manifest.fix={...manifest.site,moving:true};
 const second=snapshot();
 if(second===first)throw Error('missing fix');
 Object.assign(manifest.site,pos(p));
 if(snapshot()!==second)throw Error('tracking through stale fix')
}"""


def main():
    with sync_playwright() as run:
        browser = run.chromium.launch(executable_path=which("chromium"))
        page = open_build(browser, GAME)
        page.evaluate(SETUP, "yard")
        page.evaluate(HOOK)
        for w, h in [(860, 510), (1280, 720), (1920, 1080), (2560, 1440)]:
            page.set_viewport_size(dict(width=w, height=h))
            print(w, page.evaluate(OVERVIEW), "facilities,", page.evaluate(ROOMS), "rooms")
        page.set_viewport_size(dict(width=1280, height=720))
        page.evaluate("resize()")
        page.evaluate(INTEL)
        browser.close()
        print("Map navigation and stale contact checks passed.")


if __name__ == "__main__":
    main()
