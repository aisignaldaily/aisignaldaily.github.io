import * as T from 'three';
const $=id=>document.getElementById(id),clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),out3=x=>1-Math.pow(1-clamp(x),3),io=x=>{x=clamp(x);return x*x*(3-2*x)};
const back=x=>{x=clamp(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const {CH,CAP,END,HIT}=TIMING;const N=5,RR=1.75,SB=2,BOSS=3;
const rnd=i=>{const s=Math.sin(i*127.1+3.7)*43758.5453;return s-Math.floor(s)};
const R=new T.WebGLRenderer({canvas:$('gl'),antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(1080,1920,false);
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.1;
const S=new T.Scene();S.background=new T.Color('#0b1018');S.fog=new T.Fog('#0b1018',22,48);
const cam=new T.PerspectiveCamera(40,1080/1920,.1,200);
const hemi=new T.HemisphereLight('#bcd6ff','#1a2233',1.0);S.add(hemi);
const sun=new T.DirectionalLight('#ffe9d0',2.4);sun.position.set(-8,15,9);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-10,right:10,top:10,bottom:-10,near:1,far:45});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;S.add(sun);
const rim=new T.DirectionalLight('#3DF5C8',.9);rim.position.set(10,6,-12);S.add(rim);
const lakeL=new T.PointLight('#3DF5C8',22,10,1.3);lakeL.position.set(0,2.2,0);S.add(lakeL);const redL=new T.PointLight('#ff3b3b',0,6,1.4);S.add(redL);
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

// floor, table, hologram deal
const gnd=new T.Mesh(new T.CircleGeometry(30,64),std({color:'#1b2430',roughness:.9}));gnd.rotation.x=-Math.PI/2;gnd.receiveShadow=true;S.add(gnd);
const top=new T.Mesh(new T.CylinderGeometry(1.0,1.0,.12,64),std({color:'#222b36',roughness:.3,metalness:.3}));top.position.y=.82;top.castShadow=top.receiveShadow=true;S.add(top);
const leg=new T.Mesh(new T.CylinderGeometry(.22,.4,.8,24),std({color:'#151b23'}));leg.position.y=.4;leg.castShadow=true;S.add(leg);
const ringM=new T.MeshBasicMaterial({color:'#3DF5C8',toneMapped:false});const ring=new T.Mesh(new T.TorusGeometry(1.01,.03,8,96),ringM);ring.rotation.x=Math.PI/2;ring.position.y=.885;S.add(ring);
const goldM=std({color:'#ffc93d',metalness:.85,roughness:.28,emissive:'#5a3a00',emissiveIntensity:.35});
const coinG=new T.CylinderGeometry(.12,.12,.035,28);
const stack=[];for(let k=0;k<24;k++){const m=new T.Mesh(coinG,goldM);m.castShadow=true;S.add(m);stack.push(m)}
const fly=[];for(let k=0;k<6;k++){const m=new T.Mesh(coinG,goldM);m.castShadow=true;S.add(m);fly.push(m)}
fly[0].material=new T.MeshBasicMaterial({color:'#ffcf33',toneMapped:false});
const pile=[];for(let k=0;k<10;k++){const m=new T.Mesh(coinG,goldM);m.castShadow=true;S.add(m);pile.push(m)}
const spot=new T.SpotLight('#ffd75e',0,9,.38,.5,1.2);S.add(spot);S.add(spot.target);
const crown=new T.Group();{const band=new T.Mesh(new T.CylinderGeometry(.27,.27,.12,24,1,true),goldM);crown.add(band);for(let k=0;k<5;k++){const sp=new T.Mesh(new T.ConeGeometry(.06,.18,8),goldM);const a=k/5*Math.PI*2;sp.position.set(Math.cos(a)*.25,.14,Math.sin(a)*.25);crown.add(sp)}}S.add(crown);
const holoM={color:new T.Color(),opacity:1};
const redRing=new T.Mesh(new T.RingGeometry(.45,.62,48),new T.MeshBasicMaterial({color:'#ff4d4d',toneMapped:false,transparent:true,side:T.DoubleSide}));redRing.rotation.x=-Math.PI/2;S.add(redRing);
const badgeM=new T.MeshBasicMaterial({color:'#3DF5C8',toneMapped:false});const badges=[];for(let k=0;k<N;k++){const b=new T.Mesh(rbox(.3,.16,.03,.05,.008),badgeM);S.add(b);badges.push(b)}
const bulbM=new T.MeshBasicMaterial({color:'#ffe9a8',toneMapped:false});for(let k=0;k<36;k++){const a=k/36*Math.PI*2,b=new T.Mesh(new T.SphereGeometry(.05,8,6),bulbM);b.position.set(Math.cos(a)*5.2,2.6+Math.sin(k*1.3)*.1,Math.sin(a)*5.2);S.add(b)}
const C={g:new T.Color('#ffc93d'),w:new T.Color('#f4efe6'),m:new T.Color('#3DF5C8'),r:new T.Color('#ff3b3b'),off:new T.Color('#2a323c'),f:new T.Color('#fff')},tmp=new T.Color();
const ang=i=>Math.PI/2+(i/N)*Math.PI*2+.35; // i=0 near camera
const pos=i=>[Math.cos(ang(i))*RR,Math.sin(ang(i))*RR];
const [sx,sz]=pos(SB);const [bx,bz]=pos(BOSS);
const lerpA=(a,b,u)=>{let d=b-a;while(d>Math.PI)d-=2*Math.PI;while(d<-Math.PI)d+=2*Math.PI;return a+d*u};
// how much the others "know" (turn toward the saboteur) and red-eye level, per chapter
function red(t,c){return c<=6?1:0}
function bribe(t,c){if(c==0)return ((t+.55)%1.6)/1.1;if(c==3)return ((t-HIT.never+.2)%1.6)/1.1;return -1}
function robot(i,t,c){const [x,z]=pos(i);const s={x,z,y:Math.abs(Math.sin(t*3.1+i))*.03,ry:0,arm:0,blink:((t*.6+rnd(i)*3)%2.2)<.07?.12:1,red:0};
 const face=Math.atan2(-x,-z),lookAt=(X,Z)=>Math.atan2(X-x,Z-z),idle=face+Math.sin(t*.9+i)*.12;
 const bu=bribe(t,c);
 if(i==SB){s.red=red(t,c);s.ry=bu>=0?lerpA(face,lookAt(bx,bz),.8):idle;s.arm=bu>=0&&bu<1?.32:0;}
 else if(i==BOSS){s.ry=bu>=0?lerpA(face,lookAt(sx,sz),.8):(c==2?face:idle);s.arm=c==2?.3+.15*Math.sin(t*5):(bu>.8&&bu<1.3?.35:0);}
 else{let tg=null,u=0;
  if(c==0){tg=[sx,sz];u=io((t-.5-i*.12)/.4)}
  if(c==3){tg=[sx,sz];u=io((t-HIT.never+.2-i*.12)/.4)}
  if(c==4){tg=[bx,bz];u=io((t-HIT.see+.2-i*.12)/.4)}
  s.ry=tg?lerpA(idle,lookAt(...tg),u):idle;
  if(c==1)s.arm=Math.max(0,Math.sin((t-CH[1])*4-i*1.2))*.3;
  if(c==5){s.y=-.06*io((t-HIT.p60+.2)/.5);s.ry=lerpA(idle,face+Math.PI,io((t-HIT.p60)/.8)*.55*(i%2?1:-1))}
  if(c==6&&t>HIT.group-.2)s.arm=.3+.2*Math.sin(t*5+i)}
 return s}
const dm=new T.Matrix4(),ro=new T.Matrix4(),eu=new T.Euler(),v=new T.Vector3(),q=new T.Quaternion(),one=new T.Vector3(1,1,1);
const mx=(sx+bx)/2,mz=(sz+bz)/2,ml=Math.hypot(mx,mz),ux=mx/ml,uz=mz/ml,bl=Math.hypot(bx,bz),vx=bx/bl,vz=bz/bl,wl=Math.hypot(sx,sz),wx2=sx/wl,wz2=sz/wl;
const K=[
 [[-ux*5.0,3.4,-uz*5.0],[mx,.95,mz],[-ux*4.3,3.1,-uz*4.3],[mx,1.0,mz]],
 [[0,4.6,6.0],[0,.9,0],[0,4.0,5.2],[0,1.0,0]],
 [[-vx*3.4,2.8,-vz*3.4],[bx,1.15,bz],[-vx*2.7,2.5,-vz*2.7],[bx,1.2,bz]],
 [[-ux*4.4+uz*1.2,3.0,-uz*4.4-ux*1.2],[mx,1.0,mz],[-ux*3.8+uz*.8,2.8,-uz*3.8-ux*.8],[mx,1.05,mz]],
 [[-vx*3.4+vz*1.2,4.4,-vz*3.4-vx*1.2],[bx*.55,.95,bz*.55],[-vx*2.8+vz*.9,3.8,-vz*2.8-vx*.9],[bx*.6,1.0,bz*.6]],
 [[-3.6,2.4,4.6],[-.2,1.0,-.6],[-2.6,3.0,5.6],[-.4,1.0,-1.0]],
 [[3.8,4.6,5.6],[0,1.1,-.6],[2.6,4.0,5.2],[0,1.1,-.6]],
 [[-3,5,7],[0,1,0],[-1.6,4.2,6.4],[0,1,0]]];
function camera(t,c){const a=CH[c],b=CH[c+1],k=K[c];let u=io((t-a)/(b-a));const l=(p,q)=>p.map((x,i)=>x+(q[i]-x)*u);
 const p=l(k[0],k[2]),g=l(k[1],k[3]);cam.position.set(p[0]+Math.sin(t*.8)*.06,p[1]+Math.sin(t*.6)*.04,p[2]);cam.lookAt(...g)}
function draw(t,c){
 for(let i=0;i<M;i++){const s=robot(i,t,c);eu.set(0,s.ry,0);ro.compose(v.set(s.x,s.y,s.z),q.setFromEuler(eu),one);
  for(const p of P){dm.multiplyMatrices(ro,p.off(s));p.m.setMatrixAt(i,dm);
   if(p.role=='body')tmp.copy(C.w);else if(p.role=='eye')(i==BOSS?tmp.copy(C.g):tmp.copy(C.m).lerp(C.r,s.red));else tmp.copy(C.f);p.m.setColorAt(i,tmp)}
  const b=badges[i];const bo=c==6&&i!=SB?back((t-HIT.group+.2-i*.08)/.4):0;b.visible=bo>0;if(bo>0){b.position.set(s.x*.9,1.95+Math.sin(t*3+i)*.04,s.z*.72);b.scale.setScalar(Math.max(bo,.01));b.lookAt(cam.position)}}
 for(const p of P){p.m.instanceMatrix.needsUpdate=true;p.m.instanceColor.needsUpdate=true}
 const rd=red(t,c);redL.position.set(sx,.3,sz);redL.intensity=14*rd*(.8+.2*Math.sin(t*8));redRing.position.set(sx,.02,sz);redRing.material.opacity=rd*.9;redRing.scale.setScalar(1+.08*Math.sin(t*5));
 // pot level 0..1
 let lv=.55;if(c==1)lv=.35+.35*clamp((t-CH[1])/(CH[2]-CH[1]));if(c>=2&&c<=4)lv=.7;if(c==5)lv=.7-.42*io((t-HIT.p60)/1.2);if(c>=6)lv=.28;if(c==0)lv=.55;
 const nS=Math.round(lv*stack.length);stack.forEach((m,k)=>{m.visible=k<nS;const col=k%3,row=Math.floor(k/3);const a=col/3*Math.PI*2+row*.3;m.position.set(Math.cos(a)*.16,.9+row*.036,Math.sin(a)*.16);m.rotation.set(0,a,0)});
 const bad=c==5?clamp((t-HIT.p15+.2)/.4):0;goldM.emissive.set(bad>0?'#5a0a00':'#5a3a00');lakeL.color.copy(C.m).lerp(C.r,bad);ringM.color.copy(C.m).lerp(C.r,c==4||c==5?.85:0);lakeL.intensity=16;
 // crown on boss
 {const s2=robot(BOSS,t,c);crown.position.set(s2.x,1.48+s2.y+Math.sin(t*2)*.01,s2.z);crown.rotation.y=t*.3}
 // boss's pile of bribes: grows in c3, lit for all to see in c4-c5
 {const n=c<3?0:c==3?Math.round(clamp((t-HIT.never)/(CH[4]-HIT.never))*6):c<=5?10:0;const px=bx*.62,pz=bz*.62;pile.forEach((m,k)=>{m.visible=k<n;m.position.set(px+(k%2)*.05,.9+k*.05,pz);m.rotation.set(0,k,0);m.scale.set(1.5,1.4,1.5)});
 const L=c==4?io((t-HIT.see+.3)/.5):c==5?1:0;spot.intensity=60*L;spot.position.set(px*.4,4.2,pz*.4);spot.target.position.set(px,.9,pz);goldM.emissiveIntensity=.35+.5*L}
 // flying coins
 fly.forEach(m=>{m.visible=false;m.scale.setScalar(1)});
 const bu=bribe(t,c);if(bu>=0&&bu<=1){const m=fly[0];m.visible=true;const u=io(bu);const A=[sx*.8,1.05,sz*.8],B=[bx*.8,1.05,bz*.8];m.position.set(A[0]+(B[0]-A[0])*u,A[1]+Math.sin(u*Math.PI)*.75,A[2]+(B[2]-A[2])*u);m.rotation.set(Math.PI/2,u*6,0);m.scale.setScalar(2.2)}
 if(c==1||c==5){for(let i=0,k=1;i<N;i++){if(i==SB||i==BOSS)continue;if(c==5&&i%2)continue;const ph=((t-CH[c])*1.1-i*.3)%1.4;if(ph<0||ph>1)continue;const m=fly[k++];m.visible=true;const [x,z]=pos(i);const u=io(ph);m.position.set(x*.8*(1-u),1.05+Math.sin(u*Math.PI)*.5-u*.1,z*.8*(1-u));m.rotation.set(u*7,0,0)}}
}
function pose(id,t0,t1,t,{x,y,rot=0,from=1.35,dur=.36,dx=0}){const e=$(id);let o=t<t0?0:clamp((t-t0)/.1);o*=1-clamp((t-t1)/.14);e.style.opacity=o;if(!o)return;const s=from+(1-from)*back((t-t0)/dur);
 e.style.left=(x-e.offsetWidth/2+dx*(1-out3((t-t0)/.35)))+'px';e.style.top=(y-e.offsetHeight/2+Math.sin(t*2.3+y)*6)+'px';e.style.transform=`scale(${s}) rotate(${rot+Math.sin(t*1.7+y)*.6}deg)`}
function head(id,t0,t1,t){const e=$(id),o=(t0<0?1:clamp((t-t0)/.12))*(1-clamp((t-t1)/.12));e.style.opacity=o;e.style.transform=`translate(${(1-out3(t0<0?1:(t-t0)/.35))*-90}px,${Math.sin(t*2)*4}px)`}
const BIT=["..XXXX..",".X....X.","X.X..X.X","X......X",".XXXXXX.","..X..X..","XXXXXXXX","X.XXXX.X"];
$('bit').innerHTML=BIT.map((r,y)=>[...r].map((ch,x)=>ch=='X'?`<rect x="${x}" y="${y}" width="1" height="1" fill="#f3f5f7"/>`:'').join('')).join('')+'<rect x="2" y="2" width="1" height="1" fill="#3DF5C8"/><rect x="5" y="2" width="1" height="1" fill="#3DF5C8"/>';
const SRC='Source: Baltaji (UIUC) & Varshney (Stony Brook),<br>arXiv 2611.39305, Nov 2026 · Our 3D illustration, made with code';
window.seek=async function(t){let c=0;CH.forEach((x,k)=>{if(t>=x&&k<8)c=k});
 camera(t,c);draw(t,c);R.render(S,cam);
 $('lab').innerHTML=c==7?'Voice: AI-generated · 3D made with code':SRC;
 $('bit').style.transform=`translateY(${Math.sin(t*3)*6}px) rotate(${Math.sin(t*2)*5}deg)`;
 head('h0',-1,CH[1]-.12,t);
 head('h0',-1,CH[1]-.12,t);
 pose('c1',HIT.pot-.25,CH[2]-.1,t,{x:540,y:540,rot:1.5,dx:200});
 pose('c2',HIT.paid-.3,CH[3]-.1,t,{x:540,y:470,rot:-1.5,dx:-200});pose('s1',HIT.p81-.1,CH[3]-.1,t,{x:540,y:690,rot:-3,from:2});
 pose('c3',HIT.never-.25,CH[4]-.1,t,{x:540,y:530,rot:2,dx:200});
 pose('s3',HIT.never+.5,CH[4]-.1,t,{x:540,y:760,rot:-2.5,from:1.8});
 pose('c4',HIT.see-.25,CH[5]-.1,t,{x:540,y:470,rot:-1.5,dx:-200});pose('s4',HIT.worse-.1,CH[5]-.1,t,{x:540,y:690,rot:3,from:2});
 pose('c5',HIT.p60-.3,CH[6]-.1,t,{x:540,y:500,rot:-2,dx:200});pose('s5',HIT.p15-.1,CH[6]-.1,t,{x:540,y:730,rot:-3,from:2});
 pose('c6',HIT.group-.5,CH[7]-.1,t,{x:540,y:560,rot:-1.5,dx:-200});
 pose('nx',CH[7]+.06,END+1,t,{x:540,y:600,rot:1.5});
 {let i=CAP.length-1;while(i>0&&t<CAP[i][0][0]-.02)i--;const A=CAP[i],nx=CAP[i+1]?CAP[i+1][0][0]:END;const show=t>=A[0][0]-.02&&t<Math.min(nx,A[A.length-1][0]+.85);let k=0;A.forEach((w,j)=>{if(t>=w[0])k=j});$('cap').innerHTML=show?'<div>'+A.map((w,j)=>`<b class="${j==k?'on':''}">${w[1]}</b>`).join(' ')+'</div>':''}
 {const p=new T.Vector3(sx,1.85,sz).project(cam);const X=(p.x+1)/2*1080,Y=(1-p.y)/2*1920;const on=(c==0||c==3)?1:0;const e=$('tag'),tx=Math.min(X+175,710),ty=Y+95;e.style.opacity=on;e.style.left=(tx)+'px';e.style.top=(ty-25)+'px';const L=$('lnl');L.setAttribute('x1',X+75);L.setAttribute('y1',Y+95);L.setAttribute('x2',tx);L.setAttribute('y2',ty);L.style.opacity=on}
 {const p=new T.Vector3(bx,.55,bz).project(cam);const X=(p.x+1)/2*1080,Y=(1-p.y)/2*1920;const on=c==0?1:0;const e=$('tag2');e.style.opacity=on;e.style.left=Math.max(40,Math.min(X-e.offsetWidth/2,1000-e.offsetWidth))+'px';e.style.top=(Y-25)+'px'}
 let wx=-900;[CH[3],CH[4],CH[7]].forEach(x=>{const z=(t-(x-.2))/.4;if(z>=0&&z<=1)wx=-700+2500*z});$('wipe').style.left=wx+'px';
};
await Promise.all(['40px Anton','40px InterB','40px InterM'].map(f=>document.fonts.load(f)));await seek(0);window.READY=true;
