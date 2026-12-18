const $=id=>document.getElementById(id),clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ease=x=>{x=clamp(x);return x*x*(3-2*x)},out3=x=>1-Math.pow(1-clamp(x),3);
const back=x=>{x=clamp(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},mix=(a,b,k)=>a.map((v,i)=>v+(b[i]-v)*k);
// CH: 0 rise,1 door,2 inside,3 piano,4 bunk,5 swing,6 score,7 look closer,8 teddy,9 flowers,10 send,11 loop
const {CH,CAP,END}=TIMING,LAST=11;
let EX=1,A,paper,desk,land,clip,scan,pins=[],shOld='';
const TED=[2.05,24.32,2.75],VASE=[28.5,5.2,4.2],TIRE=[40.45,-1,2.5];
function cam(p,l,fov){const c=A.camera;c.up.set(0,1,0);c.fov=fov;c.near=p[2]>25?6:.25;c.far=700;c.aspect=1080/1920;c.position.copy(A.toWorld(...p));c.lookAt(A.toWorld(...l));c.updateProjectionMatrix()}
const proj=p=>{const v=A.toWorld(...p).project(A.camera);return[(v.x+1)*540,(1-v.y)*960]};
function pose(id,t0,t1,t,{x,y,rot=0,from=1.5,dur=.34}){const e=$(id);let o=t<t0?0:clamp((t-t0)/.08);o*=1-clamp((t-t1)/.14);e.style.opacity=o;if(!o)return;const s=from+(1-from)*back((t-t0)/dur);
 e.style.left=(x-e.offsetWidth/2)+'px';e.style.top=(y-e.offsetHeight/2+Math.sin(t*2.3+t0)*5)+'px';e.style.transform=`scale(${s}) rotate(${rot+Math.sin(t*1.7+t0)*.5}deg)`}
function head(id,t0,t1,t){const e=$(id),o=(t0<=0?1:clamp((t-t0)/.12))*(1-clamp((t-t1)/.12));e.style.opacity=o;e.style.transform=`translate(${(1-out3(t0<=0?1:(t-t0)/.35))*-90}px,${Math.sin(t*2)*4}px) rotate(-1.2deg)`}
// sketch inset: crop centre (px on sketch.png), zoom, circle radius, time
function inset(show,q,cx,cy,z,rx,ry,qc,y=335){const e=$('in'),l=$('inl');const o=show?1:0;e.style.opacity=o;l.style.opacity=o;if(!o)return;
 const k=out3(q/.3);e.style.transform=`translateX(${(1-k)*-460}px) rotate(${-4+Math.sin(window.T*1.6)*.7}deg)`;e.style.top=y+'px';l.style.left='84px';l.style.top=(y+408)+'px';l.style.transform=`translateX(${(1-k)*-460}px) rotate(-4deg)`;
 $('im').style.transform=`translate(${200-cx*z}px,${200-cy*z}px) scale(${z})`;$('ic').setAttribute('rx',rx);$('ic').setAttribute('ry',ry);$('ic').setAttribute('stroke-dashoffset',100*(1-ease((q-qc)/.4)));$('ic').style.opacity=q>qc?1:0}
const PINS=[[9.5,-1],[9.5,-3.6],[1.6,6],[16.2,2.2],[20,6.5],[28.5,5.2],[36,8.5],[31.5,11.8],[2.2,22],[29.5,22],[13.4,22.7],[43.6,2.2],[-7.5,5],[15.3,16],[5,11],[27.5,26]];
window.seek=function(t){window.T=t;
 const lp=t>=CH[LAST];let c=0;CH.forEach((v,k)=>{if(t>=v)c=k});const q=t-CH[c],D=(CH[c+1]||END)-CH[c],u=clamp(q/D);
 A.setRoof(true);A.house.scale.y=1;paper.visible=desk.visible=false;land.visible=true;let doors=1;A.setLights(1);
 let clipx=999;if(c==0||lp){clipx=lp?17.5:17.5+36*ease(clamp((q-.12)/1.25));A.setRoof(false);paper.visible=desk.visible=true;land.visible=false;doors=.6;
  const a=lp?-.07*(END-t)/(END-CH[LAST]):out3(u*.8)*.75+u*.25;
  cam(mix([24,-52,80],[17,-42,62],a),mix([18.8,18.5,0],[17.4,14.5,0],a),40.5);
 }else if(c==1){doors=ease((q+.1)/1.1);const k=ease(u)*.7+u*.3;cam(mix([9.4,-19,6.8],[9.7,-2.2,6.4],k),mix([10.5,0,7.2],[11.6,9,5.2],k),58);
 }else if(c==2){doors=1;const k=ease(u)*.5+u*.5;cam(mix([4.6,9.6,6.5],[13.4,9.6,6.4],k),mix([24,4.6,4.4],[29.5,6.2,4.2],k),66);
 }else if(c==3){doors=0;cam(mix([10.4,9.4,6.5],[8.2,8.2,6],out3(u)*.6+u*.4),mix([1,5.8,5],[1,5.9,4.8],u),62);
 }else if(c==4){doors=0;cam(mix([11.2,17.6,6.6],[10,18.6,6.3],out3(u)*.6+u*.4),mix([2,22.4,5.2],[2,22.5,5],u),66);
 }else if(c==5){doors=0;A.items['tire swing'].rotation.x=.32*Math.sin(q*3.4);cam(mix([31,-15,5],[33.5,-12.5,4.8],out3(u)*.6+u*.4),mix([41.2,0,4.4],[41,0,3.6],u),58);
 }else if(c==6){A.setRoof(false);paper.visible=desk.visible=true;land.visible=false;doors=.4;const a=-.2+u*.36;cam([18+80*Math.sin(a),11-58*Math.cos(a),86-u*5],[18,13,0],54);
 }else if(c==7){doors=0;cam(mix([10.6,18.4,6.2],[8.6,20,5.7],u),mix([2,22.6,4.8],[2,23.2,4.2],u),64);
 }else if(c==8){doors=0;cam(mix([7.6,20.6,5.5],[6.6,21.3,5.1],out3(u)*.5+u*.5),mix([1.9,23.9,2.7],[1.9,24,2.5],u),50);
 }else if(c==9){doors=0;cam(mix([22.4,10.6,6.8],[23.4,9.6,6.5],out3(u)*.5+u*.5),mix([28.5,5.2,4.8],[28.5,5.2,4.7],u),48);
 }else if(c==10){doors=1;const k=ease(u)*.6+u*.4;cam(mix([11.5,-30,6.5],[15,-52,11],k),mix([12.5,0,8.4],[18,0,9],k),56);}
 if(c!=5)A.items['tire swing'].rotation.x=.1*Math.sin(t*2);
 clip.constant=clipx+XO;scan.visible=clipx<60;scan.position.x=clipx+XO;A.setDoors(doors);A.scene.fog.near=(c==0||lp||c==6)?400:70;A.scene.fog.far=(c==0||lp||c==6)?900:230;A.renderer.toneMappingExposure=EX*(c==5?1.9:1);A.render();
 {const z=c==8?TED:c==9?VASE:c==5?TIRE:null,e=$('zc');e.style.opacity=0;if(z){const p=c==5?(()=>{const v=A.items['tire swing'].localToWorld(new A.THREE.Vector3(0,-7,0)).project(A.camera);return[(v.x+1)*540,(1-v.y)*960]})():proj(z),k=ease((q-.35)/.4);e.style.opacity=q>.35?1:0;e.setAttribute('cx',p[0]);e.setAttribute('cy',p[1]);e.setAttribute('rx',c==8?165:c==5?120:130);e.setAttribute('ry',c==8?205:c==5?150:175);e.setAttribute('stroke-dashoffset',100*(1-k));e.setAttribute('transform',`rotate(${-8+Math.sin(t*3)*2} ${p[0]} ${p[1]})`)}}
 head('h0',0,lp?99:CH[2]-.15,t);if(c>=2&&!lp)$('h0').style.opacity=0;if(lp)$('h0').style.opacity=clamp(q/.1);
 
 // insets
 if(c==2)inset(q>.15,q-.15,880,790,.235,0,0,9);
 else if(c==3)inset(true,q,425,965,1.45,150,165,.25);
 else if(c==4)inset(true,q,460,540,1.2,130,170,.25);
 else if(c==5)inset(true,q,1530,1090,1.0,165,150,.25);
 else if(c==8)inset(true,q,460,500,1.35,95,85,.3);
 else if(c==9)inset(true,q,1140,990,1.3,120,110,.3);
 else inset(false);
 pose('s1',CH[3]+.35,CH[4]-.05,t,{x:690,y:560,rot:3});pose('s2',CH[4]+.35,CH[5]-.05,t,{x:675,y:560,rot:-2});pose('s3',CH[5]+.35,CH[6]-.1,t,{x:680,y:560,rot:2});
 pose('s4',CH[6]+(TIMING.sc||1.6),CH[7]-.1,t,{x:500,y:450,rot:-3});
 pose('s5',CH[8]+1.15,CH[10]-.1,t,{x:690,y:545,rot:-3});
 pose('sd',CH[10]+.35,23.2,t,{x:512,y:450,rot:-1.4});pose('nx',23.25,CH[11]-.08,t,{x:512,y:450,rot:1.2});
 pins.forEach((e,i)=>{const t0=CH[6]+.2+i*.085,on=c==6&&t>t0;e.style.opacity=on?1:0;if(on){const p=proj([...PINS[i],2]);const s=.4+.6*back((t-t0)/.25);e.style.left=(p[0]-27)+'px';e.style.top=(p[1]-27)+'px';e.style.transform=`scale(${s})`}});
 {let i=CAP.length-1;while(i>0&&t<CAP[i][0][0]-.02)i--;const C=CAP[i];if(C){const nx=CAP[i+1]?CAP[i+1][0][0]:END;const show=t>=C[0][0]-.02&&t<Math.min(nx,C[C.length-1][0]+.85);let k=0;C.forEach((w,j)=>{if(t>=w[0])k=j});$('cap').innerHTML=show?'<div>'+C.map((w,j)=>`<b class="${j==k?'on':''}">${w[1]}</b>`).join(' ')+'</div>':''}}
 let wx=-900;[CH[1],CH[6],CH[10]].forEach(v=>{const z=(t-(v-.2))/.4;if(z>=0&&z<=1)wx=-700+2500*z});$('wipe').style.left=wx+'px';
};
PINS.forEach(()=>{const e=document.createElement('div');e.className='pin';e.textContent='✓';$('pins').appendChild(e);pins.push(e)});
function init(){const w=$('f').contentWindow;const iv=setInterval(()=>{if(w.APP&&w.APP.ready){clearInterval(iv);A=w.APP;const T=A.THREE;land=A.scene.getObjectByName('ground');EX=A.renderer.toneMappingExposure;
 new T.TextureLoader().load(new URL('sketch.png',location.href).href,tx=>{tx.colorSpace=T.SRGBColorSpace;tx.anisotropy=8;
  const c=A.toWorld(19.63,14.07,.06);paper=new T.Mesh(new T.PlaneGeometry(66.67,55.56),new T.MeshBasicMaterial({map:tx,fog:false,toneMapped:false,color:'#e6e0d6'}));paper.rotation.x=-Math.PI/2;paper.position.copy(c);A.scene.add(paper);
  desk=new T.Mesh(new T.PlaneGeometry(600,600),new T.MeshBasicMaterial({color:'#6e4a2c',fog:false}));desk.rotation.x=-Math.PI/2;desk.position.copy(c);desk.position.y-=.2;A.scene.add(desk);
  A.renderer.localClippingEnabled=true;clip=new T.Plane(new T.Vector3(-1,0,0),999);const o0=A.toWorld(0,0,0);A.house.traverse(m=>{if(m.material)(Array.isArray(m.material)?m.material:[m.material]).forEach(x=>{x.clippingPlanes=[clip];x.needsUpdate=true})});scan=new T.Mesh(new T.BoxGeometry(.22,10,30),new T.MeshBasicMaterial({color:'#3DF5C8',transparent:true,opacity:.5,fog:false,toneMapped:false}));const sp=A.toWorld(0,12,5);scan.position.set(0,sp.y,sp.z);A.scene.add(scan);window.XO=o0.x;
  Promise.all(['40px Anton','40px InterB','40px InterM'].map(f=>document.fonts.load(f))).then(()=>{seek(0);window.READY=true})})}},50)}
if($('f').contentWindow&&$('f').contentWindow.APP)init();else $('f').onload=init;
