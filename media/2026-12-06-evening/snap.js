const { chromium } = require('playwright');const path=require('path');
(async()=>{const [html,out,...ts]=process.argv.slice(2);const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+path.resolve(html));await pg.waitForFunction('window.READY===true');
for(const t of ts){await pg.evaluate(`seek(${t})`);await pg.screenshot({path:`${out}_${t}.jpg`,type:'jpeg',quality:80});}
await b.close();})();
