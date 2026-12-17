const { chromium } = require('playwright');const fs=require('fs');
(async()=>{const [k,n,total]=process.argv.slice(2).map(Number);fs.mkdirSync('fr',{recursive:true});
const br=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('http://localhost:8766/media/2026-12-17-practical/reel.html');await pg.waitForFunction('window.READY===true',{timeout:60000});
const a=Math.floor(total*k/n),b=Math.floor(total*(k+1)/n);for(let i=a;i<b;i++){await pg.evaluate(`seek(${i/30})`);await pg.screenshot({path:`fr/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:95});}
await br.close();console.log('done',a,b)})();
