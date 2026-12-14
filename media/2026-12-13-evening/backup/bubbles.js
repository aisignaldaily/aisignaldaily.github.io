const { chromium } = require('playwright'); const fs=require('fs');
const css=`@font-face{font-family:IM;src:url(../../../tools/fonts/Inter-Medium.otf)}@font-face{font-family:IB;src:url(../../../tools/fonts/Inter-Bold.otf)}
body{margin:0;background:#fff;width:900px}.d{padding:34px 40px 40px}.lab{font:24px IB;color:#8a9097;letter-spacing:1px;text-transform:uppercase;margin-bottom:18px}
.b{background:#ececf1;border-radius:40px 40px 40px 10px;padding:28px 34px;font:40px/1.36 IM;color:#15181d;display:inline-block;max-width:760px}`;
const T={
p1:`Your parcel is on hold at our depot due to an unpaid <span id="h">redelivery fee of $1.99</span>. Pay within 12 hours to avoid return to sender: parcel-redeliver-help.com`,
p2:`Hi, it's Mark. I'm stuck in a meeting and can't talk. I need you to pick up <span id="h">4 x $100 gift cards</span> for client thank-yous today. Scratch the backs and text me the codes, I'll pay you back tonight.`,
p3:`Hey Mom, this is my new number, my phone fell in the sink. Can you save it? Also I need to pay a bill today and my bank app is locked, can you <span id="h">send $380?</span> I'll explain later.`,
p4:`Riverside Dental: reminder of your cleaning tomorrow, Dec 14 at 3:00 PM. <span id="h">Reply C to confirm</span> or call the office to reschedule.`};
(async()=>{const b=await chromium.launch();const out={};
for(const [n,txt] of Object.entries(T)){const pg=await b.newPage({viewport:{width:900,height:300}});
fs.writeFileSync(`${n}.html`,`<meta charset=utf-8><style>${css}</style><div class="d"><div class="lab">Text message · made up for our test</div><div class="b">${txt}</div></div>`);
await pg.goto('file://'+process.cwd()+`/${n}.html`);await pg.waitForTimeout(250);
out[n]=await pg.evaluate(()=>({h:[...document.getElementById('h').getClientRects()].map(x=>[x.left,x.top,x.width,x.height].map(Math.round)),H:document.body.scrollHeight}));
await pg.screenshot({path:`${n}.png`,fullPage:true});}
console.log(JSON.stringify(out));await b.close();})();
