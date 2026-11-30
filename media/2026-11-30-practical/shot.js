const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:840,height:760},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/quote_app.html');await p.screenshot({path:'app.png',clip:{x:0,y:0,width:840,height:745}});await b.close();})();
