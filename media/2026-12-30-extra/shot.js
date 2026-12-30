const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/edit.html');await p.waitForTimeout(300);
for(const t of process.argv.slice(2)){await p.evaluate(`seek(${t})`);await p.screenshot({path:`/tmp/e_${t}.jpg`,type:'jpeg',quality:60});}
await b.close();})();
