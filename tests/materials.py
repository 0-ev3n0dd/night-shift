"""Check the deferred and offline ground painters and reusable case finishes."""
from shutil import which
from playwright.sync_api import sync_playwright
from rendering import GAME, ground, verify, edges, annexes

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    pages = []
    errors = []
    for worker in (True, False):
        page = browser.new_page()
        page.on("pageerror", lambda err: errors.append(str(err)))
        page.add_init_script("window.requestAnimationFrame=()=>0; Math.random=()=>.42")
        if worker:
            page.add_init_script("""window.Worker=class extends Worker{
               postMessage(...args){window.started=true;super.postMessage(...args)}
            };
            const transfer=ImageBitmapRenderingContext.prototype.transferFromImageBitmap;
            ImageBitmapRenderingContext.prototype.transferFromImageBitmap=function(bitmap){
               transfer.call(this,bitmap);window.transferred=true
            }""")
        else:
            page.add_init_script("window.Worker=undefined")
        page.route('http://localhost/', lambda route: route.fulfill(path=GAME))
        page.goto('http://localhost/', timeout=90000)
        page.wait_for_function('!groundJob', polling=50, timeout=90000)
        assert page.evaluate('!!(window.started&&window.transferred)') == worker
        page.evaluate("""()=>{
          const original=seed;
          const marks=new Set(props.filter(r=>r.type==='crate').map(r=>freightMark(r.x,r.y)%6));
          const a=freightAtlas();
          if(marks.size!==6||a.width*a.height*4>200000||seed!==original)
            throw Error('freight variation, memory or random stream');
          const finish=new Set();
          for(let i=0;i<rooms.length;i++){
            const [x,y,X,Y]=rooms[i],center={x:(x+X)/2,y:(y+Y)/2};
            const material=deckMaterial(i,uses[i]);
            if(room(center)===i&&material!==footSurface(center))throw Error('footstep material');
            finish.add(material)
          }
          if(finish.size!==3)throw Error('missing interior surface')
        }""")
        pages.append(page)
    ground(pages)
    verify(pages)
    edges(pages)
    annexes(pages)
    assert not errors, errors
    browser.close()
