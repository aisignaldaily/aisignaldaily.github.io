const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8766/media/2026-12-20-evening/reel.html');await p.waitForFunction('window.READY===true',{timeout:30000});
for(const t of process.argv.slice(2)){await p.evaluate(`seek(${t})`);await p.screenshot({path:`/tmp/s_${t}.jpg`,type:'jpeg',quality:70})}await b.close()})();
