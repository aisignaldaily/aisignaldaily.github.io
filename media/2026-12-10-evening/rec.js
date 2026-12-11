// Records OUR real run of builds/floor-plan-walkthrough (built by a fresh Claude agent from prompt.txt, no edits by us).
// node rec.js <kind morph|walk|still> <n> <start> <end> ; serves via http://localhost:8765/
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [kind,n,a,b]=process.argv.slice(2);fs.mkdirSync('rec',{recursive:true});
const br=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await br.newPage({viewport:{width:900,height:870}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8765/');await p.waitForFunction(()=>window.walkthroughReady,null,{timeout:30000});
if(kind==='walk')await p.evaluate("setView('walk')");else await p.evaluate("setView('dollhouse')");
for(let i=+a;i<+b;i++){const t=i/(+n-1);
 await p.evaluate(kind==='walk'?`tourAt(${t})`:`morphAt(${t})`);
 await p.screenshot({path:`rec/${kind[0]}${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:88});}
await br.close();console.log('done',kind,a,b);})();
