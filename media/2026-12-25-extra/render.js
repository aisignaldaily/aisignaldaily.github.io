// node render.js k n total  (OUT dir, PAGE optional, T as JSON in env TJSON). Serve repo root on :8766.
const { chromium } = require('playwright');const fs=require('fs');
(async()=>{const [k,n,total]=process.argv.slice(2).map(Number);const OUT=process.env.OUT||'/tmp/fr';fs.mkdirSync(OUT,{recursive:true});
const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('ERR',e.message));
if(process.env.TJSON)await pg.addInitScript(`window.T=${process.env.TJSON}`);
await pg.goto('http://localhost:8766/media/2026-12-25-extra/'+(process.env.PAGE||'reel.html'));await pg.waitForFunction('window.READY===true',{timeout:120000});
for(let i=k;i<total;i+=n){if(process.env.ONLY&&!process.env.ONLY.split(',').map(Number).includes(i))continue;await pg.evaluate(`seek(${i/30})`);await pg.screenshot({path:`${OUT}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:93});}
await br.close();console.log('done',k)})();
