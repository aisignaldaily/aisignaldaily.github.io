// records the untouched page (builds/wall-quote) frame by frame with a fake clock -> /tmp/rec/<seg>/NNN.jpg + <seg>.json (finger, rects, bg)
const { chromium } = require('playwright');const fs=require('fs');
const lerp=(K,t,j)=>{if(t<=K[0][0])return K[0][j];for(let i=1;i<K.length;i++)if(t<=K[i][0]){let u=(t-K[i-1][0])/(K[i][0]-K[i-1][0]);u=u*u*(3-2*u);return K[i-1][j]+(K[i][j]-K[i-1][j])*u}return K[K.length-1][j]};
// keys [t,widthFt,heightFt]; click [t,selector]
const SEG={
 drag:{secs:8,dsf:2.8,vh:800,k:[[0,9,7.2],[1.25,20,11],[2.5,20,11],[3.4,10,7],[4.4,17,10],[5.2,11,8],[6.2,15,11],[7.4,9,8],[8,9,8]],click:[[2.9,'#chips button:nth-child(4)']]},
 cat:{secs:4,dsf:5.4,vh:800,pre:['#chips button:nth-child(4)'],k:[[0,9,8],[.5,9,8],[1.1,9,11.6],[1.8,9,11.6],[2.4,7,7],[3.1,9,11],[4,8,9]],click:[]},
 rate:{secs:3.5,dsf:2.8,vh:800,pre:['#chips button:nth-child(4)'],k:[[0,8,9],[.8,12,8],[3.5,12,8]],click:[[.5,'#chips button:nth-child(5)']]},
 door:{secs:5.5,dsf:2.8,vh:800,pre:['#chips button:nth-child(5)'],k:[[0,12,8]],click:[[.55,'[data-add=door]'],[2.6,'[data-add=window]']],nodrag:1},
 text:{secs:4.5,dsf:2.8,vh:915,pre:['#chips button:nth-child(5)','[data-add=door]','[data-add=window]'],k:[[0,12,8]],click:[],nodrag:1},
 send:{secs:4,dsf:2.8,vh:800,pre:['#chips button:nth-child(7)'],k:[[0,7,7],[.8,17,10.6],[1.3,17,10.6],[1.9,12,8],[4,12,8]],click:[[1.7,'#chips button:nth-child(1)']]}};
(async()=>{const br=await chromium.launch();
await Promise.all((process.argv[2]||Object.keys(SEG).join()).split(',').map(async n=>{const S=SEG[n];fs.rmSync('/tmp/rec/'+n,{recursive:true,force:true});fs.mkdirSync('/tmp/rec/'+n,{recursive:true});
 const c=await br.newContext({viewport:{width:390,height:S.vh},deviceScaleFactor:S.dsf});const p=await c.newPage();p.on('pageerror',e=>console.log(n,e.message));
 await p.addInitScript(()=>{const m=Math.min;Math.min=(...a)=>a.length==2&&a[0]===2.5?a[1]:m(...a)}); // recording only: sharp canvas above 2.5x
 await p.clock.install({time:0});await p.goto('http://localhost:8766/builds/wall-quote/index.html');await p.clock.pauseAt(1000);
 for(const q of S.pre||[])await p.evaluate(q=>document.querySelector(q).click(),q);
 const anim=t=>p.evaluate(t=>{window.__A=window.__A||new Map();document.getAnimations().forEach(a=>{if(!__A.has(a)){a.pause();__A.set(a,t)}const q=(t-__A.get(a))*1000,e=a.effect.getComputedTiming().endTime;if(q>=e&&isFinite(e))a.finish();else a.currentTime=q})},t);
 const g=await p.evaluate(()=>({s,x0,fy}));const XY=(w,h)=>[g.x0+w*g.s,g.fy-h*g.s];
 await p.clock.runFor(1500);await anim(-9);
 if(!S.nodrag||S.k.length){const cur=await p.evaluate(()=>[W,H]);await p.mouse.move(...XY(...cur));await p.mouse.down()}
 let down=true,fired=0;const step=async t=>{await p.mouse.move(...XY(lerp(S.k,t,1),lerp(S.k,t,2)));
  if(S.nodrag&&down&&t>-.6){await p.mouse.up();down=false}
  while(S.click[fired]&&t>=S.click[fired][0]){await p.evaluate(q=>document.querySelector(q).click(),S.click[fired][1]);fired++}
  await p.clock.runFor(33);await anim(t)};
 for(let i=0;i<60;i++)await step(i/30-2);
 const P=[];for(let i=0;i<Math.round(S.secs*30);i++){const t=i/30;await step(t);await p.screenshot({path:`/tmp/rec/${n}/${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:90,...(n=='cat'?{clip:{x:0,y:0,width:390,height:470}}:{})});
  P.push(await p.evaluate(()=>{const r=q=>{const a=document.querySelector(q).getBoundingClientRect();return[a.x,a.y,a.width,a.height].map(v=>Math.round(v*10)/10)};return{g:r('#grip'),n:r('.nums'),d:r('[data-add=door]'),w:r('[data-add=window]'),m:r('.math'),b:r('#sms'),bg:getComputedStyle(document.body).backgroundColor,txt:decodeURIComponent(document.querySelector('#sms').href)}}))}
 fs.writeFileSync('/tmp/rec/'+n+'.json',JSON.stringify(P));console.log(n,P.length,P.at(-1).txt.replace(/\n/g,' | '),JSON.stringify([P[0].g,P[0].n,P[0].m,P[0].b]));await c.close()}));
await br.close()})()
