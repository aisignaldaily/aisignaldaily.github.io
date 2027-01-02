const { chromium } = require('playwright');
(async()=>{const ts=process.argv.slice(2).map(Number);const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('http://localhost:8766/media/2027-01-02-midday/reel.html');await pg.waitForFunction('window.READY===true',{timeout:60000});
for(const t of ts){await pg.evaluate(`seek(${t})`);await pg.screenshot({path:`/tmp/claude-0/snap_${t}.jpg`,type:'jpeg',quality:60});}
await br.close();})();
