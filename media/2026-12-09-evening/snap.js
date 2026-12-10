const { chromium } = require('playwright'); const path=require('path');
(async()=>{const [html,od,...ts]=process.argv.slice(2);const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+path.resolve(html));await pg.waitForFunction('window.READY===true');
for(const t of ts){await pg.evaluate(`seek(${t})`);await pg.waitForTimeout(60);await pg.evaluate(`seek(${t})`);await pg.screenshot({path:`${od}/t${t}.jpg`,type:'jpeg',quality:60});}
await br.close();})();
