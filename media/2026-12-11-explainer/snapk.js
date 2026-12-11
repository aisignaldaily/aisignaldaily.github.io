const {chromium}=require('playwright');const path=require('path');
const L=[['../2026-12-04-evening/reel.html',2.5],['../2026-12-06-evening/reel.html',2.0],['../2026-12-06-midday/reel.html',2.0],['../2026-12-09-practical/reel.html',2.0],['../2026-12-09-evening/reel.html',2.0]];
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});
for(const [i,[h,t]] of L.entries()){const p=await b.newPage({viewport:{width:1080,height:1920}});
 try{await p.goto('file://'+path.resolve(h));await p.waitForFunction('window.READY===true',{timeout:15000}).catch(()=>{});
 await p.evaluate(`(window.seek||window.render)(${t})`).catch(e=>console.log('seekerr',h,e.message));await p.waitForTimeout(300);
 await p.screenshot({path:`k/k${i}.jpg`,type:'jpeg',quality:85});console.log('ok',h)}catch(e){console.log('ERR',h,e.message)}await p.close()}
await b.close()})();
