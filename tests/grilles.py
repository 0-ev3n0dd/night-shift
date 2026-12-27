"""Interact at both ends of the west terminal ducts without leaking positions."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = open_build(browser, GAME)
    page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      const tap=k=>{for(const t of ['keydown','keyup'])window.dispatchEvent(new KeyboardEvent(t,{code:k}))};
      op=1;reset();mode('live');time=10;muted=true;
      const g=enemies.find(e=>e!==security.operator);
      enemies=[];
      for(const duct of ducts)for(const end of [duct.inlet,duct.outlet]){
        const other=end===duct.inlet?duct.outlet:duct.inlet;
        Object.assign(p,end,{a:0});near=null;
        const actions=interactionList();
        check(actions.some(a=>a.id==='listenGrille')&&actions.some(a=>a.id==='tapGrille'),duct.id);
        const quiet=ventMix(other,0);
        useGrille(end,true);
        grilleStep(.2);check(!ventMix(other,0).focused,'instant');
        grilleStep(.31);operator(p,weaponOrigin());hud();
        check(ventMix(other,0).level>quiet.level*2,'isolated return');
        check(!p.action.clue,'invented contact');
        grilleClue(other,.001,'QUIET');check(!p.action.clue,'masking');
        grilleClue(end,1,'LOCAL');check(!p.action.clue,'same room');
        Object.assign(g,other,{stun:0,alert:false,crisis:null});
        speakGuard(g,'copy');check(p.action.clue==='VOICES','audible speech');
        footContact(g,2,1/120,1);check(p.action.clue==='FOOTSTEPS','audible step');
        time+=.9;check(p.action.until<time,'persistent contact');
        tap('KeyF');check(!p.action&&!ventMix(other,0).focused,'release')
      }
      const {inlet,outlet}=ducts[0];
      Object.assign(p,inlet,{a:0});
      Object.assign(g,outlet,{task:'guard',memory:null,role:null,call:null,stun:0,alert:false});
      enemies=[g];tap('KeyF');check(p.action?.listen,'default listen');tap('KeyW');
      check(!p.action,'movement cancel');
      useGrille(inlet,false);grilleStep(.39);check(!g.memory,'early tap');
      grilleStep(.28);operator(p,weaponOrigin());
      check(g.task==='investigate'&&dist(g.memory,outlet)===0&&!g.alert&&!report,'only local grille known');
      grilleStep(.3);check(!p.action,'finished');
      useGrille(inlet,true);mode('paused');check(!p.action,'pause');
      reset('hub');check(!nearGrille(),'training leak')
    }""")
    browser.close()
