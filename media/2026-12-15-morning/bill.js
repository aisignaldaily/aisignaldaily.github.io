const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:1200},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/bill.html');await p.screenshot({path:'bill.png',fullPage:true});
console.log(JSON.stringify(await p.evaluate(()=>Object.fromEntries([...document.querySelectorAll('[id]')].map(e=>{const r=e.getBoundingClientRect();return[e.id,[r.x,r.y,r.width,r.height]]})))));await b.close()})()
