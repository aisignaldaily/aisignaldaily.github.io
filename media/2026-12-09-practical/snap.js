const { chromium } = require('playwright'); const path=require('path');
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+path.resolve('reel.html'));await pg.waitForFunction('window.READY===true');
for(const t of process.argv.slice(2)){await pg.evaluate(`seek(${t})`);await pg.screenshot({path:`snap_${t}.jpg`,type:'jpeg',quality:70});}
await br.close();})();
