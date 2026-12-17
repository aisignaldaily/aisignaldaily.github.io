const {chromium}=require('playwright');(async()=>{
const br=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8765/?rec=1');await p.waitForFunction(()=>window.APP&&APP.ready);
const shots=JSON.parse(process.argv[2]);let i=0;
for(const s of shots){const t=Date.now();await p.evaluate(s);await p.evaluate('APP.render()');await p.screenshot({path:`/tmp/p${i++}.jpg`,type:'jpeg',quality:80});console.log(Date.now()-t)}
await br.close()})();
