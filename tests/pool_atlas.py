"""Export the original antialiased water patches before prop shadows and grain."""
import argparse
import base64
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

from firefight import GAME


# Run the timer painter in a disposable page with the worker disabled. Capture
# in world coordinates so Skia's edge coverage matches the entire facility.
CAPTURE = """
const sheet=document.createElement('canvas');
sheet.width=1024;sheet.height=256*Math.ceil(pools.length/4);
const paint=sheet.getContext('2d');
pools.forEach(([x,y,w,h],i)=>{
 // The final patch is 260 px wide. It can use the unused cells to its right.
 const width=i===pools.length-1?sheet.width-i%4*256:256;
 if(w*2>width||h*2>256)throw Error('Puddle exceeds atlas space');
 paint.drawImage(map,x-w,y-h,w*2,h*2,i%4*256,Math.floor(i/4)*256,w*2,h*2)
});
window.surfacePNG=sheet.toDataURL();
return;
"""


def capture():
    html = GAME.read_text()
    at = html.index('let count=0;', html.index('else for(const pool of pools){'))
    html = html[:at] + CAPTURE + html[at:]
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page()
        page.on('pageerror', lambda error: print(error, flush=True))
        page.add_init_script('window.Worker=undefined;window.requestAnimationFrame=()=>0')
        page.route('http://localhost/', lambda route: route.fulfill(body=html, content_type='text/html'))
        page.goto('http://localhost/', timeout=90000)
        page.wait_for_function('!!window.surfacePNG', polling=50, timeout=90000)
        data = page.evaluate('surfacePNG')
        browser.close()
    return base64.b64decode(data.split(',', 1)[1], validate=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    path = parser.parse_args().output
    if path.exists():
        raise FileExistsError(path)
    png = capture()
    path.write_bytes(png)
    print(path, len(png), 'bytes')
