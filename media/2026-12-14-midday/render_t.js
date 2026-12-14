// node render_t.js reel.html START END DIR : transparent-background frames (omitBackground) at 30 fps
const { chromium } = require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const [html,a,b,dir]=process.argv.slice(2);fs.mkdirSync(dir,{recursive:true});const fps=30;
const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+path.resolve(html));await pg.waitForFunction('window.READY===true',{timeout:30000});
for(let i=+a;i<+b;i++){await pg.evaluate(`seek(${i/fps})`);await pg.screenshot({path:`${dir}/f${String(i).padStart(4,'0')}.png`,omitBackground:true});}
await br.close();})();
