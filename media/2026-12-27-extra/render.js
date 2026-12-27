const { chromium } = require('playwright');const fs=require('fs');
(async()=>{const [k,n,total]=process.argv.slice(2).map(Number);const out=process.env.OUT||'/tmp/fr27';fs.mkdirSync(out,{recursive:true});const br=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('http://localhost:8766/media/2026-12-27-extra/reel.html');await pg.waitForFunction('window.READY===true',{timeout:180000});
const only=process.env.ONLY?process.env.ONLY.split(',').map(Number):null;
for(let i=k;i<total;i+=n){if(only&&!only.includes(i))continue;await pg.evaluate(`seek(${i/30})`);await pg.screenshot({path:`${out}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
await br.close();console.log('done',k)})();
