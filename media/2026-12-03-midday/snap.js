const { chromium } = require('playwright'); const path=require('path');
(async()=>{const ts=process.argv.slice(2).map(Number);const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+path.resolve('reel.html'));await pg.waitForFunction('window.READY===true',{timeout:30000});
for(const t of ts){await pg.evaluate(`seek(${t})`);await pg.screenshot({path:`snap_${t}.jpg`,quality:70,type:'jpeg'});}
await br.close();})();
