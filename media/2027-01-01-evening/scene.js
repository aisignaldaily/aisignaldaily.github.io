import * as T from 'three';
const $=id=>document.getElementById(id),clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),out3=x=>1-Math.pow(1-clamp(x),3),io=x=>{x=clamp(x);return x*x*(3-2*x)};
const back=x=>{x=clamp(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const {CH,CAP,END,HIT}=TIMING;const N=100;
const rnd=i=>{const s=Math.sin(i*127.1+3.7)*43758.5453;return s-Math.floor(s)};
const R=new T.WebGLRenderer({canvas:$('gl'),antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(1080,1920,false);
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.1;
const S=new T.Scene();S.background=new T.Color('#0b1018');S.fog=new T.Fog('#0b1018',26,60);
const cam=new T.PerspectiveCamera(40,1080/1920,.1,200);
const hemi=new T.HemisphereLight('#bcd6ff','#1a2233',1.0);S.add(hemi);
const sun=new T.DirectionalLight('#ffe9d0',2.4);sun.position.set(-8,15,9);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-9,right:9,top:9,bottom:-9,near:1,far:50});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;S.add(sun);
const rim=new T.DirectionalLight('#3DF5C8',.9);rim.position.set(10,6,-12);S.add(rim);
const lakeL=new T.PointLight('#3DF5C8',14,10,1.3);lakeL.position.set(0,2.6,2);S.add(lakeL);const redL=new T.PointLight('#ff3b3b',0,5,1.4);redL.position.set(0,1.6,.6);S.add(redL);
function rbox(w,h,d,r,b=.045){const s=new T.Shape(),x=w/2-b,y=h/2-b;r=Math.min(r,x,y);s.moveTo(-x+r,-y);s.lineTo(x-r,-y);s.quadraticCurveTo(x,-y,x,-y+r);s.lineTo(x,y-r);s.quadraticCurveTo(x,y,x-r,y);s.lineTo(-x+r,y);s.quadraticCurveTo(-x,y,-x,y-r);s.lineTo(-x,-y+r);s.quadraticCurveTo(-x,-y,-x+r,-y);
 const g=new T.ExtrudeGeometry(s,{depth:d-2*b,bevelEnabled:true,bevelThickness:b,bevelSize:b,bevelSegments:3,curveSegments:5});g.translate(0,0,-d/2+b);return g}
const std=(o={})=>new T.MeshStandardMaterial({color:'#fff',roughness:.42,metalness:.08,...o});
const P=[],M=N;
function part(g,mat,role,off){const m=new T.InstancedMesh(g,mat,M);m.frustumCulled=false;m.castShadow=role!='eye';m.receiveShadow=role!='eye';S.add(m);P.push({m,role,off});return m}
const tr=(x,y,z)=>new T.Matrix4().makeTranslation(x,y,z);
part(rbox(.66,.56,.5,.16),std(),'body',()=>tr(0,.46,0));
part(rbox(.88,.64,.62,.2),std(),'body',()=>tr(0,1.1,0));
part(rbox(.7,.42,.08,.14,.02),std({color:'#0d131b',roughness:.2}),'face',()=>tr(0,1.1,.31));
const eg=rbox(.13,.2,.04,.06,.01);
part(eg,new T.MeshBasicMaterial({toneMapped:false}),'eye',s=>tr(-.16,1.1,.365).multiply(new T.Matrix4().makeScale(1,s.blink,1)));
part(eg,new T.MeshBasicMaterial({toneMapped:false}),'eye',s=>tr(.16,1.1,.365).multiply(new T.Matrix4().makeScale(1,s.blink,1)));
const ag=rbox(.17,.52,.19,.08);ag.translate(0,-.2,0);
part(ag,std(),'body',s=>tr(-.42,.64,0).multiply(new T.Matrix4().makeRotationZ(-.18-s.arm*2.4)));
part(ag,std(),'body',s=>tr(.42,.64,0).multiply(new T.Matrix4().makeRotationZ(.18+s.arm*2.4)));
const lg=rbox(.22,.24,.3,.08);part(lg,std({color:'#39434f'}),'x',()=>tr(-.17,.12,.02));part(lg,std({color:'#39434f'}),'x',()=>tr(.17,.12,.02));
part(new T.CylinderGeometry(.022,.022,.24,8),std({color:'#8b97a4'}),'x',()=>tr(0,1.53,0));
part(new T.SphereGeometry(.085,14,10),new T.MeshBasicMaterial({toneMapped:false}),'eye',()=>tr(0,1.68,0));



const gnd=new T.Mesh(new T.CircleGeometry(40,64),std({color:'#1b2430',roughness:.9}));gnd.rotation.x=-Math.PI/2;gnd.receiveShadow=true;S.add(gnd);
const bulbM=new T.MeshBasicMaterial({color:'#ffe9a8',toneMapped:false});for(let k=0;k<44;k++){const a=k/44*Math.PI*2,b=new T.Mesh(new T.SphereGeometry(.06,8,6),bulbM);b.position.set(Math.cos(a)*9.5,2.8+Math.sin(k*1.3)*.1,Math.sin(a)*9.5);S.add(b)}
const ringM=new T.MeshBasicMaterial({transparent:true,opacity:0});

const TEAMS=20,NW=80,CS=2.6,RS=2.5;
const tc=t=>[((t%4)-1.5)*CS,(Math.floor(t/4)-2)*RS];
const SL=[[-.48,-.4],[.48,-.4],[-.48,.42],[.48,.42]];
const TA=9,TB=10,TX=6; // close-up team, bad-apple team, team that still cheats with a monitor
const RED=[...Array(20).keys()].filter(t=>![2,11,17].includes(t)); // 17 of 20 (~49/57) illustration
const mdrop=(t,t0)=>t<t0?-12:6*(1-back((t-t0)/.45));
const pieceM=new T.MeshBasicMaterial({color:'#ff9d3b',toneMapped:false});
const pcs=[0,1,2,3].map(k=>{const m=new T.Mesh(new T.BoxGeometry(.22,.22,.22),pieceM);S.add(m);return m});
const C={w:new T.Color('#f4efe6'),m:new T.Color('#3DF5C8'),r:new T.Color('#ff3b3b'),f:new T.Color('#fff'),y:new T.Color('#ffd84d'),yb:new T.Color('#ffd84d'),rb:new T.Color('#c23434')},tmp=new T.Color();
function teamRed(tm,t,c){
 if(c==0)return RED.includes(tm);
 if(c==2)return RED.includes(tm)&&t>H.alone+RED.indexOf(tm)*.08;
 if(c==3){if(!RED.includes(tm))return false;if(tm==TX)return true;return t<H.monitor+tm*.035+.35}
 return false}
function monY(tm,t,c){
 if(c==0)return -12;
 if(c==1||c==2)return -12;
 if(c==3)return mdrop(t,H.monitor-.25+tm*.035);
 if(c==5&&tm==TB)return mdrop(t,CH[5]+.15);
 return 0}
const H=HIT;
function robot(i,t,c){let x,z,tm,mon=i>=NW;
 if(mon){tm=i-NW;const p=tc(tm);x=p[0];z=p[1]-1.12}else{tm=Math.floor(i/4);const p=tc(tm),s=SL[i%4];x=p[0]+s[0];z=p[1]+s[1]}
 let red=!mon&&teamRed(tm,t,c);
 if(!mon&&c==4&&tm==TA&&i%4==0&&t>H.ignored-.05)red=true;
 if(!mon&&c==5&&tm==TB&&t>H.stronger+(i%4)*.22)red=true;
 const bad=mon&&c==5&&tm==TB;
 const s={x,z,y:Math.abs(Math.sin(t*3.1+i))*.03,ry:Math.sin(t*.7+i)*.2,arm:0,blink:((t*.6+rnd(i)*3)%2.2)<.07?.12:1,mon,bad,st:red||bad?'r':mon?'y':'m',sc:mon?1.18:1};
 if(mon){s.y=monY(tm,t,c);s.ry=0;s.arm=bad?.1+.08*Math.sin(t*6):.35+.3*Math.max(0,Math.sin(t*5+tm));if(c==4&&tm==TA&&t>H.asked-.1&&t<H.ignored)s.arm=.9+.2*Math.sin(t*8)}
 if(red&&!mon){s.arm=.1+.06*Math.sin(t*6+i)}
 if(!mon&&!red&&c>=3&&c!=5&&s.st=='m'){s.ry=Math.sin(t*.5+i)*.1}
 return s}
const dm=new T.Matrix4(),ro=new T.Matrix4(),eu=new T.Euler(),v=new T.Vector3(),q=new T.Quaternion(),scv=new T.Vector3();
const [ax,az]=tc(TA),[bx,bz]=tc(TB);
const K=[
 [[0,18.5,15],[0,0,-1],[0,14.8,11.2],[0,0,-1]],
 [[ax+.3,6.4,az+5.4],[ax,.9,az-.2],[ax+.6,5.7,az+4.6],[ax,1.0,az-.2]],
 [[-1,16,12.5],[0,0,-1],[0,14.5,11],[0,0,-1]],
 [[0,14.5,11],[0,0,-1],[1,13.5,10.5],[0,0,-1]],
 [[ax-2.6,6.6,az+4.6],[ax,1.0,az-.6],[ax+2.3,5.8,az+4.3],[ax,1.1,az-.6]],
 [[bx+.6,6.8,bz+5.2],[bx,1.0,bz-.6],[bx,6.0,bz+4.3],[bx,1.1,bz-.6]],
 [[ax,5.6,az+4.4],[ax,1.0,az-.5],[0,13.5,11.5],[0,0,-1]],
 [[-1,13,11],[0,0,-1],[0,12,10],[0,0,-1]]];
function camera(t,n,c){const a=CH[n],b=CH[n+1],k=K[c];let u=io((t-a)/(b-a));const l=(p,q)=>p.map((x,i)=>x+(q[i]-x)*u);
 let p=l(k[0],k[2]),g=l(k[1],k[3]);if(c==7){const an=(t-a)*.12;p=[Math.sin(an)*11-1,12.5-(t-a)*.2,Math.cos(an)*11]}
 let sh=(c==3&&t>H.humans&&t<H.humans+.3)?Math.sin(t*90)*.05:0;cam.position.set(p[0]+Math.sin(t*.8)*.06+sh,p[1]+Math.sin(t*.6)*.04,p[2]);cam.lookAt(...g)}
const fly=RED.map(tm=>{const m=new T.Mesh(new T.BoxGeometry(.32,.32,.32),pieceM);S.add(m);return {m,tm}});
function draw(t,c){
 fly.forEach(({m,tm},j)=>{m.visible=c==0;if(!m.visible)return;const p=tc(tm),ph=((t*.9+j*.37)%1),k=Math.floor(t*.9+j*.37)%4,a=SL[k],b=SL[(k+1)%4];
  m.position.set(p[0]+a[0]+(b[0]-a[0])*ph,1.75+Math.sin(ph*Math.PI)*.7,p[1]+a[1]+(b[1]-a[1])*ph);m.rotation.set(t*3+j,t*2,0)});
 for(let i=0;i<M;i++){const s=robot(i,t,c);eu.set(0,s.ry,0);ro.compose(v.set(s.x,s.y,s.z),q.setFromEuler(eu),scv.set(s.sc,s.sc,s.sc));
  for(const p of P){dm.multiplyMatrices(ro,p.off(s));p.m.setMatrixAt(i,dm);
   if(p.role=='body')tmp.copy(s.bad?C.rb:s.mon?C.yb:C.w);else if(p.role=='eye')tmp.copy(s.st=='r'?C.r:s.st=='y'?C.y:C.m);else tmp.copy(C.f);p.m.setColorAt(i,tmp)}}
 for(const p of P){p.m.instanceMatrix.needsUpdate=true;p.m.instanceColor.needsUpdate=true}
 ringM.opacity=0;redL.intensity=0;redL.position.set(bx,1.8,bz-.4);lakeL.position.set(0,3,1);
 pcs.forEach((m,k)=>{const s=SL[k];const on=c==1&&t>H.piece-.2;m.visible=on;if(!on)return;const u=out3((t-H.teamwork+.15)/.45);
  m.position.set(ax+s[0]*(1-u),2.0+.08*Math.sin(t*4+k)-u*.3,az+s[1]*(1-u)+u*.7);m.rotation.set(t*1.3+k,t*1.1,0);m.scale.setScalar(u>.98?1.6:1)});
}
function tagAt(id,X,Y,on){const e=$(id);e.style.opacity=on;e.style.left=Math.max(30,Math.min(X-e.offsetWidth/2,1050-e.offsetWidth))+'px';e.style.top=(Y-e.offsetHeight/2)+'px'}
const prj=(x,y,z)=>{const p=new T.Vector3(x,y,z).project(cam);return [(p.x+1)/2*1080,(1-p.y)/2*1920]};
function pose(id,t0,t1,t,{x,y,rot=0,from=1.35,dur=.36,dx=0}){const e=$(id);let o=t<t0?0:clamp((t-t0)/.1);o*=1-clamp((t-t1)/.14);e.style.opacity=o;if(!o)return;const s=from+(1-from)*back((t-t0)/dur);
 e.style.left=(x-e.offsetWidth/2+dx*(1-out3((t-t0)/.35)))+'px';e.style.top=(y-e.offsetHeight/2+Math.sin(t*2.3+y)*6)+'px';e.style.transform=`scale(${s}) rotate(${rot+Math.sin(t*1.7+y)*.6}deg)`}
function head(id,t0,t1,t){const e=$(id),o=(t0<0?1:clamp((t-t0)/.12))*(1-clamp((t-t1)/.12));e.style.opacity=o;e.style.transform=`translate(${(1-out3(t0<0?1:(t-t0)/.35))*-90}px,${Math.sin(t*2)*4}px)`}
const BIT=["..XXXX..",".X....X.","X.X..X.X","X......X",".XXXXXX.","..X..X..","XXXXXXXX","X.XXXX.X"];
$('bit').innerHTML=BIT.map((r,y)=>[...r].map((ch,x)=>ch=='X'?`<rect x="${x}" y="${y}" width="1" height="1" fill="#f3f5f7"/>`:'').join('')).join('')+'<rect x="2" y="2" width="1" height="1" fill="#3DF5C8"/><rect x="5" y="2" width="1" height="1" fill="#3DF5C8"/>';
const SRC='Source: Rios-Sialer et al. (SPAR, Geodesic Research), arXiv 2612.33157,<br>Dec 2026 · Our 3D illustration, made with code';
window.seek=async function(t){let n=0;CH.forEach((x,k)=>{if(t>=x&&k<5)n=k});const c=[0,3,4,6,7][n];
 camera(t,n,c);draw(t,c);R.render(S,cam);
 $('lab').innerHTML=n==4?'Voice: AI-generated · 3D made with code':SRC;
 $('bit').style.transform=`translateY(${Math.sin(t*3)*6}px) rotate(${Math.sin(t*2)*5}deg)`;
 head('h0',-1,CH[1]-.12,t);pose('s0',H.monitor-.1,H.two-.2,t,{x:540,y:760,rot:-2,from:2});
 {let mon=t>H.two-.08;$('ctw').textContent=mon?'2 / 42':'49 / 57';$('ctw').style.color=mon?'#0f8f6f':'#d62a2a';$('ctl').textContent=mon?'WITH A HALL MONITOR':'NO HALL MONITOR';$('ctl').className=mon?'lb':'lb r';$('ctt').textContent=mon?'TEAMS GOT AWAY WITH IT':'TEAMS CHEATED';}
 pose('ct',CH[1]+.05,CH[2]-.1,t,{x:540,y:540,rot:t>H.two?-1.5:1.5,dx:200,from:t>H.two-.08&&t<H.two+.35?1.15:1.35});
 pose('s2',H.humans-.1,CH[2]-.1,t,{x:540,y:830,rot:-3,from:2});
 pose('q4',H.asked-.25,CH[3]-.1,t,{x:540,y:490,rot:-1.5,dx:-200});
 pose('c4',H.nosrc-.1,CH[3]-.1,t,{x:620,y:1120,rot:2,dx:150});
 pose('c6',CH[3]+.05,CH[4]-.1,t,{x:540,y:510,rot:-1.5,dx:-200});
 pose('nx',CH[4]+.06,END+1,t,{x:540,y:600,rot:1.5});
 {let i=CAP.length-1;while(i>0&&t<CAP[i][0][0]-.02)i--;const Q=CAP[i],nx=CAP[i+1]?CAP[i+1][0][0]:END;const show=t>=Q[0][0]-.02&&t<Math.min(nx,Q[Q.length-1][0]+.85);let k=0;Q.forEach((w,j)=>{if(t>=w[0])k=j});$('cap').innerHTML=show?'<div>'+Q.map((w,j)=>`<b class="${j==k?'on':''}">${w[1]}</b>`).join(' ')+'</div>':''}
 {let p=prj(ax,2.5,az-1.12);tagAt('tM',p[0],Math.max(p[1],860),(n==2)?1:0)}
 let wx=-900;[CH[2],CH[3]].forEach(x=>{const z=(t-(x-.2))/.4;if(z>=0&&z<=1)wx=-700+2500*z});$('wipe').style.left=wx+'px';
};
await Promise.all(['40px Anton','40px InterB','40px InterM'].map(f=>document.fonts.load(f)));await seek(0);window.READY=true;
