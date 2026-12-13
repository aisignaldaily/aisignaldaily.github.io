// node rec.js <html> <prefix> <t0> <t1> : JPEG frames at 30 fps of Claude's file via window.step(t)
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const [h,pre,a,b]=process.argv.slice(2);fs.mkdirSync('rec',{recursive:true});const br=await chromium.launch();
const p=await br.newPage({viewport:{width:1080,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+path.resolve(h));await p.waitForFunction('window.READY===true');
for(let i=Math.round(a*30);i<Math.round(b*30);i++){await p.evaluate(`step(${i/30})`);await p.screenshot({path:`rec/${pre}${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
await br.close();console.log('done',pre,a,b)})();
