"""Check Paper Trail navigation and proof with staged actors and real map input."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = open_build(browser, GAME)
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.evaluate("""()=>{
      op=0;muted=true;reset();mode('live');time=1;startTrial();
      window.beforePin=[seed,stats.branch.events.length];
      bindings.KeyF='KeyJ'
    }""")
    page.keyboard.down('Tab')
    page.keyboard.press('j')
    assert page.evaluate("""()=>{
      floorPlan();
      return stats.branch.inquiry.pinned==='worker'&&missionMarkers()[0].id==='W'&&
       leadLegend(stats.branch).includes('J')&&!using&&!held&&!keys.KeyF&&
       seed===beforePin[0]&&stats.branch.events.length===beforePin[1]
    }""")
    page.keyboard.up('Tab')
    assert page.evaluate("stats.branch.inquiry.firstPin.name==='Freight worker'")
    print(page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      bindings.KeyF='KeyF';
      const at=a=>Object.assign(p,pos(a),{a:0});
      function hold(s){keys.KeyF=true;time+=s;const r=tickOps(s);keys.KeyF=false;return r}
      function show(b,key){
        for(let n=0;n<16&&b.inquiry.pinned!==key;n++)cycleLead(b);
        check(pinnedLead(b)?.key===key,'cannot pin '+key);
        floorPlan();objectiveStrip();drawDevices()
      }
      const start=()=>{reset();mode('live');time=1;startTrial();return stats.branch};
      const take=()=>{at(manifest.site);manifestStep(.01);hold(1.2);check(p.shipment,'case')};
      function ask(b){
        const w=civilians.find(w=>w.zone===11);
        Object.assign(w,{x:1600,y:1730});at({x:1600,y:1770});escortOrder(w,true);time+=1;
        show(b,'worker');hold(2);
        check(b.inquiry.loader===w&&!sealRecord(b)&&!exitZone,'tip counted as proof');
        check(pinnedLead(b).key==='loader'&&missionMarkers()[0].id==='A','no follow-up');
        return w
      }
      let b=stats.branch;
      const choices=()=>inquiryChoices(b).map(a=>a.key);
      check(missionMarkers().length===2&&missionMarkers().every(t=>t.id==='W'),'missing second work area');
      check(choices().join()==='worker,archive','undiscovered leads');
      show(b,'archive');
      const panel=circuits[b.archive.zone].panel;
      check(!dist(panel,missionMarkers()[0])&&objective().includes(panel.code),'wrong breaker');
      panel.off=true;
      check(!dist(b.archive.at,missionMarkers()[0]),'missing drive');
      panel.off=false;check(!dist(panel,missionMarkers()[0]),'power restored');
      b.customs.desk.ruined=true;inquiryStep(b,.1);
      check(!b.inquiry.pinned&&!caseLead(b)&&missionMarkers().length===2,'lost fallback');
      b=start();b.drive=true;
      const feed=circuits[b.customs.zone].panel;feed.off=true;
      check(!dist(feed,missionMarkers()[0])&&objective().includes(feed.code),'offline Customs');
      feed.broken=true;
      check(!customsLead(b)&&branchHint().includes('destroyed'),'dead reader');
      b=start();at({x:918,y:461});readOrder();
      p.badges.add('Security');
      for(const k of ['ledger','vale','pass','divert','queue'])show(b,k);
      b.inquiry.erased=true;inquiryStep(b,.1);
      check(!b.inquiry.pinned&&!choices().includes('queue')&&!choices().includes('ledger'),'purge');
      b=start();let w=ask(b);
      commandWorker(w,'waitWorker');
      check(!w.escort.moving&&objective().includes('Bring'),'waiting');
      const meeting=pos(w);
      alarmWorker(w,p,'shot');inquiryStep(b,.1);
      check(!w.escort&&!b.inquiry.pinned,'contact fled');
      w.x+=100;show(b,'regroup');
      check(!dist(missionMarkers()[0],meeting),'tracked the missing worker');
      w.x-=100;time+=5;commandWorker(w,'stopWorker');
      w.task='stopped';w.hands=1;commandWorker(w,'followWorker');
      check(w.escort?.moving&&b.inquiry.pinned==='loader','reunion');
      time+=1;take();
      check(!exitZone&&pinnedLead(b).pin.id==='W','no seal check');
      // Bring the same contact to a different room. No other escort can substitute.
      at({x:1600,y:910});
      const stranger=civilians.find(v=>v!==w&&!v.hostage);
      Object.assign(stranger,pos(p));escortOrder(stranger,true);time+=1;
      check(!fieldOptions().some(t=>t.key==='identify'),'wrong person');
      Object.assign(w,pos(p));
      const action=interactionList().find(a=>a.target.key==='identify');
      check(action?.hold==='SHOW SEAL','missing wheel action');
      useInteraction(action,true);tickOps(1);w.panicUntil=time+4;updateUse(.01);
      check(!held&&!using&&!exitZone,'panic did not interrupt');
      time+=5;w.task='restrained';check(!nearTask(),'unexpected evidence at test point');hold(3);check(!exitZone,'coerced');
      w.task='following';hold(2.3);
      check(b.signer===w&&exitZone&&stats.receipt.proof==='SEAL'&&!b.inquiry.pinned,'bad identification');
      const r=trialReport(document.querySelector('#trial form')).investigation;
      check(r.first.name==='Worker named bay'&&r.verified>r.pickup&&r.match==='SEAL','bad report');
      at(exitZone);hold(.75);w.hp=0;hold(.7);
      check(!exitZone&&!held&&!extracted&&p.shipment&&!stats.receipt.proof,'dead witness');
      at(b.inquiry.stub);hold(2);
      check(exitZone&&stats.receipt.match==='Carbon copy','lost physical fallback');
      b=start();w=ask(b);take();Object.assign(w,pos(p));recordHarm(hostage,'operator');
      hold(3);check(!exitZone&&!pinnedLead(b),'misconduct ignored');
      b=start();take();w=civilians.find(w=>w.zone===11);
      Object.assign(w,{x:1600,y:1730});at({x:1600,y:1770});escortOrder(w,true);time+=1;
      hold(2);check(!exitZone&&b.inquiry.loader===w,'late tip');hold(2.3);
      check(exitZone&&stats.receipt.proof==='SEAL','late proof');
      at(exitZone);Object.assign(w,pos(p));check(hold(1.3)&&extracted,'seal exit');
      b=start();check(!b.inquiry.first&&!b.inquiry.loader&&!b.inquiry.pinned,'retry leaked');
      at({x:918,y:461});readOrder();
      at(b.at);Object.assign(hostage,pos(p),{task:'following'});escortOrder(hostage,true);time+=1;
      b.pass=true;lockdown={active:true,until:time+30};
      check(!hold(2.1)&&!extracted&&stats.receipt.witness&&b.inquiry.switched,'Vale bypass');
      check(!hold(1.4)&&!extracted&&branchHint().includes('Lockdown'),'old X');
      check(!freightExit(),'locked freight gate');
      lockdown=null;
      check(freightExit()===b.gate,'booking lost on signature');
      at(exitZone);Object.assign(hostage,pos(p));check(hold(1.4)&&hostage.safe,'new X');
      return 'Map controls, discovery, witness custody, interruption, failure recovery and diverted Vale passed'
    }"""))
    assert not errors, errors
    browser.close()
