"""Stage a four-chapter campaign through the new paths and validate each save."""
from argparse import ArgumentParser
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build

parser = ArgumentParser(description=__doc__)
parser.add_argument('--compare', type=Path, help='Also validate operator files against this release')
args = parser.parse_args()
with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    files = page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)},saves=[];
      let stream=127;
      Math.random=()=>((stream=Math.imul(1664525,stream)+1013904223>>>0)/4294967296);
      muted=true;mode('operators');switchOperator(1);
      function chapter(i){
        brief(i);reset();mode('live');time=6;capture(true);
        check(job.story&&career.next===i,'wrong chapter');
        return stats.branch
      }
      function hold(at,dt){
        Object.assign(p,pos(at));time+=dt;keys.KeyF=true;
        const end=tickOps(dt);keys.KeyF=false;return end
      }
      function task(key,dt){
        const a=interactionList().find(a=>a.target.key===key);
        check(a,'missing task '+key);
        useInteraction(a,true);time+=dt;tickOps(dt);updateUse(.01)
      }
      function finish(){
        check(op===3||extracted,'missing handoff');
        capture(true);mode('won');uiDraw(0);
        const copy=JSON.parse(JSON.stringify(operatorFile()));
        check(validOperatorFile(copy),'invalid backup '+op);
        saves.push(copy);
        check(!('branch' in copy.career),'branch leak');
        return copy.career.report
      }
      // Positions and contacts are staged. Use the normal interaction,
      // evidence, settlement and career transitions for each chapter.
      let b=chapter(0);
      Object.assign(p,{x:918,y:461,a:0});readOrder();
      Object.assign(p,{x:1600,y:1770,a:0});
      Object.assign(hostage,{x:1600,y:1730,a:PI});
      startRelease(hostage);cuffStep(1.2);time+=2;
      Object.assign(p,pos(b.archive.at));p.y+=46;
      switchBreaker(circuits[b.archive.zone].panel);task('drive',2.5);
      Object.assign(p,pos(b.customs.at));p.y+=46;
      task('backup',2.9);check(freightExit()===b.gate,'freight');
      Object.assign(hostage,pos(b.gate));check(hold(b.gate,3.1),'freight exit');
      let r=finish();check(r.card&&r.witness&&r.marked,'chapter 1 lead');
      b=chapter(1);
      check(p.badges.has('Security')&&enemies.some(e=>e.postKnown),'lost intelligence');
      const [a,d]=targets;
      hold(a,1.35);tickOps(.01);
      Object.assign(b.tech,pos(a));escortOrder(b.tech,true);time+=.25;
      task('assignA',1.6);hold(d,2.7);time+=4.1;tickOps(4.1);
      check(stats.pair.safe.join('')==='BA'&&b.used.includes('TECHNICIAN'),'tech');
      check(hold(exitZone,1.3),'charge exit');r=finish();
      check(r.witness&&r.cipher&&!r.card,'radio log');
      b=chapter(2);
      takeBadge(security.operator);Object.assign(p,pos(security.desk));task('record',2.1);
      hold(targets[0],1.3);time+=10.1;tickOps(10.1);
      Object.assign(p,pos(security.desk));task('tape',2.6);
      check(job.missed&&b.identity&&hold(exitZone,1.3),'no alternative identity');
      r=finish();check(r.buyer&&r.witness,'identity handoff');
      b=chapter(3);
      const g=security.inspector;
      check(g.postKnown,'supervisor post');
      for(const e of enemies)Object.assign(e,{task:'surrender',crisis:{yielded:1}});
      Object.assign(p,{x:390,y:370,a:PI/2});
      Object.assign(g,{x:429,y:370,a:-PI/2});g.crisis.secured=true;
      const listener=enemies.find(e=>e!==g&&e!==security.operator);
      Object.assign(listener,{x:515,y:370,task:'guard',crisis:null,morale:.62,lastSeen:-5,
        traits:{aggression:.62,experience:.62}});
      task('appeal',2);
      check(b.local===1&&surrendered(listener),'local appeal');
      time+=1;check(tickOps(.01),'remaining guards');
      check(!finish()&&career.ending===3&&career.cycles===1,'ending');
      reset('hub');check(!stats.branch&&!manifest&&!exitZone,'hub leak');
      return saves
    }""")
    assert len(files) == 4 and not errors, errors
    if args.compare:
        previous = open_build(browser, args.compare.resolve())
        assert previous.evaluate('files=>files.every(validOperatorFile)', files)
        assert page.evaluate('file=>validOperatorFile(file)', previous.evaluate('operatorFile()'))
        print('Four chapter backups accepted by the previous release and previous save accepted here')
    print('Powered archive, gate rescue, technician, recording and local appeal reached ending 3')
    browser.close()
