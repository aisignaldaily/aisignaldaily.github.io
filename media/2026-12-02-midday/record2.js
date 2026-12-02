const { chromium } = require('playwright');
(async()=>{
const b=await chromium.launch();
const ctx=await b.newContext({viewport:{width:960,height:1400},deviceScaleFactor:1,recordVideo:{dir:'/tmp/claude-0/rec/out2',size:{width:960,height:1400}}});
await ctx.addInitScript(()=>{document.addEventListener('DOMContentLoaded',()=>{document.documentElement.style.zoom='2'})});
const p=await ctx.newPage(); const T0=Date.now(); const mark=m=>console.log(((Date.now()-T0)/1000).toFixed(2),m);
await p.goto('file:///home/claude/aisignaldaily.github.io/builds/secret-santa/index.html'); await p.waitForTimeout(400);
for(const n of ['Sam','Priya','Leo']){await p.click('#nameIn');await p.type('#nameIn',n,{delay:50});await p.click('#addName');await p.waitForTimeout(120);}
await p.selectOption('#c1','Sam');await p.selectOption('#c2','Priya');await p.click('#addPair');await p.waitForTimeout(500);
mark('draw');await p.click('#draw');await p.waitForTimeout(3000);mark('end');
console.log(await p.textContent('#err'));
await ctx.close();await b.close();})();
