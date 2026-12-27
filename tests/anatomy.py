"""Check the shared projected skeleton across poses in the packed build."""
from shutil import which
from playwright.sync_api import sync_playwright

from replayability import GAME

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which('chromium'))
    page = browser.new_page()
    page.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.42')
    page.route('http://localhost/', lambda route: route.fulfill(path=GAME))
    page.goto('http://localhost/')
    result = page.evaluate("""()=>{
      function check(ok,reason){if(!ok)throw Error(reason)}
      op=0;reset();mode('live');muted=true;solid=[];
      kit=[0,0,0,1,0,1,0,0];issueKit();
      const guard=enemies[0],worker=civilians.find(a=>!a.hostage);
      const original=characterFrame;
      let rig,poses=0,arms=0,knees=0;
      const fit=fitElbow,knee=kneeJoint;
      const distance=(a,b)=>hypot(a[0]-b[0],a[1]-b[1]);
      fitElbow=(socket,hand,hint)=>{
       const q=fit(socket,hand,hint);
       check(distance(socket,q)<=17.001&&distance(hand,q)<=18.001,'overextended arm');
       arms++;return q
      };
      kneeJoint=(hip,ankle,...args)=>{
       const q=knee(hip,ankle,...args);
       const span=hypot(...hip.map((n,i)=>n-ankle[i]));
       if(span<31)check(distance(hip,q)<=15.501&&distance(ankle,q)<=15.501,'leg projection');
       check(q.every(Number.isFinite),'invalid knee');knees++;return q
      };
      for(const d of [0,.01,1,14,30,35,39,60]){
       for(const angle of [0,.25,PI/2,PI,4.5]){
        const socket=[0,0],hand=[d*cos(angle),d*sin(angle)];
        reachSocket(socket,hand);
        for(const hint of [[0,0],hand,[9,15],[20,-12],[-40,32]])fitElbow(socket,hand,hint);
        check(distance(socket,[0,0])<=5.001,'detached clavicle')
       }
      }
      characterFrame=(...args)=>rig=original(...args);
      for(const o of [p,guard,worker]){
       Object.assign(o,{x:1600,y:2300,forward:0,right:0,action:null,phase:0,wind:0,
        respiration:0,fall:0,loadX:0,loadY:0});
       for(let i=0;i<(o===p?1:16);i++){
        o.a=i*PI/8;
        for(const peek of [-30,0,30]){
         let prior;
         for(let j=0;j<=10;j++){
          o.peek=peek;o.duck=j/10;rig=null;
          const m=c.getTransform().toString();
          operator(o,o===p?weaponOrigin():undefined);
          check(c.getTransform().toString()===m,'unbalanced painter stack');
          const {pelvis,sternum,neck,skull,hip,socket}=rig;
          const joints=[pelvis,sternum,neck,skull,hip(-1),hip(1),socket(-1),socket(1)];
          check(joints.flat().every(Number.isFinite),'invalid joint');
          check(skull[1]<neck[1]&&neck[1]<sternum[1]&&sternum[1]<pelvis[1],'inverted spine '+[i,j,peek,skull,neck,sternum,pelvis]);
          check(hypot(skull[0]-neck[0],skull[1]-neck[1])<12,'detached helmet');
          if(!peek&&!i&&!j){
           const breadth=socket(1)[0]-socket(-1)[0];
           check(breadth>21&&breadth<25&&hip(1)[0]-hip(-1)[0]<breadth,'proportions');
           check(-skull[1]>49&&-skull[1]<55&&-pelvis[1]>22,'standing height')
          }
          if(prior)joints.forEach(([x,y],k)=>check(hypot(x-prior[k][0],y-prior[k][1])<2.6,'crouch snap'));
          prior=joints;poses++
         }
        }
       }
      }
      check(arms===poses*2+200&&knees===poses*2,'missing chains');
      return poses
    }""")
    browser.close()
print(f'{result} operator, guard and civilian poses passed.')
