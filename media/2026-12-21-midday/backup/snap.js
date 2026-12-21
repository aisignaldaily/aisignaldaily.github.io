const { chromium } = require('playwright');
(async()=>{const ts=process.argv.slice(2).map(Number);const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('http://localhost:8766/media/2026-12-21-midday/backup/reel.html');await pg.waitForFunction('window.READY===true',{timeout:60000});
for(const t of ts){await pg.evaluate(`seek(${t})`);await pg.screenshot({path:`/tmp/snap_${t}.jpg`,type:'jpeg',quality:70});}
await br.close();})();
