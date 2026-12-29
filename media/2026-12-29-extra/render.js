// node render.js k n [only-list via ONLY=...]; every worker steps the fake clock through ALL frames (page physics need history) and screenshots frames i%n==k.
const { chromium } = require('playwright');const fs=require('fs');
(async()=>{const [k,n]=process.argv.slice(2).map(Number);const out=process.env.OUT||'/tmp/fr29';fs.mkdirSync(out,{recursive:true});
const br=await chromium.launch();const ctx=await br.newContext({viewport:{width:1080,height:1920},reducedMotion:'no-preference'});
await ctx.clock.install({time:new Date('2026-12-29T12:00:00')});await ctx.addInitScript(()=>{let x=12345;Math.random=()=>{x=(x*1103515245+12345)%2147483648;return x/2147483648}});const pg=await ctx.newPage();pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('http://localhost:8766/media/2026-12-29-extra/reel.html');
for(let i=0;i<100;i++){await ctx.clock.runFor(50);if(await pg.evaluate('window.READY===true'))break;}
const total=Math.round(await pg.evaluate('window.TM.dur')*30);const only=process.env.ONLY?process.env.ONLY.split(',').map(Number):null;
for(let i=0;i<total;i++){await pg.evaluate(`seek(${i/30})`);await ctx.clock.runFor(1000/30);
 if(i%n!==k)continue;if(only&&!only.includes(i))continue;
 await pg.screenshot({path:`${out}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});}
await br.close();console.log('done',k,total)})();
