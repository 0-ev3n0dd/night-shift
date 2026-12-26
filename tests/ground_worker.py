"""Exercise a real deferred ground worker and a failed bitmap handoff."""
from shutil import which

from playwright.sync_api import sync_playwright

from firefight import GAME


def run(browser, fail):
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.add_init_script("""
        window.requestAnimationFrame=()=>0;
        Math.random=()=>.42;
        window.Worker=class extends Worker {
            postMessage(...args){window.resume=()=>super.postMessage(...args)}
            terminate(){window.stopped=true;super.terminate()}
        };
    """)
    if fail:
        page.add_init_script("""
            ImageBitmapRenderingContext.prototype.transferFromImageBitmap=()=>{
                window.failed=true;throw Error('Injected transfer failure')
            }
        """)
    page.route("http://localhost/", lambda route: route.fulfill(path=GAME))
    page.goto("http://localhost/", timeout=90000)
    page.evaluate("""()=>{
        muted=true;lockView=beginAudio=()=>{};
        enterHub();frame(last+16);
        brief(0);mode('ready');openGear(false);chooseEntry(2);
        window.plan=pending[op];frame(last+16);button.click()
    }""")
    assert page.evaluate("!!groundWorker && deployQueued && entryIndex===2")
    page.keyboard.press("Escape")
    assert page.evaluate("!deployQueued && state==='brief'")
    page.evaluate("mode('ready');openGear(false);chooseEntry(2)")
    page.keyboard.press("Enter")
    assert page.evaluate("deployQueued && !!plan && pending[op]===plan")
    page.evaluate("resume()")
    page.wait_for_function("!groundJob", polling=50, timeout=90000)
    assert page.evaluate("""stopped&&!groundWorker&&!deployQueued&&state==='live'&&
                          time===0&&entryIndex===2&&!pending[op]""")
    assert page.evaluate("!!window.failed") == fail
    assert page.evaluate("!!map.getContext('2d')" if fail else "!!map.getContext('bitmaprenderer')")
    assert not errors, errors
    page.close()


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    for failure in (False, True):
        run(browser, failure)
        print("Queued deployment passed with", "transfer failure" if failure else "bitmap transfer")
    browser.close()
