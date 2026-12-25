import * as T from 'three';
const $=id=>document.getElementById(id),clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),out3=x=>1-Math.pow(1-clamp(x),3),io=x=>{x=clamp(x);return x*x*(3-2*x)};
const back=x=>{x=clamp(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const {CH,CAP,END,HIT}=TIMING;const N=17,RR=4.6;
const rnd=i=>{const s=Math.sin(i*127.1+3.7)*43758.5453;return s-Math.floor(s)};
const R=new T.WebGLRenderer({canvas:$('gl'),antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(1080,1920,false);
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.1;
const S=new T.Scene();S.background=new T.Color('#0b1018');S.fog=new T.Fog('#0b1018',22,48);
const cam=new T.PerspectiveCamera(40,1080/1920,.1,200);
const hemi=new T.HemisphereLight('#bcd6ff','#1a2233',1.0);S.add(hemi);
const sun=new T.DirectionalLight('#ffe9d0',2.4);sun.position.set(-8,15,9);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-10,right:10,top:10,bottom:-10,near:1,far:45});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;S.add(sun);
const rim=new T.DirectionalLight('#3DF5C8',.9);rim.position.set(10,6,-12);S.add(rim);
const lakeL=new T.PointLight('#3DF5C8',30,14,1.3);lakeL.position.set(0,1.2,0);S.add(lakeL);
function rbox(w,h,d,r,b=.045){const s=new T.Shape(),x=w/2-b,y=h/2-b;r=Math.min(r,x,y);s.moveTo(-x+r,-y);s.lineTo(x-r,-y);s.quadraticCurveTo(x,-y,x,-y+r);s.lineTo(x,y-r);s.quadraticCurveTo(x,y,x-r,y);s.lineTo(-x+r,y);s.quadraticCurveTo(-x,y,-x,y-r);s.lineTo(-x,-y+r);s.quadraticCurveTo(-x,-y,-x+r,-y);
 const g=new T.ExtrudeGeometry(s,{depth:d-2*b,bevelEnabled:true,bevelThickness:b,bevelSize:b,bevelSegments:3,curveSegments:5});g.translate(0,0,-d/2+b);return g}
const std=(o={})=>new T.MeshStandardMaterial({color:'#fff',roughness:.42,metalness:.08,...o});
const P=[],M=N+1;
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
// ground, lake, arch, lights
const gnd=new T.Mesh(new T.CircleGeometry(30,64),std({color:'#1b2430',roughness:.9}));gnd.rotation.x=-Math.PI/2;gnd.receiveShadow=true;S.add(gnd);
const lakeM=new T.MeshStandardMaterial({color:'#0c3b40',emissive:'#1fb8a0',emissiveIntensity:.9,roughness:.15,metalness:.3});
const lake=new T.Mesh(new T.CircleGeometry(2.7,64),lakeM);lake.rotation.x=-Math.PI/2;lake.position.y=.02;S.add(lake);
const rimRing=new T.Mesh(new T.TorusGeometry(2.75,.09,10,80),std({color:'#e7b84c',roughness:.35}));rimRing.rotation.x=Math.PI/2;rimRing.position.y=.05;S.add(rimRing);
const archM=std({color:'#f4efe6',roughness:.35});const arch=new T.Mesh(new T.TorusGeometry(2.1,.15,12,48,Math.PI),archM);arch.position.set(0,0,-RR-1.2);arch.castShadow=true;S.add(arch);
const bulbM=new T.MeshBasicMaterial({color:'#ffe9a8',toneMapped:false});const bulbs=[];
for(let k=0;k<13;k++){const a=Math.PI*k/12;const b=new T.Mesh(new T.SphereGeometry(.07,8,6),bulbM);b.position.set(Math.cos(a)*2.1,Math.sin(a)*2.1,-RR-1.03);S.add(b);bulbs.push(b)}
for(let k=0;k<40;k++){const a=k/40*Math.PI*2,b=new T.Mesh(new T.SphereGeometry(.06,8,6),bulbM);b.position.set(Math.cos(a)*(RR+1.4),2.4+Math.sin(k*1.3)*.12,Math.sin(a)*(RR+1.4));S.add(b);bulbs.push(b)}
// confetti
const cf=new T.InstancedMesh(new T.PlaneGeometry(.09,.14),new T.MeshBasicMaterial({side:T.DoubleSide,toneMapped:false}),160);cf.frustumCulled=false;S.add(cf);
const cfc=['#3DF5C8','#ffe14d','#ff7aa8','#ffffff','#7ab8ff'].map(c=>new T.Color(c));for(let k=0;k<160;k++)cf.setColorAt(k,cfc[k%5]);
// music notes (simple quads) for chapter 2
const noteM=new T.MeshBasicMaterial({color:'#3DF5C8',toneMapped:false,transparent:true});const notes=[];
for(let k=0;k<17;k++){const g=new T.Group();const h=new T.Mesh(new T.SphereGeometry(.09,10,8),noteM);h.scale.set(1.2,.85,1);const st=new T.Mesh(new T.BoxGeometry(.03,.32,.03),noteM);st.position.set(.09,.16,0);g.add(h,st);S.add(g);notes.push(g)}
const C={w:new T.Color('#f4efe6'),m:new T.Color('#3DF5C8'),off:new T.Color('#2a323c'),f:new T.Color('#fff'),gold:new T.Color('#f2c75c'),pink:new T.Color('#ffb3c9')},tmp=new T.Color();
const ang=i=>Math.PI/2+((i+.5)/N)*Math.PI*2; // i=0 nearest camera
const offT=i=>HIT.internet-.2+((i*7)%N)/N*1.1; // eyes go dark one by one
function robot(i,t,c){
 const s={x:0,y:0,z:0,ry:0,arm:0,blink:((t*.6+rnd(i)*3)%2.2)<.07?.12:1,eye:1,sc:1,show:1,tint:0};
 if(i==N){ // the tiny "daughter"
  const z=HIT.tiny-.25;const u=c==3?back((t-z)/.6):(c>3&&c<6?1:0);s.show=u>0?1:0;s.sc=.42*clamp(u,0,1.15);s.y=.05+Math.abs(Math.sin(t*4))*.08;s.ry=t*1.4;s.eye=c==6?1-clamp((t-offT(3))/.2):1;return s}
 const a=ang(i);s.x=Math.cos(a)*RR;s.z=Math.sin(a)*RR;s.ry=Math.atan2(-s.x,-s.z)+Math.sin(t*.9+i)*.12;
 const bob=Math.abs(Math.sin(t*3.1+rnd(i)*6));s.y=bob*.04;
 if(i==8||i==9){s.tint=1} // the couple near the arch (far side)
 if(c==0){if(t>HIT.wed-.1)s.arm=.6+.4*Math.sin(t*6+i)*(rnd(i)>.4?1:0)}
 if(c==2){s.y+=.35*Math.abs(Math.sin(t*5+i*.7));s.arm=.5+.5*Math.sin(t*7+i);if(t>HIT.group-.1){s.arm=1}}
 if(c==3){s.ry=Math.atan2(-s.x,-s.z);s.arm=.3}
 if(c==5){s.ry+=Math.sin(t*2+i)*.2}
 if(c==6){s.eye=1-clamp((t-offT(i))/.2);s.arm=0;s.y=s.y*s.eye}
 if(c>=7){s.arm=c==8||c==9?.5+.5*Math.sin(t*6+i):0}
 return s}
const dm=new T.Matrix4(),ro=new T.Matrix4(),eu=new T.Euler(),v=new T.Vector3(),q=new T.Quaternion(),one=new T.Vector3(1,1,1);
// camera keys per chapter: from pos, from target, to pos, to target
const K=[
 [[0,3.0,11.2],[0,1.2,-3],[0,3.4,9.2],[0,1.0,-3.4]],
 [[6,5,9],[0,.6,-1],[4.5,4.4,7.6],[0,.6,-1]],
 [[-6.5,3.6,7],[0,1,-2],[-4.8,3.2,6.2],[0,1,-2.4]],
 [[0,3.4,5.4],[0,.4,0],[0,2.6,4.2],[0,.35,0]],
 [[0,9,10],[0,0,-.5],[0,14,13],[0,0,-.5]],
 [[3.2,4.6,2.2],[0,1.5,-6.5],[1.6,4.1,1.2],[0,1.6,-6.5]],
 [[0,11,12],[0,0,-.5],[0,8.5,10],[0,0,-.5]],
 [[0,4,11],[0,1,-1],[0,3.4,10],[0,1,-1]],
 [[-4,6,10],[0,1,-1],[-2,5,9],[0,1,-1]]];
const OC=[0,2,3,5,6,9,7,8],CK=[0,2,3,5,6,1,7,8];
function camera(t,c){const a=CH[c],b=CH[c+1],k=K[CK[c]];let u=io((t-a)/(b-a));const l=(p,q)=>p.map((x,i)=>x+(q[i]-x)*u);
 const p=l(k[0],k[2]),g=l(k[1],k[3]);cam.position.set(p[0]+Math.sin(t*.8)*.1,p[1]+Math.sin(t*.6)*.05,p[2]);cam.lookAt(...g)}
function draw(t,c){
 for(let i=0;i<M;i++){const s=robot(i,t,c);eu.set(0,s.ry,0);ro.compose(v.set(s.x,s.y,s.z),q.setFromEuler(eu),one.clone().multiplyScalar(s.show?Math.max(s.sc,1e-5):1e-5));
  for(const p of P){dm.multiplyMatrices(ro,p.off(s));p.m.setMatrixAt(i,dm);
   if(p.role=='body')tmp.copy(C.w).lerp(i==N?C.gold:C.pink,s.tint||i==N?(i==N?1:.5):0);else if(p.role=='eye')tmp.copy(C.off).lerp(C.m,s.eye);else tmp.copy(C.f);p.m.setColorAt(i,tmp)}}
 for(const p of P){p.m.instanceMatrix.needsUpdate=true;p.m.instanceColor.needsUpdate=true}
 const dark=c==6?clamp((t-HIT.internet+.1)/1.2):c>6?1:0;const lit=c>=7?(c==7?.35:1):1-dark*.85;
 lakeM.emissive.set(dark>.5&&c==6?'#a32a2a':'#1fb8a0');lakeM.emissiveIntensity=.9*lit+.15+.1*Math.sin(t*3);lakeL.intensity=30*lit;lakeL.color.set(dark>.5&&c==6?'#ff4d4d':'#3DF5C8');
 bulbM.color.set('#ffe9a8').multiplyScalar(lit*(.85+.15*Math.sin(t*9)));hemi.intensity=1-.45*dark;
 const cfOn=c==2&&t>HIT.group-.15?(t-HIT.group+.15):(c==0&&t>HIT.wed?(t-HIT.wed):-1);
 for(let k=0;k<160;k++){if(cfOn<0){dm.makeScale(0,0,0)}else{const x=(rnd(k)-.5)*9,z=(rnd(k+3)-.5)*9-1,y=7-((cfOn*1.6+rnd(k+7)*6)%7);eu.set(t*3+k,t*2+k*.3,0);dm.compose(v.set(x+Math.sin(t+k)*.3,y,z),q.setFromEuler(eu),one)}cf.setMatrixAt(k,dm)}cf.instanceMatrix.needsUpdate=true;
 notes.forEach((g,k)=>{const on=c==2;g.visible=on;if(on){const a=ang(k),ph=((t*.7+rnd(k))%1);g.position.set(Math.cos(a)*RR,2+ph*2.2,Math.sin(a)*RR);noteM.opacity=1;g.rotation.y=t;g.scale.setScalar(1-ph*.4)}});
}
function pose(id,t0,t1,t,{x,y,rot=0,from=1.35,dur=.36,dx=0}){const e=$(id);let o=t<t0?0:clamp((t-t0)/.1);o*=1-clamp((t-t1)/.14);e.style.opacity=o;if(!o)return;const s=from+(1-from)*back((t-t0)/dur);
 e.style.left=(x-e.offsetWidth/2+dx*(1-out3((t-t0)/.35)))+'px';e.style.top=(y-e.offsetHeight/2+Math.sin(t*2.3+y)*6)+'px';e.style.transform=`scale(${s}) rotate(${rot+Math.sin(t*1.7+y)*.6}deg)`}
function head(id,t0,t1,t){const e=$(id),o=(t0<0?1:clamp((t-t0)/.12))*(1-clamp((t-t1)/.12));e.style.opacity=o;e.style.transform=`translate(${(1-out3(t0<0?1:(t-t0)/.35))*-90}px,${Math.sin(t*2)*4}px)`}
const BIT=["..XXXX..",".X....X.","X.X..X.X","X......X",".XXXXXX.","..X..X..","XXXXXXXX","X.XXXX.X"];
$('bit').innerHTML=BIT.map((r,y)=>[...r].map((ch,x)=>ch=='X'?`<rect x="${x}" y="${y}" width="1" height="1" fill="#f3f5f7"/>`:'').join('')).join('')+'<rect x="2" y="2" width="1" height="1" fill="#3DF5C8"/><rect x="5" y="2" width="1" height="1" fill="#3DF5C8"/>';
const SRC='Source: OpenAI report on EIM-1, Dec 23, 2026<br>Our 3D illustration, made with code';
window.seek=async function(t){let c=0;CH.forEach((x,k)=>{if(t>=x&&k<8)c=k});
 camera(t,c);draw(t,OC[c]);R.render(S,cam);
 $('lab').innerHTML=c==7?'Voice: AI-generated · 3D made with code':SRC;
 const b=$('bit');b.style.transform=`translateY(${Math.sin(t*3)*6}px) rotate(${Math.sin(t*2)*5}deg)`;
 head('h0',-1,CH[1]-.12,t);
 pose('s1',HIT.mostly-.1,HIT.poems-.1,t,{x:540,y:830,rot:-3,from:2});pose('c1',HIT.chip-.25,HIT.poems+.2,t,{x:520,y:1130,rot:2,dx:200});
pose('c3',HIT.tiny-.05,CH[3]-.1,t,{x:540,y:1140,rot:-2,dx:-200});
 pose('c5',HIT.employee-.2,CH[4]-.1,t,{x:540,y:1110,rot:-2,dx:-200});
 pose('c6',CH[4]+.1,CH[5]-.1,t,{x:540,y:540,rot:-1.5,dx:200});pose('s6',HIT.love-.3,CH[5]-.1,t,{x:540,y:1110,rot:-4,from:2});
 pose('c7',HIT.helpers-.1,CH[6]-.1,t,{x:540,y:560,rot:-2,dx:-200});
 pose('sd',CH[6]+.06,CH[7]-.1,t,{x:540,y:560,rot:-2});pose('nx',CH[7]+.06,END+1,t,{x:540,y:580,rot:1.5});
 {let i=CAP.length-1;while(i>0&&t<CAP[i][0][0]-.02)i--;const A=CAP[i],nx=CAP[i+1]?CAP[i+1][0][0]:END;const show=t>=A[0][0]-.02&&t<Math.min(nx,A[A.length-1][0]+.85);let k=0;A.forEach((w,j)=>{if(t>=w[0])k=j});$('cap').innerHTML=show?'<div>'+A.map((w,j)=>`<b class="${j==k?'on':''}">${w[1]}</b>`).join(' ')+'</div>':''}
 let wx=-900;[CH[2],CH[3],CH[6]].forEach(x=>{const z=(t-(x-.2))/.4;if(z>=0&&z<=1)wx=-700+2500*z});$('wipe').style.left=wx+'px';
};
await Promise.all(['40px Anton','40px InterB','40px InterM'].map(f=>document.fonts.load(f)));await seek(0);window.READY=true;
