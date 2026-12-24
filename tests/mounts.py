"""Check fixture projection as the camera turns around wall and floor mounts."""
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    page.add_init_script("window.requestAnimationFrame=()=>0")
    game = Path(__file__).resolve().parents[1] / "index.html"
    page.route("http://localhost/", lambda route: route.fulfill(path=game))
    page.goto("http://localhost/")
    page.evaluate("""()=>{
      reset();mode('live');
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      const close=(x,y)=>Math.abs(x-y)<.001;
      const mounts=fixtures.filter(f=>!f.exterior&&['light','breaker'].includes(f.kind));
      check(new Set(mounts.map(f=>f.mount)).size===2,'both wall directions');
      const rect=c.fillRect,draws=[];
      c.fillRect=function(x,y,w,h){
        draws.push({w,h,t:c.getTransform()});
        rect.call(this,x,y,w,h)
      };
      for(const a of [0,.52,PI/2,PI,3.86,-PI/2,-.61]){
        p.a=a;c.resetTransform();c.rotate(-a);
        for(const f of mounts){
          draws.length=0;
          drawFixture(f);
          const face=draws.find(d=>d.w===26&&d.h===46||d.w===40&&d.h===16);
          const tangent=cos(f.mount-a);
          check(!!face===(tangent>.0001),'front visibility');
          if(face){
            const t=face.t;
            check(close(t.a,tangent)&&close(t.b,sin(f.mount-a)),'wall alignment');
            check(close(t.c,0)&&close(t.d,1),'vertical face');
            check(close(t.e,f.x*cos(a)+f.y*sin(a))&&
              close(t.f,f.y*cos(a)-f.x*sin(a)-f.z*Math.SQRT2),'fixed anchor')
          }else check(draws.some(d=>d.h===5),'housing still visible')
        }
        for(const {inlet,outlet} of ducts)for(const g of [inlet,outlet]){
          p.x=g.x;p.y=g.y;draws.length=0;drawGrilles();
          check(draws.some(({w,h,t})=>w===46&&h===32&&
            close(t.e,g.x*cos(a)+g.y*sin(a))&&close(t.f,g.y*cos(a)-g.x*sin(a))&&
            close(t.a,cos(a))&&close(t.b,-sin(a))),'floor alignment')
        }
      }
      c.fillRect=rect
    }""")
    browser.close()
    print("Wall fixtures and floor grilles stay aligned through camera rotation.")
