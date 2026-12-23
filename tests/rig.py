"""Physical inventory, slot transfers and mass conservation in the packed game."""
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
      function mass(expected,msg){check(Math.abs(carriedMass()-expected)<1e-8,msg+' '+carriedMass()+' expected '+expected)}
      function advance(n){reload=tickReload(p,reload,n*weapon.feed.job.duration)}
      function toggle(){switchTo(1-slot);tickGear(2)}
      function layout(f){
        const assigned=f.spare.filter(m=>m.pocket>=0);
        check(assigned.every(m=>m.pocket<f.slots&&pocketMag(f,m.pocket)===m),'pocket collision');
        check(!f.inserted||f.inserted.pocket===-1,'inserted also in rig');
      }
      kit=[0,0,0,1,0,1,0,0];reset();mode('live');muted=true;enemies=[];
      mass(13.408,'patrol kit');check(sprintSpeed(carriedMass())===265,'reference');
      for(let i=0;i<4;i++)for(let j=0;j<2;j++)for(let e=0;e<5;e++){
        kit[0]=i;kit[1]=j;kit[6]=e;const preview=issueMass();
        issueKit();mass(preview,'issue preview');
        if(e===1)p.hp=65;
        useGear();mass(preview-(e===4?0:kitMass[6][e]),'device');
        operator(p,weaponOrigin())
      }
      for(let i=0;i<6;i++){
        kit[0]=i%4;kit[1]=i%2;issueKit();
        if(i>=4)toggle();
        const f=weapon.feed,start=carriedMass(),cost=[12,12,43,24,12,16][i]/1000;
        for(let j=0;j<3;j++)expend(p);
        const partial=start-3*cost;
        mass(partial,'shots');
        check(sprintSpeed(partial)>sprintSpeed(start),'speed response');
        if(f.tube||f.cylinder){
          loadGun();advance(1);mass(partial,'transfer loose');
          check(pocketRounds(f,f.slots-1)===(f.tube?5:3),'loose stack');
          continue
        }
        const original=f.inserted,next=f.spare[0],fixed=f.spare[1];
        loadGun();advance(.22);layout(f);mass(partial,'removed');
        check(pocketMag(f,0)===next&&original.pocket===-1,'outgoing in hand');
        toggle();mass(partial,'holstered');toggle();loadGun();advance(.25);
        check(pocketMag(f,0)===original&&next.pocket===-1,'exchange');
        mass(partial,'incoming in hand');layout(f);
        toggle();toggle();loadGun();advance(.6);layout(f);mass(partial,'retained');
        check(f.inserted===next&&pocketMag(f,1)===fixed,'stable pockets');
        expend(p);loadGun(false,true);advance(.28);
        const light=partial-cost-([120,105,0,165,80,0][i]/1000+next.rounds*cost);
        mass(light,'dropped');advance(.15);layout(f);
        check(!pocketMag(f,1)&&pocketMag(f,0)===original,'empty slot');
        toggle();recoverMag(droppedMags[0]);mass(partial-cost,'recovered');
        check(pocketMag(f,1)===next,'recovered into vacancy');
        toggle();loadGun();advance(.7);mass(partial-cost,'resume');layout(f);
        check(f.inserted===fixed,'incoming seated');
        while(ammo)expend(p);
        const dry=carriedMass();loadGun(false,true);advance(1);
        mass(dry-magGrams[i]/1000,'empty magazine');
        recoverMag(droppedMags[0]);mass(dry,'empty recovered');layout(f)
      }
    }""")
    browser.close()
    print("Rig placement, 40 kit previews, device use and six weapon mass checks passed.")
