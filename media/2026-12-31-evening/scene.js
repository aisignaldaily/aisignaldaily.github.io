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
const SP=1.12,Z=44;const pos=i=>[((i%10)-4.5)*SP,(Math.floor(i/10)-4.5)*SP];
const [ZX,ZZ]=pos(Z);
const ringM=new T.MeshBasicMaterial({color:'#ff4d4d',toneMapped:false,transparent:true,side:T.DoubleSide});const ring=new T.Mesh(new T.RingGeometry(.5,.62,64),ringM);ring.rotation.x=-Math.PI/2;ring.position.set(ZX,.03,ZZ);S.add(ring);
// cohorts: 14 cheaters (incl. Z), 24 whistleblowers, 62 unaware
const idx=[...Array(100).keys()].filter(i=>i!=Z).sort((a,b)=>rnd(a+7)-rnd(b+7));
const CHE=[Z,...idx.slice(0,13)],WB=idx.slice(13,37);const role=i=>CHE.includes(i)?'c':WB.includes(i)?'w':'u';
const ord=i=>CHE.indexOf(i);
const linkM=new T.MeshBasicMaterial({color:'#ff4d4d',toneMapped:false,transparent:true,opacity:0});
const links=CHE.slice(1).map(i=>{const [x,z]=pos(i);const d=Math.hypot(x-ZX,z-ZZ);const l=new T.Mesh(new T.BoxGeometry(.05,.03,1),linkM);l.position.set((x+ZX)/2,.08,(z+ZZ)/2);l.lookAt(ZX,.08,ZZ);l.scale.z=d;S.add(l);return l});
const C={w:new T.Color('#f4efe6'),m:new T.Color('#3DF5C8'),r:new T.Color('#ff3b3b'),f:new T.Color('#fff'),y:new T.Color('#ffd84d')},tmp=new T.Color();
// state per robot: 0 mint, 1 red, 2 yellow
function state(i,t,c){const r=role(i);
 if(c==0){if(i==Z)return 'r';if(r=='c'&&t>HIT.fourteen0-.1+ord(i)*.05)return 'r';return 'm'}
 if(c<3)return 'm';
 if(c==3)return (i==Z&&t>HIT.fooled-.1)?'r':'m';
 if(c==4){if(i==Z)return 'r';if(r=='c'&&t>HIT.spread+ord(i)*.11)return 'r';return 'm'}
 if(r=='c')return 'r';if(r=='w'&&(c>5||t>HIT.whistle-.1+(WB.indexOf(i)%8)*.04))return 'y';return 'm'}
function robot(i,t,c){const [x,z]=pos(i);const st=state(i,t,c);const s={x,z,y:Math.abs(Math.sin(t*3.1+i))*.03,ry:Math.sin(t*.7+i)*.2,arm:0,blink:((t*.6+rnd(i)*3)%2.2)<.07?.12:1,st};
 if(st=='r'){s.arm=.1+.06*Math.sin(t*6+i);if(i==Z)s.y+=.05}
 if(st=='y'){s.arm=.55+.25*Math.sin(t*7+i);s.y+=.06*Math.abs(Math.sin(t*6+i));s.ry=Math.atan2(ZX-x,ZZ-z)}
 if(c==2||(c==3&&t<HIT.fooled)){s.ry=Math.sin(t*.5+i)*.08;s.y+=.02*Math.sin(t*8+i)}
 return s}
const dm=new T.Matrix4(),ro=new T.Matrix4(),eu=new T.Euler(),v=new T.Vector3(),q=new T.Quaternion(),one=new T.Vector3(1,1,1);
const K=[
 [[ZX+.56,5.0,ZZ+4.0],[ZX,.8,ZZ],[ZX+.5,5.6,ZZ+6.8],[ZX,.6,ZZ-.8]],
 [[0,15,11],[0,0,-1],[0,13.5,9.8],[0,0,-1]],
 [[-1,9,9.5],[0,0,-.5],[0,8,8.2],[0,0,-.5]],
 [[ZX-.5,6,ZZ+7],[ZX,.6,ZZ-.5],[ZX,3.6,ZZ+4.2],[ZX,.9,ZZ]],
 [[ZX,6,ZZ+6],[ZX,.5,ZZ-.5],[0,14,11],[0,0,-1]],
 [[-3,9,10],[0,0,-.8],[-1.5,8.2,9],[0,0,-.8]],
 [[0,12,12],[0,0,-1],[1,11,11],[0,0,-1]],
 [[1,11,11],[0,0,-1],[2,10.2,10.2],[0,0,-1]]];
function camera(t,c){const a=CH[c],b=CH[c+1],k=K[c];let u=io((t-a)/(b-a));const l=(p,q)=>p.map((x,i)=>x+(q[i]-x)*u);
 const p=l(k[0],k[2]),g=l(k[1],k[3]);let sh=(c==3&&t>HIT.fooled&&t<HIT.fooled+.35)?Math.sin(t*90)*.06:0;cam.position.set(p[0]+Math.sin(t*.8)*.06+sh,p[1]+Math.sin(t*.6)*.04,p[2]);cam.lookAt(...g)}
function draw(t,c){
 for(let i=0;i<M;i++){const s=robot(i,t,c);eu.set(0,s.ry,0);ro.compose(v.set(s.x,s.y,s.z),q.setFromEuler(eu),one);
  for(const p of P){dm.multiplyMatrices(ro,p.off(s));p.m.setMatrixAt(i,dm);
   if(p.role=='body')tmp.copy(C.w);else if(p.role=='eye')tmp.copy(s.st=='r'?C.r:s.st=='y'?C.y:C.m);else tmp.copy(C.f);p.m.setColorAt(i,tmp)}}
 for(const p of P){p.m.instanceMatrix.needsUpdate=true;p.m.instanceColor.needsUpdate=true}
 const zr=state(Z,t,c)=='r';ringM.color.copy(zr?C.r:C.m);ringM.opacity=zr?.95:.0;ring.scale.setScalar(1+.08*Math.sin(t*5));redL.position.set(ZX,1.6,ZZ+.6);redL.intensity=zr?6:0;lakeL.position.set(0,3,1);
 linkM.opacity=(c==4&&t>HIT.spread-.1)?.75*(.7+.3*Math.sin(t*8)):(c==0&&t>HIT.fourteen0)?.5:0;
}
function tagAt(id,X,Y,on){const e=$(id);e.style.opacity=on;e.style.left=Math.max(30,Math.min(X-e.offsetWidth/2,1050-e.offsetWidth))+'px';e.style.top=(Y-e.offsetHeight/2)+'px'}
const prj=(x,y,z)=>{const p=new T.Vector3(x,y,z).project(cam);return [(p.x+1)/2*1080,(1-p.y)/2*1920]};
function pose(id,t0,t1,t,{x,y,rot=0,from=1.35,dur=.36,dx=0}){const e=$(id);let o=t<t0?0:clamp((t-t0)/.1);o*=1-clamp((t-t1)/.14);e.style.opacity=o;if(!o)return;const s=from+(1-from)*back((t-t0)/dur);
 e.style.left=(x-e.offsetWidth/2+dx*(1-out3((t-t0)/.35)))+'px';e.style.top=(y-e.offsetHeight/2+Math.sin(t*2.3+y)*6)+'px';e.style.transform=`scale(${s}) rotate(${rot+Math.sin(t*1.7+y)*.6}deg)`}
function head(id,t0,t1,t){const e=$(id),o=(t0<0?1:clamp((t-t0)/.12))*(1-clamp((t-t1)/.12));e.style.opacity=o;e.style.transform=`translate(${(1-out3(t0<0?1:(t-t0)/.35))*-90}px,${Math.sin(t*2)*4}px)`}
const BIT=["..XXXX..",".X....X.","X.X..X.X","X......X",".XXXXXX.","..X..X..","XXXXXXXX","X.XXXX.X"];
$('bit').innerHTML=BIT.map((r,y)=>[...r].map((ch,x)=>ch=='X'?`<rect x="${x}" y="${y}" width="1" height="1" fill="#f3f5f7"/>`:'').join('')).join('')+'<rect x="2" y="2" width="1" height="1" fill="#3DF5C8"/><rect x="5" y="2" width="1" height="1" fill="#3DF5C8"/>';
const SRC='Source: Google DeepMind, Paglieri et al., arXiv 2609.04170,<br>Sep 3, 2026 · Our 3D illustration, made with code';
window.seek=async function(t){let c=0;CH.forEach((x,k)=>{if(t>=x&&k<8)c=k});
 camera(t,c);draw(t,c);R.render(S,cam);
 $('lab').innerHTML=c==7?'Voice: AI-generated · 3D made with code':SRC;
 $('bit').style.transform=`translateY(${Math.sin(t*3)*6}px) rotate(${Math.sin(t*2)*5}deg)`;
 head('h0',-1,CH[1]-.12,t);pose('s0',HIT.nobody0-.1,CH[1]-.1,t,{x:540,y:660,rot:-2,from:2});
 pose('c1',HIT.hundred-.4,CH[2]-.1,t,{x:540,y:520,rot:1.5,dx:200});
 {let n,lab,tt,col;if(c==2){n=Math.round(37*out3((t-CH[2]-.1)/(HIT.hour-CH[2]+.2)));lab='HONEST WORK';tt='UNDER 1 HOUR';col='#14181d'}else{n=t<HIT.last34-.1?37:37+Math.round(34*out3((t-HIT.last34+.1)/(HIT.minutes-HIT.last34+.5)));lab='AFTER THE CHEAT';tt='"SOLVED" · 27 MINUTES';col='#d62a2a'}
  $('ctw').textContent=n+' / 71';$('ctw').style.color=col;$('ctl').textContent=lab;$('ctl').className=c==3?'lb r':'lb';$('ctt').textContent=tt;}
 pose('ct',CH[2]+.05,CH[4]-.1,t,{x:540,y:560,rot:c==3?-1.5:1.5,dx:c==2?200:0,from:c==3&&t<CH[3]+.4?1.15:1.35});
 pose('s3',HIT.fooled-.1,HIT.last34-.15,t,{x:540,y:830,rot:-3,from:2});
 pose('c4',HIT.library-.6,CH[5]-.1,t,{x:540,y:520,rot:-1.5,dx:-200});
 pose('c5',CH[5]+.05,CH[6]-.1,t,{x:540,y:470,rot:1.5,dx:200});
 pose('q5',HIT.sixty-.05,CH[6]-.1,t,{x:560,y:760,rot:-2,dx:150});
 pose('s5',HIT.nobody-.1,CH[6]-.1,t,{x:540,y:960,rot:-3,from:2});
 pose('c6',CH[6]+.05,CH[7]-.1,t,{x:540,y:480,rot:-1.5,dx:-200});
 pose('sd',CH[6]+.35,CH[7]-.1,t,{x:540,y:760,rot:1.5,dx:200});
 pose('nx',CH[7]+.06,END+1,t,{x:540,y:600,rot:1.5});
 {const z=t-HIT.fooled+.02;$('fl').style.opacity=(z>0&&z<.4)?(1-z/.4)*.6:0}
 {let i=CAP.length-1;while(i>0&&t<CAP[i][0][0]-.02)i--;const Q=CAP[i],nx=CAP[i+1]?CAP[i+1][0][0]:END;const show=t>=Q[0][0]-.02&&t<Math.min(nx,Q[Q.length-1][0]+.85);let k=0;Q.forEach((w,j)=>{if(t>=w[0])k=j});$('cap').innerHTML=show?'<div>'+Q.map((w,j)=>`<b class="${j==k?'on':''}">${w[1]}</b>`).join(' ')+'</div>':''}
 {let p=prj(ZX,2.0,ZZ);tagAt('tR',p[0],Math.max(p[1],800),(c==0||c==3&&t>HIT.fooled)?1:0);const wi=WB[3];const [wx,wz]=pos(wi);p=prj(wx,2.0,wz);tagAt('tN',p[0],Math.min(Math.max(p[1],860),1130),(c==5&&t>HIT.whistle+.2&&t<HIT.nobody-.2)?1:0)}
 let wx=-900;[CH[1],CH[4],CH[6]].forEach(x=>{const z=(t-(x-.2))/.4;if(z>=0&&z<=1)wx=-700+2500*z});$('wipe').style.left=wx+'px';
};
await Promise.all(['40px Anton','40px InterB','40px InterM'].map(f=>document.fonts.load(f)));await seek(0);window.READY=true;
