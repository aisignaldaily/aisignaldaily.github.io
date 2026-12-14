const { chromium } = require('playwright'); const fs=require('fs');
const css=`@font-face{font-family:IM;src:url(../../../tools/fonts/Inter-Medium.otf)}@font-face{font-family:IB;src:url(../../../tools/fonts/Inter-Bold.otf)}
body{margin:0;background:#fff;width:900px}.d{padding:40px 48px;font:42px/1.42 IM;color:#2a2e35}.lab{font:24px IB;color:#8a9097;letter-spacing:1px;margin-bottom:18px;text-transform:uppercase}
h4{font:42px IB;color:#101318;margin:0 0 8px}p{margin:0}`;
const docs={thu2:`<div class="d"><div class="lab">Claude + 1 line · Thursday post</div><h4>THURSDAY, Dec 17: Holiday orders</h4><p>Hosting this holiday season? Let Sunny Side Bakery handle the bread and breakfast. <span id="c1">[CHECK: Do you take pre-orders?</span> If yes: ...]</p></div>`,thu:`<div class="d"><div class="lab">Claude · Thursday post</div><h4>THURSDAY, DEC 17: Holiday pre-orders</h4><p>Hosting this holiday season? Let us handle breakfast. <span id="thu">We're taking holiday pre-orders</span> for sourdough loaves, croissants and cinnamon rolls for pickup on [dates].</p></div>`,
intro:`<div class="d"><p>Before you paste: fill in anything in [brackets] (hours, prices, dates, phone). <span id="promise"><span id="p6">I didn't make up any offers</span> or details.</span> If you don't run something I mention, like pre-orders, cut that line.</p></div>`};
(async()=>{const b=await chromium.launch();const out={};
for(const [n,h] of Object.entries(docs)){const pg=await b.newPage({viewport:{width:900,height:300}});
fs.writeFileSync(`build/${n}.html`,`<meta charset=utf-8><style>${css}</style>${h}`);await pg.goto('file://'+process.cwd()+`/build/${n}.html`);await pg.waitForTimeout(300);
out[n]=await pg.evaluate(()=>{const r={};document.querySelectorAll('span[id]').forEach(s=>{r[s.id]=[...s.getClientRects()].map(x=>[x.left,x.top,x.width,x.height].map(Math.round))});r.H=document.body.scrollHeight;return r});
await pg.screenshot({path:`build/${n}.png`,fullPage:true});}
console.log(JSON.stringify(out));await b.close();})();
