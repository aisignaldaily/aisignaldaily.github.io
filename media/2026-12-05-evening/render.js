// Parallel frame renderer: node render.js reel.html <secs> <start> <end> <outdir>  (frames [start,end) at 30 fps)
const { chromium } = require('playwright'); const path=require('path'); const fs=require('fs');
(async()=>{const [html,secs,a,b,od]=process.argv.slice(2);const fps=30;fs.mkdirSync(od,{recursive:true});
const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+path.resolve(html));await pg.waitForFunction('window.READY===true',{timeout:30000});
for(let i=+a;i<+b;i++){await pg.evaluate(`seek(${i/fps})`);await pg.evaluate('window.waitImgs&&window.waitImgs()');await pg.screenshot({path:`${od}/f${String(i).padStart(4,'0')}.png`});}
await br.close();console.log('done',a,b);})();
