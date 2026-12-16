import sys, html
from playwright.sync_api import sync_playwright
F=sys.argv[1]; OUT=sys.argv[2]
CSS=f"""
@font-face{{font-family:Anton;src:url(file://{F}/Anton-Regular.ttf)}}
@font-face{{font-family:Inter;src:url(file://{F}/Inter-Medium.otf);font-weight:500}}
@font-face{{font-family:Inter;src:url(file://{F}/Inter-Bold.otf);font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;font-family:Inter;color:#E8EEF5;
background:radial-gradient(900px 700px at 70% 10%,#123049 0%,#0A1420 55%,#05080D 100%);position:relative;overflow:hidden}}
.pad{{position:absolute;inset:60px 60px 0 60px}}
.pill{{display:inline-block;background:#3DF5C8;color:#06090F;font-weight:700;font-size:30px;padding:14px 26px;border-radius:40px;letter-spacing:.5px}}
.num{{position:absolute;right:0;top:14px;font-size:30px;color:#8A97A8;font-weight:700}}
h1{{font-family:Anton;font-weight:400;text-transform:uppercase;line-height:1.02;letter-spacing:.5px;color:#fff}}
.m{{color:#3DF5C8}}
p{{font-size:40px;line-height:1.38}}
b{{color:#fff}}
.card{{background:#0F1B2A;border:2px solid #1E3247;border-radius:28px;padding:34px 38px}}
.row{{display:flex;gap:26px;align-items:center;font-size:38px;font-weight:700;color:#fff;padding:22px 0;border-bottom:2px solid #1E3247}}
.row:last-child{{border:none}}
.dot{{width:22px;height:22px;border-radius:50%;background:#3DF5C8;flex:none}}
.x{{background:#FF6B81}}
.box{{background:#3DF5C8;color:#06090F;border-radius:28px;padding:34px 38px}}
.box .k{{font-size:28px;font-weight:700;letter-spacing:1px;opacity:.75}}
.box .t{{font-size:38px;font-weight:700;line-height:1.3;margin-top:10px}}
.foot{{position:absolute;left:60px;right:60px;bottom:52px;display:flex;justify-content:space-between;font-size:32px;font-weight:700;color:#8A97A8}}
.foot .s{{color:#3DF5C8}}
.bar{{position:absolute;left:60px;right:60px;bottom:30px;height:6px;background:#1E3247;border-radius:4px}}
.bar i{{display:block;height:6px;background:#3DF5C8;border-radius:4px}}
.c{{position:absolute;left:0;right:0;top:110px;bottom:170px;display:flex;flex-direction:column;justify-content:center}}
.c>*:first-child{{margin-top:0!important}}
.tilt{{display:flex;gap:30px;margin-top:50px}}
.tc{{flex:1;background:#0F1B2A;border:2px solid #1E3247;border-radius:26px;padding:30px;box-shadow:0 20px 40px rgba(0,0,0,.45)}}
.tc .l{{font-size:26px;font-weight:700;color:#8A97A8;letter-spacing:1px}}
.tc .v{{font-size:40px;font-weight:700;color:#fff;margin-top:12px;line-height:1.2}}
.badge{{display:flex;gap:22px;margin-top:46px}}
.bd{{flex:1;height:200px;background:#0F1B2A;border:2px solid #1E3247;border-radius:24px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;box-shadow:0 18px 36px rgba(0,0,0,.45)}}
.bd .md{{font-family:Anton;font-size:86px;color:#3DF5C8;line-height:1}}
.bd .t{{font-size:26px;font-weight:700;color:#8A97A8;letter-spacing:1px}}
.bit{{position:absolute;right:70px;bottom:150px;width:150px}}
"""
BIT='''<svg class="bit" viewBox="0 0 120 140"><line x1="60" y1="8" x2="60" y2="26" stroke="#3DF5C8" stroke-width="5"/><circle cx="60" cy="8" r="7" fill="#3DF5C8"/><rect x="18" y="26" width="84" height="66" rx="20" fill="#E8EEF5"/><rect x="30" y="40" width="60" height="36" rx="12" fill="#0A1420"/><circle cx="47" cy="58" r="7" fill="#3DF5C8"/><circle cx="73" cy="58" r="7" fill="#3DF5C8"/><rect x="34" y="98" width="52" height="38" rx="12" fill="#E8EEF5"/></svg>'''
N=9
def page(i,kicker,body,swipe="SWIPE →",bit=False):
    return f"""<html><head><style>{CSS}</style></head><body><div class=pad><span class=pill>{kicker}</span><span class=num>{i}/{N}</span><div class=c>{body}</div></div>{BIT if bit else ''}
<div class=foot><span>@aisignaldaily.news</span><span class=s>{swipe}</span></div><div class=bar><i style="width:{i/N*100:.1f}%"></i></div></body></html>"""
S=[]
S.append(page(1,"⚠ WARNING",'''<h1 style="font-size:176px">DO NOT<br>FOLLOW<br>THIS <span class=m>PAGE.</span></h1>
<p style="margin-top:46px;font-size:44px">We show you <b>exactly how we make every AI video.</b> For free. Then you'll make your own.</p>''',bit=True))
S.append(page(2,"OUR STORY",'''<h1 style="font-size:118px">WE ALMOST<br>DIDN'T <span class=m>START IT.</span></h1>
<p style="margin-top:44px">We're <b>3 physicians.</b> A new Instagram page was the last thing we had time for.</p>
<div class=badge><div class=bd style="transform:rotate(-3deg)"><div class=md>MD</div><div class=t>PHYSICIAN 1</div></div><div class=bd><div class=md>MD</div><div class=t>PHYSICIAN 2</div></div><div class=bd style="transform:rotate(3deg)"><div class=md>MD</div><div class=t>PHYSICIAN 3</div></div></div>'''))
S.append(page(3,"WHAT WE DO",'''<h1 style="font-size:100px">WE BUILD AI FOR<br>PHYSICIANS <span class=m>AND EVERY</span><br><span class=m>BUSINESS.</span></h1>
<div class=tilt><div class=tc style="transform:rotate(-2.5deg)"><div class=l>OUR TEAM BUILT</div><div class=v>Allyzent AI</div></div><div class=tc style="transform:rotate(2.5deg)"><div class=l>OUR TEAM BUILT</div><div class=v>Latis AI</div></div></div>
<p style="margin-top:50px">AI for <b>physicians</b> and for <b>businesses in every industry.</b></p>
<p style="margin-top:36px;font-size:34px;color:#C9D3DE">Full disclosure: Allyzent AI and Latis AI are our team.</p>'''))
S.append(page(4,"THEN PEOPLE STARTED ASKING",'''<h1 style="font-size:92px;margin-top:90px">FRIENDS, FAMILY,<br><span class=m>STRANGERS.</span></h1>
<div class=card style="margin-top:50px">
<div class=row><span class=dot></span>"Which AI news actually matters?"</div>
<div class=row><span class=dot></span>"How do I use AI at my job?"</div>
<div class=row><span class=dot></span>"Can AI help me land a job?"</div>
<div class=row><span class=dot></span>"Where do I even start?"</div></div>'''))
S.append(page(5,"THE PROBLEM",'''<h1 style="font-size:100px">AI MOVES FAST.<br>SO DO THE <span class=m>SHORTCUTS.</span></h1>
<div class=tilt><div class=tc style="transform:rotate(-2.5deg);border-color:#5A2633"><div class=l style="color:#FF6B81">WHAT'S OUT THERE</div><div class=v>"Get rich with AI" courses</div></div><div class=tc style="transform:rotate(2.5deg);border-color:#3DF5C8"><div class=l style="color:#3DF5C8">WHAT WE WANTED</div><div class=v>Honest, checked, and free</div></div></div>
<p style="margin-top:50px">So we built it ourselves.</p>'''))
S.append(page(6,"SO WE MADE ONE PLACE",'''<h1 style="font-size:92px">AI NEWS. FUNNY AI VIDEOS.<br>AND <span class=m>HOW WE MADE THEM.</span></h1>
<div class=card style="margin-top:44px">
<div class=row><span class=dot></span>AI news, checked, every day</div>
<div class=row><span class=dot></span>Funny AI videos + the exact steps</div>
<div class=row><span class=dot></span>AI for your job and your job search</div>
<div class=row><span class=dot></span>Start a side project with AI, step by step</div>
<div class=row><span class=dot></span>All of it open. Learn it. Do it yourself. Free.</div></div>'''))
S.append(page(7,"TRY THIS TONIGHT",'''<h1 style="font-size:96px;margin-top:100px">ONE PROMPT.<br>ONE <span class=m>BETTER RÉSUMÉ.</span></h1>
<p style="margin-top:40px">Paste a job post + your résumé into any free AI chat and ask:</p>
<div class=box style="margin-top:36px"><div class=k>COPY THIS · SAVE FOR TONIGHT</div><div class=t>"Which 3 skills does this role want that my résumé doesn't show yet? How can I show them honestly?"</div></div>'''))
S.append(page(8,"WHY YOU SHOULDN'T FOLLOW US",'''<h1 style="font-size:100px">WE'RE BAD<br>AT <span class=m>KEEPING SECRETS.</span></h1>
<div class=card style="margin-top:46px">
<div class=row><span class=dot></span>We show how we did it. You won't need us.</div>
<div class=row><span class=dot></span>It's all free. No course to upsell you.</div>
<div class=row><span class=dot></span>No hype. Boring, we know.</div>
<div class=row><span class=dot></span>No faces. Just what works.</div></div>'''))
S.append(page(9,"LAST CHANCE",'''<h1 style="font-size:132px">STILL HERE?<br>THEN DON'T<br><span class=m>FOLLOW US.</span></h1>
<p style="margin-top:36px;font-size:44px">Unless you want AI to work <b>for you.</b></p>
<div class=box style="margin-top:46px"><div class=t>Follow @aisignaldaily.news, then comment <span style="text-decoration:underline">AI</span> and we'll DM you our free AI toolkit.</div></div>
<p style="margin-top:30px;font-size:34px;color:#C9D3DE">Send this to the friend who says AI isn't for them.</p>''',swipe=""))
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1350})
    for i,h in enumerate(S,1):
        pg.set_content(h); pg.wait_for_timeout(300)
        pg.screenshot(path=f"{OUT}/{i:02d}.jpg",type="jpeg",quality=92)
    b.close()
