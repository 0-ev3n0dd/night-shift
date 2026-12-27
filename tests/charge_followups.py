"""Separate diagnostics for the door stop and both Staff Room first losses in Step 140."""
from shutil import which

from playwright.sync_api import sync_playwright
from replayability import DRIVER, GAME

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = browser.new_page()
    page.add_init_script("window.requestAnimationFrame=()=>0")
    page.route('http://localhost/', lambda route: route.fulfill(path=GAME))
    page.goto('http://localhost/', timeout=120000)
    for seed, fingerprint in [(68067, 847734816), (65007, 931157677), (68002, 1849757024)]:
        # Back away from a moving door. On Staff Room first, try the blue job
        # before either charge, with the same entry, guards and equipment.
        plan = 'direct' if seed == 68067 else 'assignment'
        run = page.evaluate(DRIVER, dict(operation=1, plan=plan, hz=30,
                                         pairSeed=seed, firstCharge=0, recover=True))
        assert run['fingerprint'] == fingerprint
        safe = page.evaluate("stats.pair.safe.join('')")
        print(seed, plan, run['task'], run['completed'], run['backsteps'], safe,
              run['outcome'], run['time'], run['leg'], flush=True)
        if seed == 68067:
            assert run['backsteps'][0][2] == 56 and run['outcome'] == 'won'
    browser.close()
