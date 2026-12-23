const { chromium } = require('playwright');
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:900,height:800},deviceScaleFactor:1});
await pg.goto('file://'+process.cwd()+'/shot.html');const el=await pg.$('#w');await el.screenshot({path:'logshot.png'});
const r=await pg.evaluate(()=>{const b=document.getElementById('nr').getBoundingClientRect();return [b.x,b.y,b.width,b.height]});console.log(JSON.stringify(r));await br.close()})();
