"""Compare exact cover choices and count work inside seeded guard searches."""
import argparse
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

from firefight import GAME, load, simulate


INSTRUMENT = """()=>{
  let searching=false;
  window.counts={};
  window.choices=[];
  const original=findCover;
  findCover=(e,target)=>{
    searching=true;
    const plan=original(e,target);
    searching=false;
    choices.push(plan?[plan.hide.i,plan.peek.i,plan.lean,plan.path.map(v=>v.i)]:null);
    return plan
  };
  for(const name of ['occupied','sightLine','screened','coverHeight','ray']){
    const fn=window[name];
    window[name]=(...args)=>{
      if(searching)counts[name]=(counts[name]||0)+1;
      return fn(...args)
    }
  }
}"""


def capture(browser, path):
    page = load(browser, path)
    page.evaluate(INSTRUMENT)
    scenes = simulate(page, paired=True, trace=True)
    choices = page.evaluate('choices')
    print(path.name, len(choices), 'searches', page.evaluate('counts'))
    page.close()
    assert any(choices), 'No cover selected'
    return choices, [row[5] for row in scenes]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path, required=True)
    args = parser.parse_args()
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        reference, old = capture(browser, args.compare)
        current, new = capture(browser, GAME)
        assert reference == current, 'Cover positions or paths changed'
        assert old == new, 'Gameplay diverged'
        browser.close()
    print('All cover choices, paths and 240 gameplay snapshots matched.')
