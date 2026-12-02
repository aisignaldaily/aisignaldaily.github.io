const { chromium } = require('playwright');
(async()=>{
const b=await chromium.launch();
const ctx=await b.newContext({viewport:{width:960,height:1400},deviceScaleFactor:1,recordVideo:{dir:'/tmp/claude-0/rec/out',size:{width:960,height:1400}}});
await ctx.addInitScript(()=>{document.addEventListener('DOMContentLoaded',()=>{document.documentElement.style.zoom='2'})});const p=await ctx.newPage(); const T0=Date.now(); const mark=m=>console.log(((Date.now()-T0)/1000).toFixed(2),m);
await p.goto('file:///home/claude/aisignaldaily.github.io/builds/secret-santa/index.html'); await p.waitForTimeout(600);
mark('names start');
for(const n of ['Sam','Priya','Leo','Maya','Omar','Jess']){await p.click('#nameIn');await p.type('#nameIn',n,{delay:55});await p.click('#addName');await p.waitForTimeout(150);}
mark('couple start');
await p.selectOption('#c1','Sam');await p.waitForTimeout(250);await p.selectOption('#c2','Priya');await p.waitForTimeout(250);await p.click('#addPair');await p.waitForTimeout(400);
mark('budget');
await p.click('#budget');await p.type('#budget','$25',{delay:90});await p.waitForTimeout(400);
mark('draw');await p.click('#draw');await p.waitForTimeout(900);
mark('tap Sam');await p.click('button.who[data-n="Sam"]');await p.waitForTimeout(800);
mark('show');await p.click('#showBtn');await p.waitForTimeout(2200);
mark('hide');await p.click('#hideBtn');await p.waitForTimeout(700);
mark('tap Leo');await p.click('button.who[data-n="Leo"]');await p.waitForTimeout(700);
await p.click('#showBtn');mark('leo reveal');await p.waitForTimeout(2000);
await p.click('#hideBtn');await p.waitForTimeout(1000);mark('end');
const sam=await p.evaluate(()=>result);console.log(JSON.stringify(sam));
await ctx.close();await b.close();})();
