"""Check menu pointer targets against the displayed canvas at three aspect ratios."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = open_build(browser, GAME)
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    for width, height in [(800, 900), (1280, 720), (1920, 800)]:
        page.set_viewport_size(dict(width=width, height=height))
        x, y = page.evaluate("""()=>{
          resize();mode('home');uiDraw(100);
          function check(count){
            if(buttons.length!==count)throw Error(state+' button count');
            for(const [i,b] of buttons.entries()){
              if(b.x<0||b.y<0||b.x+b.w>W||b.y+b.h>H)throw Error(state+' off screen');
              for(const f of [.07,.5,.93]){
                if(uiHit({clientX:b.x+b.w*f,clientY:b.y+b.h/2})!==i)
                  throw Error(state+' overlap');
              }
            }
          }
          check(6);
          const {x,y,w,h}=buttons[2];
          mode('settings');uiDraw(100);check(12);
          mode('missions');
          for(let i=0;i<5;i++){selection=i;uiDraw(100);check(6)}
          mode('home');uiDraw(100);
          return [x+w/2,y+h/2]
        }""")
        page.mouse.click(x, y)
        assert page.evaluate("state") == 'missions'
        page.evaluate("uiDraw(100)")
        page.keyboard.press("ArrowDown")
        page.keyboard.press("Enter")
        assert page.evaluate("[state,op]") == ["brief", 1]
    assert not errors, errors
    browser.close()
