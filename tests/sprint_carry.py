"""Check the projected sprint carry, shoulder transfer, load and wall clearance."""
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
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.evaluate("""()=>{
      function check(ok,msg){if(!ok)throw Error(msg)}
      function close(a,b){return Math.abs(a-b)<1e-5}
      function setup(i,muzzle=0,sight=0,grip=0){
        kit=[i%4,i%2,muzzle,sight,grip,1,0,0];issueKit();
        if(i>=4){switchTo(1);tickGear(2)}
        Object.assign(gun,{ready:-1,pace:1.45,transfer:0,carryRoom:1});
        Object.assign(p,{x:1600,y:2300,a:0,forward:1.45,phase:0});
        keys={KeyW:true,ShiftLeft:true}
      }
      op=0;reset();mode('live');muted=true;solid=[];enemies=[];
      const draw=heldWeapon,stroke=line,ellipse=oval;
      let rig,hands,elbows;
      heldWeapon=(arm,profile,g,yaw,loading)=>{
        if(arm===weapon)rig={g,yaw};
        draw(arm,profile,g,yaw,loading)
      };
      line=(x,y,u,v,color,width)=>{
        if(color==='#596554'&&width===10)elbows.push([x,y,u,v]);
        stroke(x,y,u,v,color,width)
      };
      oval=(x,y,w,h,color)=>{
        if(color==='#303a38'&&w===3.5)hands.push([x,y]);
        ellipse(x,y,w,h,color)
      };
      function frameCheck(){
        hands=[];elbows=[];rig=null;
        operator(p,weaponOrigin());
        const pose=sprintPose(1,sprintLoad()),tag=weapon.name+' / '+gun.transfer;
        check(pose.height>42&&pose.height<48&&pose.y>16&&pose.y<30,'chest '+tag);
        check(hands.length===2&&elbows.length===2,'missing limb '+tag);
        for(const [j,[sx,sy,x,y]] of elbows.entries()){
          const [hx,hy]=hands[j];
          // Crossing to the left shoulder brings the elbows in front of
          // the vest. Check each segment against its actual rig length.
          check(hypot(x-sx,y-sy)<17.01&&hypot(hx-x,hy-y)<18.01,'stretched arm '+tag);
          check(hy<-35,'low hand '+tag)
        }
        if(weapon.name==='Rook')return;
        const {g,yaw}=rig,grip=g(pose.pivot),tip=g(weaponReach());
        check(close(yaw,lampBearing()-p.a),'lamp alignment '+tag);
        check(tip[1]<grip[1]&&grip[1]<-42,'dropped muzzle '+tag);
        // The two rows of a rigid orthographic projection are orthonormal.
        // A shortened barrel or sheared receiver fails this even mid-stride.
        const axes=[g(pose.pivot+1),g(pose.pivot,1),g(pose.pivot,0,1)];
        const dot=(i,j)=>axes.reduce((n,a)=>n+(a[i]-grip[i])*(a[j]-grip[j]),0);
        check(close(dot(0,0),1)&&close(dot(1,1),1)&&close(dot(0,1),0),'flat weapon '+tag);
        const profile=weaponProfile(weapon);
        const support=slot?g(31,-2,-5):weapon.grip?
          g(profile.start+profile.unit*profile.grip[0],-2,(-profile.grip[1]-4)*.18):
          g(min(32,weapon.len-11),-2,-2.5);
        const trigger=slot?g(29,2,-5):g(12,2,-4);
        for(const [i,point] of [support,trigger].entries())
          check(point.every((x,j)=>close(x,hands[i][j])),'detached glove '+tag)
      }
      for(let i=0;i<6;i++)for(let grip=0;grip<(i<4?3:1);grip++){
        setup(i,grip===1?1:0,grip,grip);
        for(const side of (i<4?[0,.25,.5,.75,1]:[0]))for(let j=0;j<8;j++){
          gun.transfer=side;p.phase=j*PI/4;
          for(const angle of [0,PI/2,PI,-PI/2]){
            p.forward=1.45*cos(angle);p.right=1.45*sin(angle);frameCheck()
          }
        }
      }
      setup(0);const base=sprintLoad();
      expend(p);check(sprintLoad()<base,'ammo mass');
      setup(0,1,2,1);check(sprintLoad()>base,'fittings');
      setup(3,1,2,1);
      for(const side of [1,-1]){
        gun.transfer=side===1?0:1;
        solid=[{x:p.x-(side===1?32:-24),y:p.y-100,w:8,h:120,type:'wall'}];
        handlingStep(1/120);
        const t=sprintAmount(),pose=sprintPose(t,sprintLoad());
        check(t>0&&t<1&&inspectionClear(pose.x,pose.y,pose.yaw,20),'wall clearance');
        solid=[];for(let j=0;j<60;j++)handlingStep(1/120);
        check(sprintAmount()===1,'return from wall')
      }
    }""")
    assert not errors, errors
    browser.close()
    print("Six sprint poses, grip contact, rigid projection, weapon mass and wall clearance passed.")
