// Real run of the Claude-built invoice tracker (builds/invoice-tracker/index.html), recorded with Playwright. Clock fixed to Dec 14, 2026 (then jumped to Dec 21 for the "a week later" beat).
const { chromium } = require('playwright'); const path=require('path'); const fs=require('fs');
(async()=>{
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2});
 // fake "now" for the test (page sees Dec 14, 2026, 5 PM CT; later Dec 21) via a Date shim; the app code is untouched
 await ctx.addInitScript(()=>{const tgt=Date.parse('2026-12-14T17:00:00-06:00');const off=tgt-Date.now();const R=Date;class D extends R{constructor(...a){if(a.length)super(...a);else super(R.now()+off)}static now(){return R.now()+off}};window.Date=D;});
 const T0=Date.now();const M={};const mark=k=>M[k]=(Date.now()-T0)/1000;
 const p=await ctx.newPage();
 let REC=true;const FR=[];fs.mkdirSync(path.join(__dirname,'shots'),{recursive:true});
 await p.goto('file://'+path.resolve(__dirname,'../../builds/invoice-tracker/index.html'));
 await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(400);
 const startLoop=()=>(async()=>{while(REC){const t=(Date.now()-T0)/1000;const f=`shots/s${String(FR.length).padStart(4,'0')}.jpg`;try{await p.screenshot({path:path.join(__dirname,f),type:'jpeg',quality:88,timeout:3000,animations:'allow',caret:'initial'});FR.push([t,f])}catch(e){console.log("ERR",String(e).slice(0,200));await new Promise(r=>setTimeout(r,200))}}})();
 let loop=startLoop();
 const add=async(w,a,d,slow)=>{ if(slow){await p.click('#who');await p.keyboard.type(w,{delay:55});await p.click('#amt');await p.keyboard.type(a,{delay:110});} else {await p.fill('#who',w);await p.fill('#amt',a);} await p.fill('#due',d); if(slow)await p.waitForTimeout(250); mark(slow?'tap':'x'); await p.click('button.add'); await p.waitForTimeout(slow?60:120);};
 await add('Harbor Yoga','300','2026-12-22');await add('Pinecrest Plumbing','400','2026-12-18');await add('Blue Door Cafe','450','2026-12-16');
 await p.evaluate(()=>window.scrollTo(0,0));await p.waitForTimeout(1200);
 mark('calm');await p.waitForTimeout(600);
 mark('type');await add('Maple Lane Studio','1850','2026-11-28',true);mark('red');
 await p.evaluate(()=>window.scrollTo(0,0));await p.waitForTimeout(2200);
 mark('paidtap');await p.click('button.paid');mark('paid');await p.waitForTimeout(2200);
 mark('jump');await ctx.addInitScript(()=>{const tgt=Date.parse('2026-12-21T17:00:00-06:00');const R=Date;const off=tgt-R.now();class D extends R{constructor(...a){if(a.length)super(...a);else super(R.now()+off)}static now(){return R.now()+off}};window.Date=D;});REC=false;await loop;await p.reload();await p.waitForTimeout(300);REC=true;loop=startLoop();mark('week');
 await p.evaluate(()=>window.scrollTo(0,0));await p.waitForTimeout(2500);mark('end');
 REC=false;await loop;fs.writeFileSync('frames.json',JSON.stringify(FR));await p.screenshot({path:'final_week.png'});
 await ctx.close();await b.close();fs.writeFileSync('marks.json',JSON.stringify(M,null,1));console.log(M);
})();
