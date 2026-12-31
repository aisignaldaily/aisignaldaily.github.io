const { chromium } = require('playwright');const fs=require('fs');
(async()=>{const [mode,dir]=process.argv.slice(2);fs.mkdirSync(dir,{recursive:true});const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('file://'+__dirname+'/reel_built.html');await pg.waitForFunction('window.READY===true');
const T=await pg.evaluate('TOTAL');console.log('TOTAL',T);
const times = mode==='check' ? [0,0.5,1.5,3,4.6,6,8,10.5,12.5,14.5,16.5,19,21,24,27,29.5,T-0.1] : null;
if(times){for(const t of times){await pg.evaluate(`seek(${t})`);await pg.screenshot({path:`${dir}/t${t.toFixed(1)}.jpg`,type:'jpeg',quality:80});}}
else{const n=Math.ceil(T*30);for(let i=0;i<n;i++){await pg.evaluate(`seek(${i/30})`);await pg.screenshot({path:`${dir}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}}
await br.close();})();
