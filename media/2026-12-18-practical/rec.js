// records the untouched site (builds/dog-groomer) frame by frame with a fake clock; output /tmp/rec/<seg>/NNN.jpg + pos.json
const { chromium } = require('playwright');const fs=require('fs');
const lerp=(K,t)=>{if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<=K[i][0]){let u=(t-K[i-1][0])/(K[i][0]-K[i-1][0]);u=u*u*(3-2*u);return K[i-1][1]+(K[i][1]-K[i-1][1])*u}return K[K.length-1][1]};
const SEG={
 drag:{secs:7,scroll:[[0,158]],pos:[[0,.88],[.35,.97],[1.3,.05],[1.6,.05],[2.8,.97],[3.3,.97],[4.2,.3],[5.3,.97],[7,.97]]},
 scroll:{secs:4,scroll:[[0,158],[.3,158],[1.3,1150],[1.9,1260],[2.8,1760],[4,1800]],pos:[[0,.97]]},
 tap:{secs:2.4,scroll:[[0,300]],pos:[[0,.97]]},
 msg:{secs:4,scroll:[[0,1800],[.5,1862],[4,1880]],pos:[[0,.97]]}};
(async()=>{const br=await chromium.launch();const meta={};
for(const n of (process.argv[2]||Object.keys(SEG).join()).split(',')){const S=SEG[n];fs.rmSync('/tmp/rec/'+n,{recursive:true,force:true});fs.mkdirSync('/tmp/rec/'+n,{recursive:true});
 const c=await br.newContext({viewport:{width:390,height:800},deviceScaleFactor:2.5});const p=await c.newPage();p.on('pageerror',e=>console.log(n,e.message));
 await p.clock.install({time:0});await p.goto('http://localhost:8766/builds/dog-groomer/index.html');await p.clock.pauseAt(1000);
 const step=async(t)=>{await p.evaluate(([v,y,t])=>{const r=document.querySelector('#range');const k=Math.round(v*1000);if(window.__k!==k){window.__k=k;r.value=k;r.dispatchEvent(new Event('input',{bubbles:true}))}scrollTo({top:y,behavior:'instant'})},[lerp(S.pos,t),lerp(S.scroll,t),t]);
  await p.clock.runFor(33);
  await p.evaluate(t=>{window.__A=window.__A||new Map();document.getAnimations().forEach(a=>{if(!__A.has(a)){a.pause();__A.set(a,t)}const q=(t-__A.get(a))*1000,e=a.effect.getComputedTiming().endTime;if(q>=e&&isFinite(e))a.finish();else a.currentTime=q})},t)};
 for(let i=0;i<45;i++)await step(i/30-1.5);
 const N=Math.round(S.secs*30),P=[];
 for(let i=0;i<N;i++){const t=i/30;await step(t);await p.screenshot({path:`/tmp/rec/${n}/${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:90});
  P.push(await p.evaluate(()=>{const a=document.getElementById('thumb').getBoundingClientRect(),b=document.getElementById('cta').getBoundingClientRect(),m=document.getElementById('preview').getBoundingClientRect();return [a.x+a.width/2,a.y+a.height/2,b.x+b.width/2,b.y+b.height/2,m.x,m.y,m.width,m.height,document.body.dataset.size].map(v=>typeof v=='number'?Math.round(v*10)/10:v)}));}
 meta[n]=P;fs.writeFileSync('/tmp/rec/'+n+'.json',JSON.stringify(P));await c.close();console.log(n,N)}
await br.close()})()
