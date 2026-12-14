const { chromium } = require('playwright'); const fs=require('fs');
const css=`@font-face{font-family:IM;src:url(file:///home/claude/aisignaldaily.github.io/tools/fonts/Inter-Medium.otf)}
@font-face{font-family:IB;src:url(file:///home/claude/aisignaldaily.github.io/tools/fonts/Inter-Bold.otf)}
body{margin:0;background:#fff;width:900px}
.d{padding:46px 52px;font:31px/1.5 IM;color:#2a2e35}
.lab{font:22px IB;color:#8a9097;letter-spacing:1px;margin-bottom:22px;text-transform:uppercase}
h4{font:32px IB;color:#101318;margin:30px 0 6px}
p{margin:0 0 10px}`;
const run1=`<div class="d"><div class="lab">Claude · fresh chat · Dec 13, 2026 · excerpt</div>
<p>Before you paste: fill in anything in [brackets] (hours, prices, dates, phone). <span id="promise">I didn't make up any offers or details.</span> <span id="fine">If you don't run something I mention, like pre-orders, cut that line.</span></p>
<h4>MONDAY, DEC 14: Sourdough intro</h4>
<p>Start the week with real sourdough. Our loaves are made with our own starter and given time to rise, so you get a crackly crust and a soft, chewy inside. They're great for toast, sandwiches, or tearing off a piece on the drive home. Fresh loaves are out every morning from [time]. <span id="mon">Come early, because they do <span id="mons">sell out</span>.</span></p>
<h4>TUESDAY, DEC 15: Croissants behind the scenes</h4>
<p>Ever wonder why a good croissant shatters when you bite into it? It's all in the layers. We fold butter into the dough again and again, then bake until each croissant is golden and flaky. Pair one with a coffee and your Tuesday gets a lot better. <span id="tue"><span id="tues">Available daily</span> while they last.</span></p>
<h4>WEDNESDAY, DEC 16: Cinnamon rolls</h4>
<p>Halfway through the week calls for a cinnamon roll. Ours are soft and swirled with cinnamon sugar, then <span id="wed">topped with <span id="weds">icing</span> while they're still warm.</span></p>
<h4>THURSDAY, DEC 17: Holiday pre-orders</h4>
<p>Hosting this holiday season? Let us handle breakfast. <span id="thu">We're taking holiday pre-orders</span> for sourdough loaves, croissants and cinnamon rolls for pickup on [dates]. Order by [deadline] to get your spot.</p></div>`;
const run2=`<div class="d"><div class="lab">Claude · fresh chat + 1 line · Dec 13, 2026 · excerpt</div>
<h4>THURSDAY, Dec 17: Holiday orders</h4>
<p>Hosting this holiday season? Let Sunny Side Bakery handle the bread and breakfast. <span id="c1">[CHECK: Do you take pre-orders?</span> If yes: "Pre-order sourdough, croissants and cinnamon rolls by [CHECK: deadline] for pickup on [CHECK: pickup dates]."]</p>
<p>Call us at [CHECK: phone number] to place your order.</p>
<p>[CHECK: holiday hours or closures, e.g. "We're closed Dec 25."]</p>
<h4>FRIDAY, Dec 18: Weekend mix for a group</h4>
<p>Bringing breakfast to the office, a team or a family morning? Mix croissants and cinnamon rolls and you have something for everyone.</p>
<p>[CHECK: Can people order larger amounts ahead? If yes: "For bigger orders, call us at [CHECK: phone] by [CHECK: how far in advance]."]</p>
<p>See you this weekend at [CHECK: address].</p></div>`;
(async()=>{const b=await chromium.launch();const out={};
for(const [n,h] of [['run1',run1],['run2',run2]]){const pg=await b.newPage({viewport:{width:900,height:400},deviceScaleFactor:1});
fs.writeFileSync(`build/${n}.html`,`<meta charset=utf-8><style>${css}</style>${h}`);await pg.goto('file://'+process.cwd()+`/build/${n}.html`);await pg.waitForTimeout(300);
out[n]=await pg.evaluate(()=>{const r={};document.querySelectorAll('span[id]').forEach(s=>{const rs=[...s.getClientRects()].map(x=>[x.left,x.top,x.width,x.height].map(Math.round));r[s.id]=rs});r.H=document.body.scrollHeight;return r});
await pg.screenshot({path:`build/${n}.png`,fullPage:true});}
fs.writeFileSync('build/boxes.json',JSON.stringify(out));console.log(JSON.stringify(out));await b.close();})();
