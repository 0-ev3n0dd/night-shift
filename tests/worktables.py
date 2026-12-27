"""Check room-safe mobile cover against the actual grid, shots and controller."""
from shutil import which

from playwright.sync_api import sync_playwright
from rendering import GAME, open_build


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = open_build(browser, GAME)
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.evaluate("""()=>{
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      const press=(code,down)=>window.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code}));
      const tap=code=>{press(code,true);press(code,false)};
      const r=benches.find(r=>r.x===412&&r.y===414);
      check(benches.length>=20&&!transferDesk.cart&&!consoleDesk.cart,'fixed equipment');
      const station=()=>{
        op=1;muted=true;reset();mode('live');enemies=[];civilians=[];
        Object.assign(p,{x:r.x+r.w/2,y:r.y+r.h+20,a:0});update(1/120)
      };
      const checkGrid=()=>{
        for(let j=17;j<=33;j++)for(let i=17;i<=33;i++){
          const cell=cells[j*strideN+i];
          check(cell.free===!props.some(b=>touches(cell.x,cell.y,b,16)),'stale cell '+[i,j]);
          const links=cell.steps;
          linkCell(cell);check(links===cell.steps,'stale diagonal '+[i,j])
        }
      };
      const fireLine=()=>ray(p,0,-1,110,shoulder);
      for(const hz of [30,60,144]){
        const tick=n=>{for(let i=0;i<Math.ceil(hz*n);i++)update(1/hz)};
        station();checkGrid();
        check(!r.fold&&r.y===414&&r.x===412&&coverHeight(r)===38,'reset');
        check(fireLine()===110,'standing shot over low desk');
        check(interactionList().map(v=>v.id).join()==='vault,rollBench,tipBench','table wheel');
        capture(true);const original=track.at(-1);
        const y=p.y;scars.set(r,[{x:r.x+1,y:r.y+1,z:2,ax:0,ay:1,size:1}]);
        press('KeyF',true);tick(.35);
        check(wheel&&wheel.door===undefined,'action wheel');
        choice=interactionList().find(v=>v.id==='rollBench');press('KeyF',false);
        check(p.action?.rolling,'grip');
        keys.KeyS=true;tick(.72);keys.KeyS=false;
        operator(p,weaponOrigin());hud();capture(true);
        const moved=r.y-414;
        check(moved>17&&Math.abs(moved-(p.y-y))<.001,'shared displacement');
        check(Math.abs(scars.get(r)[0].y-r.y-1)<.001,'scar detached');
        checkGrid();
        check(original.tables[0].y===414&&track.at(-1).tables[0].y===r.y,'replay drift');
        check(localSolids(r.x,r.y,15).includes(r)&&nearbyBlocks(940).includes(r),'spatial queries');
        tap('KeyF');check(!p.action,'release');
        startWorktop(r,false);tick(.5);operator(p,weaponOrigin());hud();
        check(r.fold>0&&r.fold<1,'moving worktop');tick(.5);
        check(!p.action&&r.fold===1&&fireLine()<25,'standing shot blocked');
        check(!vaultPlan(findPlayerCover())&&!interactionList().some(t=>t.id==='rollBench'),'locked castors');
        tap('KeyF');tick(1);
        check(!p.action&&!r.fold&&fireLine()===110,'lowered');
        startWorktop(r,true);tick(.4);keys.KeyS=true;tick(1);keys.KeyS=false;
        check(!sitePool.some(t=>t&&overlap(t[0],t[1],r,39)),'site clearance');
        mode('paused');mode('live');check(!p.action,'pause releases');
        checkGrid()
      }
      station();
      check(!tableClear(r,320,r.y)&&!tableClear(r,412,500),'wall and reserved position');
      const next={x:r.x+20,y:r.y-18};
      civilians=[next];check(!tableClear(r,r.x,r.y-4),'occupant crushed');civilians=[];
      startWorktop(r,true);r.ruined=true;worktopStep(.2);
      check(!p.action&&coverHeight(r)===9,'damaged base');
      station();checkGrid();
      reset('hub');check(!interactionList().some(t=>t.target?.cart),'hub leak')
    }""")
    assert not errors, errors
    browser.close()
