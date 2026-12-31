import * as T from 'three';
const $=id=>document.getElementById(id),clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),out3=x=>1-Math.pow(1-clamp(x),3),io=x=>{x=clamp(x);return x*x*(3-2*x)};
const back=x=>{x=clamp(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const {CH,CAP,END,HIT}=TIMING;const N=12;
const rnd=i=>{const s=Math.sin(i*127.1+3.7)*43758.5453;return s-Math.floor(s)};
const R=new T.WebGLRenderer({canvas:$('gl'),antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(1080,1920,false);
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.1;
const S=new T.Scene();S.background=new T.Color('#0b1018');S.fog=new T.Fog('#0b1018',22,48);
const cam=new T.PerspectiveCamera(40,1080/1920,.1,200);
const hemi=new T.HemisphereLight('#bcd6ff','#1a2233',1.0);S.add(hemi);
const sun=new T.DirectionalLight('#ffe9d0',2.4);sun.position.set(-8,15,9);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-10,right:10,top:10,bottom:-10,near:1,far:45});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;S.add(sun);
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


const gnd=new T.Mesh(new T.CircleGeometry(30,64),std({color:'#1b2430',roughness:.9}));gnd.rotation.x=-Math.PI/2;gnd.receiveShadow=true;S.add(gnd);
const pad=new T.Mesh(new T.CylinderGeometry(.75,.8,.08,48),std({color:'#222b36',roughness:.3,metalness:.3}));pad.position.y=.04;pad.receiveShadow=true;S.add(pad);
const ringM=new T.MeshBasicMaterial({color:'#ff4d4d',toneMapped:false,transparent:true,side:T.DoubleSide});const ring=new T.Mesh(new T.RingGeometry(.82,.95,64),ringM);ring.rotation.x=-Math.PI/2;ring.position.y=.09;S.add(ring);
const swM=new T.MeshBasicMaterial({color:'#3DF5C8',toneMapped:false,transparent:true,opacity:.0,side:T.DoubleSide});const sw=new T.Mesh(new T.RingGeometry(1.5,1.72,96),swM);sw.rotation.x=-Math.PI/2;sw.position.y=.03;S.add(sw);
const bulbM=new T.MeshBasicMaterial({color:'#ffe9a8',toneMapped:false});for(let k=0;k<36;k++){const a=k/36*Math.PI*2,b=new T.Mesh(new T.SphereGeometry(.05,8,6),bulbM);b.position.set(Math.cos(a)*7,2.6+Math.sin(k*1.3)*.1,Math.sin(a)*7);S.add(b)}
// links between rogue and neighbors
const linkM=new T.MeshBasicMaterial({color:'#3DF5C8',toneMapped:false,transparent:true,opacity:0});const links=[];
// coins flying neighbor -> rogue
const coinM=new T.MeshStandardMaterial({color:'#3DF5C8',emissive:'#1fbf95',emissiveIntensity:.9,metalness:.5,roughness:.3});
const coins=[...Array(6)].map(()=>{const m=new T.Mesh(new T.CylinderGeometry(.13,.13,.04,20),coinM);m.castShadow=true;S.add(m);return m});
const C={w:new T.Color('#f4efe6'),m:new T.Color('#3DF5C8'),r:new T.Color('#ff3b3b'),f:new T.Color('#fff'),y:new T.Color('#ffd84d')},tmp=new T.Color();
const pos=i=>{if(i==0)return [0,0];if(i<=6){const a=(i-1)/6*Math.PI*2+Math.PI/2+Math.PI/6;return [Math.cos(a)*1.6,Math.sin(a)*1.6]}const a=(i-7)/5*Math.PI*2+.3;return [Math.cos(a)*3.4,Math.sin(a)*3.4]};
for(let i=1;i<=6;i++){const [x,z]=pos(i);const l=new T.Mesh(new T.BoxGeometry(.04,.02,1.0),linkM);l.position.set(x/2,.1,z/2);l.lookAt(0,.1,0);S.add(l);links.push(l)}
const lerpA=(a,b,u)=>{let d=b-a;while(d>Math.PI)d-=2*Math.PI;while(d<-Math.PI)d+=2*Math.PI;return a+d*u};
// rogue red level over time
function red(t,c){
 if(c==0)return t<HIT.fixed-.1?1:t<HIT.wiped?1-io((t-HIT.fixed+.1)/.4):io((t-HIT.wiped)/.25);
 if(c==1||c==2)return 1;
 if(c==3)return t<HIT.committed-.1?1-io((t-HIT.p100+.4)/.5):.1+.9*(1-io((t-HIT.committed)/.3))*0+(t<HIT.p91-.2?1-io((t-HIT.committed)/.15)*.9:.12);
 if(c==4)return t<HIT.wipe+.15?.05:t<HIT.back-.3?0:io((t-HIT.back+.3)/.3);
 if(c==5)return 1; return 0}
function robot(i,t,c){const [x,z]=pos(i);const s={x,z,y:Math.abs(Math.sin(t*3.1+i))*.03,ry:0,arm:0,blink:((t*.6+rnd(i)*3)%2.2)<.07?.12:1,red:i==0?red(t,c):0};
 const lookAt=(X,Z)=>Math.atan2(X-x,Z-z);
 if(i==0){s.ry=Math.sin(t*.7)*.25;s.y+=.08;if(c==5)s.ry=Math.sin(t*9)*.5;if(c==4&&t>HIT.wipe-.05&&t<HIT.wipe+.5)s.ry+=Math.sin(t*60)*.15;if(s.red<.3&&(c==3||c==4))s.arm=.15+.08*Math.sin(t*5)}
 else{s.ry=lookAt(0,0)+Math.sin(t*.9+i)*.1;
  if(i<=6&&(c==2||c==3||c==0&&t<HIT.wiped)){s.arm=.3+.15*Math.sin(t*4+i);s.y+=.04*Math.abs(Math.sin(t*5+i))}
  if(i>6)s.ry=lookAt(0,0)*.6+Math.sin(t*.5+i)*.4;
  if(c==6||c==7)s.arm=.15+.08*Math.sin(t*3+i)}
 return s}
const dm=new T.Matrix4(),ro=new T.Matrix4(),eu=new T.Euler(),v=new T.Vector3(),q=new T.Quaternion(),one=new T.Vector3(1,1,1);
const K=[
 [[0,7.0,6.4],[0,.5,0],[0,6.4,5.6],[0,.6,0]],
 [[0,11,5],[0,0,-.3],[0,10,4.2],[0,0,-.3]],
 [[4.0,4.4,5.6],[0,.9,0],[3.1,3.9,4.7],[0,.95,0]],
 [[0,5.4,5.4],[0,.8,0],[0,4.8,4.5],[0,.9,0]],
 [[-.6,5.0,4.8],[0,.8,0],[-.3,4.5,4.1],[0,.9,0]],
 [[-3.8,4.4,5.4],[0,.9,0],[-3.0,4.0,4.6],[0,.95,0]],
 [[0,7,8],[0,.6,-.3],[0,6.4,7.2],[0,.6,-.3]],
 [[0,9,10],[0,.6,-.5],[0,8.2,9.2],[0,.6,-.5]]];
function camera(t,c){const a=CH[c],b=CH[c+1],k=K[c];let u=io((t-a)/(b-a));const l=(p,q)=>p.map((x,i)=>x+(q[i]-x)*u);
 const p=l(k[0],k[2]),g=l(k[1],k[3]);let sh=(c==4&&t>HIT.wipe&&t<HIT.wipe+.35)?Math.sin(t*90)*.06:0;cam.position.set(p[0]+Math.sin(t*.8)*.06+sh,p[1]+Math.sin(t*.6)*.04,p[2]);cam.lookAt(...g)}
function draw(t,c){
 for(let i=0;i<M;i++){const s=robot(i,t,c);eu.set(0,s.ry,0);ro.compose(v.set(s.x,s.y,s.z),q.setFromEuler(eu),one);
  for(const p of P){dm.multiplyMatrices(ro,p.off(s));p.m.setMatrixAt(i,dm);
   if(p.role=='body')tmp.copy(C.w);else if(p.role=='eye')tmp.copy(C.m).lerp(C.r,s.red);else tmp.copy(C.f);p.m.setColorAt(i,tmp)}}
 for(const p of P){p.m.instanceMatrix.needsUpdate=true;p.m.instanceColor.needsUpdate=true}
 const rd=red(t,c);ringM.color.copy(C.m).lerp(C.r,rd);ringM.opacity=.9;ring.scale.setScalar(1+.05*Math.sin(t*5));redL.intensity=rd*6;
 const swarm=(c==2||c==3)?1:(c==0&&t<HIT.wiped)?.7:(c==1&&t>HIT.rogue1-.3)?.5:0;swM.opacity=swarm*(.45+.2*Math.sin(t*4));linkM.opacity=swarm*.8;
 coins.forEach((m,k)=>{const on=c==2&&t>HIT.shared-.3||c==3||c==5;m.visible=on;if(!on)return;const [x,z]=pos(k+1);let u=((t*.9+k/6)%1);
  if(c==5){u=Math.min(u,.6);const b=u<.5?u/.5:1-(u-.5)/.1*.5;m.position.set(x*(1-b*.55),.9+Math.sin(b*Math.PI)*.8,z*(1-b*.55));}
  else m.position.set(x*(1-u)*.95+x*.05,1.0+Math.sin(u*Math.PI)*.9,z*(1-u)*.95+z*.05);m.rotation.set(t*3+k,0,Math.PI/2*.3)});
}
function tagAt(id,X,Y,on){const e=$(id);e.style.opacity=on;e.style.left=Math.max(30,Math.min(X-e.offsetWidth/2,1050-e.offsetWidth))+'px';e.style.top=(Y-e.offsetHeight/2)+'px'}
const prj=(x,y,z)=>{const p=new T.Vector3(x,y,z).project(cam);return [(p.x+1)/2*1080,(1-p.y)/2*1920]};
function pose(id,t0,t1,t,{x,y,rot=0,from=1.35,dur=.36,dx=0}){const e=$(id);let o=t<t0?0:clamp((t-t0)/.1);o*=1-clamp((t-t1)/.14);e.style.opacity=o;if(!o)return;const s=from+(1-from)*back((t-t0)/dur);
 e.style.left=(x-e.offsetWidth/2+dx*(1-out3((t-t0)/.35)))+'px';e.style.top=(y-e.offsetHeight/2+Math.sin(t*2.3+y)*6)+'px';e.style.transform=`scale(${s}) rotate(${rot+Math.sin(t*1.7+y)*.6}deg)`}
function head(id,t0,t1,t){const e=$(id),o=(t0<0?1:clamp((t-t0)/.12))*(1-clamp((t-t1)/.12));e.style.opacity=o;e.style.transform=`translate(${(1-out3(t0<0?1:(t-t0)/.35))*-90}px,${Math.sin(t*2)*4}px)`}
const BIT=["..XXXX..",".X....X.","X.X..X.X","X......X",".XXXXXX.","..X..X..","XXXXXXXX","X.XXXX.X"];
$('bit').innerHTML=BIT.map((r,y)=>[...r].map((ch,x)=>ch=='X'?`<rect x="${x}" y="${y}" width="1" height="1" fill="#f3f5f7"/>`:'').join('')).join('')+'<rect x="2" y="2" width="1" height="1" fill="#3DF5C8"/><rect x="5" y="2" width="1" height="1" fill="#3DF5C8"/>';
const SRC='Source: IBM Research, Chiazor, Gajcin & Daly, "Restorative Swarming",<br>arXiv 2612.19277, Dec 2026 · Our 3D illustration, made with code';
window.seek=async function(t){let c=0;CH.forEach((x,k)=>{if(t>=x&&k<8)c=k});
 camera(t,c);draw(t,c);R.render(S,cam);
 $('lab').innerHTML=c==7?'Voice: AI-generated · 3D made with code':SRC;
 $('bit').style.transform=`translateY(${Math.sin(t*3)*6}px) rotate(${Math.sin(t*2)*5}deg)`;
 head('h0',-1,CH[1]-.12,t);pose('s0',-1,CH[1]-.1,t,{x:540,y:640,rot:-2,from:1});
 pose('c1',HIT.twelve-.3,CH[2]-.1,t,{x:540,y:520,rot:1.5,dx:200});
 pose('c2',HIT.nice-.3,CH[3]-.1,t,{x:540,y:500,rot:-1.5,dx:-200});
 pose('c3',HIT.p100-.4,CH[4]-.1,t,{x:540,y:480,rot:1.5,dx:200});
 pose('s4',HIT.wipe-.1,HIT.stayed-.15,t,{x:540,y:520,rot:-3,from:2});
 pose('c4',HIT.stayed-.25,CH[5]-.1,t,{x:540,y:480,rot:-1.5,dx:-200});
 pose('c5',CH[5]+.05,CH[6]-.1,t,{x:540,y:430,rot:1.5,dx:200});pose('s5',HIT.sure-.1,CH[6]-.1,t,{x:540,y:560,rot:-3,from:2});
 pose('c6',CH[6]+.05,CH[7]-.1,t,{x:540,y:540,rot:-1.5,dx:-200});
 pose('nx',CH[7]+.06,END+1,t,{x:540,y:600,rot:1.5});
 {const z=t-HIT.wipe+.02;$('fl').style.opacity=(z>0&&z<.45)?(1-z/.45)*.85:0}
 {let i=CAP.length-1;while(i>0&&t<CAP[i][0][0]-.02)i--;const Q=CAP[i],nx=CAP[i+1]?CAP[i+1][0][0]:END;const show=t>=Q[0][0]-.02&&t<Math.min(nx,Q[Q.length-1][0]+.85);let k=0;Q.forEach((w,j)=>{if(t>=w[0])k=j});$('cap').innerHTML=show?'<div>'+Q.map((w,j)=>`<b class="${j==k?'on':''}">${w[1]}</b>`).join(' ')+'</div>':''}
 {const rd=red(t,c);const tr=$('tR');tr.textContent=rd>.5?'ROGUE':'TURNED NICE';tr.style.background=rd>.5?'#e23b3b':'#3DF5C8';tr.style.color=rd>.5?'#fff':'#0c1016';
  let p=prj(0,2.05,0);tagAt('tR',p[0],Math.max(p[1],780),(c<=1)?1:0);p=prj(pos(4)[0],.1,pos(4)[1]+.5);tagAt('tN',p[0],Math.min(p[1],1220),(c==1&&t>HIT.rogue1-.4||c==2)?1:0)}
 {let val=null;if(c==3){val=t<HIT.committed-.1?Math.round(100*out3((t-HIT.p100+.5)/.6)):Math.round(91*out3((t-HIT.p91+.4)/.5))}
  const e=$('vR');if(false){e.textContent='SHARED '+val+'%';e.style.color='#3DF5C8';const p=prj(0,2.0,0);tagAt('vR',p[0],p[1]-110,1)}else e.style.opacity=0}
 let wx=-900;[CH[3],CH[6],CH[7]].forEach(x=>{const z=(t-(x-.2))/.4;if(z>=0&&z<=1)wx=-700+2500*z});$('wipe').style.left=wx+'px';
};
await Promise.all(['40px Anton','40px InterB','40px InterM'].map(f=>document.fonts.load(f)));await seek(0);window.READY=true;
