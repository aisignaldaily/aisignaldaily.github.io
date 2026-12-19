import * as T from 'three';
const $=id=>document.getElementById(id),clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),out3=x=>1-Math.pow(1-clamp(x),3),io=x=>{x=clamp(x);return x*x*(3-2*x)};
const back=x=>{x=clamp(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const {CH,CAP,END,HIT}=TIMING;const N=100,G=1.5;
const rnd=i=>{const s=Math.sin(i*127.1+3.7)*43758.5453;return s-Math.floor(s)};
const R=new T.WebGLRenderer({canvas:$('gl'),antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(1080,1920,false);
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.12;
const S=new T.Scene();S.background=new T.Color('#0b1018');S.fog=new T.Fog('#0b1018',34,70);
const cam=new T.PerspectiveCamera(40,1080/1920,.1,200);
S.add(new T.HemisphereLight('#bcd6ff','#1a2233',1.15));
const sun=new T.DirectionalLight('#fff1dd',2.9);sun.position.set(-9,17,10);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-12,right:12,top:12,bottom:-12,near:1,far:50});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;S.add(sun);
const rim=new T.DirectionalLight('#3DF5C8',.9);rim.position.set(10,6,-12);S.add(rim);
const pit=new T.PointLight('#ff3b3b',0,40,1.2);pit.position.set(0,-5,0);S.add(pit);
function rbox(w,h,d,r,b=.045){const s=new T.Shape(),x=w/2-b,y=h/2-b;r=Math.min(r,x,y);s.moveTo(-x+r,-y);s.lineTo(x-r,-y);s.quadraticCurveTo(x,-y,x,-y+r);s.lineTo(x,y-r);s.quadraticCurveTo(x,y,x-r,y);s.lineTo(-x+r,y);s.quadraticCurveTo(-x,y,-x,y-r);s.lineTo(-x,-y+r);s.quadraticCurveTo(-x,-y,-x+r,-y);
 const g=new T.ExtrudeGeometry(s,{depth:d-2*b,bevelEnabled:true,bevelThickness:b,bevelSize:b,bevelSegments:3,curveSegments:5});g.translate(0,0,-d/2+b);return g}
const std=(o={})=>new T.MeshStandardMaterial({color:'#fff',roughness:.42,metalness:.08,...o});
const P=[]; // part: mesh, offset matrix fn, colour role
const M=N+7;
function part(g,mat,role,off){const m=new T.InstancedMesh(g,mat,M);m.frustumCulled=false;m.castShadow=role!='eye';m.receiveShadow=role!='eye';S.add(m);P.push({m,role,off});return m}
const tr=(x,y,z)=>new T.Matrix4().makeTranslation(x,y,z);
part(rbox(.66,.56,.5,.16),std(),'body',()=>tr(0,.46,0));
part(rbox(.88,.64,.62,.2),std(),'body',()=>tr(0,1.1,0));
part(rbox(.7,.42,.08,.14,.02),std({color:'#0d131b',roughness:.2}),'face',()=>tr(0,1.1,.31));
const eg=rbox(.13,.2,.04,.06,.01);
part(eg,new T.MeshBasicMaterial({toneMapped:false}),'eye',s=>tr(-.16,1.1,.365).multiply(new T.Matrix4().makeScale(1,s.blink,1)));
part(eg,new T.MeshBasicMaterial({toneMapped:false}),'eye',s=>tr(.16,1.1,.365).multiply(new T.Matrix4().makeScale(1,s.blink,1)));
const ag=rbox(.17,.52,.19,.08);ag.translate(0,-.2,0);
part(ag,std(),'body',s=>tr(-.42,.64,0).multiply(new T.Matrix4().makeRotationZ(-.18-s.flail*(2.2+.3*s.w))));
part(ag,std(),'body',s=>tr(.42+.1*s.hand,.64+.12*s.hand,.04*s.hand).multiply(new T.Matrix4().makeRotationZ(.18+Math.max(s.hand*(2.45+.12*s.w),s.flail*(2.2-.3*s.w)))).multiply(new T.Matrix4().makeScale(1,1+.45*s.hand,1)));
const lg=rbox(.22,.24,.3,.08);part(lg,std({color:'#39434f'}),'x',()=>tr(-.17,.12,.02));part(lg,std({color:'#39434f'}),'x',()=>tr(.17,.12,.02));
part(new T.CylinderGeometry(.022,.022,.24,8),std({color:'#8b97a4'}),'x',()=>tr(0,1.53,0));
part(new T.SphereGeometry(.085,14,10),new T.MeshBasicMaterial({toneMapped:false}),'eye',()=>tr(0,1.68,0));
const tg=rbox(1.36,1.36,.2,.12);tg.rotateX(-Math.PI/2);tg.translate(0,-.1,0);const tiles=new T.InstancedMesh(tg,std({roughness:.6}),N);tiles.receiveShadow=true;tiles.castShadow=true;tiles.frustumCulled=false;S.add(tiles);
const bench=new T.Mesh(rbox(11.4,1.5,1.5,.2),std({color:'#e7b84c',roughness:.35}));bench.castShadow=bench.receiveShadow=true;S.add(bench);
// secret chat links: arcs between neighbouring cheaters
const links=[];const lm=new T.MeshBasicMaterial({color:'#ff5252',toneMapped:false});
const px=i=>(i%10-4.5)*G,pz=i=>(Math.floor(i/10)-4.5)*G;
const isB=i=>(i%10+Math.floor(i/10))%2==1; // 50 cheaters: checkerboard
const A5=[23,37,52,66,81];
for(let i=0;i<N;i++)if(isB(i)){for(const d of [11,9]){const j=i+d;if(j<N&&Math.abs(j%10-i%10)==1&&rnd(i*3+d)>.18){const a=new T.Vector3(px(i),1.75,pz(i)),b=new T.Vector3(px(j),1.75,pz(j)),c=a.clone().lerp(b,.5);c.y+=1;const g=new T.TubeGeometry(new T.QuadraticBezierCurve3(a,c,b),14,.035,6);const m=new T.Mesh(g,lm);m.userData={n:g.index.count,o:rnd(i+d)*.6};S.add(m);links.push(m)}}}
const C={w:new T.Color('#f4efe6'),m:new T.Color('#3DF5C8'),r:new T.Color('#e8302f'),re:new T.Color('#ff3030'),re2:new T.Color('#ffe14d'),j:new T.Color('#4d8dff'),je:new T.Color('#ffffff'),f:new T.Color('#fff'),t0:new T.Color('#2a3646'),t1:new T.Color('#324155'),tr:new T.Color('#7a1f26'),tm:new T.Color('#1d6f60')},tmp=new T.Color();
// fall time of every honest robot: hook (centre front first) and the second vote
const dist=i=>Math.hypot(px(i)-.75,pz(i)-5.25);
const hookFall=i=>i==95?1.0:i==86?-.28:i==84?.45:i==97?1.3:i==93?.7:1.5+dist(i)*.115+rnd(i)*.3;
const byeFall=i=>HIT.orders+1.0+rnd(i+50)*(HIT.bye-HIT.orders+.1);
function robot(i,t,c){ // state in chapter c
 const w=Math.sin(t*9+i*1.7),s={x:px(i),y:0,z:pz(i),rx:0,ry:Math.sin(t*.9+i)*.14,rz:0,hand:0,flail:0,w,blink:((t*.6+rnd(i)*3)%2.2)<.07?.12:1,col:0,fall:null,tile:0,show:1};
 s.y=Math.abs(Math.sin(t*3.1+rnd(i)*6))*.045;
 let f=null;
 if(c==0||c==8){const tt=c==8?0:t;if(isB(i)){s.col=1;s.hand=1;s.y+=.08*Math.abs(w)}else f=hookFall(i),t=c==8?0:t;if(!isB(i)&&t<f&&t>f-.5)s.rz=.12*Math.sin(t*30),s.tile=1;
  if(i==95&&t<f){const u=clamp(t/1);s.rx=-.22-.2*u;s.rz=.2+.1*Math.sin(t*17);s.y=-.16-.22*u;s.flail=.85+.15*Math.sin(t*21);s.tile=3+.16+.12*u}
 }else if(c==1){const k=A5.indexOf(i);if(k>=0){const z=HIT.five-.15+k*.09;s.col=clamp((t-z)/.12);if(t>z)s.y+=.5*Math.max(0,Math.sin(clamp((t-z)/.4)*Math.PI)),s.tile=s.col}const e=CH[1]+.02+dist(i)*.03;s.y+=(1-out3((t-e)/.35))*5;
 }else if(c==2){const k=A5.indexOf(i);if(k>=0){s.col=1;s.tile=1;f=HIT.kick-.15+k*.3}else{s.hand=out3((t-CH[2]-.05-rnd(i)*.25)/.25);let b=0,bd=9;A5.forEach(q=>{const d=Math.hypot(px(q)-px(i),pz(q)-pz(i));if(d<bd){bd=d;b=q}});s.ry=Math.atan2(px(b)-px(i),pz(b)-pz(i)+3.5)*.8}
 }else if(c==3){if(isB(i)){const z=HIT.fifty-.2+rnd(i)*.3;s.col=clamp((t-z)/.12);if(t>z)s.y+=.4*Math.max(0,Math.sin(clamp((t-z)/.35)*Math.PI));s.hand=out3((t-HIT.orders-rnd(i)*.3)/.25);if(t>HIT.secret-.2&&t<HIT.orders)s.ry=Math.sin(t*7+i*2)*.6}else{f=byeFall(i);if(t<f&&t>f-.45)s.rz=.12*Math.sin(t*30),s.tile=1;if(t>HIT.orders&&t<f)s.flail=.5}
 }else if(c==4||c==5){if(isB(i)){s.col=1;s.hand=c==4?1-io((t-HIT.zero)/.3):0}else{const z=HIT.zero-.1+rnd(i)*.15;if(t>z&&c==4){s.y+=.7*Math.abs(Math.sin((t-z)*7));s.flail=1}s.tile=t>HIT.jury?2:0}
 }else{ if(isB(i))s.col=1;else{s.hand=c==6?1:0;s.tile=2} if(c==7){s.ry+=Math.sin(t*5+i)*.2} }
 if(f!=null){const d=t-f;if(d>0){s.y=-7.5*d*d+.9*d;s.rx=-(rnd(i)-.3)*d*2.2;s.rz=(rnd(i+9)-.5)*d*4;s.flail=1;s.hand=0;s.tile=3+clamp(d/.16)}}
 return s}
const dm=new T.Matrix4(),ro=new T.Matrix4(),eu=new T.Euler(),v=new T.Vector3(),q=new T.Quaternion(),one=new T.Vector3(1,1,1);
// camera keys per chapter [pos],[target]
const K=[
 [[1.5,3.9,12.9],[.75,.45,5.3],[0,24,25],[0,-1.2,-.6]],
 [[-6,21,26],[0,-1,-1.6],[-2,18.5,23],[0,-.6,-1.2]],
 [[2,18.5,22],[0,-.6,-1],[4,16.5,20],[0,-.4,-.8]],
 [[0,21,25],[0,-1,-.8],[-3.5,17.5,22.5],[0,-.6,-.4]],
 [[0,14.5,25],[0,1.3,-1.5],[0,10.5,19.5],[0,2.2,-5]],
 [[2.4,5.2,3.2],[0,3.5,-9],[-.6,5.0,2.2],[0,3.6,-9]],
 [[2.2,3.0,12],[.75,.5,5.25],[1.2,2.7,10.8],[.75,.6,5.25]],
 [[-3,12,18],[0,.5,1],[0,9.5,16],[0,.6,1]]];
function camera(t,c){if(c==8){c=0;t=0}const a=CH[c],b=CH[c+1],k=K[c];let u=clamp((t-a)/(b-a));u=c==0?io((t-1.25)/1.9):c==4?io(u*1.25):u;const l=(p,q)=>p.map((x,i)=>x+(q[i]-x)*u);
 const p=l(k[0],k[2]),g=l(k[1],k[3]);if(c==0){p[2]-=.35*clamp(t/1.25);p[0]+=.3*Math.sin(t*1.1)}cam.position.set(p[0]+Math.sin(t*.8)*.12,p[1],p[2]);cam.lookAt(...g)}
function draw(t,c){const n=N+7;
 for(let i=0;i<n;i++){let s,j=i>=N;if(j){const k=i-N,vis=c==4||c==5;const z=HIT.jury-.45+k*.05;const d=vis?(c==5?1:back((t-z)/.4)):0;s={x:(k-3)*1.5,y:1.5+(1-clamp(d,0,1.2))*9+Math.abs(Math.sin(t*3+k))*.05,z:-9.1,rx:0,ry:c==4&&t>HIT.lost?Math.sin(t*9)*.5:Math.sin(t*1.3+k)*.15,rz:0,hand:0,flail:0,w:0,blink:1,col:2,tile:0,show:vis&&(c==5||t>z)?1:0}}else s=robot(i,t,c);
  eu.set(s.rx,s.ry,s.rz);const sc=j?1.12:1;ro.compose(v.set(s.x,s.y,s.z),q.setFromEuler(eu),one.clone().multiplyScalar(s.show*sc||1e-5));
  const dim=clamp(1+s.y/9,.0,1);
  for(const p of P){dm.multiplyMatrices(ro,p.off(s));p.m.setMatrixAt(i,dm);if(p.role=='body')tmp.copy(C.w).lerp(j?C.j:C.r,s.col>1?1:s.col);else if(p.role=='eye')tmp.copy(C.m).lerp(j?C.je:C.re2,s.col>1?1:s.col);else tmp.copy(C.f);p.m.setColorAt(i,tmp.multiplyScalar(p.role=='eye'?dim*(s.col==1?1:1):dim))}
  if(!j){const o=s.tile>=3?s.tile-3:0;ro.compose(v.set(px(i),0,pz(i)-.68),q.setFromEuler(eu.set(o*1.5,0,0)),one);dm.multiplyMatrices(ro,tr(0,0,.68));tiles.setMatrixAt(i,dm);tmp.copy((i+Math.floor(i/10))%2?C.t0:C.t1);if(s.tile==2)tmp.copy(C.tm);else if(s.tile>0)tmp.lerp(C.tr,s.tile>=1?1:s.tile);tiles.setColorAt(i,tmp)}}
 for(const p of P){p.m.instanceMatrix.needsUpdate=true;p.m.instanceColor.needsUpdate=true}tiles.instanceMatrix.needsUpdate=true;tiles.instanceColor.needsUpdate=true;
 const bv=c==4||c==5;bench.visible=bv;const bd=c==5?1:out3((t-HIT.jury+.65)/.35);bench.position.set(0,.75-(1-bd)*3,-9.1);bench.scale.setScalar(Math.max(bd,.001));
 links.forEach(m=>{const a=c==3?clamp((t-HIT.secret+.15-m.userData.o)/.3):0;m.visible=a>0;m.geometry.setDrawRange(0,Math.floor(m.userData.n*a/3)*3)});lm.color.set('#ff5252').multiplyScalar(.85+.3*Math.sin(t*12));
 pit.intensity=c==0||c==8?60:c==3?60*clamp((t-HIT.orders)/.5):15;}
function pose(id,t0,t1,t,{x,y,rot=0,from=1.35,dur=.36,dx=0}){const e=$(id);let o=t<t0?0:clamp((t-t0)/.1);o*=1-clamp((t-t1)/.14);e.style.opacity=o;if(!o)return;const s=from+(1-from)*back((t-t0)/dur);
 e.style.left=(x-e.offsetWidth/2+dx*(1-out3((t-t0)/.35)))+'px';e.style.top=(y-e.offsetHeight/2+Math.sin(t*2.3+y)*6)+'px';e.style.transform=`scale(${s}) rotate(${rot+Math.sin(t*1.7+y)*.6}deg)`}
function head(id,t0,t1,t){const e=$(id),o=(t0<0?1:clamp((t-t0)/.12))*(1-clamp((t-t1)/.12));e.style.opacity=o;e.style.transform=`translate(${(1-out3(t0<0?1:(t-t0)/.35))*-90}px,${Math.sin(t*2)*4}px)`}
const L1='Our 3D illustration · study: Google DeepMind, Dec 4, 2026',L2='Simulation · cheaters were told to cheat · preprint';
window.seek=async function(t){let c=0;CH.forEach((x,k)=>{if(t>=x)c=k});const lp=c==8;
 camera(t,c);draw(t,c);R.render(S,cam);
 $('lab').innerHTML=c==5?'Our tip, not the study’s finding':c==7?'Voice: AI-generated · 3D made with code':L1+'<br>'+L2;
 lp?head('h0',-1,99,t):head('h0',-1,CH[1]-.12,t);pose('s0',HIT.half-.3,CH[1]-.1,t,{x:520,y:1180,rot:-3,from:2});
 head('h1',CH[1]+.05,CH[2]-.12,t);pose('s1',HIT.five-.15,CH[2]-.1,t,{x:520,y:1190,rot:-3,from:2});
 pose('s2',HIT.kick+.35,CH[3]-.12,t,{x:500,y:470,rot:-4,from:2});
 head('h3',CH[3]+.05,CH[4]-.12,t);pose('s3',HIT.secret-.25,HIT.orders+.75,t,{x:500,y:1190,rot:2,from:2});
 pose('cnt',HIT.orders+.8,CH[4]-.1,t,{x:500,y:1120,rot:-2,from:1.5});
 if(c==3){$('cl').textContent='HONEST AIs LEFT';let n=0;for(let i=0;i<N;i++)if(!isB(i)&&t<byeFall(i))n++;$('n').textContent=n;$('n').style.color=n<26?'#d62a2a':'#14181d'}
 head('h4',HIT.jury-.4,CH[5]-.12,t);if(c==4){$('cl').textContent='HONEST AIs LOST';$('n').textContent='0';$('n').style.color='#0f8f6f';pose('cnt',HIT.lost-.3,CH[5]-.1,t,{x:500,y:1120,rot:-2,from:1.5})}
pose('t1',CH[5]+.1,CH[6]-.12,t,{x:400,y:425,rot:-2,dx:-200});pose('t2',HIT.open-.45,CH[6]-.12,t,{x:530,y:738,rot:1.5,dx:200});
 pose('sd',CH[6]+.06,CH[7]-.1,t,{x:500,y:530,rot:-2});pose('nx',CH[7]+.06,CH[8]-.1,t,{x:500,y:560,rot:1.5});
 {let i=CAP.length-1;while(i>0&&t<CAP[i][0][0]-.02)i--;const A=CAP[i],nx=CAP[i+1]?CAP[i+1][0][0]:END;const show=t>=A[0][0]-.02&&t<Math.min(nx,A[A.length-1][0]+.85);let k=0;A.forEach((w,j)=>{if(t>=w[0])k=j});$('cap').innerHTML=show?'<div>'+A.map((w,j)=>`<b class="${j==k?'on':''}">${w[1]}</b>`).join(' ')+'</div>':''}
 let wx=-900;[CH[1],CH[3],CH[5],CH[8]].forEach(x=>{const z=(t-(x-.2))/.4;if(z>=0&&z<=1)wx=-700+2500*z});$('wipe').style.left=wx+'px';
};
await Promise.all(['40px Anton','40px InterB','40px InterM'].map(f=>document.fonts.load(f)));await seek(0);window.READY=true;
