import * as T from 'three';
const $=id=>document.getElementById(id),clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),out3=x=>1-Math.pow(1-clamp(x),3),io=x=>{x=clamp(x);return x*x*(3-2*x)};
const back=x=>{x=clamp(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const {CH,CAP,END,HIT}=TIMING;const N=5,RR=1.75,SB=2;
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
const holoM=new T.MeshBasicMaterial({color:'#3DF5C8',toneMapped:false,transparent:true,opacity:.9});
const ghostM=new T.MeshBasicMaterial({color:'#3DF5C8',toneMapped:false,wireframe:true,transparent:true,opacity:.5});
const panels=[];for(let k=0;k<5;k++){const g=new T.Mesh(rbox(.3,.22,.03,.04,.008),holoM);S.add(g);panels.push(g)}
const core=new T.Mesh(new T.OctahedronGeometry(.26,0),holoM);S.add(core);
const ghost=new T.Mesh(new T.OctahedronGeometry(.42,0),ghostM);S.add(ghost);
const redRing=new T.Mesh(new T.RingGeometry(.45,.62,48),new T.MeshBasicMaterial({color:'#ff4d4d',toneMapped:false,transparent:true,side:T.DoubleSide}));redRing.rotation.x=-Math.PI/2;S.add(redRing);
const badgeM=new T.MeshBasicMaterial({color:'#3DF5C8',toneMapped:false});const badges=[];for(let k=0;k<N;k++){const b=new T.Mesh(rbox(.3,.16,.03,.05,.008),badgeM);S.add(b);badges.push(b)}
const bulbM=new T.MeshBasicMaterial({color:'#ffe9a8',toneMapped:false});for(let k=0;k<36;k++){const a=k/36*Math.PI*2,b=new T.Mesh(new T.SphereGeometry(.05,8,6),bulbM);b.position.set(Math.cos(a)*5.2,2.6+Math.sin(k*1.3)*.1,Math.sin(a)*5.2);S.add(b)}
const C={w:new T.Color('#f4efe6'),m:new T.Color('#3DF5C8'),r:new T.Color('#ff3b3b'),off:new T.Color('#2a323c'),f:new T.Color('#fff')},tmp=new T.Color();
const ang=i=>Math.PI/2+(i/N)*Math.PI*2+.35; // i=0 near camera
const pos=i=>[Math.cos(ang(i))*RR,Math.sin(ang(i))*RR];
const [sx,sz]=pos(SB);
const lerpA=(a,b,u)=>{let d=b-a;while(d>Math.PI)d-=2*Math.PI;while(d<-Math.PI)d+=2*Math.PI;return a+d*u};
// how much the others "know" (turn toward the saboteur) and red-eye level, per chapter
function know(t,c,i){if(c==0)return clamp((t-.15-i*.15)/.45);if(c==1)return 0;if(c==2)return clamp((t-HIT.caught+.6-i*.22)/.5);if(c==3||c==4)return 1;return 0}
function red(t,c){if(c==0)return 1;if(c==1)return 0;if(c==2)return clamp((t-HIT.caught+.4)/.4);if(c>=3&&c<=5)return 1;return 0}
function robot(i,t,c){const [x,z]=pos(i);const s={x,z,y:Math.abs(Math.sin(t*3.1+i))*.03,ry:0,arm:0,blink:((t*.6+rnd(i)*3)%2.2)<.07?.12:1,eye:1,red:0,sc:1,show:1,tint:0};
 const face=Math.atan2(-x,-z),look=Math.atan2(sx-x,sz-z);
 if(i==SB){s.red=red(t,c);s.ry=face+Math.sin(t*1.3)*.15;if(c==1&&t>HIT.secret-.1)s.ry=face+Math.sin(t*6)*.25;s.arm=c==3?.25+.25*Math.sin(t*5):0;}
 else{const u=io(know(t,c,i));s.ry=lerpA(face+Math.sin(t*.9+i)*.12,look,u);if(c==2&&u>.9)s.arm=.35;if(c==5&&t>HIT.pts-.3)s.arm=.5+.5*Math.sin(t*6+i);if(c==3)s.y=0}
 if(c>=6)s.ry=face+Math.sin(t*.9+i)*.12;
 return s}
const dm=new T.Matrix4(),ro=new T.Matrix4(),eu=new T.Euler(),v=new T.Vector3(),q=new T.Quaternion(),one=new T.Vector3(1,1,1);
const K=[
 [[.9,3.9,5.4],[-.3,1.0,-.9],[.7,3.3,4.6],[-.35,1.1,-1.0]],
 [[0,8,8.6],[0,.6,0],[0,6.4,7.4],[0,.7,0]],
 [[4.6,3.2,4.6],[sx*.5,1.1,sz*.5],[3.6,2.8,3.6],[sx*.6,1.1,sz*.6]],
 [[0,3.2,4.4],[0,1.4,0],[0,4.2,5.4],[0,1.2,0]],
 [[-4.8,4.2,4.2],[0,1.2,0],[-3.8,3.6,3.6],[0,1.3,0]],
 [[0,2.4,4.0],[0,1.5,0],[0,3.4,5.4],[0,1.3,0]],
 [[3.8,5.2,5.6],[0,1,0],[2.4,4.4,5.4],[0,1,0]],
 [[0,6,7.6],[0,.8,0],[0,5,6.6],[0,.8,0]],
 [[-3,5,7],[0,1,0],[-1.6,4.2,6.4],[0,1,0]]];
function camera(t,c){const a=CH[c],b=CH[c+1],k=K[c];let u=io((t-a)/(b-a));const l=(p,q)=>p.map((x,i)=>x+(q[i]-x)*u);
 const p=l(k[0],k[2]),g=l(k[1],k[3]);cam.position.set(p[0]+Math.sin(t*.8)*.06,p[1]+Math.sin(t*.6)*.04,p[2]);cam.lookAt(...g)}
function draw(t,c){
 for(let i=0;i<M;i++){const s=robot(i,t,c);eu.set(0,s.ry,0);ro.compose(v.set(s.x,s.y,s.z),q.setFromEuler(eu),one);
  for(const p of P){dm.multiplyMatrices(ro,p.off(s));p.m.setMatrixAt(i,dm);
   if(p.role=='body')tmp.copy(C.w);else if(p.role=='eye')tmp.copy(C.m).lerp(C.r,s.red);else tmp.copy(C.f);p.m.setColorAt(i,tmp)}
  const b=badges[i];const bo=c==5&&i!=SB?back((t-HIT.rules+.2-i*.08)/.4):0;b.visible=bo>0;if(bo>0){b.position.set(s.x*.9,1.95+Math.sin(t*3+i)*.04,s.z*.72);b.scale.setScalar(Math.max(bo,.01));b.lookAt(cam.position)}}
 for(const p of P){p.m.instanceMatrix.needsUpdate=true;p.m.instanceColor.needsUpdate=true}
 const rd=red(t,c);redL.position.set(sx,.3,sz);redL.intensity=14*rd*(.8+.2*Math.sin(t*8));redRing.position.set(sx,.02,sz);redRing.material.opacity=rd*.9;redRing.scale.setScalar(1+.08*Math.sin(t*5));
 // deal hologram: 0 whole, 1 broken (flying apart)
 let br=0;if(c==0)br=clamp((t-HIT.nodeal+.2)/.5);if(c==3)br=clamp((t-HIT.nod+.3)/.5);if(c==4)br=1;if(c==5)br=1-clamp((t-HIT.rules)/.8);
 const hc=tmp.copy(C.m).lerp(C.r,Math.min(1,br*1.5));holoM.color.copy(hc);ringM.color.copy(C.m).lerp(C.r,c>=3&&c<=4?.8:0);lakeL.color.copy(hc);
 panels.forEach((g,k)=>{const a=t*.6+k/5*Math.PI*2,r=.45+br*1.4*(1+rnd(k)),y=1.12+Math.sin(t*2+k)*.04+br*(rnd(k+2)-.3)*1.2;g.position.set(Math.cos(a)*r,y,Math.sin(a)*r);g.lookAt(0,y,0);g.rotation.z+=br*(rnd(k)*3);holoM.opacity=.9-br*.5});
 core.position.set(0,1.15+Math.sin(t*2)*.06,0);core.rotation.set(t*.7,t,0);core.scale.setScalar(1-br*.7);
 const gh=c==4?clamp((t-CH[4]-.3)/.5):0;ghost.visible=gh>0;ghost.position.set(0,1.3,0);ghost.rotation.set(0,t*.8,0);ghost.scale.setScalar(.6+.4*out3(gh));ghostM.opacity=.6*gh;
 lakeL.intensity=22*(1-br*.4);
}
function pose(id,t0,t1,t,{x,y,rot=0,from=1.35,dur=.36,dx=0}){const e=$(id);let o=t<t0?0:clamp((t-t0)/.1);o*=1-clamp((t-t1)/.14);e.style.opacity=o;if(!o)return;const s=from+(1-from)*back((t-t0)/dur);
 e.style.left=(x-e.offsetWidth/2+dx*(1-out3((t-t0)/.35)))+'px';e.style.top=(y-e.offsetHeight/2+Math.sin(t*2.3+y)*6)+'px';e.style.transform=`scale(${s}) rotate(${rot+Math.sin(t*1.7+y)*.6}deg)`}
function head(id,t0,t1,t){const e=$(id),o=(t0<0?1:clamp((t-t0)/.12))*(1-clamp((t-t1)/.12));e.style.opacity=o;e.style.transform=`translate(${(1-out3(t0<0?1:(t-t0)/.35))*-90}px,${Math.sin(t*2)*4}px)`}
const BIT=["..XXXX..",".X....X.","X.X..X.X","X......X",".XXXXXX.","..X..X..","XXXXXXXX","X.XXXX.X"];
$('bit').innerHTML=BIT.map((r,y)=>[...r].map((ch,x)=>ch=='X'?`<rect x="${x}" y="${y}" width="1" height="1" fill="#f3f5f7"/>`:'').join('')).join('')+'<rect x="2" y="2" width="1" height="1" fill="#3DF5C8"/><rect x="5" y="2" width="1" height="1" fill="#3DF5C8"/>';
const SRC='Source: Sarker et al., UMass Amherst, arXiv 2610.31971, Oct 2026<br>Our 3D illustration, made with code';
window.seek=async function(t){let c=0;CH.forEach((x,k)=>{if(t>=x&&k<8)c=k});
 camera(t,c);draw(t,c);R.render(S,cam);
 $('lab').innerHTML=c==7?'Voice: AI-generated · 3D made with code':SRC;
 $('bit').style.transform=`translateY(${Math.sin(t*3)*6}px) rotate(${Math.sin(t*2)*5}deg)`;
 head('h0',-1,CH[1]-.12,t);pose('s0',HIT.nodeal-.15,CH[1]-.1,t,{x:540,y:1120,rot:-3,from:2});
  pose('pp',CH[1]+.1,HIT.game-.2,t,{x:540,y:560,rot:1.5,dx:200});
 pose('s2',HIT.game-.15,CH[3]-.1,t,{x:540,y:480,rot:-3,from:2});pose('c2',HIT.pct-.15,CH[3]-.1,t,{x:540,y:1120,rot:2,dx:200});
 pose('s3',HIT.nod-.25,CH[4]-.1,t,{x:540,y:480,rot:-4,from:2});pose('c3',HIT.up65-.25,CH[4]-.1,t,{x:540,y:1120,rot:2,dx:-200});
 pose('c4',CH[4]+.1,CH[5]-.1,t,{x:540,y:520,rot:-2,dx:200});
 pose('c5',CH[5]+.1,CH[6]-.1,t,{x:540,y:520,rot:-2,dx:-200});pose('s5',HIT.pts-.2,CH[6]-.1,t,{x:540,y:1120,rot:-3,from:2});
 pose('c6',HIT.agent-.2,CH[7]-1.5,t,{x:540,y:560,rot:-2,dx:200});
 pose('sd',CH[7]-1.45,CH[7]-.1,t,{x:540,y:560,rot:-2});pose('nx',CH[7]+.06,END+1,t,{x:540,y:600,rot:1.5});
 {let i=CAP.length-1;while(i>0&&t<CAP[i][0][0]-.02)i--;const A=CAP[i],nx=CAP[i+1]?CAP[i+1][0][0]:END;const show=t>=A[0][0]-.02&&t<Math.min(nx,A[A.length-1][0]+.85);let k=0;A.forEach((w,j)=>{if(t>=w[0])k=j});$('cap').innerHTML=show?'<div>'+A.map((w,j)=>`<b class="${j==k?'on':''}">${w[1]}</b>`).join(' ')+'</div>':''}
 {const p=new T.Vector3(sx,1.85,sz).project(cam);const X=(p.x+1)/2*1080,Y=(1-p.y)/2*1920;const on=(c==0&&t>.15&&t<HIT.nodeal-.2)||(c==2&&t>HIT.caught)?1:0;const e=$('tag'),tx=Math.min(X+175,710),ty=Y+95;e.style.opacity=on;e.style.left=(tx)+'px';e.style.top=(ty-25)+'px';const L=$('lnl');L.setAttribute('x1',X+75);L.setAttribute('y1',Y+95);L.setAttribute('x2',tx);L.setAttribute('y2',ty);L.style.opacity=on}
 let wx=-900;[CH[3],CH[5],CH[6]].forEach(x=>{const z=(t-(x-.2))/.4;if(z>=0&&z<=1)wx=-700+2500*z});$('wipe').style.left=wx+'px';
};
await Promise.all(['40px Anton','40px InterB','40px InterM'].map(f=>document.fonts.load(f)));await seek(0);window.READY=true;
