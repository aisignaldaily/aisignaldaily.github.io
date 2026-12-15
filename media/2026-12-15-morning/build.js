// Free AI, checked No. 2 (Dec 15, 2026). node build.js -> 01..07.jpg  (bill.png must exist: node bill.js)
const {chromium}=require('playwright');const N=7,F='file://'+process.cwd()+'/../../tools/fonts/';
const pathD=i=>{let s='';for(let x=0;x<=1080;x+=6){const X=x+i*1080;s+=(x?'L':'M')+x+' '+(1222+20*Math.sin(X/160)).toFixed(1)}return s};
const crop=(x,y,w,h,s,extra='')=>`<div class=crop style="width:${w*s}px;height:${h*s}px;${extra}"><img src=bill.png style="width:${900*s}px;left:${-x*s}px;top:${-y*s}px"></div>`;
const q=(t)=>`<div class=q><b>WHAT CLAUDE ANSWERED</b><p>“${t}”</p></div>`;
const S=[
`<div style="position:absolute;left:150px;top:176px;transform:rotate(-5deg)">${crop(20,20,860,640,.98)}</div>
 <div class=fade></div>
 <div class=stamp style="right:60px;top:470px">3/3<small>AI CAUGHT</small></div>
 <div class=pills><span class=pill>FREE AI, CHECKED · No. 2</span></div>
 <h1 style="top:752px;font-size:112px">THIS BILL WENT UP $14.<br>AI FOUND <i>$36.50</i><br><i>IN MISTAKES.</i></h1><div class=sub>We hid 3 mistakes. Spot them first? →</div>`,
`<div class=k>THE TEST BILL (MADE UP BY US) · AUTOPAY IS ON</div><h1 style="top:196px;font-size:92px">SPOT THE <i>3 MISTAKES.</i></h1>
 <div style="position:absolute;left:80px;top:306px">${crop(24,262,852,806,1.08)}</div>`,
`<div class=k>MISTAKE 1 OF 3 · THE PHONE THAT NEVER GETS PAID OFF</div><h1 style="top:196px">PAYMENT <i>37 OF 36.</i></h1>
 <div class=lab style="top:372px">LAST BILL</div><div class=cc style="top:420px;transform:rotate(-1.5deg)">${crop(36,798,828,50,1.1)}</div>
 <div class=lab style="top:530px">THIS BILL</div><div class=cc style="top:578px;transform:rotate(1.2deg)">${crop(36,364,828,56,1.1)}<u style="left:299px;top:-9px;width:158px;height:76px"></u></div>
 <div class=stamp style="right:56px;top:846px;width:236px;height:236px;font-size:60px;background:#ff5c5c">$22.50<small>TOO MUCH</small></div>
 <div style="position:absolute;top:862px;left:70px;width:690px">${q('This month’s $22.50 charge should not exist.')}</div>
 <div class=sq>${Array(37).fill().map((_,k)=>`<s${k==36?' class=x':''}>${k==36?37:k==35?36:''}</s>`).join('')}</div><div class=go>Next: the one you can’t see →</div>`,
`<div class=k>MISTAKE 2 OF 3 · THE ONE THAT’S EASY TO MISS</div><h1 style="top:196px">A LINE THAT<br><i>ISN’T THERE.</i></h1>
 <div class=lab style="top:466px">LAST BILL</div><div class=cc style="top:512px;transform:rotate(-1.2deg)">${crop(36,714,828,90,1.1)}<u style="left:-4px;top:42px;width:262px;height:56px;border-color:#3df5c8"></u></div>
 <div class=lab style="top:660px">THIS BILL</div><div class=cc style="top:706px;transform:rotate(1deg)">${crop(36,308,828,52,1.1)}<div class=gap>AutoPay discount: missing</div></div>
 <div class=stamp style="right:56px;top:862px;width:230px;height:230px;font-size:88px;background:#ff5c5c">$10<small>TOO MUCH</small></div>
 <div style="position:absolute;top:884px;left:70px;width:690px">${q('This bill has no discount line, so you are $10.00 over.')}</div><div class=go>Next: the price that was “locked” →</div>`,
`<div class=k>MISTAKE 3 OF 3 · THE “LOCKED” PRICE THAT MOVED</div><h1 style="top:196px">$90 LOCKED.<br><i>$94</i> CHARGED.</h1>
 <div class=cc style="top:470px;transform:rotate(-1.2deg)">${crop(36,306,828,54,1.1)}<u style="left:770px;top:-6px;width:135px;height:72px"></u></div>
 <div class=cc style="top:570px;transform:rotate(1deg)">${crop(151,1001,589,28,1.51,"box-sizing:content-box;border:11px solid #fff")}<u style="left:243px;top:-5px;width:248px;height:72px;border-color:#0aa583"></u></div>
 <div class=sum><div><span>Bill went up</span><b>$14</b></div><div class=red><span>Actually wrong</span><b>$36.50</b></div></div>
 <div class=note>The phone was paid off, so this bill should have <b style="color:#3df5c8">dropped to $102.15.</b> They charged $138.65.</div>
 <div class=go>Save the next slide: the exact message →</div>`,
`<div class=k><span class=pill>SAVE THIS</span></div><h1 style="top:240px;font-size:92px">CHECK <i>YOUR</i> BILL TONIGHT.</h1>
 <div class=card style="top:372px;transform:rotate(-1deg);border:3px solid #3df5c8"><b>PASTE THIS INTO CLAUDE WITH A PHOTO OF THE BILL</b><p style="font-size:39px;line-height:1.32">“Here’s a photo of my phone bill. Is anything wrong with it? Tell me what to ask the phone company.”</p></div>
 <div class=steps style="top:690px"><div><em>01</em><p><strong>Cover your name, address + account no.</strong>before you take the photo</p></div>
 <div><em>02</em><p><strong>Add last month’s bill + your plan terms</strong>our test photo showed both</p></div>
 <div><em>03</em><p><strong>Ask for a corrected bill in writing</strong>plus a reference number for the call</p></div></div>`,
`<div style="position:absolute;left:640px;top:150px;transform:rotate(7deg)">${crop(20,20,860,700,.62)}</div><div style="position:absolute;left:0;top:100px;width:1080px;height:560px;background:linear-gradient(90deg,#06090f 52%,#06090f66 80%,#06090f22)"></div>
 <div class=stamp style="right:60px;top:330px;width:230px;height:230px;font-size:92px">3/3<small>CAUGHT</small></div>
 <div class=k>THE HONEST PART</div><h1 style="top:196px;font-size:96px">CLAUDE CAUGHT<br>ALL 3. <i>STILL,</i><br><i>CHECK IT.</i></h1>
 <div class=card style="top:576px;transform:rotate(-1deg)"><p style="font-size:33px;line-height:1.34;margin:0">One made-up bill, 3 fresh chats, 3 out of 3 each time. Real bills are messier, and AI can’t know a deal you don’t show it.</p></div>
 <div class=card style="top:794px;transform:rotate(1.2deg);border:3px solid #3df5c8"><p style="font-size:36px;margin:0">Send this to the person who pays</p><p style="font-size:50px;font-weight:700;color:#3df5c8;margin:4px 0 0">the family phone bill.</p></div>
 <div class=card style="top:984px;transform:rotate(-.8deg)"><b>NEXT REEL · THU, DEC 17, 12:30 PM CT</b><p style="font-size:38px;font-weight:700;margin:10px 0 0">The fine print No. 3: a “free” AI phone app</p></div>`];
const foot=['Our own test, Dec 15, 2026. Bill made up by us. AI = Claude Sonnet 5.5.','Maple Mobile is a made-up company. Nobody’s real bill.',...Array(3).fill('Our test, Dec 15: Claude Sonnet 5.5 (on Claude’s free plan). Made-up bill.'),'The exact message we used. Claude Sonnet 5.5, run directly, not in the app.','Run on the model directly, not in the app. Not sponsored.'];
const css=`@font-face{font-family:A;src:url(${F}Anton-Regular.ttf)}@font-face{font-family:I;src:url(${F}Inter-Bold.otf);font-weight:700}@font-face{font-family:I;src:url(${F}Inter-Medium.otf);font-weight:500}
*{box-sizing:border-box}body{margin:0;background:#06090f;width:1080px;height:1350px;position:relative;overflow:hidden;font:500 30px I;color:#f5f7fa;background-image:radial-gradient(#141c28 1.3px,transparent 1.4px);background-size:40px 40px}
h1{position:absolute;left:70px;margin:0;font:400 104px/1.14 A;text-transform:uppercase;white-space:nowrap}h1 i{font-style:normal;color:#3df5c8}
.k{position:absolute;left:70px;top:146px;font:700 28px I;color:#3df5c8}.lab{position:absolute;left:72px;font:700 28px I;color:#d6dee6}
.hd{position:absolute;left:60px;top:48px;display:flex;gap:14px;align-items:center;z-index:5}.hd img{width:54px}.hd b{font-size:28px;display:block}.hd span{font-size:21px;color:#aab6c2}
.hd.c{background:#06090fe0;border-radius:24px;padding:10px 24px 10px 10px;left:50px;top:40px}
.n{position:absolute;right:60px;top:56px;background:#182130;border-radius:24px;padding:8px 22px;font:700 26px I;z-index:5}
.crop{position:relative;overflow:hidden;background:#fff;border-radius:14px;box-shadow:0 26px 50px #000c}.crop img{position:absolute}
.cc{position:absolute;left:84px}.cc u{position:absolute;border:6px solid #ff5c5c;border-radius:50%;transform:rotate(-2deg)}
.gap{border:4px dashed #ff5c5c;color:#ff8a8a;border-radius:14px;padding:12px 22px;margin-top:14px;font:700 34px I;width:640px}
.fade{position:absolute;left:0;top:520px;width:1080px;height:830px;background:linear-gradient(#06090f00,#06090f 26%)}
.stamp{position:absolute;width:270px;height:270px;border-radius:50%;background:#3df5c8;color:#06090f;font:400 112px/1 A;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(9deg);box-shadow:0 0 0 8px #06090f,0 20px 40px #000b;outline:5px solid #06090f;outline-offset:-20px;z-index:4}.stamp small{font:700 25px I;margin-top:10px}
.pills{position:absolute;left:60px;top:142px;z-index:5}.pill{background:#3df5c8;color:#06090f;font:700 28px I;border-radius:26px;padding:8px 22px;display:inline-block}
.q,.card{background:#182130;border-radius:30px;padding:28px 36px;box-shadow:0 22px 44px #000b}.q{border:3px solid #3df5c8;transform:rotate(-1.2deg)}.q b,.card b{font-size:25px;color:#3df5c8}.q p{font:700 40px/1.3 I;margin:12px 0 0}.card{position:absolute;left:75px;width:930px}.card p{margin:12px 0 0}
.go{position:absolute;left:70px;top:1118px;border:2px solid #3df5c8;border-radius:28px;background:#182130;color:#3df5c8;font:700 30px I;padding:9px 26px}
.sum{position:absolute;left:75px;top:690px;display:flex;gap:26px}.sum div{width:452px;background:#182130;border-radius:30px;padding:24px 34px;transform:rotate(-1.5deg);box-shadow:0 22px 44px #000b}.sum .red{background:#ff5c5c;color:#06090f;transform:rotate(1.5deg)}.sum span{font:700 32px I;display:block}.sum b{font:400 128px/1.15 A}
.note{position:absolute;left:78px;top:990px;width:900px;font-size:34px;line-height:1.35;color:#d6dee6}
.steps{position:absolute;left:75px;width:930px}.steps div{display:flex;gap:30px;align-items:center;background:#101722;border-radius:26px;padding:12px 32px;margin-bottom:16px;height:142px;box-shadow:0 14px 30px #000a}.steps em{font:400 84px/1 A;color:#3df5c8;width:100px}.steps p{margin:0;font-size:29px;color:#c4ced8}.steps strong{display:block;font:700 36px I;color:#fff;margin-bottom:4px}
.sub{position:absolute;left:72px;top:1140px;font:700 36px I;color:#3df5c8}.sq{position:absolute;left:80px;top:694px;width:930px;display:flex;flex-wrap:wrap;gap:8px}.sq s{width:40px;height:40px;border-radius:9px;background:#3df5c8;text-decoration:none;color:#06090f;font:700 20px/40px I;text-align:center}.sq s.x{background:#ff5c5c;width:64px;height:64px;font-size:32px;line-height:64px;margin:-8px 0 0 10px;transform:rotate(8deg)}.ft{position:absolute;left:70px;top:1280px;font-size:23px;color:#aab6c2}.dot{position:absolute;left:932px;width:56px;height:56px;border-radius:50%;background:#3df5c8;color:#06090f;font:700 22px/56px I;text-align:center}`;
(async()=>{const fs=require('fs');const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=0;i<N;i++){const y=1222+20*Math.sin((i*1080+960)/160);
fs.writeFileSync('_s.html',`<!doctype html><meta charset=utf-8><style>${css}</style>${S[i]}<svg width=1080 height=1350 style="position:absolute;left:0;top:0;pointer-events:none"><path d="${pathD(i)}" fill=none stroke=#3df5c8 stroke-width=22 opacity=.18 /><path d="${pathD(i)}" fill=none stroke=#3df5c8 stroke-width=6 /></svg><div class=dot style="top:${y-28}px">0${i+1}</div><div class="hd ${i?'':'c'}"><img src=../../tools/logo.png><div><b>AI Signal Daily</b><span>@aisignaldaily.news</span></div></div><div class=n>${i+1}/${N}</div><div class=ft>${foot[i]}</div>`);
await p.goto('file://'+process.cwd()+'/_s.html');await p.waitForTimeout(250);await p.screenshot({path:`0${i+1}.jpg`,type:'jpeg',quality:93})}
fs.unlinkSync('_s.html');await b.close()})()
