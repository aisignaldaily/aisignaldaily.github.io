const { chromium } = require('playwright');
(async()=>{const ts=process.argv.slice(2).map(Number);const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('ERR',e.message));pg.on('console',m=>console.log('LOG',m.text()));
await pg.goto('http://localhost:8766/media/2026-12-20-hold/reel.html');await pg.waitForFunction('window.READY===true',{timeout:60000});
for(const t of ts){await pg.evaluate(`seek(${t})`);await pg.screenshot({path:`/tmp/claude-0/-home-claude/b36003a0-2e51-5ca1-9da2-3a99cf888321/scratchpad/s_${t}.jpg`,type:'jpeg',quality:85});}
await br.close();})();
