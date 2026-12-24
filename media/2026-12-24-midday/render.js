const { chromium } = require('playwright');const fs=require('fs');
(async()=>{const [k,n,total]=process.argv.slice(2).map(Number);fs.mkdirSync('/tmp/claude-0/-home-claude/94f57821-f6ac-5bd6-9996-d5c2f286b0e1/scratchpad/fr',{recursive:true});const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('http://localhost:8766/media/2026-12-24-midday/'+(process.env.PAGE||"build.html")+'');await pg.waitForFunction('window.READY===true',{timeout:120000});
for(let i=k;i<total;i+=n){if(process.env.ONLY&&!process.env.ONLY.split(',').map(Number).includes(i))continue;await pg.evaluate(`seek(${i/30})`);await pg.screenshot({path:`/tmp/claude-0/-home-claude/94f57821-f6ac-5bd6-9996-d5c2f286b0e1/scratchpad/fr/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:93});}
await br.close();console.log('done',k)})();
