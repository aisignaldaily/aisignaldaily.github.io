const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:480,height:700},deviceScaleFactor:2});
await p.goto('file:///home/claude/aisignaldaily.github.io/index.html');await p.waitForTimeout(1500);
const loc=p.getByText('Open the Secret Santa picker (free)').first();await loc.scrollIntoViewIfNeeded();const bb=await loc.boundingBox();await p.evaluate(y=>window.scrollBy(0,y-260),bb.y);const h=bb.y;
console.log(h);await p.waitForTimeout(500);await p.screenshot({path:'lp.png'});await b.close();})();
