"""Check the packed weapon models at rest and during reloads."""
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    game = Path(__file__).resolve().parents[1] / "index.html"
    page.route("http://localhost/", lambda route: route.fulfill(path=game))
    page.goto("http://localhost/")
    page.evaluate("""()=>{
      reset();
      const guard=enemies[0],original=c,sheet=document.createElement('canvas');
      sheet.width=320;sheet.height=240;c=sheet.getContext('2d');
      function render(actor){
        c.clearRect(0,0,320,240);
        c.save();c.translate(160,180);c.scale(2,2*pitch());c.translate(-actor.x,-actor.y);
        operator(actor,actor===p?weaponOrigin():undefined);
        c.restore();
        return sheet.toDataURL()
      }
      function check(ok,msg){if(!ok)throw Error(msg)}
      try{
        // Capture the helmet transform while keeping breathing and posture fixed.
        const gradient=c.createRadialGradient;
        let helmet;
        c.createRadialGradient=function(...args){
          if(args[5]===12)helmet=this.getTransform().toString();
          return gradient.apply(this,args)
        };
        function headPose(){
          helmet=null;
          operator(p,weaponOrigin());
          check(helmet,'missing helmet');
          return helmet
        }
        for(const side of [0,1])for(let i=0;i<4;i++){
          gun.transfer=side;kit[0]=i;kit[1]=i%2;issueKit();
          const rest=headPose();
          for(const target of [1,0]){
            switchTo(target);
            for(const phase of [.15,.5,.85,1]){
              swap=swapLength*(1-phase);
              check(headPose()===rest,'helmet shifted during swap')
            }
            for(const phase of [.1,.4,.75,1]){
              reload=weapon.load*(1-phase);
              check(headPose()===rest,'helmet shifted during reload')
            }
          }
        }
        c.createRadialGradient=gradient;
        // Sample both arms during the handoff between sling and holster.
        const solve=swapElbow;
        const project=visibleElbow;
        // The outline strokes capture actual paint order, including the
        // elbow overlap that cannot be checked from joint angles alone.
        const stroke=line;
        const outlines=[];
        let joint;
        line=function(x,y,u,v,color,width){
          if(joint&&color==='#090f12'&&((width===10&&x===joint[0]&&y===joint[1])||
             (width===12&&u===joint[0]&&v===joint[1])))outlines.push(width);
          stroke(...arguments)
        };
        let samples=0;
        swapElbow=(shoulder,hand,side,depth)=>{
          const elbow=solve(shoulder,hand,side,depth);
          check(side*(elbow[0]-shoulder[0])>=1.49,'elbow folded into vest');
          check(elbow.every(Number.isFinite)&&hand.every(Number.isFinite),'invalid swap pose');
          return elbow
        };
        visibleElbow=(shoulder,hand,pose,weight)=>{
          const elbow=project(shoulder,hand,pose,weight);
          joint=elbow;
          // Measure the visible angle at the elbow on both sides.
          const ax=shoulder[0]-elbow[0],ay=shoulder[1]-elbow[1];
          const bx=hand[0]-elbow[0],by=hand[1]-elbow[1];
          const cosine=(ax*bx+ay*by)/(Math.hypot(ax,ay)*Math.hypot(bx,by));
          check(weight<1||cosine<=.5,'folded forearm '+[cosine,shoulder,hand,elbow,swap/swapLength]);
          samples++;
          return elbow
        };
        for(const side of [0,1])for(let i=0;i<4;i++)for(let j=0;j<2;j++)for(const duck of [0,1]){
          gun.transfer=side;
          kit[0]=i;kit[1]=j;kit[4]=i%3;issueKit();
          p.duck=duck;
          for(const target of [1,0]){
            switchTo(target);
            for(let frame=0;frame<48;frame++){
              swap=swapLength*(1-frame/48);
              joint=null;outlines.length=0;
              operator(p,weaponOrigin());
              const draw=target?frame/48:1-frame/48;
              if(draw>=.15&&draw<=.78)
                check(outlines.join()==='10,12,10,12','forearm over sleeve during reach');
              if(draw<.08||draw>.85)
                check(outlines.join()==='12,10,12,10','wrong arm order in ready pose')
            }
            swap=0
          }
        }
        check(samples===2*4*2*2*2*48*2,'missing arm samples');
        swapElbow=solve;visibleElbow=project;
        // Feet also use outline strokes. The last four are the two arms.
        line=function(x,y,u,v,color,width){
          if(color==='#090f12'&&(width===10||width===12))outlines.push(width);
          stroke(...arguments)
        };
        for(let i=0;i<4;i++)for(const duck of [0,1]){
          kit[0]=i;kit[1]=i%2;issueKit();p.duck=duck;
          for(const target of [1,0]){
            switchTo(target);swap=0;
            for(const phase of [.06,.28,.37,.41,.57,.8]){
              reload=weapon.load*(1-phase);
              outlines.length=0;
              operator(p,weaponOrigin());
              const pickup=phase>=.28&&phase<=.41;
              check(outlines.slice(-4).join()===(pickup?'10,12,12,10':'12,10,12,10'),
                    weapon.name+' reload sleeve order at '+phase)
            }
            reload=0
          }
        }
        for(const loadout of guardKits)for(const duck of [0,1]){
          guard.loadout=loadout;guard.duck=duck;
          for(const a of [0,1.4,PI,-1.4]){
            guard.a=p.a+a;
            const cycles=loadout.gun.pellets?3:1;
            for(let i=0;i<cycles;i++)for(const t of [.32,.62]){
              guard.reload=loadout.gun.load*(cycles-i-t);
              outlines.length=0;
              operator(guard);
              const sleeves=outlines.slice(-4);
              // In profile the far arm is painted first.
              if(sin(a)<-.65)sleeves.push(...sleeves.splice(0,2));
              check(sleeves.join()===(t<.4?'10,12,12,10':'12,10,12,10'),
                    loadout.gun.name+' guard reload at '+[a,duck,i,t])
            }
          }
        }
        gun.transfer=0;guard.reload=guard.duck=0;
        line=stroke;
        p.duck=0;
        guard.a=p.a+2.2;
        const reference=render(guard);
        for(let i=0;i<4;i++){
          kit[0]=i;
          const variants=new Set();
          for(let m=0;m<3;m++)for(let s=0;s<3;s++)for(let g=0;g<3;g++){
            kit[2]=m;kit[3]=s;kit[4]=g;issueKit();
            const profile=weaponProfile(weapon);
            check(Math.abs(profile.start+profile.end*profile.unit-weaponReach())<1e-6,'muzzle alignment');
            const {sight,grip,muzzle,rail,end,trim}=profile;
            check(sight[1]<0&&grip[1]>0&&sight[0]<grip[0]&&grip[0]<rail&&
                  rail<muzzle[0]&&muzzle[0]<end,'misplaced fitting');
            check(!!profile.lens===!!s,'wrong optic');
            check(trim.length&&[...profile.parts,...trim].every(({color,xy})=>
              gunColors[color]&&xy.every((v,j)=>Number.isFinite(v)&&(j%2||v<=end))),
              'invalid surface or geometry beyond muzzle');
            c.clearRect(0,0,320,240);
            drawWeapon(weapon,160,120,280);
            variants.add(sheet.toDataURL());
            c.clearRect(0,0,320,240);
            operator(p,weaponOrigin())
          }
          check(variants.size===27,'missing attachment variant')
        }
        check(render(guard)===reference,'player kit changed guard');
        for(const loadout of guardKits){
          guard.loadout=loadout;
          for(const a of [0,1.4,2.45,PI,-1.4]){guard.a=p.a+a;render(guard)}
        }
        // Compare the painted gloves with the mount projected by the weapon
        // renderer. The far arm can be drawn before or after the rifle.
        const drawModel=heldWeapon,drawOval=oval,gloves=[];
        let contact;
        heldWeapon=function(w,profile,project){
          if(profile.rail&&w.grip){
            const [x,y]=profile.grip;
            contact=project(profile.start+x*profile.unit,-2,(-y-4)*.18)
          }
          drawModel(...arguments)
        };
        oval=function(x,y,w,h,color){
          if(w===3.5&&h===3.2&&color==='#303a38')gloves.push([x,y]);
          drawOval(...arguments)
        };
        function checkGrip(actor){
          contact=null;gloves.length=0;
          operator(actor,actor===p?weaponOrigin():undefined);
          check(contact&&gloves.some(([x,y])=>Math.hypot(x-contact[0],y-contact[1])<1e-5),
                'support glove left the grip')
        }
        for(let i=0;i<4;i++)for(const grip of [1,2]){
          kit[0]=i;kit[4]=grip;issueKit();
          for(const side of [0,1])for(const peek of [-15,0,15])for(const lift of [0,1]){
            gun.transfer=side;p.peek=peek;p.checkAge=.87*lift;p.checkLift=lift;
            checkGrip(p)
          }
        }
        for(const loadout of guardKits)if(loadout.gun.grip){
          guard.loadout=loadout;
          for(const a of [0,1.4,PI,-1.4]){
            guard.a=p.a+a;checkGrip(guard)
          }
        }
        heldWeapon=drawModel;oval=drawOval;
        gun.transfer=p.peek=0;
        kit[1]=1;issueKit();switchTo(1);swap=0;
        for(const duck of [0,1]){
          p.duck=duck;ammo=0;reload=0;
          const closed=render(p);
          ammo=6;
          check(render(p)===closed,'rounds visible in closed Rook');
          reload=weapon.load*.32;
          check(render(p)!==closed,'missing reload pose')
        }
        for(let i=0;i<2;i++){
          kit[1]=i;reset('range');mode('live');
          const shoulder=weaponOrigin().offset;
          switchTo(1);swap=0;
          const aim=frameAim(.01);
          check(aim.origin.offset===shoulder&&aim.body===enemies[2],'sidearm alignment');
          shoot();
          const round=shots[0];
          check(round.x===aim.origin.x,'muzzle / laser mismatch');
          for(let j=0;j<30;j++)advanceRounds(1/120);
          check(aim.body.holes.length===1,'missed aimed plate');
          solid.push({x:p.x+8,y:p.y-40,w:22,h:60,type:'wall'});
          const tucked=weaponOrigin(.01);
          check(tucked.offset<=5&&tucked.x<p.x+8,'sidearm crossed wall')
        }
      }finally{c=original}
    }""")
    browser.close()
    print("108 primary variants, grip contact, guard equipment, muzzle lengths and Rook poses passed.")
