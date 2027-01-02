// node film4.js part every [k n]   parts: a0 (tube rider) a1 (human rider) chain tyre city
const fs=require('fs'),OUT=(process.env.OUT||'/home/claude/aisignaldaily.github.io/media/2027-01-02-moto-real/f/');fs.mkdirSync(OUT,{recursive:true});
const part=process.argv[2],ev=+process.argv[3]||1,K=+process.argv[4]||0,N=+process.argv[5]||1,small=ev>1;
const T0=1.5,STEP=1.2,stageAt=f=>Math.max(0,Math.min(9,Math.floor((f/30-T0)/STEP)+1));
const LAY=`window.LAY=n=>{const G=GAME,L=G.LOOK;if(window.LN!==n){window.LN=n;
 G.sun.visible=true;if(!window.S0)window.S0=[G.sun.intensity,G.hemi.intensity,G.hemi.color.getHex(),G.hemi.groundColor.getHex(),G.fill.intensity];
 G.sun.intensity=n>=1?S0[0]:0.0;G.hemi.intensity=n>=1?S0[1]:3.4;G.fill.intensity=n>=1?S0[4]:1.1;G.hemi.groundColor.setHex(n>=1?S0[3]:0xb8b8b8);G.sun.castShadow=n>=1;G.under.visible=n>=1;
 L.sky.value=n>=2?1:0;L.photo.value=n>=3?1:0;L.relief.value=n>=4?1:0;for(const m of G.PLANTS)m.visible=n>=5;L.grade.value=n>=9?1:0;G.bloom.enabled=n>=7;G.dustPoints.visible=n>=8;
 const seen=new Set;G.scene.traverse(o=>{const m=o.material;if(m&&m.envMapIntensity!==undefined&&!seen.has(m)){seen.add(m);if(m.userData.env0===undefined)m.userData.env0=m.envMapIntensity;if(n<7){if(m.userData.cc0===undefined)m.userData.cc0=m.clearcoat;m.envMapIntensity=m.userData.env0*0.35}else m.envMapIntensity=m.userData.env0}});}
 if(n<8)G.streaks.uniforms.uAmount.value=0};`;
(async()=>{const{b,p}=await require('./gt.js')('?film'+(part=='a0'?'&nohuman':''),small?{width:390,height:694}:{width:540,height:960});
await p.addStyleTag({content:(part=='city'?'.layer{padding-top:128px!important}#sound,#page,#note,#pads,#count{display:none!important}#hit{bottom:212px!important}':'.layer,#sound{display:none!important}')+'*{transition:none!important}'});
await p.evaluate(require('./bot2.js').replace(/let s=11;Math\.random=\(\)=>\{.*?\};/,''));await p.evaluate(LAY);
await p.evaluate(()=>{window.seed=s=>{window.SD=s;Math.random=()=>{SD=(SD*16807)%2147483647;return SD/2147483647}};seed(7);GAME.setState('grid');window.CAMS=(o)=>{window.CAM=(c,at,fx,fz,rx,rz)=>{const q=a=>[at.x+rx*a[0]+fx*a[2],a[1],at.z+rz*a[0]+fz*a[2]];c.position.set(...q(o.p));c.lookAt(...q(o.t));c.fov=o.f;if(o.r)c.rotateZ(o.r)}}});
const shot=async(name,i)=>{if(i%ev||Math.floor(i/ev)%N!=K)return;const f=OUT+name+'_'+String(i).padStart(4,'0')+'.jpg';if(fs.existsSync(f)&&!small)return;await p.evaluate(()=>{const k=SD;GAME.draw();SD=k});await p.screenshot({path:f,type:'jpeg',quality:93})};
const PRE=`(()=>{const G=GAME,m=G.me;for(let i=0;i<60*3.3;i++)G.step(1/60);window.NOCARS=()=>{for(const c of G.cars){c.g.visible=false;c.dist=-1e6}};
 window.PACK=(o,k)=>{const r=G.rivals[k];r.hp=1;r.wait=9;const t=m.dist+o.g;r.speed+=Math.max(-20,Math.min(20,((m.speed+(t-r.dist)*.8)-r.speed)*3))/60;r.aim=o.x};
 window.SETUP=(d,v,x)=>{m.dist=d;m.speed=v;m.x=x;m.heading=0;m.trail.length=0;G.race.safe=0;G.race.crash=0;for(const r of G.rivals){r.hp=1;r.down=0;r.act=null;r.speed=v;r.heading=0;r.trail.length=0;r.safe=0}};
 window.STEER=(x)=>{const w=(x-m.x)*.9-m.heading*7;G.keys.ArrowLeft=w<-.10;G.keys.ArrowRight=w>.10}})()`;
if(part[0]=='a'){await p.evaluate(PRE);await p.evaluate(()=>{SETUP(-690,33,-1);window.PK=[{g:5,x:2.6},{g:13,x:-1.8},{g:21,x:2},{g:30,x:-.5},{g:38,x:2.6}];GAME.rivals.forEach((r,k)=>{r.dist=GAME.me.dist+PK[k].g;r.x=r.aim=PK[k].x});for(let i=0;i<40;i++){NOCARS();STEER(-1);GAME.me.speed=33;PK.forEach(PACK);GAME.step(1/60)}});
 const cut=Math.ceil((T0+5*STEP)*30);                       // word 6 = the human rider
 for(let i=0;i<Math.round((T0+9*STEP+.6)*30);i++){const n=stageAt(i);await p.evaluate(([i,n])=>{const t=i/30,e=Math.min(1,t/12.9),s=Math.sin(e*Math.PI);CAMS({p:[1.25-2.5*e,1.40+.15*s,-3.2-.3*s],t:[.1-.2*e,.98,3.2],f:62,r:-GAME.me.lean*.10});PK[0].g=5-2.8*Math.min(1,t/9);PK[0].x=2.4;for(let j=0;j<2;j++){NOCARS();STEER(-.9+.8*Math.sin(t*.8));GAME.me.speed=33;PK.forEach(PACK);GAME.step(1/60)}LAY(n)},[i,n]);if(part=='a0'?i<cut:i>=cut)await shot('a',i)}}
if(part=='chain'||part=='tyre'){await p.evaluate(PRE);await p.evaluate(k=>{const G=GAME,m=G.me,C=k=='chain';SETUP(C?-335:-420,37,-1.2);window.R=G.rivals[C?0:2];G.rivals.forEach((r,i)=>{r.dist=m.dist+34+9*i;r.x=r.aim=i%2?2:-1});R.aim=R.x=C?1.0:.6;R.dist=m.dist+(C?1.5:17);G.grab(m,k);
  window.HOLD=()=>{NOCARS();if(R.down<=0){R.hp=Math.min(R.hp,.9);R.x=C?1.0:.6;R.vx=0;R.heading=0;if(C)R.dist=m.dist+1.5;else R.dist=Math.max(R.dist,m.dist+8);R.speed=m.speed}STEER(-1.2)};for(let i=0;i<14;i++){HOLD();G.step(1/60)}},part);
 const L=part=='chain'?78:72;for(let i=0;i<L;i++){await p.evaluate(([i,k])=>{const G=GAME;if(k=='chain')CAMS({p:[-.55,1.75,-4.1],t:[.75,.95,2.2],f:60});else CAMS({p:[.95,1.5,-3.2],t:[.2,.85,5],f:58});if(i==(k=='chain'?20:14))G.hit();for(let j=0;j<2;j++){HOLD();G.step(1/60)}},[i,part]);await shot(part,i)}}
if(part=='city'){await p.evaluate(()=>{for(let i=0;i<60*(+(window.CT||47));i++)BOT()});for(let i=0;i<156;i++){await p.evaluate(i=>{const G=GAME;if(i==8){G.me.item='nitro'}if(i==14)G.hit();BOT();BOT()},i);await shot('city',i)}}
await b.close()})();
