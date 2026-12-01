# Allyzent AI one-off: "Your AI sales team" (SALES half of the free blueprint), Tue Dec 1 2026, 5:45 PM practical.
# Dark theme, connected signal line, tilted shadow cards, stamps, menu slide 2, before/after split. 9 slides.
# Prices checked Dec 1, 2026 on calendly.com/pricing, cal.com/pricing, hubspot.com/products/crm, stripe.com/pricing.
# Run from repo root: python3 media/2026-12-01-practical/build.py  -> media/2026-12-01-practical/01.jpg..09.jpg
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); FD=os.path.join(HERE,"../../tools/fonts/")
def f(n,s): return ImageFont.truetype(FD+n,s)
IB,IM,AN="Inter-Bold.otf","Inter-Medium.otf","Anton-Regular.ttf"
W,H=1080,1350; N=10; PW=W*N
BG=(6,9,15); INK=(6,9,15); WHITE=(245,247,250); MUTED=(139,152,165); SOFT=(214,222,230); MINT=(61,245,200); RED=(255,92,92); CARD=(16,23,34); CARD2=(24,33,48)
pan=Image.new("RGBA",(PW,H),BG+(255,)); d=ImageDraw.Draw(pan)
for x in range(0,PW,40):
    for y in range(0,H,40): d.ellipse((x,y,x+2,y+2),fill=(20,28,40))
hero=Image.open(os.path.join(HERE,"hero.jpg")).convert("RGBA").resize((W,H),Image.LANCZOS).crop((0,0,W,840))
mask=Image.new("L",hero.size,255); md=ImageDraw.Draw(mask)
for i in range(200): md.line((0,hero.height-200+i,W,hero.height-200+i),fill=int(255*(1-i/200)))
pan.paste(hero,(0,0),mask); d=ImageDraw.Draw(pan)

def D():
    global d; d=ImageDraw.Draw(pan)
def shadow_card(w,h,r=30,fill=CARD,blur=20,off=16,alpha=150,outline=None):
    c=Image.new("RGBA",(w+90,h+90),(0,0,0,0)); sd=ImageDraw.Draw(c)
    sd.rounded_rectangle((45,45+off,45+w,45+h+off),r,fill=(0,0,0,alpha)); c=c.filter(ImageFilter.GaussianBlur(blur))
    ImageDraw.Draw(c).rounded_rectangle((45,45,45+w,45+h),r,fill=fill,outline=outline,width=3 if outline else 0); return c
def paste_rot(im,ang,cx,cy):
    r=im.rotate(ang,expand=True,resample=Image.BICUBIC); pan.alpha_composite(r,(int(cx-r.width/2),int(cy-r.height/2))); D()
def words(x,y,text,font,maxw,lh,col=WHITE,acc=MINT,dr=None):
    dr=dr or d; toks=text.split(); line=[]; lines=[]
    for t in toks:
        trial=" ".join(line+[t]).replace("*","")
        if dr.textlength(trial,font=font)<=maxw or not line: line.append(t)
        else: lines.append(line); line=[t]
    lines.append(line); on=False
    for ln in lines:
        xx=x
        for t in ln:
            if t.startswith("*"): on=True
            core=t.strip("*"); dr.text((xx,y),core,font=font,fill=acc if on else col)
            if t.endswith("*"): on=False
            xx+=dr.textlength(core+" ",font=font)
        y+=lh
    return y+(int(font.size*0.3) if font.path.endswith('Anton-Regular.ttf') else 0)
def stamp(txt,sub,ang,cx,cy,size=250,fill=MINT,ink=INK,fs=96):
    st=Image.new("RGBA",(size,size),(0,0,0,0)); sd=ImageDraw.Draw(st); sd.ellipse((6,6,size-6,size-6),fill=fill); sd.ellipse((18,18,size-18,size-18),outline=ink,width=5)
    ft=f(AN,fs); bb=sd.textbbox((0,0),txt,font=ft); tw=bb[2]-bb[0]
    ty=size*0.12 if sub else size/2-(bb[3]+bb[1])/2
    sd.text((size/2-tw/2-bb[0],ty),txt,font=ft,fill=ink)
    if sub:
        fs2=f(IB,int(size*0.085)); sd.text((size/2-sd.textlength(sub,font=fs2)/2,size*0.70),sub,font=fs2,fill=ink)
    paste_rot(st,ang,cx,cy)
def prompt_card(text,w,h,ang,cx,cy,label="COPY THIS PROMPT",fs=31,lh=42):
    c=shadow_card(w,h,r=30,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
    lw=cd.textlength(label,font=f(IB,22)); cd.rounded_rectangle((75,72,75+lw+36,110),19,fill=MINT); cd.text((93,78),label,font=f(IB,22),fill=INK)
    words(80,135,text,f(IM,fs),w-80,lh,col=WHITE,acc=MINT,dr=cd)
    paste_rot(c,ang,cx,cy)
def wrapc(cd,x,y,text,ft,maxw,lh,col):
    line=""
    for wd in text.split():
        if cd.textlength((line+" "+wd).strip(),font=ft)>maxw and line: cd.text((x,y),line,font=ft,fill=col); y+=lh; line=wd
        else: line=(line+" "+wd).strip()
    cd.text((x,y),line,font=ft,fill=col); return y+lh

# signal line + nodes
def line_y(x): return 1214+22*math.sin(x/160.0)
pts=[(x,line_y(x)) for x in range(0,PW,4)]
glow=Image.new("RGBA",(PW,H),(0,0,0,0)); gd=ImageDraw.Draw(glow); gd.line(pts,fill=MINT+(120,),width=24); glow=glow.filter(ImageFilter.GaussianBlur(14)); pan.alpha_composite(glow)
D(); d.line(pts,fill=MINT,width=6)
for i in range(N):
    cx=i*W+W-120; cy=line_y(cx)
    d.ellipse((cx-28,cy-28,cx+28,cy+28),fill=MINT); t=f"{i+1:02d}"; ft=f(IB,22); d.text((cx-d.textlength(t,font=ft)/2,cy-13),t,font=ft,fill=INK)
logo=Image.open(os.path.join(HERE,"../../tools/logo.png")).convert("RGBA"); logo=logo.resize((54,int(54*logo.height/logo.width)),Image.LANCZOS)
sh=Image.new("RGBA",(W,170),(6,9,15,0)); sdd=ImageDraw.Draw(sh)
for k in range(170): sdd.line((0,k,W,k),fill=(6,9,15,int(170*(1-k/170))))
pan.alpha_composite(sh,(0,0)); D()
badge=Image.new("RGBA",(300,74),(0,0,0,0)); ImageDraw.Draw(badge).rounded_rectangle((0,0,299,73),22,fill=(6,9,15,215)); pan.alpha_composite(badge,(52,56)); D()
for i in range(N):
    x0=i*W; pan.alpha_composite(logo,(x0+64,66)); D()
    d.text((x0+132,64),"AI Signal Daily",font=f(IB,28),fill=WHITE); d.text((x0+132,98),"@aisignaldaily.news",font=f(IM,20),fill=MUTED)
    t=f"{i+1}/{N}"; d.rounded_rectangle((x0+W-156,68,x0+W-64,114),23,fill=CARD2); d.text((x0+W-110-d.textlength(t,font=f(IB,26))/2,76),t,font=f(IB,26),fill=WHITE)
def teaser(i,text):
    x0=i*W; ft=f(IB,30); tw=d.textlength(text,font=ft)
    d.rounded_rectangle((x0+70,1118,x0+70+tw+56,1170),26,fill=CARD2,outline=MINT,width=2); d.text((x0+98,1127),text,font=ft,fill=MINT)
def foot(i,text): d.text((i*W+70,1278),text,font=f(IM,22),fill=MUTED)
def kicker(i,text,y=170): d.text((i*W+70,y),text,font=f(IB,28),fill=MINT)

# ---------- 1 cover
d.rounded_rectangle((W-200,128,W-64,160),16,fill=(0,0,0)); d.text((W-186,133),"Made with AI",font=f(IB,20),fill=SOFT)
d.rounded_rectangle((70,700,640,750),25,fill=MINT); d.text((94,708),"FREE SALES BLUEPRINT · PART 1 OF 2",font=f(IB,28),fill=INK)
y=790
for ln in ["MISSED DMs = MISSED JOBS.","4 *FREE* AI HELPERS FIX IT."]:
    y=words(70,y,ln,f(AN,84),960,90)-25
d.text((70,y+14),"Lead keeper → Booker → Closer → Coach",font=f(IB,36),fill=MINT)
d.text((70,y+62),"Swipe for the loop  →",font=f(IB,30),fill=SOFT)
stamp("$0","TO START",-12,910,610,size=220,fs=84)
foot(0,"Free tools + copy-paste prompts. Prices checked Dec 1, 2026.")

# ---------- 2 menu / second cover
i=1; x0=W
kicker(i,"THE SALES HALF OF OUR FREE BLUEPRINT")
y=words(x0+70,214,"4 AI HELPERS. *ONE LOOP.*",f(AN,100),940,108)
d.text((x0+70,y+4),"Free tools + copy-paste prompts. You press send.",font=f(IM,34),fill=SOFT)
menu=[("01","Lead keeper","Every DM lands in one list"),("02","Booker","They pick a time. Done."),("03","Closer","Quote, pay link, follow-ups"),("04","Coach","Mondays: what actually booked")]
for k,(num,ti,sub) in enumerate(menu):
    c=shadow_card(820,150,r=28,fill=CARD if k%2==0 else CARD2); cd=ImageDraw.Draw(c)
    cd.rounded_rectangle((75,75,165,165),20,fill=MINT); cd.text((120-cd.textlength(num,font=f(AN,54))/2,82),num,font=f(AN,54),fill=INK)
    cd.text((195,72),ti,font=f(IB,44),fill=WHITE); cd.text((195,128),sub,font=f(IM,30),fill=SOFT)
    paste_rot(c,[-2.5,2,-1.5,2.5][k],x0+W/2-30+(k%2)*60,y+150+k*168)
d.text((x0+930,y+430),"↻",font=f(IB,110),fill=MINT)
teaser(i,"Helper 1: a free list that never forgets  →")
foot(i,"Comment BLUEPRINT for the full page: every helper, every prompt.")

# ---------- 3 lead keeper
i=2; x0=2*W
kicker(i,"01 · LEAD KEEPER")
y=words(x0+70,214,"NO LEAD GETS *LOST*",f(AN,104),940,112)
c=shadow_card(440,250,r=28,fill=CARD); cd=ImageDraw.Draw(c)
cd.text((80,72),"HubSpot CRM",font=f(IB,38),fill=WHITE); cd.rounded_rectangle((80,128,190,166),19,fill=MINT); cd.text((98,133),"FREE",font=f(IB,24),fill=INK)
wrapc(cd,80,186,"\"100% free with no expiration date\"",f(IM,25),380,32,SOFT)
paste_rot(c,-3,x0+290,y+150)
c=shadow_card(470,250,r=28,fill=(232,240,236)); cd=ImageDraw.Draw(c)
cd.text((80,70),"or a Google Sheet",font=f(IB,34),fill=INK)
cols=["Name","Source","Wants","Next step"]
for k,cn in enumerate(cols):
    cd.rectangle((80+k*105,125,80+(k+1)*105,165),fill=(61,245,200) if k==3 else (205,218,212),outline=(150,165,160)); cd.text((86+k*105,134),cn,font=f(IB,17),fill=INK)
    for r_ in range(2): cd.rectangle((80+k*105,165+r_*40,80+(k+1)*105,205+r_*40),fill="white",outline=(190,200,196))
cd.text((86,174),"Maria",font=f(IM,18),fill=INK); cd.text((191,174),"IG DM",font=f(IM,18),fill=INK); cd.text((296,174),"Quote",font=f(IM,18),fill=INK); cd.text((401,174),"Call Wed",font=f(IM,18),fill=INK)
cd.text((86,214),"example",font=f(IM,16),fill=MUTED)
paste_rot(c,3,x0+770,y+170)
prompt_card("Here are this week's new leads with their messages: [paste]. Rate each *hot / warm / cold* with one reason, and write my next message to each (under 50 words, in my voice).",900,290,-1,x0+W/2,y+500)
teaser(i,"We ran this prompt on 3 DMs  →")
foot(i,"HubSpot quote: hubspot.com/products/crm, checked Dec 1, 2026")

# ---------- 4 PROOF: our own test run of the lead-keeper prompt
i=3; x0=3*W
kicker(i,"WE RAN THE PROMPT · 3 SAMPLE DMs")
y=words(x0+70,214,"HOT, WARM OR *COLD?*",f(AN,104),940,112)
runs=[("Hi! How much for a full kitchen deep clean? Are you free this Saturday?","HOT","Asks price + a date",MINT),
      ("Do you clean gutters too?","WARM","Interested, no date yet",(255,196,92)),
      ("cool page","COLD","No request",(120,135,150))]
for k,(msg,lab,why,col) in enumerate(runs):
    c=shadow_card(900,150 if k else 175,r=28,fill=CARD if k%2==0 else CARD2); cd=ImageDraw.Draw(c)
    cd.text((80,66),"DM",font=f(IB,20),fill=MUTED)
    wrapc(cd,80,92,msg,f(IM,30),600,40,WHITE)
    lw=cd.textlength(lab,font=f(AN,44)); cd.rounded_rectangle((760-lw/2-25,70,760+lw/2+25,130),18,fill=col); cd.text((760-lw/2,72),lab,font=f(AN,44),fill=INK)
    cd.text((760-cd.textlength(why,font=f(IM,20))/2,140 if k else 150),why,font=f(IM,20),fill=SOFT)
    paste_rot(c,[-1.5,1.5,-1][k],x0+W/2,y+95+k*172+(12 if k else 0))
c=shadow_card(900,190,r=28,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
cd.text((80,68),"CLAUDE'S DRAFT REPLY TO THE HOT ONE",font=f(IB,22),fill=MINT)
wrapc(cd,80,104,"Hi! A full kitchen deep clean is [your price]. For Saturday, pick any open time here: [booking link]",f(IM,30),800,40,WHITE)
paste_rot(c,1,x0+W/2,y+640)
teaser(i,"Next: kill the back-and-forth texts  →")
foot(i,"Our own test run in Claude, Dec 1, 2026. DMs are samples we wrote.")

# ---------- 5 booker: before / after
i=4; x0=4*W
kicker(i,"02 · BOOKER")
y=words(x0+70,214,"ONE LINK ENDS THE *TEXTING*",f(AN,92),940,98)
c=shadow_card(420,440,r=30,fill=(28,20,24),outline=(120,60,60)); cd=ImageDraw.Draw(c)
cd.text((80,72),"BEFORE",font=f(IB,30),fill=RED)
msgs=[("Can you do Tuesday?",0),("Tues is full. Wed?",1),("What time Wed?",0),("2? Or 4?",1),("...",0)]
for k,(m,side) in enumerate(msgs):
    ft=f(IM,25); tw=cd.textlength(m,font=ft); bx=80 if side==0 else 465-tw-40
    cd.rounded_rectangle((bx,125+k*66,bx+tw+40,175+k*66),22,fill=(60,50,56) if side==0 else (90,60,64)); cd.text((bx+20,135+k*66),m,font=ft,fill=WHITE)
cd.text((80,440),"example",font=f(IM,18),fill=MUTED)
paste_rot(c,-3,x0+290,y+300)
c=shadow_card(420,440,r=30,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
cd.text((80,72),"AFTER",font=f(IB,30),fill=MINT)
cd.rounded_rectangle((80,130,440,200),20,fill=(40,52,68)); cd.text((100,147),"Book: [your link]",font=f(IM,26),fill=WHITE)
for r_ in range(3):
    for k in range(4):
        sel=(r_==1 and k==2); cd.rounded_rectangle((80+k*98,230+r_*70,160+k*98,285+r_*70),12,fill=MINT if sel else (40,52,68));
cd.text((80,432),"They pick. It hits your calendar.",font=f(IB,22),fill=SOFT)
paste_rot(c,3,x0+790,y+300)
d.text((x0+70,y+610),"Calendly Free: 1 event type, 1 calendar",font=f(IB,32),fill=WHITE)
d.text((x0+70,y+660),"Cal.com: free for individuals. Put the link in your bio + DMs.",font=f(IM,28),fill=SOFT)
teaser(i,"Next: the follow-up most people skip  →")
foot(i,"Sources: calendly.com/pricing, cal.com/pricing (checked Dec 1, 2026)")

# ---------- 5 closer
i=5; x0=5*W
kicker(i,"03 · CLOSER")
y=words(x0+70,214,"QUOTE. PAY LINK. *FOLLOW UP.*",f(AN,96),780,104)
c=shadow_card(900,150,r=28,fill=CARD); cd=ImageDraw.Draw(c)
cd.text((80,70),"Stripe Payment Links",font=f(IB,38),fill=WHITE)
cd.text((80,122),"2.9% + 30¢, only when a US card payment succeeds",font=f(IM,29),fill=SOFT)
paste_rot(c,-2,x0+W/2,y+95)
for k,(dd,lab) in enumerate([("DAY 2","helpful"),("DAY 5","answer a worry"),("DAY 10","last friendly check")]):
    bx=x0+70+k*318; by=y+215
    d.rounded_rectangle((bx,by,bx+290,by+90),24,fill=CARD2,outline=MINT,width=2); d.text((bx+24,by+12),dd,font=f(AN,38),fill=MINT); d.text((bx+24,by+56),lab,font=f(IM,22),fill=SOFT)
prompt_card("Write 3 short follow-ups for a customer who got my quote for [service, price] and went quiet: *day 2, day 5, day 10.* Then a 2-line review request with my link: [link].",900,290,1.5,x0+W/2,y+495)
teaser(i,"Save the next one: 20 min every Monday  →")
foot(i,"Stripe fee: stripe.com/pricing (domestic cards), checked Dec 1, 2026")

# ---------- 6 coach SAVE
i=6; x0=6*W
d.rounded_rectangle((x0+70,166,x0+290,212),23,fill=MINT); d.text((x0+92,174),"SAVE THIS",font=f(IB,28),fill=INK)
d.text((x0+320,174),"04 · COACH",font=f(IB,28),fill=MINT)
y=words(x0+70,236,"THE *MONDAY* PROMPT",f(AN,110),940,118)
d.text((x0+70,y),"20 minutes. It feeds what booked back into the loop.",font=f(IM,32),fill=SOFT)
prompt_card("Here are last week's leads: where each one came from, who booked and who paid: [paste]. *What worked, what didn't?* Give me 3 changes for next week. Be blunt. Only use what the numbers show.",920,400,-1.5,x0+W/2,y+290,fs=34,lh=48)
for k,t in enumerate(["Paste numbers","Read it","Change 3"]):
    bx=x0+70+k*318; by=y+540
    d.rounded_rectangle((bx,by,bx+290,by+80),24,fill=CARD2,outline=MINT,width=2); d.text((bx+24,by+20),f"{k+1}  {t}",font=f(IB,30),fill=WHITE)
teaser(i,"What AI should never do for you  →")
foot(i,"Works in ChatGPT or Claude (free plans).")

# ---------- 7 still needs you
i=7; x0=7*W
kicker(i,"HONEST PART")
y=words(x0+70,214,"WHAT STILL NEEDS *YOU*",f(AN,104),940,112)
items=[("Prices + promises","Never let AI quote what you didn't set."),("Hot leads + complaints","A human answers those."),("Honesty","No fake reviews. No made-up results."),("Consent","Only message people who contacted you or opted in.")]
for k,(a,b) in enumerate(items):
    c=shadow_card(880,140,r=28,fill=CARD if k%2==0 else CARD2); cd=ImageDraw.Draw(c)
    cd.ellipse((75,82,135,142),fill=MINT); cd.text((105-cd.textlength("✓",font=f(IB,34))/2,92),"✓",font=f(IB,34),fill=INK)
    cd.text((165,68),a,font=f(IB,40),fill=WHITE); cd.text((165,122),b,font=f(IM,29),fill=SOFT)
    paste_rot(c,[1.5,-2,2,-1.5][k],x0+W/2,y+110+k*175)
teaser(i,"Get every prompt free  →")
foot(i,"AI moves the information. You run the business.")

# ---------- 8 offer
i=9; x0=9*W
kicker(i,"WANT IT BUILT FOR YOU?")
y=words(x0+70,214,"OR LET *ALLYZENT AI* DO IT",f(AN,100),940,108)
c=shadow_card(900,230,r=30,fill=CARD); cd=ImageDraw.Draw(c)
wrapc(cd,80,75,"An AI that answers calls, texts and chats 24/7, qualifies leads, books appointments and follows up, connected to the software you already use.",f(IM,33),800,46,WHITE)
paste_rot(c,-1.5,x0+W/2,y+130)
c=shadow_card(900,230,r=30,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
cd.text((80,72),"Call our AI agent yourself",font=f(IB,32),fill=MINT)
cd.text((80,118),"+1 (713) 597-8651",font=f(AN,84),fill=WHITE)
paste_rot(c,2,x0+W/2,y+400)
d.text((x0+70,y+560),"Comment BLUEPRINT: the DM has a Book a demo button.",font=f(IB,32),fill=WHITE)
d.rounded_rectangle((x0+70,y+625,x0+1010,y+680),27,fill=(30,40,56)); d.text((x0+96,y+636),"Full disclosure: Allyzent AI is our team.",font=f(IB,30),fill=SOFT)
foot(i,"Not partnered with any tool named in this post.")

# ---------- 9 end
i=8; x0=8*W
kicker(i,"THE WHOLE BLUEPRINT, FREE",y=180)
y=words(x0+70,228,"COMMENT *BLUEPRINT*",f(AN,110),940,118)
d.text((x0+70,y),"We'll DM you the page: every helper, every prompt.",font=f(IM,33),fill=SOFT)
c=shadow_card(900,210,r=30,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
cd.text((80,70),"SEND THIS TO",font=f(IB,26),fill=MINT)
wrapc(cd,80,112,"the plumber, stylist or shop owner who answers DMs at midnight",f(IB,40),800,52,WHITE)
paste_rot(c,-2,x0+W/2,y+230)
c=shadow_card(900,210,r=30,fill=CARD); cd=ImageDraw.Draw(c)
cd.text((80,70),"FOLLOW · PART 2 · THU DEC 3, 5:45 PM CT",font=f(IB,26),fill=MINT)
wrapc(cd,80,112,"The MARKETING half: Scout, Writer, Designer, Scheduler, DM helper",f(IB,36),800,48,WHITE)
paste_rot(c,1.5,x0+W/2,y+530)
teaser(i,"Want it built for you instead?  →")
foot(i,"Prices: official pricing pages, checked Dec 1, 2026.")

for k in range(N):
    pan.crop((k*W,0,(k+1)*W,H)).convert("RGB").save(os.path.join(HERE,f"{k+1:02d}.jpg"),quality=92)
print("ok")
