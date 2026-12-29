// Headless mission player. No position writes, simulated hits, time skips or NPC overrides.
async ({site,plan,hz,debug,operation=0,recover=false,present=null,pairSeed=null,firstCharge=0,routeSeed=null,entrance=null})=>{
  if(routeSeed==null&&!operation&&!siteChoices[0].some(([id])=>site===id))throw Error('Unknown site');
  let random;
  const draw=()=>((random=(Math.imul(random,1664525)+1013904223)>>>0)/4294967296);
  Math.random=draw;
  // Sample by origin only. Never reject a roster, restriction, exit or outcome.
  let scenario=63000;
  if(routeSeed!=null)scenario=routeSeed;
  else if(operation)scenario=operation===1&&pairSeed!=null?pairSeed:65000+operation;
  else do{random=++scenario}while(mix(siteChoices[0])[0][0]!==site);
  seed=random=scenario;
  localStorage.clear();pending.length=lastSites.length=0;
  if(typeof lastOrders!=="undefined")lastOrders.length=0;
  op=operation;difficulty=1;muted=!present;
  const layout=previewFor(op),origin=point(...(layout.sites[0]||sitePool[11]));
  const nearest=entries.map((_,i)=>i).sort((a,b)=>dist(entryPoint(a),origin)-dist(entryPoint(b),origin))[0];
  entryIndex=entrance??(plan==='west'?7:routeSeed!=null?[7,0,7,0][op]:nearest);
  reset();mode('live');
  const dt=1/hz,zone=o=>rooms[room(o)]?.[4]||'YARD',stamp=()=>+time.toFixed(2);
  const d1=circuits[7].panel;
  const row={scenario,site,plan,hz,entry:entryNames[entryIndex],origin:zone(origin),
    exit:op===3?null:entryNames[layoutPlan.exit??entryIndex],holding:hostage?zone(hostage):null,rainFrom:!squall?null:squall.westbound?'E':'W',
    route:[],distance:0,yard:0,rain:0,opens:0,kicks:0,detours:0,waits:0,protected:0,
    pickup:null,tagAt:null,pings:0,heard:0,contact:null,cut:null,restored:null,released:null,
    dock:false,freightLock:false,transfer:false,inspection:false,shift:false,rotation:false,lock:false,
    maintenance:false,civilianClose:false,events:[],trace:[],diverted:false,priority:false,truck:false,
    rainTravel:0,escortWait:0,nearSupervisor:false,shiftStarted:false,guardChecks:0};
  // Check matching starting conditions across both members of the pair.
  const startingState=workers=>JSON.stringify([layoutPlan.sites,layoutPlan.exit,layoutPlan.holding,
    doors.map(d=>d.access),layoutPlan.cams,enemies.map(g=>[g.x,g.y,g.a,g.loadout.gun.name,g.traits]),
    workers.map(pos),manifest?.stops,manifest?.next,squall,random,seed]);
  const fingerprint=workers=>[...startingState(workers)].reduce((s,c)=>Math.imul(s^c.charCodeAt(0),16777619)>>>0,2166136261);
  row.fingerprint=fingerprint(civilians);
  if(op===1)row.legacyRoster=fingerprint(civilians.filter(w=>!w.electrician));
  const log=msg=>{row.events.push([stamp(),msg,zone(p)]);if(debug)console.log(time.toFixed(1),msg,Math.round(p.x),Math.round(p.y))};
  let leg='',path=[],target=null,best=Infinity,progress=0,anchor=pos(p),checkAt=0;
  let chosen=null,since=0,blockedAt=0,followUntil=0,rerouteAt=0,nextTrace=0;
  let retreat=null;
  if(recover)Object.assign(row,{operation:ops[op][0],task:job.id,room:zone(job),limit:parTime(),
    started:null,completed:null,field:job.field,backsteps:[],fieldAt:null});
  const entering=plan==='late'?110:0;
  // The branch demonstrations have fixed plans. No time skips,
  // actor position writes or free credentials.
  function alternative(){
    const b=stats.branch;
    if(op===0){
      if(!b.paper)return ['order',point(918,461)];
      if(hostage.task==='captive')return ['rescue',hostage];
      if(!hostage.escort?.moving)return ['recall',hostage];
      return ['witness',b.at]
    }
    if(op===1){
      if(!targets[0].synced)return ['stage',targets[0]];
      if(!targets[1].done)return ['B',targets[1]];
      if(!earned('tools'))return ['assignment',job];
      return ['console',security.desk]
    }
    if(op===2&&b.forward)return ['home',b.home];
    if(op===3&&b.used)return;
    if(!p.badges.has('Security')&&(op===3||!p.badges.has('Terminal'))){
      const body=enemies.filter(e=>!e.hp&&!e.searched&&
        (e.badge==='Security'||op===2&&e.badge==='Terminal')).sort((a,b)=>dist(a,p)-dist(b,p))[0];
      return body?['badge',body]:['security',security.desk]
    }
    if(op===3)return job.done?['console',security.desk]:['assignment',job];
    if(linkTime>=5)return ['dispatch',point(918,461)]
  }
  // Visit a scheduled freight area. Approach the employee only on sight,
  // then follow the same earned pins as the operator. Abandon an empty
  // work area or a broken escort instead of reading the real cargo position.
  const contactPlan=plan==='loader'||plan==='rendezvous';
  let askedAt=null,showAt=null,abandoned=false,waitIssued=false,atPost=null;
  function goal(){
    if(contactPlan&&!exitZone&&!abandoned){
      const b=stats.branch,i=b.inquiry;
      if(askedAt===null){
        askedAt=time;
        keys.Tab=true;
        for(let n=0;n<8&&i.pinned!=='worker';n++)cycleLead(b);
        releaseInput(bindings.Tab)
      }
      const pin=pinnedLead(b);
      if(pin?.key==='worker'&&time-askedAt<40){
        const worker=civilians.find(w=>w.hp&&w.zone===i.workZone&&dist(w,p)<300&&sightLine(p,w));
        if(worker)return ['clerk',worker];
        if(pin.other&&dist(p,pin.pin)<52)atPost??=time;
        const checkStore=atPost!==null&&time-atPost>1.5;
        return ['area',checkStore?pin.other:pin.pin]
      }
      if(pin?.key==='loader'){
        if(!p.shipment){
          if(plan==='rendezvous'&&!waitIssued){
            waitIssued=true;
            if(commandTarget()===i.loader)commandWorker(i.loader,'waitWorker')
          }
          return ['case',pin.pin]
        }
        showAt??=time;
        if(time-showAt<(plan==='rendezvous'?80:12)){
          const w=i.loader;
          return dist(p,w)<270&&sightLine(p,w)?['clerk',w]:['meet',pin.pin]
        }
      }
      abandoned=true;
      if(i.pinned){
        keys.Tab=true;
        for(let n=0;n<12&&i.pinned;n++)cycleLead(b);
        releaseInput(bindings.Tab)
      }
    }
    if(['ledger','offline','clerk'].includes(plan)&&!exitZone){
      const b=stats.branch;
      if(!b.paper&&!transferDesk.ruined)return ['order',point(918,461)];
      if(b.partial&&!b.customs.desk.ruined&&powered(b.customs.zone))
        return ['audit',point(b.customs.at.x,b.customs.at.y+46)];
      if(plan==='clerk'&&b.paper&&!conductReport().violations){
        const worker=civilians.find(w=>w.hp&&w.zone===11&&room(w)===11);
        if(worker)return ['clerk',worker]
      }
      if(plan==='offline'&&!security.offline)return ['isolate',security.desk];
      if(!paperCard('Terminal')){
        const body=enemies.filter(e=>!e.hp&&!e.searched&&
          (e.badge==='Security'||e.badge==='Terminal')).sort((a,b)=>dist(a,p)-dist(b,p))[0];
        if(body)return ['badge',body]
      }
      if(b.paper&&!b.inquiry?.erased&&paperCard('Terminal')&&!b.admin.desk.ruined&&powered(0))
        return ['ledger',point(b.admin.at.x,b.admin.at.y+46)]
    }
    if(plan==='branch'&&!exitZone){
      const route=alternative();
      if(route)return route
    }
    if(plan==='assignment'&&!job.done&&(!job.started||job.kind==='link'))return ['assignment',job];
    if(plan==='power'&&row.cut===null)return ['D1',d1];
    if(op===3){
      const nearest=enemies.filter(e=>!cleared(e)).sort((a,b)=>dist(p,a)-dist(p,b))[0];
      return ['clear',nearest||p]
    }
    if(op===2&&linkTime&&!exitZone)return ['link',targets[0]];
    if(op===1&&!exitZone){
      const charge=targets[firstCharge].done?activeTargets()[0]:targets[firstCharge];
      return [charge.id,charge]
    }
    if(!exitZone&&op===0){
      // Use the same exposed leads as the HUD. The steering grid still
      // knows geometry. It cannot use the concealed case as a navigation goal.
      const pins=missionMarkers(),pin=id=>pins.find(a=>a.id===id);
      const target=plan==='security'&&pin('S')||pins[0];
      if(target.id==='D')return ['order',point(918,461)];
      if(target.id==='S')return ['queue',security.desk];
      if(target.id==='C')return ['verify',point(target.x,target.y+46)];
      if(target.id==='?')return ['inspect',target];
      if(target.id==='B')return ['stub',target];
      return ['case',target]
    }
    if(!exitZone)return ['case',missionMarkers()[0]];
    // Separate Step 133 demonstration on the Weigh In → Cold Dock job.
    // Take service roads around Port Authority and Cold Chain. Ordinary
    // steering, door operation, vision, hearing and guard updates still run.
    if(plan==='apron'){
      if(p.x>9440&&p.y<1930)return ['loading',point(9500,2040)];
      if(p.x>7250)return ['north road',point(7050,2010)];
      if(p.y<3990)return ['west road',point(7170,4150)];
      if(p.x>4760)return ['crossing',point(4620,4090)];
      if(p.y<6520)return ['apron',point(4660,6640)]
    }
    if(plan==='rescue'&&hostage.hp&&!hostage.safe){
      if(hostage.task==='captive')return ['rescue',hostage];
      if(!hostage.escort?.moving&&time<followUntil)return ['recall',hostage]
    }
    return ['exit',exitZone]
  }
  function turn(at,offset=0){
    const a=atan2(at.x-p.x,p.y-at.y)-p.a-offset;
    const delta=atan2(sin(a),cos(a));
    turnOperator(max(-10*dt,min(10*dt,delta)));
    return Math.abs(delta)
  }
  // Smooth the game's own navigation cells only across clear floor.
  function walkable(q){
    const r=dist(p,q),n=Math.ceil(r/7),solids=localSolids(p.x,p.y,r+17);
    for(let k=1;k<=n;k++){
      const x=p.x+(q.x-p.x)*k/n,y=p.y+(q.y-p.y)*k/n;
      if(solids.some(s=>touches(x,y,s,15)))return false
    }
    return true
  }
  function steer(g){
    // A leaf swinging toward the player cannot finish until we back out
    // of its arc. Use ordinary movement and rebuild the route once clear.
    if(recover&&near?.moving&&near.blocked&&!retreat&&touches(p.x,p.y,near,35)){
      const center={x:near.x+near.w/2,y:near.y+near.h/2};
      retreat={center,until:time+.58};
      row.backsteps.push([stamp(),zone(p),doors.indexOf(near)])
    }
    if(retreat){
      if(time<retreat.until){
        if(p.brace)toggleCover();
        if(turn(retreat.center)<.6)keys.KeyS=true;
        return
      }
      path=[];target=null;retreat=null
    }
    if(!target||dist(target,g)>55||!path.length&&dist(p,g)>50||
        time>=rerouteAt&&path.slice(0,10).some(a=>blocked(a,p))){
      if(target&&dist(target,g)<55&&path.length){row.detours++;log('blocked route')}
      target=pos(g);path=route(p,g,false);rerouteAt=time+.45
    }
    while(path.length&&dist(p,path[0])<10)path.shift();
    let to=path[0]||g;
    for(let j=min(6,path.length-1);j>=1;j--)if(walkable(path[j])){to=path[j];path.splice(0,j);break}
    if(dist(p,g)<105&&walkable(g))to=g;
    if(near&&!near.open&&!near.moving&&!near.ruined&&near.access!=='sealed'&&!reload&&
        path.slice(0,6).some(a=>overlap(a.x,a.y,near,16))){
      const kick=!!(near.access||near.defender);
      interact(near,kick);if(kick)row.kicks++;else row.opens++;
      if(near.moving)return
    }
    if(near?.moving&&path.slice(0,4).some(a=>overlap(a.x,a.y,near,16)))return;
    if(p.brace)toggleCover();
    const delta=turn(to);
    if(delta>.34)return;
    keys.KeyW=true;
    keys.ShiftLeft=dist(p,to)>46&&!(hostage?.escort?.moving||plan==='walk'&&room(p)<yard)
  }
  function act(){
    keys.KeyV=keys.KeyW=keys.ShiftLeft=keys.KeyF=fire=focus=false;
    if(recover)keys.KeyS=false;
    if(p.action)return;
    if(plan!=='apron'&&time>=checkAt){
      checkAt=time+.10;
      const visible=enemies.filter(g=>!cleared(g)&&dist(p,g)<440&&sightLine(p,g)&&
        (dist(p,g)<120||g.alert||(g.x-p.x)*sin(p.a)-(g.y-p.y)*cos(p.a)>0));
      const b=visible.sort((a,b)=>dist(a,p)-dist(b,p))[0]||null;
      if(b!==chosen){chosen=b;since=time}
    }
    if(chosen&&!cleared(chosen)&&ammo>0&&!reload&&time-since<3.5){
      focus=true;
      const d=dist(p,chosen),at=viewpoint(chosen);
      const angle=turn(at,Math.asin(max(-.9,min(.9,shoulderOffset()/max(20,d)))));
      if(time-since>.14&&angle<.05&&sightLine(p,chosen)){
        const o=weaponOrigin(),hit=contact(o,sin(bearing()),-cos(bearing()),d+25,true,o.slope).body;
        if(hit&&(hit.civilian||surrendered(hit)))row.protected++;
        else fire=true
      }
      return
    }
    if(ammo<5&&!reload&&cool<=0&&time>=blockedAt){loadGun();blockedAt=time+3}
    if(time<entering)return;
    const [name,g]=goal();
    if(leg!==name){
      leg=name;path=[];target=null;progress=time;anchor=pos(p);best=Infinity;log(leg)
    }
    if(leg==='ledger'&&nearTask()?.key==='ledger'||leg==='audit'&&nearTask()?.key==='backup'){
      keys.KeyF=true;return
    }
    if(leg==='isolate'&&atConsole()){cutSecurity();return}
    if(contactPlan&&leg==='area'&&dist(p,g)<45){p.a+=dt*3;return}
    if(plan==='loader'&&leg==='case'){
      const w=stats.branch.inquiry.loader;
      if(w?.escort?.moving&&dist(p,w)>142&&time-progress<2){row.escortWait+=dt;return}
    }
    if(leg==='clerk'&&dist(p,g)<128&&sightLine(p,g)){
      turn(g);
      if(!g.escort&&commandTarget()===g){
        if(canEscort(g))commandWorker(g,'followWorker');
        else if(!g.command&&time>=g.panicUntil)commandWorker(g,'stopWorker');
        return
      }
      if(nearTask()?.person===g){keys.KeyF=true;return}
    }
    if(leg==='order'&&canReadOrder()){readOrder();return}
    if(leg==='queue'&&atConsole()){keys.KeyV=true;return}
    if(['inspect','stub','verify'].includes(leg)&&nearTask()?.fieldTask){keys.KeyF=true;return}
    if(['branch','ledger','offline','clerk'].includes(plan)){
      if(leg==='badge'&&nearbyBody()===g){handleBody();releaseBody();return}
      if(leg==='stage'&&nearTask()===g){keys.KeyF=true;return}
      if(['witness','console','dispatch'].includes(leg)&&nearTask()===stats.branch){
        keys.KeyF=true;return
      }
      if((leg==='home'||leg==='witness')&&dist(p,g)<30)return
    }
    if(leg==='link'&&dist(p,g)<160&&room(p)===room(g))return;
    if(op&&nearTask()===g&&g!==job){keys.KeyF=true;return}
    if(leg==='assignment'&&(nearTask()===job||job.started&&inLinkRange())){
      keys.KeyF=!job.started;return
    }
    if(leg==='D1'&&reachableBreaker()===d1&&!reload){
      switchBreaker(d1);row.cut=stamp();log('power cut');return
    }
    if(leg==='case'&&nearTask()===targets[0]||leg==='exit'&&inRange(exitZone)){
      if(exitZone&&hostage?.escort?.moving&&dist(hostage,p)>85&&time<followUntil)return;
      keys.KeyF=true;return
    }
    if(leg==='rescue'&&dist(p,g)<45&&clearView(p,g)){
      turn(g);if(canFree(g))startRelease(g);return
    }
    if(leg==='recall'&&dist(p,g)<160&&sightLine(p,g)){
      turn(g);if(commandTarget()===g)commandWorker(g,'followWorker');return
    }
    if(leg==='exit'&&hostage?.escort?.moving&&dist(hostage,p)>147&&time<followUntil){row.escortWait+=dt;return}
    if(dist(p,g)<best-30){best=dist(p,g);progress=time}
    if(dist(anchor,p)>45){anchor=pos(p);progress=time}
    if(time-progress>1.4){
      path=[];target=null;progress=time;row.waits++;log('replan')
    }
    steer(g)
  }
  let ticks=0;
  while(state==='live'&&time<(operation?max(parTime(),300):270)&&row.waits<6){
    act();
    const old=pos(p),previous=tagAlarm?.remaining;
    update(dt);
    if(present&&++ticks%6===0)await present()
    if(recover){
      if(job.started)row.started??=stamp();
      if(job.done)row.completed??=stamp();
      if(job.fieldDone)row.fieldAt??=stamp()
    }
    const travel=dist(p,old);
    row.distance+=travel;
    if(room(p)>=yard)row.yard+=travel;
    if(rainNoise(p)>.2){row.rain+=dt;row.rainTravel+=travel}
    if(time>=nextTrace){row.trace.push([stamp(),Math.round(p.x),Math.round(p.y)]);nextTrace+=.5}
    if(traffic.truck?.priority)row.priority=true;
    if(traffic.diversion?.active&&path.some(a=>overlap(a.x,a.y,traffic.diversion.gate.d,16)))row.diverted=true;
    if(enemies.some(e=>e.roll?.late))row.guardChecks++;
    if(shiftJob)row.shiftStarted=true;
    if(security.inspector?.hp&&dist(p,security.inspector)<300)row.nearSupervisor=true;
    if(zone(p)!==row.route.at(-1))row.route.push(zone(p));
    if(exitZone&&row.pickup===null){row.pickup=stamp();row.recovered=zone(p);log('taken')}
    if(detected&&row.contact===null){row.contact=stamp();log('spotted')}
    if(tagAlarm&&row.tagAt===null){row.tagAt=stamp();log('tag armed')}
    if(tagAlarm&&previous!==undefined&&tagAlarm.remaining>previous+4&&powered(7)){
      row.pings++;
      if(enemies.some(e=>e.lastHeard===time&&e.task==='investigate'))row.heard++;
    }
    if(hostage?.escort&&row.released===null){row.released=stamp();followUntil=time+125;log('freed')}
    if(row.cut!==null&&powered(7)&&row.restored===null){row.restored=stamp();log('restored')}
    for(const [k,v] of Object.entries({truck:traffic.truck,dock:traffic.truck?.phase==='dock',freightLock:traffic.diversion?.active,
      inspection:security.inspector?.audit?.arrived,shift:security.lastShift,rotation:relief,
      lock:lockdown?.active,maintenance:d1.outage?.technician||d1.outage?.guard,transfer:manifest?.moved,
      civilianClose:civilians.some(w=>!w.hostage&&dist(p,w)<100)})){
      if(v&&!row[k]){row[k]=true;log(k)}
    }
    if(debug&&time%5<dt)console.log(stamp(),leg,p.x|0,p.y|0,p.hp,ammo,path.length,chosen?.id)
  }
  row.trace.push([stamp(),Math.round(p.x),Math.round(p.y)]);
  row.rainTravel=Math.round(row.rainTravel);
  row.escortWait=+row.escortWait.toFixed(1);
  row.guardChecks=+(row.guardChecks/hz).toFixed(1);
  const result=conductReport(),success=state==='won';
  return {...row,distance:Math.round(row.distance),yard:Math.round(row.yard),rain:+row.rain.toFixed(1),
    outcome:success?'won':state==='lost'||!p.hp?'lost':row.waits>=6?'stalled':'cap',time:stamp(),leg,hp:p.hp,
    shots:stats.fired,hits:stats.hits,guards:enemies.filter(g=>!g.hp).length,violations:result.violations,
    rescued:result.hostage,workers:result.worker,score:result.score,ghost:success&&!detected,rank:success?medal:null}
}
