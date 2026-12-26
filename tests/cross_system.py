"""Check pruning against exhaustive queries and contacts across world changes."""
from shutil import which

from playwright.sync_api import sync_playwright

from firefight import GAME, load


with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = load(browser, GAME)
    page.evaluate("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      let roll=66;
      Math.random=()=>((roll=Math.imul(roll,1664525)+1013904223>>>0)/4294967296);
      muted=true;op=0;previewFor(op).shift=0;reset();mode('live');

      // Gate buckets may overselect, but must preserve both membership and
      // order after the precise radius check. Include bucket boundaries.
      for(const g of portals)for(const dx of [-142,-128,0,128,142]){
        const at=point(g.x+dx,g.y),within=a=>dist(a,at)<=142;
        const expected=portals.filter(within),actual=gatesInReach(at).filter(within);
        check(actual.length===expected.length&&actual.every((x,i)=>x===expected[i]),'gate order')
      }
      const query=localSolids;
      for(const g of portals.filter((_,i)=>i%9===0)){
        const eye={x:g.x-33,y:g.y+30,z:48};
        for(const reach of [300,770,1100]){
          const local=beamPath(eye,1.2,reach,.32,15);
          localSolids=()=>solid;
          const all=beamPath(eye,1.2,reach,.32,15);
          localSolids=query;
          check(JSON.stringify(local)===JSON.stringify(all),'beam corner missing')
        }
      }

      // Compare flank routes, including ties, to an unpruned breadth-first
      // traversal. This reference deliberately uses independent search state.
      function reference(e,at,axis,gate){
        const start=closestCell(e),queue=[[start,0]],parent=new Map([[start,null]]);
        let best=null,score=Infinity;
        const minRange=min(170,dist(e,at)*.8)**2;
        for(const [a,len] of queue){
          const dx=a.x-at.x,dy=a.y-at.y,r=hypot(dx,dy),dot=(axis.x*dx+axis.y*dy)/(r||1);
          if(r>=190&&r<430&&dot<.45&&a.zone===room(at)&&!occupied(e,a)&&
             !portals.some(g=>(g.x-a.x)**2+(g.y-a.y)**2<85**2)){
            const cost=len*17+Math.abs(r-283)*.56+Math.abs(dot+.25)*270+(clearView(a,at)?0:390);
            if(cost<score){best=a;score=cost}
          }
          if(len===73)continue;
          for(const b of a.links){
            if(parent.has(b)||blocked(b,e)||(b.x-at.x)**2+(b.y-at.y)**2<minRange||
               gate&&dist(gate,b)<72)continue;
            parent.set(b,a);queue.push([b,len+1])
          }
        }
        if(!best)return null;
        const path=[];
        for(let a=best;a!==start;a=parent.get(a))path.push(a.i);
        return [score,path.reverse()]
      }
      let found=0;
      for(const [i,e] of enemies.entries()){
        const at=point(e.x+[210,610,1220,2040][i%4],e.y+(i%3-1)*190);
        const axis=point(-1,0),gate=i%2?portals.find(g=>dist(g,e)<360):null;
        const expected=reference(e,at,axis,gate);
        const plan=flankPlan(e,at,axis,gate),actual=plan&&[plan.score,plan.lane.map(a=>a.i)];
        check(JSON.stringify(expected)===JSON.stringify(actual),'flank '+i);
        if(plan){
          found++;
          check(!flankPlan(e,at,axis,gate,plan.score),'equal lane must keep earlier guard');
          const better=flankPlan(e,at,axis,gate,plan.score+.01);
          check(better&&better.score===plan.score&&
            better.lane.map(a=>a.i).join()===actual[1].join(),'pruned better lane '+i)
        }
      }
      check(found&&found<enemies.length,'need both reachable and rejected candidates');
      searchId=0xfffffffe;
      const path=()=>route(p,targets[0],false).map(a=>a.i).join();
      const first=path();
      check(first&&first===path()&&searchId===1,'generation rollover');

      // A visibility query can stop on any opaque hit, even when a
      // different object is actually nearest to the muzzle.
      for(const [i,g] of portals.entries()){
        const from=point(g.x-180,g.y-35),to=point(g.x+145,g.y+20);
        const dx=to.x-from.x,dy=to.y-from.y,d=hypot(dx,dy);
        for(const z of [0,47]){
          const full=ray(from,dx/d,dy/d,d+.1,z);
          const short=ray(from,dx/d,dy/d,d+.1,z,0,null,null,d);
          check((full>d)===(short>d),'sight obstruction '+i)
        }
      }

      // Dense mixed debris, sleeping contacts and wakeups. Keep random
      // state and impact order identical to the all-pairs reference.
      caseSound=()=>{};
      clearCases();
      for(let i=0;i<caseLimit;i++){
        keepCase({x:(i%8)*2.4,y:Math.floor(i/8)*2.1,h:i%3,r:1.4+i%4*.5,
          vx:i%5-2,vy:i%7-3,vz:0,spin:0,shell:!!(i%2),asleep:i%3!==0})
      }
      const copy=structuredClone(casings);
      collideCases();
      for(const [i,a] of copy.entries())if(!a.asleep){
        for(const [j,b] of copy.entries())if(j!==i&&(j>i||b.asleep))casePair(a,b)
      }
      check(JSON.stringify(copy)===JSON.stringify(casings),'pair resolution order');

      // Build the casing index before a delivery. Exercise navigation, rays
      // and brass in the same lane after the truck crosses several buckets.
      enemies=[];civilians=[];Object.assign(p,{x:90,y:2480});
      const dt=1/120;
      function brass(x,y,h,asleep){
        clearCases();
        return Object.assign(spawnCase(p,arsenal[0],0,viewpoint()),{x,y,h,asleep,vx:0,vy:0,vz:0})
      }
      brass(1450,2430,0,true);tickCases(dt);
      const original=caseWorld;
      truckAtGate();const truck=traffic.truck;
      truck.priority=false;
      const x=truck.lane.x;
      function step(){time+=dt;trafficStep(dt);tickCases(dt)}
      while(truck.y>2480&&time<80)step();
      check(truck.y<=2480&&original===solid,'truck approach');
      const spent=brass(x,truck.y-4,0,true);
      for(let i=0;i<4;i++)step();
      check(!spent.asleep&&spent.vy<0&&spent.y<truck.y,'moving bumper');
      while(truck.phase==='reverse'&&time<85)step();
      check(truck.phase==='dock','dock');
      const y=truck.y+70,cell=closestCell(point(x-80,y));
      const hit={};
      check(ray(point(x-80,y),1,0,120,48,0,hit)===40&&hit.surface===truck.parts[0],'truck ray');
      const road=cells[Math.floor(y/20)*strideN+Math.floor(x/20)];
      check(cell.free&&road.free&&blocked(road),'truck obstruction');
      const roof=brass(x,y,97,false);
      for(let i=0;i<200;i++)step();
      check(roof.onTruck&&roof.h===96&&roof.asleep,'truck support');
      while(traffic.truck&&time<155)step();
      check(!traffic.truck&&!roof.h&&!roof.onTruck&&!blocked(road),'unload cleanup');
      check(ray(point(x-80,y),1,0,120,48)===120,'stale ray');
      reset('hub');check(!traffic&&!casings.length,'hub leak')
    }""")
    browser.close()
    print('Gate order, beam bounds, flanking, search rollover, case pairs and truck contacts passed.')
