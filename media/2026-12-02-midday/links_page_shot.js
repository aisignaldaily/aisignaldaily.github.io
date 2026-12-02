const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const s=960/560;const p=await b.newPage({viewport:{width:560,height:Math.round(1400/s)},deviceScaleFactor:s});
await p.goto('file:///home/claude/aisignaldaily.github.io/index.html');await p.waitForTimeout(1500);
const t=p.getByText('Built with AI No. 1: a free Secret Santa picker',{exact:false}).first();await t.scrollIntoViewIfNeeded();
const tb=await t.boundingBox();await p.evaluate(y=>window.scrollBy(0,y-70),tb.y);await p.waitForTimeout(400);
const bt=await p.getByText('Open the Secret Santa picker (free)').first().boundingBox();
console.log(JSON.stringify({x:bt.x*s,y:bt.y*s,w:bt.width*s,h:bt.height*s}));
await p.screenshot({path:'lp2.png'});await b.close();})();
