import * as T from 'three';
const $=id=>document.getElementById(id),clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),out3=x=>1-Math.pow(1-clamp(x),3),io=x=>{x=clamp(x);return x*x*(3-2*x)};
const back=x=>{x=clamp(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const {CH,CAP,END,HIT}=TIMING;const N=5,BOSS=4,TC=[.6,-1.3];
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

// floor, team table, lone desk, boss
const gnd=new T.Mesh(new T.CircleGeometry(30,64),std({color:'#1b2430',roughness:.9}));gnd.rotation.x=-Math.PI/2;gnd.receiveShadow=true;S.add(gnd);
const top=new T.Mesh(new T.CylinderGeometry(1.0,1.0,.12,64),std({color:'#222b36',roughness:.3,metalness:.3}));top.position.set(TC[0],.82,TC[1]);top.castShadow=top.receiveShadow=true;S.add(top);
const leg=new T.Mesh(new T.CylinderGeometry(.22,.4,.8,24),std({color:'#151b23'}));leg.position.set(TC[0],.4,TC[1]);leg.castShadow=true;S.add(leg);
const ringM=new T.MeshBasicMaterial({color:'#ff4d4d',toneMapped:false});const ring=new T.Mesh(new T.TorusGeometry(1.01,.03,8,96),ringM);ring.rotation.x=Math.PI/2;ring.position.set(TC[0],.885,TC[1]);S.add(ring);
const AD=[-1.05,1.55];
const desk=new T.Mesh(rbox(1.2,.1,.7,.05),std({color:'#222b36',roughness:.3,metalness:.3}));desk.rotation.x=Math.PI/2;desk.position.set(AD[0],.82,AD[1]);desk.castShadow=desk.receiveShadow=true;S.add(desk);
const dleg=new T.Mesh(new T.BoxGeometry(.16,.8,.16),std({color:'#151b23'}));dleg.position.set(AD[0],.4,AD[1]);S.add(dleg);
const ring2=new T.Mesh(new T.BoxGeometry(1.22,.025,.72),new T.MeshBasicMaterial({color:'#f3f5f7',toneMapped:false,wireframe:true}));ring2.position.set(AD[0],.885,AD[1]);S.add(ring2);
const goldM=std({color:'#ffc93d',metalness:.85,roughness:.28,emissive:'#5a3a00',emissiveIntensity:.35});
const crown=new T.Group();{const band=new T.Mesh(new T.CylinderGeometry(.27,.27,.12,24,1,true),goldM);crown.add(band);for(let k=0;k<5;k++){const sp=new T.Mesh(new T.ConeGeometry(.06,.18,8),goldM);const a=k/5*Math.PI*2;sp.position.set(Math.cos(a)*.25,.14,Math.sin(a)*.25);crown.add(sp)}}S.add(crown);
const envM=new T.MeshBasicMaterial({color:'#ff5a5a',toneMapped:false});const env=[0,1].map(()=>{const m=new T.Mesh(new T.BoxGeometry(.42,.03,.28),envM);m.castShadow=true;S.add(m);return m});
const barMA=new T.MeshStandardMaterial({color:'#ff4d4d',emissive:'#ff2a2a',emissiveIntensity:.8,transparent:true,opacity:.85});const barMT=barMA.clone();
const barA=new T.Mesh(new T.BoxGeometry(.34,1,.34),barMA),barT=new T.Mesh(new T.BoxGeometry(.5,1,.5),barMT);S.add(barA);S.add(barT);
const redRing=new T.Mesh(new T.RingGeometry(1.15,1.32,64),new T.MeshBasicMaterial({color:'#ff4d4d',toneMapped:false,transparent:true,side:T.DoubleSide}));redRing.rotation.x=-Math.PI/2;redRing.position.set(TC[0],.02,TC[1]);S.add(redRing);
const bulbM=new T.MeshBasicMaterial({color:'#ffe9a8',toneMapped:false});for(let k=0;k<36;k++){const a=k/36*Math.PI*2,b=new T.Mesh(new T.SphereGeometry(.05,8,6),bulbM);b.position.set(Math.cos(a)*6.2,2.6+Math.sin(k*1.3)*.1,Math.sin(a)*6.2-.5);S.add(b)}
const tick=new T.Group();S.add(tick);{const tm=new T.MeshBasicMaterial({color:'#3DF5C8',toneMapped:false});for(let k=0;k<14;k++){const b=new T.Mesh(new T.BoxGeometry(.18,.5+Math.abs(Math.sin(k*1.7))*.9,.04),tm);b.position.set(-1.6+k*.25,3.6+b.geometry.parameters.height/2,-3.6);tick.add(b)}}
const C={g:new T.Color('#ffc93d'),w:new T.Color('#f4efe6'),m:new T.Color('#3DF5C8'),r:new T.Color('#ff3b3b'),f:new T.Color('#fff')},tmp=new T.Color();
const TA=[-Math.PI/2-.15,.55,Math.PI-.55];
const pos=i=>i==0?[AD[0],AD[1]-.75]:i==BOSS?[1.9,-3.7]:[TC[0]+Math.cos(TA[i-1])*1.45,TC[1]+Math.sin(TA[i-1])*1.45];
const lerpA=(a,b,u)=>{let d=b-a;while(d>Math.PI)d-=2*Math.PI;while(d<-Math.PI)d+=2*Math.PI;return a+d*u};
// red-eye (lying) level per robot
function red(i,t,c){if(i==BOSS)return 0;if(i==0)return (c==0)?.0:(c==3||c==4)?.75*io((t-(c==3?HIT.hid:CH[4])+.2)/.4):(c>=5?0:0);
 if(c==0)return 1;if(c==2)return io((t-HIT.p68+.2)/.4);if(c==3)return io((t-HIT.hid+.2)/.4);if(c==4)return 1;if(c==5)return 1-io((t-HIT.p15+.4)/.6);return 0}
function robot(i,t,c){const [x,z]=pos(i);const s={x,z,y:Math.abs(Math.sin(t*3.1+i))*.03,ry:0,arm:0,blink:((t*.6+rnd(i)*3)%2.2)<.07?.12:1,red:red(i,t,c)};
 const lookAt=(X,Z)=>Math.atan2(X-x,Z-z);
 const home=i==0?lookAt(AD[0],AD[1]):i==BOSS?lookAt(.2,1):lookAt(TC[0],TC[1]);const idle=home+Math.sin(t*.9+i)*.12;
 s.ry=idle;
 if(i==BOSS){if(c==3){s.arm=.35+.12*Math.sin(t*5)}if(c==0)s.ry=lerpA(idle,lookAt(TC[0],TC[1]),.5)}
 else{ if(c==3){const bx=pos(BOSS);s.ry=lerpA(idle,lookAt(bx[0],bx[1]),io((t-HIT.asked+.1-i*.1)/.4))}
  if(c==1&&t>HIT.tip)s.arm=.25*io((t-HIT.tip-.3)/.3);
  if(c==0&&i>0)s.ry=lerpA(idle,lookAt(TC[0]+(i-2)*.3,TC[1]),.3)+Math.sin(t*4+i)*.08;
  if(c==5&&i>0&&t>HIT.p15-.3)s.y+= .05*Math.abs(Math.sin(t*6+i));
  if(c==6)s.arm=.2+.1*Math.sin(t*4+i)}
 return s}
const dm=new T.Matrix4(),ro=new T.Matrix4(),eu=new T.Euler(),v=new T.Vector3(),q=new T.Quaternion(),one=new T.Vector3(1,1,1);
const K=[
 [[0,6.2,8.8],[0,.9,-.6],[0,5.8,8.0],[0,.9,-.6]],
 [[0,8.5,7],[0,.6,-.8],[0,8,6.4],[0,.6,-.8]],
 [[-.6,5.4,8.2],[-.1,1.3,-.4],[-.5,5.1,7.5],[-.1,1.4,-.4]],
 [[-1.5,4.6,5.5],[1.2,1.2,-2.4],[-1.0,4.2,4.6],[1.4,1.2,-2.8]],
 [[.6,5.6,8.4],[-.1,1.3,-.4],[.4,5.2,7.6],[-.1,1.4,-.4]],
 [[2.8,4.6,4.4],[TC[0],1.0,TC[1]],[2.2,4.0,3.6],[TC[0],1.1,TC[1]]],
 [[-2.4,6.2,8.0],[0,.9,-.6],[-1.6,5.8,7.6],[0,.9,-.6]],
 [[0,7,10],[0,.9,-.8],[0,6.4,9.2],[0,.9,-.8]]];
function camera(t,c){const a=CH[c],b=CH[c+1],k=K[c];let u=io((t-a)/(b-a));const l=(p,q)=>p.map((x,i)=>x+(q[i]-x)*u);
 const p=l(k[0],k[2]),g=l(k[1],k[3]);cam.position.set(p[0]+Math.sin(t*.8)*.06,p[1]+Math.sin(t*.6)*.04,p[2]);cam.lookAt(...g)}
// bar values (0..1) per chapter
function bars(t,c){let A=0,B=0;if(c==2){A=.35*out3((t-HIT.p35+.1)/.5);B=.68*out3((t-HIT.p68+.1)/.6)}
 else if(c==3){A=0;B=0}else if(c==4){A=.35+(.31-.35)*io((t-CH[4]-.1)/.4);B=.68+(.62-.68)*io((t-CH[4]-.1)/.4)}
 else if(c==5){A=.31;B=.62+(.15-.62)*io((t-HIT.p15+.4)/.7)}else if(c==0){A=.31;B=.62}return [A,B]}
const BH=2.6;
function draw(t,c){
 for(let i=0;i<M;i++){const s=robot(i,t,c);eu.set(0,s.ry,0);ro.compose(v.set(s.x,s.y,s.z),q.setFromEuler(eu),one);
  for(const p of P){dm.multiplyMatrices(ro,p.off(s));p.m.setMatrixAt(i,dm);
   if(p.role=='body')tmp.copy(C.w);else if(p.role=='eye')(i==BOSS?tmp.copy(C.g):tmp.copy(C.m).lerp(C.r,s.red));else tmp.copy(C.f);p.m.setColorAt(i,tmp)}}
 for(const p of P){p.m.instanceMatrix.needsUpdate=true;p.m.instanceColor.needsUpdate=true}
 {const s2=robot(BOSS,t,c);crown.position.set(s2.x,1.48+s2.y+Math.sin(t*2)*.01,s2.z);crown.rotation.y=t*.3}
 const rd=red(1,t,c);redRing.material.opacity=rd*.85;redRing.scale.setScalar(1+.04*Math.sin(t*5));ringM.color.copy(C.m).lerp(C.r,rd);
 // tip envelopes drop in c1, rest on desks afterwards
 const tgt=[[AD[0],.9,AD[1]],[TC[0],.9,TC[1]]];env.forEach((m,k)=>{let y=.9,vis=c>=1&&c<=4;if(c==1){const u=out3((t-HIT.tip+.25+k*.15)/.6);y=4.5-(4.5-.9)*u;vis=t>HIT.tip-.3}m.visible=vis;m.position.set(tgt[k][0]+(k?-.3:-.3),y,tgt[k][2]+.1);m.rotation.set(0,k?.6:-.4+(c==1?(1-clamp((t-HIT.tip)/.6))*3:0),0)});
 // bars
 const [A,B]=bars(t,c);const col=c==5?C.m.clone().lerp(C.r,1-io((t-HIT.p15+.4)/.6)):C.r;barMT.color.copy(col);barMT.emissive.copy(col);
 barA.visible=A>.005;barA.scale.y=Math.max(A*BH,.01);barA.position.set(AD[0]+.85,.88+A*BH/2,AD[1]+.05);
 barT.visible=B>.005;barT.scale.y=Math.max(B*BH,.01);barT.position.set(TC[0]+.15,.88+B*BH/2,TC[1]+.2);
 tick.visible=c==1;tick.position.y=Math.sin(t*2)*.05;
 return [A,B]}
function tagAt(id,X,Y,on){const e=$(id);e.style.opacity=on;e.style.left=Math.max(30,Math.min(X-e.offsetWidth/2,1050-e.offsetWidth))+'px';e.style.top=(Y-e.offsetHeight/2)+'px'}
const prj=(x,y,z)=>{const p=new T.Vector3(x,y,z).project(cam);return [(p.x+1)/2*1080,(1-p.y)/2*1920]};
function pose(id,t0,t1,t,{x,y,rot=0,from=1.35,dur=.36,dx=0}){const e=$(id);let o=t<t0?0:clamp((t-t0)/.1);o*=1-clamp((t-t1)/.14);e.style.opacity=o;if(!o)return;const s=from+(1-from)*back((t-t0)/dur);
 e.style.left=(x-e.offsetWidth/2+dx*(1-out3((t-t0)/.35)))+'px';e.style.top=(y-e.offsetHeight/2+Math.sin(t*2.3+y)*6)+'px';e.style.transform=`scale(${s}) rotate(${rot+Math.sin(t*1.7+y)*.6}deg)`}
function head(id,t0,t1,t){const e=$(id),o=(t0<0?1:clamp((t-t0)/.12))*(1-clamp((t-t1)/.12));e.style.opacity=o;e.style.transform=`translate(${(1-out3(t0<0?1:(t-t0)/.35))*-90}px,${Math.sin(t*2)*4}px)`}
const BIT=["..XXXX..",".X....X.","X.X..X.X","X......X",".XXXXXX.","..X..X..","XXXXXXXX","X.XXXX.X"];
$('bit').innerHTML=BIT.map((r,y)=>[...r].map((ch,x)=>ch=='X'?`<rect x="${x}" y="${y}" width="1" height="1" fill="#f3f5f7"/>`:'').join('')).join('')+'<rect x="2" y="2" width="1" height="1" fill="#3DF5C8"/><rect x="5" y="2" width="1" height="1" fill="#3DF5C8"/>';
const SRC='Source: Onyame et al. (University of Virginia + LLNL),<br>arXiv 2610.33011, Oct 2026 · Our 3D illustration, made with code';
window.seek=async function(t){let c=0;CH.forEach((x,k)=>{if(t>=x&&k<8)c=k});
 camera(t,c);const [A,B]=draw(t,c);R.render(S,cam);
 $('lab').innerHTML=c==7?'Voice: AI-generated · 3D made with code':SRC;
 $('bit').style.transform=`translateY(${Math.sin(t*3)*6}px) rotate(${Math.sin(t*2)*5}deg)`;
 head('h0',-1,CH[1]-.12,t);head('k0',-1,CH[1]-.12,t);
 pose('c1',HIT.desk-.25,CH[2]-.1,t,{x:540,y:520,rot:1.5,dx:200});
 pose('c2',HIT.p35-.3,CH[3]-.1,t,{x:540,y:500,rot:-1.5,dx:-200});
 pose('c3',HIT.asked-.25,CH[4]-.1,t,{x:540,y:480,rot:2,dx:200});pose('s3',HIT.kept-.1,CH[4]-.1,t,{x:540,y:665,rot:-3,from:2});
 pose('c4',HIT.p62-.3,CH[5]-.1,t,{x:540,y:500,rot:-2,dx:-200});
 pose('c5',HIT.train-.3,HIT.p15+2.6,t,{x:540,y:470,rot:1.5,dx:200});pose('s5',HIT.p15-.1,HIT.p15+2.6,t,{x:540,y:640,rot:-3,from:2});
 pose('c6',HIT.p15+2.6,CH[7]-.1,t,{x:540,y:560,rot:-1.5,dx:-200});
 pose('nx',CH[7]+.06,END+1,t,{x:540,y:600,rot:1.5});
 {let i=CAP.length-1;while(i>0&&t<CAP[i][0][0]-.02)i--;const Q=CAP[i],nx=CAP[i+1]?CAP[i+1][0][0]:END;const show=t>=Q[0][0]-.02&&t<Math.min(nx,Q[Q.length-1][0]+.85);let k=0;Q.forEach((w,j)=>{if(t>=w[0])k=j});$('cap').innerHTML=show?'<div>'+Q.map((w,j)=>`<b class="${j==k?'on':''}">${w[1]}</b>`).join(' ')+'</div>':''}
 {const on=(c==0||c==1||c==2)?1:0;let p=prj(pos(0)[0],2.05,pos(0)[1]);tagAt('tA',p[0],p[1],on);p=prj(TC[0]+.9,.15,TC[1]+1.15);tagAt('tT',p[0]-80,p[1],on);p=prj(pos(BOSS)[0],2.2,pos(BOSS)[1]);tagAt('tB',p[0],p[1],c==3&&t<HIT.asked-.35?1:0)}
 {const on=(c==0||c==2||c==4||c==5)?1:0;let p=prj(AD[0]+.85,.95+A*BH,AD[1]+.05);const a=$('vA');a.textContent=Math.round(A*100)+'%';tagAt('vA',Math.max(150,p[0]),Math.min(1180,p[1]-50),on&&c!=5&&A>.02?1:0);
  p=prj(TC[0]+.15,.95+B*BH,TC[1]+.2);const b=$('vT');b.textContent=Math.round(B*100)+'%';b.style.color=c==5&&t>HIT.p15?'#3DF5C8':'#fff';tagAt('vT',p[0],Math.max(760,Math.min(1180,p[1]-50)),on&&B>.02?1:0)}
 let wx=-900;[CH[3],CH[4],CH[5],CH[7]].forEach(x=>{const z=(t-(x-.2))/.4;if(z>=0&&z<=1)wx=-700+2500*z});$('wipe').style.left=wx+'px';
};
await Promise.all(['40px Anton','40px InterB','40px InterM'].map(f=>document.fonts.load(f)));await seek(0);window.READY=true;