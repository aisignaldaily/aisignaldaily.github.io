const {chromium}=require('playwright');const path=require('path');
const ts=process.argv.slice(3).map(Number);const html=process.argv[2];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(html));await p.waitForFunction('window.READY===true');
for(const t of ts){await p.evaluate(`seek(${t})`);await p.screenshot({path:`snap/t${t}.jpg`,type:'jpeg',quality:80})}
await b.close()})();
