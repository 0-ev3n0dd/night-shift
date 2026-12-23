"""Magazine identity, chamber state, interruptions and finite ammunition."""
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    page.add_init_script("window.requestAnimationFrame=()=>0")
    game = Path(__file__).resolve().parents[1] / "index.html"
    page.route("http://localhost/", lambda route: route.fulfill(path=game))
    page.goto("http://localhost/")
    page.evaluate("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      let f,stock;
      function setup(i=0,practice=false){
        kit[0]=i%4;kit[1]=i%2;reset(practice?'range':'mission');mode('live');muted=true;
        if(!practice)enemies=[];
        if(i>=4){switchTo(1);tickGear(2)}
        f=weapon.feed;stock=weapon.cap*(slot?3:4);
        check(loaded(f)+reserve(f)===stock&&ammo===weapon.cap,'issued total');
      }
      function total(){
        const all=f.inserted?[...f.spare,f.inserted]:f.spare;
        check(new Set(all.map(m=>m.id)).size===all.length,'duplicate magazine');
        check(all.every(m=>m.rounds>=0&&m.rounds<=f.cap),'invalid magazine count');
        check(loaded(f)===ammo,'loaded counter');
        return loaded(f)+reserve(f)
      }
      function fireOne(){
        const before=total();
        cool=0;gun.ready=0;shots=[];shoot();
        check(shots.length===(weapon.pellets||1)&&total()===before-1,'one cartridge '+weapon.name);
        return shots[0]
      }
      function advance(fraction){
        reload=tickReload(p,reload,weapon.load*fraction)
      }
      function finish(){
        loadGun();
        check(reload>0,'reload starts '+weapon.name);
        advance(1.01);check(!reload&&!f.job,'reload ends')
      }
      function swapBack(){
        const start=slot,before=total(),left=f.job?.left;
        switchTo(1-start);tickGear(2);switchTo(start);tickGear(2);
        check(!reload&&f===weapon.feed&&before===total()&&left===f.job?.left,'preserve through swap')
      }
      for(const i of [0,1,3,4]){
        setup(i);
        for(let j=0;j<4;j++)fireOne();
        const first=f.inserted;
        finish();
        check(ammo===f.cap+1&&first.rounds===f.cap-5&&f.spare.includes(first),'tactical +1');
        check(f.chamber===5&&fireOne().tracer===(i!==4),'retained tracer');
        check(f.chamber===1&&total()===stock-5,'new magazine first cartridge');
        swapBack();
        for(let n=0;n<(slot?1:2);n++){fireOne();finish()}
        check(f.spare.includes(first),'partial retained');
        while(ammo)fireOne();
        const fullest=nextMagazine(f);
        finish();check(f.inserted===fullest&&f.chamber,'fullest partial returns');
        while(total()){
          if(!ammo)finish();
          fireOne()
        }
        loadGun();cool=0;shots=[];shoot();
        check(!ammo&&!reload&&!shots.length&&!total(),'finite supply');
      }
      setup();fireOne();loadGun();advance(.31);
      check(!f.inserted&&ammo===1&&total()===stock-1,'mag out');
      swapBack();fireOne();check(!ammo,'chamber only');
      loadGun();advance(.38);check(f.inserted&&!f.chamber,'seated, bolt open');
      swapBack();shots=[];cool=0;shoot();
      check(reload&&!shots.length,'cannot fire before chambering');
      advance(.4);check(f.chamber===1&&ammo===30&&total()===stock-2,'resume bolt');
      for(const i of [2,5]){
        setup(i);fireOne();fireOne();loadGun();advance(.35);swapBack();
        check(total()===stock-2,'loose reserve before insert');
        loadGun();advance(.4);swapBack();
        check(total()===stock-2&&ammo===(i===2?5:6),'loose reserve after insert');
        finish();
        while(total()){
          if(!ammo)finish();
          fireOne()
        }
        loadGun();check(!reload&&!ammo,'loose reserve exhausted')
      }
      setup(2);while(ammo)fireOne();
      loadGun();update(weapon.load+.001);
      check(ammo===1&&reload&&f.chamber,'Forge first shell chambered');
      fireOne();check(!reload&&!ammo&&!f.job,'interrupt shell chain');
      for(const i of [0,2,5]){
        setup(i,true);
        for(let n=0;n<stock+4;n++){
          if(!ammo)finish();
          fireOne()
        }
      }
      reset();const [a,b]=enemies;
      a.loadout=b.loadout=guardKits[0];a.rounds=b.rounds=1;
      const fresh=feedFor(b);
      guardReload(a);a.reload=tickReload(a,a.reload,2);
      check(a.rounds===31&&b.rounds===1&&loaded(fresh)===1,'unique guard magazines');
      for(let i=0;i<3;i++){
        while(a.rounds)expend(a);
        guardReload(a);a.reload=tickReload(a,a.reload,2)
      }
      check(!a.rounds&&!a.reload&&!reserve(a.feed),'guard supply exhausted');
    }""")
    browser.close()
    print("Six weapon feeds, tactical and empty reloads, interrupted swaps, tracer order and supply limits passed.")
