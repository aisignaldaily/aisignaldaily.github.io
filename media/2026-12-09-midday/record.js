const { chromium } = require('playwright');
(async()=>{
const b=await chromium.launch();
const ctx=await b.newContext({viewport:{width:960,height:1400},deviceScaleFactor:1,recordVideo:{dir:'rec_out',size:{width:960,height:1400}}});
await ctx.addInitScript(()=>{document.addEventListener('DOMContentLoaded',()=>{document.documentElement.style.zoom='2'})});
const p=await ctx.newPage();const T0=Date.now();const mark=m=>console.log(((Date.now()-T0)/1000).toFixed(2),m);
await p.goto('file:///home/claude/aisignaldaily.github.io/builds/white-elephant/index.html');await p.waitForTimeout(500);
mark('names');
for(const n of ['Sam','Priya','Leo','Maya','Omar']){await p.click('#name-input');await p.type('#name-input',n,{delay:45});await p.click('#add-player-btn');await p.waitForTimeout(120);}
mark('shuffle');await p.click('#start-btn');await p.waitForTimeout(900);
const who=()=>p.evaluate(()=>document.querySelector('#current-player').innerText.trim());
const open=async g=>{const w=await who();mark('open '+w+' '+g);await p.click('#gift-name-input');await p.type('#gift-name-input',g,{delay:45});await p.click('#open-gift-btn');await p.waitForTimeout(700);};
const steal=async id=>{const w=await who();mark('steal '+w);await p.evaluate(()=>document.querySelector('#gift-list').scrollIntoView({block:'start'}));await p.waitForTimeout(500);await p.click(`.steal-btn[data-gift-id="${id}"]`);await p.waitForTimeout(900);await p.evaluate(()=>window.scrollTo(0,0));await p.waitForTimeout(400);};
await open('Heated blanket');
const bid=await p.evaluate(()=>document.querySelector('#gift-list li.gift').dataset.giftId);
await open('Socks');
await steal(bid); // steal 1
mark('blocked view');await p.evaluate(()=>document.querySelector('#gift-list').scrollIntoView({block:'start'}));await p.waitForTimeout(1600);await p.evaluate(()=>window.scrollTo(0,0));await p.waitForTimeout(300);
await open('Coffee mug');
await steal(bid); // steal 2
await open('Puzzle');
await steal(bid); // steal 3 -> locked
mark('locked view');await p.evaluate(()=>document.querySelector('#gift-list').scrollIntoView({block:'start'}));await p.waitForTimeout(2500);
await p.screenshot({path:'locked.png'});
mark('end');
console.log(await p.evaluate(()=>document.querySelector('#gift-list').innerText));
await ctx.close();await b.close();})();
