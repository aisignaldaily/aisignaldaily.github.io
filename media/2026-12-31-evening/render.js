const { chromium } = require('playwright');const fs=require('fs');
(async()=>{const [k,n,total,dir]=process.argv.slice(2);fs.mkdirSync(dir,{recursive:true});const br=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('http://localhost:8766/media/2026-12-31-evening/reel.html');await pg.waitForFunction('window.READY===true',{timeout:60000});
const R0=+(process.env.R0||0);for(let i=R0+ +k;i<+total;i+=+n){await pg.evaluate(`seek(${i/30})`);await pg.screenshot({path:`${dir}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:93});}
await br.close();console.log('done',k)})();
