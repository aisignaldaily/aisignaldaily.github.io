const {chromium}=require('playwright');const path=require('path');
(async()=>{const ts=process.argv.slice(2).map(Number);const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});
pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('file://'+path.resolve('reel.html'));await pg.waitForFunction('window.READY===true',{timeout:30000});
for(const t of ts){await pg.evaluate(`seek(${t})`);await pg.screenshot({path:`chk_${t}.jpg`,type:'jpeg',quality:80});}
await br.close();})();
