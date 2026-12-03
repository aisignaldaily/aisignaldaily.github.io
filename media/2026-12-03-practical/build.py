# Latis AI one-off: MARKETING half of the free blueprint (Part 2 of 2), Thu Dec 3 2026, 5:45 PM practical. Built from the Dec 1 template.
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
d.rounded_rectangle((70,700,720,750),25,fill=MINT); d.text((94,708),"FREE MARKETING BLUEPRINT · PART 2 OF 2",font=f(IB,28),fill=INK)
y=780
for ln in ["YOUR LAST 20 CUSTOMER MESSAGES","= YOUR NEXT *10* *POSTS.*"]:
    y=words(70,y,ln,f(AN,69),960,76)-12
d.text((70,y+14),"Scout → Writer → Designer → Scheduler → DM helper",font=f(IB,32),fill=MINT)
d.text((70,y+60),"We tested it. Swipe for the proof  →",font=f(IB,30),fill=SOFT)
stamp("$0","TO START",-12,910,610,size=220,fs=84)
foot(0,"Free plans + copy-paste prompts. Limits checked Dec 3, 2026.")

# ---------- 2 PROOF
i=1; x0=W
kicker(i,"WE TESTED IT · CLAUDE · DEC 3, 2026")
y=words(x0+70,214,"3 MESSAGES IN. *6 POST IDEAS* OUT.",f(AN,70),980,78)
msgs=["Do you make gluten-free birthday cakes? My son has celiac.","How early do I need to order for Christmas?","Love your sourdough but it's stale in 2 days. Help?"]
for k,m in enumerate(msgs):
    c=shadow_card(430,120,r=24,fill=CARD if k%2==0 else CARD2); cd=ImageDraw.Draw(c)
    cd.text((70,62),"DM",font=f(IB,18),fill=MUTED); wrapc(cd,70,86,m,f(IM,23),370,29,WHITE)
    paste_rot(c,[-2,1.5,-1.5][k],x0+275,y+140+k*150)
d.text((x0+502,y+275),"→",font=f(AN,90),fill=MINT)
c=shadow_card(470,560,r=28,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
cd.text((75,70),"POST IDEAS IT WROTE",font=f(IB,22),fill=MINT)
ideas=["Gluten-free cake? Here's what we can do","Christmas orders: book by this date","Celiac-safe? How our kitchen works","How far ahead to order a custom cake","Keep sourdough fresh longer: 3 steps","Freeze bread the right way"]
yy=112
for k,t in enumerate(ideas):
    cd.text((75,yy),f"{k+1}",font=f(AN,30),fill=MINT); yy=wrapc(cd,112,yy+4,t,f(IM,24),360,30,WHITE)+12
paste_rot(c,2,x0+790,y+320)
d.text((x0+70,y+660),"Each one answers a question a real customer would ask.",font=f(IB,30),fill=WHITE)
teaser(i,"The exact prompt we used  →")
foot(i,"Sample messages, made up for this test. Ideas: our own run in Claude.")

# ---------- 3 scout
i=2; x0=2*W
kicker(i,"01 · SCOUT")
y=words(x0+70,214,"YOUR CUSTOMERS ARE THE *IDEA LIST*",f(AN,92),940,100)
c=shadow_card(440,220,r=28,fill=CARD); cd=ImageDraw.Draw(c)
cd.text((80,72),"Your reviews + DMs",font=f(IB,34),fill=WHITE); cd.rounded_rectangle((80,124,190,162),19,fill=MINT); cd.text((98,129),"FREE",font=f(IB,24),fill=INK)
wrapc(cd,80,180,"The words they really use",f(IM,25),380,32,SOFT)
paste_rot(c,-3,x0+290,y+140)
c=shadow_card(440,220,r=28,fill=CARD2); cd=ImageDraw.Draw(c)
cd.text((80,72),"Google Trends",font=f(IB,34),fill=WHITE); cd.rounded_rectangle((80,124,190,162),19,fill=MINT); cd.text((98,129),"FREE",font=f(IB,24),fill=INK)
wrapc(cd,80,180,"What your area searches",f(IM,25),380,32,SOFT)
paste_rot(c,3,x0+790,y+150)
prompt_card("Here are my last 20 customer messages and reviews: [paste]. List the *10 questions and worries* they mention most, and turn each into a post idea with a hook under 10 words.",900,300,-1,x0+W/2,y+480)
teaser(i,"The whole loop on one screen  →")
foot(i,"Works in ChatGPT or Claude (free plans).")

# ---------- 4 menu loop (cheat sheet)
i=3; x0=3*W
d.rounded_rectangle((x0+70,166,x0+290,212),23,fill=MINT); d.text((x0+92,174),"SAVE THIS",font=f(IB,28),fill=INK)
d.text((x0+320,174),"THE MARKETING HALF",font=f(IB,28),fill=MINT)
y=words(x0+70,236,"5 HELPERS. *ONE LOOP.*",f(AN,100),940,108)
menu=[("01","Scout","Customer words → 10 ideas"),("02","Writer","Ideas → 5 posts in your voice"),("03","Designer","One template, same colors"),("04","Scheduler","Load Sunday, it posts all week"),("05","DM helper","Comment a word → get a DM")]
for k,(num,ti,sub) in enumerate(menu):
    c=shadow_card(820,128,r=26,fill=CARD if k%2==0 else CARD2); cd=ImageDraw.Draw(c)
    cd.rounded_rectangle((70,66,150,146),18,fill=MINT); cd.text((110-cd.textlength(num,font=f(AN,48))/2,72),num,font=f(AN,48),fill=INK)
    cd.text((180,62),ti,font=f(IB,40),fill=WHITE); cd.text((180,112),sub,font=f(IM,28),fill=SOFT)
    paste_rot(c,[-2,1.5,-1.5,2,-1][k],x0+W/2-30+(k%2)*60,y+95+k*137)
teaser(i,"Writer: a week of posts in one sitting  →")
foot(i,"DMs that come back go to Part 1: the sales half.")

# ---------- 5 writer
i=4; x0=4*W
kicker(i,"02 · WRITER")
y=words(x0+70,214,"5 POSTS. *ONE SITTING.*",f(AN,100),940,108)
prompt_card("Using my brand file, write 5 Instagram posts for next week from these ideas: [paste]. Each: *a hook under 10 words,* 3 short useful lines, one question, and \"Book: [link]\". No claims that aren't in my brand file.",900,330,-1.5,x0+W/2,y+190)
c=shadow_card(900,250,r=28,fill=(232,240,236)); cd=ImageDraw.Draw(c)
cd.text((80,68),"ONE POST IT WROTE (FROM IDEA 2)",font=f(IB,22),fill=(20,120,95))
wrapc(cd,80,104,"Christmas cakes: order by [your date].",f(IB,34),800,42,INK)
wrapc(cd,80,152,"We bake a limited number each week. Custom designs need extra time. Which flavor is your family's favorite? Book: [link]",f(IM,26),800,34,INK)
paste_rot(c,1.5,x0+W/2,y+500)
teaser(i,"Next: the free hour that runs your week  →")
foot(i,"Brand file = your business, voice, prices, booking link. Template on the blueprint page.")

# ---------- 6 designer + scheduler before/after
i=5; x0=5*W
kicker(i,"03 DESIGNER · 04 SCHEDULER")
y=words(x0+70,214,"ONE HOUR ON *SUNDAY*",f(AN,104),940,112)
c=shadow_card(420,420,r=30,fill=(28,20,24),outline=(120,60,60)); cd=ImageDraw.Draw(c)
cd.text((80,72),"BEFORE",font=f(IB,30),fill=RED)
for k,t in enumerate(["Mon: what do I post?","Tue: skipped","Wed: blurry photo","Thu: skipped","Fri: posted at 11 PM"]):
    cd.text((80,130+k*56),t,font=f(IM,27),fill=WHITE if "skipped" not in t else (200,120,120))
cd.text((80,420),"example",font=f(IM,18),fill=MUTED)
paste_rot(c,-3,x0+290,y+260)
c=shadow_card(420,420,r=30,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
cd.text((80,72),"AFTER",font=f(IB,30),fill=MINT)
days=["M","T","W","T","F","S","S"]
for k,dd in enumerate(days):
    bx=80+k*52; cd.text((bx+12,128),dd,font=f(IB,22),fill=SOFT)
    cd.rounded_rectangle((bx,165,bx+44,215),10,fill=MINT if k<5 else (40,52,68))
cd.text((80,240),"Same template",font=f(IB,28),fill=WHITE); cd.text((80,280),"Same colors",font=f(IB,28),fill=WHITE)
cd.text((80,320),"Posts go out on time",font=f(IB,28),fill=WHITE)
cd.text((80,420),"example",font=f(IM,18),fill=MUTED)
paste_rot(c,3,x0+790,y+260)
d.text((x0+70,y+530),"Canva Free plan: free templates, reuse one",font=f(IB,31),fill=WHITE)
d.text((x0+70,y+578),"Buffer Free: 3 channels, 10 scheduled posts each",font=f(IB,31),fill=WHITE)
d.text((x0+70,y+626),"Real photos of your work beat AI images for trust.",font=f(IM,28),fill=SOFT)
teaser(i,"Helper 5 is working on you right now  →")
foot(i,"Buffer limits: buffer.com/pricing, checked Dec 3, 2026")

# ---------- 7 DM helper
i=6; x0=6*W
kicker(i,"05 · DM HELPER")
y=words(x0+70,214,"COMMENT A WORD. *GET A DM.*",f(AN,84),960,92)
c=shadow_card(900,200,r=28,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
cd.text((80,66),"YOU'RE LOOKING AT ONE",font=f(IB,22),fill=MINT)
wrapc(cd,80,104,"Comment BLUEPRINT on this post and a ManyChat automation DMs you the page. Same trick, for your price list or booking link.",f(IM,30),800,40,WHITE)
paste_rot(c,-1.5,x0+W/2,y+150)
prompt_card("Write a friendly Instagram DM flow: (1) thank them and offer my *[price list / booking link]* with a button, (2) the message with the link, (3) one follow-up a day later if they didn't book. Under 40 words each.",900,300,1.5,x0+W/2,y+440)
d.text((x0+70,y+655),"ManyChat has a free plan. Check its current limits.",font=f(IB,28),fill=SOFT)
teaser(i,"What AI should never do for you  →")
foot(i,"Only DM people who commented or messaged you first.")

# ---------- 8 still needs you
i=7; x0=7*W
kicker(i,"HONEST PART")
y=words(x0+70,214,"WHAT STILL NEEDS *YOU*",f(AN,104),940,112)
items=[("Approve every post","Read it before it goes live."),("Real photos","Your work, not AI pictures of it."),("Honesty","No fake reviews. No made-up results."),("Prices + promises","Never let AI invent an offer.")]
for k,(a,b) in enumerate(items):
    c=shadow_card(880,140,r=28,fill=CARD if k%2==0 else CARD2); cd=ImageDraw.Draw(c)
    cd.ellipse((75,82,135,142),fill=MINT); cd.text((105-cd.textlength("✓",font=f(IB,34))/2,92),"✓",font=f(IB,34),fill=INK)
    cd.text((165,68),a,font=f(IB,40),fill=WHITE); cd.text((165,122),b,font=f(IM,29),fill=SOFT)
    paste_rot(c,[1.5,-2,2,-1.5][k],x0+W/2,y+110+k*175)
teaser(i,"Get every prompt free  →")
foot(i,"AI writes the drafts. You run the business.")

# ---------- 9 CTA
i=8; x0=8*W
kicker(i,"THE WHOLE BLUEPRINT, FREE",y=180)
y=words(x0+70,228,"COMMENT *BLUEPRINT*",f(AN,110),940,118)
d.text((x0+70,y),"We'll DM you the page: every helper, every prompt.",font=f(IM,33),fill=SOFT)
c=shadow_card(900,210,r=30,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
cd.text((80,70),"SEND THIS TO",font=f(IB,26),fill=MINT)
wrapc(cd,80,112,"the friend with a bakery or salon who posts once a month",f(IB,40),800,52,WHITE)
paste_rot(c,-2,x0+W/2,y+230)
c=shadow_card(900,210,r=30,fill=CARD); cd=ImageDraw.Draw(c)
cd.text((80,70),"FOLLOW · TOMORROW (FRI) 9:15 AM CT",font=f(IB,26),fill=MINT)
wrapc(cd,80,112,"Free swaps No. 5: paid password apps vs their free swaps",f(IB,36),800,48,WHITE)
paste_rot(c,1.5,x0+W/2,y+530)
teaser(i,"Too many logins? One option  →")
foot(i,"Missed Part 1 (the sales half)? It's on our page.")

# ---------- 10 offer
i=9; x0=9*W
kicker(i,"WANT IT IN ONE PLACE?")
y=words(x0+70,214,"OR RUN IT ALL IN *LATIS AI*",f(AN,100),940,108)
c=shadow_card(900,420,r=30,fill=CARD); cd=ImageDraw.Draw(c)
yy=75
for t in ["Drafts your posts and emails in your business's voice","Schedules posts: nothing publishes until you approve","Answers calls, and makes outbound calls with your customers' consent","Tracks your Meta ads and catches leads from them"]:
    cd.text((80,yy),"•",font=f(IB,30),fill=MINT); yy=wrapc(cd,112,yy,t,f(IM,30),760,40,WHITE)+14
paste_rot(c,-1.5,x0+W/2,y+235)
c=shadow_card(900,170,r=30,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
cd.text((80,70),"See it yourself",font=f(IB,30),fill=MINT)
cd.text((80,108),"latisai.com",font=f(AN,70),fill=WHITE)
paste_rot(c,2,x0+W/2,y+545)
d.rounded_rectangle((x0+70,y+670,x0+1010,y+725),27,fill=(30,40,56)); d.text((x0+96,y+681),"Full disclosure: Latis AI is our team.",font=f(IB,30),fill=SOFT)
foot(i,"No other tool here paid us or partners with us.")

for k in range(N):
    pan.crop((k*W,0,(k+1)*W,H)).convert("RGB").save(os.path.join(HERE,f"{k+1:02d}.jpg"),quality=92)
print("ok")
