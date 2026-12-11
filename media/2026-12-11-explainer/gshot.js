const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:1400},deviceScaleFactor:2});
await p.goto('https://support.google.com/business/answer/3474050?hl=en',{timeout:30000,waitUntil:'domcontentloaded'});await p.waitForTimeout(3000);
const el=await p.getByText('Your reply is publicly posted',{exact:false}).first();await el.scrollIntoViewIfNeeded();
const bb=await el.boundingBox();console.log(JSON.stringify(bb));
await p.screenshot({path:'gpub.png',clip:{x:Math.max(0,bb.x-30),y:bb.y-20,width:820,height:150}});await b.close()})().catch(e=>{console.log('ERR',e.message);process.exit(1)});
