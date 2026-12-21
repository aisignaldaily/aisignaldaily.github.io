// records builds/bike-repair untouched, fake clock, real taps -> /tmp/rec5/NNN.jpg + rec.json (finger targets)
const {chromium}=require('playwright');const fs=require('fs');
const TAPS=JSON.parse(process.argv[2]);const SECS=+process.argv[3];
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:+(process.env.VH||844)},deviceScaleFactor:+(process.env.DSF||2.77),hasTouch:false});const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.clock.install({time:0});await p.goto('http://localhost:8766/builds/bike-repair/index.html');await p.clock.pauseAt(1000);
const anim=t=>p.evaluate(t=>{window.__A=window.__A||new Map();document.getAnimations().forEach(a=>{if(!__A.has(a)){a.pause();__A.set(a,t)}const q=(t-__A.get(a))*1000,e=a.effect.getComputedTiming().endTime;if(q>=e&&isFinite(e))a.finish();else a.currentTime=q})},t);
await p.clock.runFor(1500);await anim(-9);
const ctr=q=>p.evaluate(q=>{const r=document.querySelector(q).getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2+scrollY]},q);
let k=0;const P=[];const N=Math.round(SECS*30);
for(let i=-6;i<N;i++){const t=i/30;
 while(TAPS[k]&&t>=TAPS[k][0]){const nc=TAPS[k][1][0]=='!',qq=nc?TAPS[k][1].slice(1):TAPS[k][1];const xy=await ctr(qq);const sms=await p.evaluate(()=>decodeURIComponent((document.querySelector('a[href^="sms"]')||{}).href||''));if(!nc)await p.evaluate(q=>{const e=document.querySelector(q);e.tagName=="BUTTON"?e.click():e.dispatchEvent(new MouseEvent("click",{bubbles:true}))},qq);P.push({t:TAPS[k][0],q:qq,xy,sms});k++}
 await p.clock.runFor(33);await anim(t);
 if(i>=0)await p.screenshot({path:`/tmp/rec5/${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:90});}
const pos={}; for(const q of ['#money','#p-frontTire','#p-backTire','button[data-part=frontBent]','.part.chain','#textBtn','#math','button[data-part=frontBent]'])pos[q]=await ctr(q).catch(()=>null);
fs.writeFileSync('/tmp/rec5/rec.json',JSON.stringify({taps:P,pos}));console.log(JSON.stringify({taps:P,pos}));await b.close()})()
