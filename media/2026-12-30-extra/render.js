// node render.js k n ; ONLY=list for checks. Frames to $OUT.
const { chromium } = require('playwright');const fs=require('fs');
(async()=>{const [k,n]=process.argv.slice(2).map(Number);const out=process.env.OUT||'/tmp/fr30';fs.mkdirSync(out,{recursive:true});
const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('http://localhost:8766/media/2026-12-30-extra/reel.html');await pg.waitForFunction('window.READY===true');await pg.waitForTimeout(400);
const total=Math.round(await pg.evaluate('window.TM.dur')*30);const only=process.env.ONLY?process.env.ONLY.split(',').map(Number):null;
for(let i=0;i<total;i++){if(i%n!==k)continue;if(only&&!only.includes(i))continue;await pg.evaluate(`seek(${i/30})`);
 await pg.screenshot({path:`${out}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});}
await br.close();console.log('done',k,total)})();
