"""Exercise full-resolution culling against exhaustive geometry and count work."""
from shutil import which

from playwright.sync_api import sync_playwright

from firefight import GAME
from rendering import SETUP, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    page.evaluate(SETUP, 'firefight')
    result = page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      // The cached block selection must be a stable superset, including
      // positions just inside a tile, rotated corners and ultrawide views.
      for(const [x,y] of [[64,90],[511.9,1024],[512,1023.9],[1830,2560],
          [2047.99,2559.99],[5320,3940],[8960,4950],[11920,6710]]){
        Object.assign(p,{x,y});
        for(const side of [460,780,1230,1790]){
          const nearby=nearbyBlocks(side);
          for(let turn=0;turn<16;turn++){
            const angle=turn*tau/16,u=sin(angle),v=cos(angle);
            const seen=r=>{
              const dx=r.x+r.w/2-x,dy=r.y+r.h/2-y;
              const depth=dy*v-dx*u;
              return depth>-950&&depth<680&&Math.abs(dx*v+dy*u)<side
            };
            const all=blocks.filter(seen),local=nearby.filter(seen);
            check(all.length===local.length&&local.every((r,i)=>r===all[i]),'block order')
          }
        }
      }
      // Cross zone boundaries with swinging doors at both sides of a fan.
      let checked=0;
      for(const [i,g] of portals.entries()){
        const d=g.d,initial=d.turn;
        const eye={x:g.x+45,y:g.y+58,z:i%2?48:65};
        for(const turn of [0,1.24]){
          orient(d,turn);
          const a=i*.77,width=i%2?.415:PI/4;
          const fan=fanSolids(eye,a,610,width,localSolids(eye.x,eye.y,610),[]);
          for(let k=-4;k<=4;k++){
            const b=a+width*k/4,dx=sin(b),dy=-cos(b);
            const expected=ray(eye,dx,dy,610,eye.z,0,null,solid);
            check(ray(eye,dx,dy,610,eye.z,0,null,fan)===expected,'door ray '+i);
            checked++
          }
        }
        orient(d,initial)
      }
      return checked
    }""")
    print(result, 'door rays and 512 block comparisons passed.')

    page.evaluate(SETUP, 'firefight')
    counts = page.evaluate("""()=>{
      const trace=ray,face=lightFace;
      let column=false,columns=0,localCount=0,beamCount=0;
      lightFace=(...args)=>{
        column=true;face(...args);column=false
      };
      let queries=0,full=0,filtered=0;
      ray=(o,x,y,r,z,slope,hit,fan)=>{
        const d=trace(o,x,y,r,z,slope,hit,fan);
        if(column&&!fan)throw Error('missing wall beam');
        if(fan){
          const all=localSolids(o.x,o.y,r);
          if(d!==trace(o,x,y,r,z,slope,null,all))throw Error('visibility ray changed');
          if(column){columns++;localCount+=all.length;beamCount+=fan.length}
          queries++;full+=all.length;filtered+=fan.length
        }
        return d
      };
      for(let i=0;i<12;i++)renderStep(i);
      if(queries<12*481||filtered>=full)throw Error('missing ray groups');
      if(!columns||beamCount>=localCount)throw Error('no wall work saved');
      return {queries,full,filtered,columns,localCount,beamCount}
    }""")
    print(counts)
    browser.close()
