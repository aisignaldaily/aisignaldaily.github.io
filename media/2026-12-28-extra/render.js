const { chromium } = require('playwright');const fs=require('fs');
// node render.js k n total  (OUT, ONLY, TJSON env optional). Run from anywhere with a server on :8766 serving the repo root.
(async()=>{const [k,n,total]=process.argv.slice(2).map(Number);const out=process.env.OUT||'/home/user/e28/fr';fs.mkdirSync(out,{recursive:true});const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('ERR',e.message));
if(process.env.TJSON)await pg.addInitScript(`window.T=${process.env.TJSON}`);
await pg.goto('http://localhost:8766/media/2026-12-28-extra/reel.html');await pg.waitForFunction('window.READY===true',{timeout:180000});
const only=process.env.ONLY?process.env.ONLY.split(',').map(Number):null;
for(let i=k;i<total;i+=n){if(only&&!only.includes(i))continue;await pg.evaluate(`seek(${i/30})`);await pg.screenshot({path:`${out}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
await br.close();console.log('done',k)})();
