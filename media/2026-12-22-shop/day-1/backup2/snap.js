const { chromium } = require('playwright');
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('http://localhost:8766/media/2026-12-22-shop/day-1/backup2/reel.html');await pg.waitForFunction('window.READY===true');
for(const t of process.argv.slice(2)){await pg.evaluate(`seek(${t})`);await pg.screenshot({path:`/tmp/claude-0/csnap_${t}.jpg`,type:'jpeg',quality:70});}
await br.close()})();
