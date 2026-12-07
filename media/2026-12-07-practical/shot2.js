const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:840,height:900},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/tracker_app_v2.html');const h=await p.evaluate(()=>document.body.scrollHeight);
await p.screenshot({path:'app_v2.png',fullPage:true});await b.close();})();
