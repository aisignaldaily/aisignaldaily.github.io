const { chromium } = require('playwright');const fs=require('fs');
(async()=>{const [k,n,total]=process.argv.slice(2).map(Number);fs.mkdirSync('/tmp/claude-0/fr2',{recursive:true});const br=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('http://localhost:8766/media/2026-12-22-shop/day-2/reel.html');await pg.waitForFunction('window.READY===true',{timeout:60000});
const L=[];for(let i=0;i<total;i++)if(!process.env.R||process.env.R.split(',').some(q=>{const[x,y]=q.split('-').map(Number);return i>=x&&i<y}))L.push(i); // R=from-to,... = only those frames
for(let m=k;m<L.length;m+=n){const i=L[m];await pg.evaluate(`seek(${i/30})`);await pg.screenshot({path:`/tmp/claude-0/fr2/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:94});}
await br.close();console.log('done',k)})();
