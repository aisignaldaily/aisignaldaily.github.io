const {chromium}=require('playwright');const path=require('path'),fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve('reel.html'));await p.waitForFunction('window.READY===true');
const ts=process.argv[2].split(',').map(Number);fs.mkdirSync('chk',{recursive:true});
for(const t of ts){await p.evaluate(`seek(${t})`);await p.screenshot({path:`chk/t${t}.png`});}await b.close();})();
