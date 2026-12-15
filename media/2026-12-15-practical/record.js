// Real run of the Claude-built chore chart (builds/chore-chart/index.html, unedited). Date shim: Dec 15, then Mon Dec 21, 2026.
const { chromium } = require('playwright'); const path=require('path'); const fs=require('fs');
(async()=>{
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2});
 const shim=iso=>`(()=>{const tgt=Date.parse('${iso}');const R=Date;const off=tgt-R.now();class D extends R{constructor(...a){if(a.length)super(...a);else super(R.now()+off)}static now(){return R.now()+off}};window.Date=D;})()`;
 await ctx.addInitScript(shim('2026-12-15T17:00:00-06:00'));
 const T0=Date.now();const M={};const mark=k=>M[k]=(Date.now()-T0)/1000;
 const p=await ctx.newPage();const FR=[];fs.rmSync('shots',{recursive:true,force:true});fs.mkdirSync('shots');
 await p.goto('file://'+path.resolve(__dirname,'../../builds/chore-chart/index.html'));
 await p.waitForTimeout(500);
 let REC=true;
 const startLoop=()=>(async()=>{while(REC){const t=(Date.now()-T0)/1000;const f=`shots/s${String(FR.length).padStart(4,'0')}.jpg`;try{await p.screenshot({path:f,type:'jpeg',quality:86,animations:'allow',caret:'initial'});FR.push([+t.toFixed(3),f])}catch(e){console.log(String(e).slice(0,150))}}})();
 let loop=startLoop();const w=ms=>p.waitForTimeout(ms);
 const box={};const bb=async(k,sel)=>{box[k]=await p.locator(sel).first().boundingBox()};
 mark('locked');await w(1200);
 // kids scroll down and tick everything
 await p.evaluate(()=>window.scrollTo(0,390));await w(300);mark('tick');
 const ch=await p.locator('.chore').count();
 for(let i=0;i<ch;i++){ if(i==3){await p.evaluate(()=>window.scrollTo(0,700));await w(150);} mark('tick'+i);await p.locator('.chore').nth(i).click();await bb('c'+i,`.chore >> nth=${i}`);await w(170);}
 await w(500);
 await p.evaluate(()=>window.scrollTo(0,0));await w(600);mark('wiggle');await p.click('#lock');await w(900);
 // wrong code
 await p.click('#parent');mark('pin');await w(400);for(const d of '1111'){await p.locator('#pad button',{hasText:new RegExp('^'+d+'$')}).click();await w(120);}mark('wrong');await w(1500);
 // right code
 mark('right');for(const d of '1234'){await p.locator('#pad button',{hasText:new RegExp('^'+d+'$')}).click();await w(130);}await w(250);mark('review');await w(900);
 await bb('okall','#okall');await p.locator('#okall').scrollIntoViewIfNeeded();await w(300);await bb('okall2','#okall');mark('okall');await p.click('#okall');await w(4200);mark('opened');
 REC=false;await loop;
 await ctx.addInitScript(shim('2026-12-21T07:00:00-06:00'));await p.reload();await w(400);REC=true;loop=startLoop();mark('monday');await w(1200);mark('end');REC=false;await loop;
 await p.screenshot({path:'final_monday.png'});
 fs.writeFileSync('frames.js','window.FRAMES='+JSON.stringify(FR));fs.writeFileSync('marks.json',JSON.stringify({M,box},null,1));console.log(M,box,FR.length);await b.close();
})();
