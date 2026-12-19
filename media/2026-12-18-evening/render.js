const { chromium } = require('playwright');const fs=require('fs');
(async()=>{const [k,n,total]=process.argv.slice(2).map(Number);fs.mkdirSync("/tmp/fr",{recursive:true});
const br=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('http://localhost:8766/media/2026-12-18-evening/reel.html');await pg.waitForFunction('window.READY===true',{timeout:60000});
const L=[];for(let i=0;i<total;i++)if(!process.env.R||process.env.R.split(',').some(q=>{const[x,y]=q.split('-').map(Number);return i>=x&&i<y}))L.push(i);const a=Math.floor(L.length*k/n),b=Math.floor(L.length*(k+1)/n);for(const i of L.slice(a,b)){await pg.evaluate(`seek(${i/30})`);await pg.screenshot({path:/tmp/fr/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:95});}
await br.close();console.log('done',a,b)})();
