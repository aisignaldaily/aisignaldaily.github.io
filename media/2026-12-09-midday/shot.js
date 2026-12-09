const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:480,height:700},deviceScaleFactor:2});const p=await ctx.newPage();
await p.goto('file:///home/claude/aisignaldaily.github.io/builds/white-elephant/index.html');
for(const n of ['Sam','Priya','Leo','Maya','Omar']){await p.fill('#name-input',n);await p.click('#add-player-btn');}
await p.screenshot({path:'s1.png'});await p.click('#start-btn');await p.waitForTimeout(300);await p.screenshot({path:'s2.png',fullPage:true});
console.log(await p.evaluate(()=>document.querySelector('#order-list')?.innerText));
await b.close();})();
