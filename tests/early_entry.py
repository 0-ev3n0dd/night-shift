"""Hold the floor timer so even a fast machine can exercise early deployment."""
from shutil import which

from playwright.sync_api import sync_playwright

from firefight import GAME

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.add_init_script("""
        window.requestAnimationFrame=()=>0;
        window.Worker=undefined;
        Math.random=()=>.42;
        const delay=window.setTimeout.bind(window);
        window.setTimeout=(fn,ms,...args)=>{
            if(fn.name==='scheduleGround'){window.resumeBake=fn;return 0}
            return delay(fn,ms,...args)
        }
    """)
    page.route("http://localhost/", lambda route: route.fulfill(path=GAME))
    page.goto("http://localhost/", timeout=90000)
    page.evaluate("""()=>{
        muted=true;lockView=beginAudio=()=>{};
        enterHub();frame(last+16);
        brief(0);mode('ready');openGear(false);chooseEntry(2);
        window.plan=pending[op];frame(last+16);
        button.click()
    }""")
    # Compare every neighbor list with the original ordered append traversal.
    page.evaluate("""()=>{
        if(!Object.isFrozen(noLinks)||!cells.some(a=>!a.free))
            throw Error('Expected blocked cells with immutable links');
        const unique=new Set(cells.map(a=>a.steps));
        if(unique.size>256||![...unique].every(Object.isFrozen))
            throw Error('Expected shared, immutable exit patterns');
        for(const a of cells){
            if(!a.free&&a.steps!==noLinks)throw Error('Separate list for blocked cell');
            const actual=a.links,links=[];
            if(a.free)for(const dir of dirs){
                const b=cells[a.i+dir];
                if(!b?.free)continue;
                const side=Math.sign(b.x-a.x);
                if(side&&a.y!==b.y&&(!cells[a.i+side].free||!cells[b.i-side].free))continue;
                links.push(b)
            }
            if(links.length!==actual.length||links.some((b,i)=>b!==actual[i]))
                throw Error('Changed navigation links at '+a.i)
        }
    }""")
    page.keyboard.press("ArrowRight")
    assert page.evaluate("!!groundJob && deployQueued && entryIndex===2 && button.textContent==='PREPARING SITE'")
    page.keyboard.press("Escape")
    assert page.evaluate("!deployQueued && state==='brief'")
    page.evaluate("mode('ready');openGear(false);chooseEntry(2)")
    page.keyboard.press("Enter")
    assert page.evaluate("deployQueued")
    page.evaluate("window.onblur()")
    assert page.evaluate("!deployQueued && state==='ready'")
    page.keyboard.press("Enter")
    page.keyboard.press("Enter")
    assert page.evaluate("""()=>{
        const context=c,initial=time;
        if(!deployQueued||!plan||pending[op]!==plan)return false;
        while(groundJob){
            const before=seed;
            resumeBake();
            if(c!==context)return false;
            if(groundJob&&(seed!==before||state!=='ready'||time!==initial))return false
        }
        return state==='live'&&!deployQueued&&entryIndex===2&&!pending[op]&&time===0
    }""")
    assert not errors, errors
    browser.close()
    print("Early deployment, cancellation, stable entry and isolated floor batches passed")
