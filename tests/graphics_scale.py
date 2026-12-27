"""Check fixed-eye visibility, render size, mouse input and optional paired benchmarks."""
from shutil import which
import argparse
from playwright.sync_api import sync_playwright
from rendering import GAME, SETUP, open_build, measure


def verify(page):
    page.evaluate(SETUP, 'yard')
    print(page.evaluate("""()=>{
      const d=doors[0],eye={x:d.cx+68,y:d.cy+62,z:48};
      const original=ray;
      let casts=0;
      ray=(...args)=>{casts++;return original(...args)};
      const test=(change,expected=481)=>{
        change();casts=0;
        const path=sightMask(eye);
        if(casts!==expected)throw Error('Unexpected ray count '+casts+' after '+change);
        // Simulate the caller changing its own copy.
        path.rect(-500,-500,1000,1000)
      };
      test(()=>{});
      test(()=>{time+=1},0);
      const normal=sightMask(eye);
      lastSight=null;
      const fresh=sightMask(eye);
      for(let x=-450;x<450;x+=17)for(let y=-450;y<450;y+=17)
        if(ctx.isPointInPath(normal,x,y)!==ctx.isPointInPath(fresh,x,y))throw Error('view mutated');
      test(()=>p.a+=.001);test(()=>eye.x+=.01);test(()=>eye.z=46);
      test(()=>orient(d,d.turn+.5));
      test(()=>{d.access=null;d.shattered=true});test(()=>d.access='sealed');
      const crate=solid.find(r=>r.type==='crate'&&!r.ruined);
      test(()=>Object.assign(eye,{x:crate.x-10,y:crate.y+20,z:29}));
      test(()=>crate.ruined=true);
      test(()=>{},0);
      ray=original;
      mode('home');configure();frame(last+1);
      return 'Cache hits, independent path copies and obstruction changes passed.'
    }"""))
    for scale in (75, 85, 100, 75):
        page.evaluate('selection=10')
        page.keyboard.press('ArrowRight')
        assert page.evaluate('pixelScale') == scale
        x, y = page.evaluate("""()=>{
          frame(last+1);
          const b=buttons.at(-1);
          return [b.x+b.w/2,b.y+b.h/2]
        }""")
        assert page.evaluate('[canvas.width,canvas.height]') == [1280*scale//100, 720*scale//100]
        page.mouse.click(x, y)
        assert page.evaluate("state==='home'")
        page.evaluate('configure();frame(last+1)')
    page.reload()
    assert page.evaluate('pixelScale===75&&canvas.width===960')
    page.set_viewport_size(dict(width=1344, height=768))
    page.evaluate('resize()')
    assert page.evaluate('canvas.width===1008&&canvas.height===576')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--runs', type=int, default=0)
    parser.add_argument('--frames', type=int, default=42)
    args = parser.parse_args()
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        page = open_build(browser, GAME)
        if args.runs:
            low = open_build(browser, GAME)
            low.evaluate('pixelScale=75;resize()')
            measure([page, low], args.runs, args.frames)
        verify(page)
        browser.close()
