const { chromium } = require('playwright');
(async()=>{
const b=await chromium.launch();
const ctx=await b.newContext({viewport:{width:960,height:1680},deviceScaleFactor:1,recordVideo:{dir:'rec_out',size:{width:960,height:1680}}});
await ctx.addInitScript(()=>{document.addEventListener('DOMContentLoaded',()=>{document.documentElement.style.zoom='2'})});
const fs=require('fs');await ctx.route('https://aisignaldaily.github.io/**',r=>r.fulfill({contentType:'text/html',body:fs.readFileSync('/home/claude/aisignaldaily.github.io/builds/who-brings-what/index.html')}));const p=await ctx.newPage();const T0=Date.now();const mark=m=>console.log(((Date.now()-T0)/1000).toFixed(2),m);
await p.goto('https://aisignaldaily.github.io/builds/who-brings-what/');await p.waitForTimeout(600);
mark('type');await p.click('#dish-input');await p.type('#dish-input','Turkey, 2 sides, rolls, pie, drinks',{delay:40});
mark('add');await p.click('#add-dish-btn');await p.waitForTimeout(1300);
const claim=async(i,n)=>{mark('claim '+n);await p.locator('li.dish .dish-btn').nth(i).click();await p.waitForTimeout(450);await p.type('#claim-name',n,{delay:55});await p.waitForTimeout(150);await p.click('#claim-confirm');await p.waitForTimeout(200);await p.evaluate(()=>window.scrollTo(0,0));await p.waitForTimeout(3400);};
await claim(0,'Maya');await claim(4,'Uncle Omar');await claim(3,'Leo');
mark('taken tap');await p.locator('li.dish .dish-btn').nth(4).click();await p.waitForTimeout(3700);
mark('share');await p.click('#share-btn');await p.waitForTimeout(2400);
await p.screenshot({path:'share.png'});
mark('end');
await ctx.close();await b.close();})();
