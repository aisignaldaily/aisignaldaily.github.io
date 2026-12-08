# ChatGPT Tax Checkup carousel, Tue Dec 8 2026 morning (dark, connected line, 6 slides).
# Sources: OpenAI ChatGPT release notes, Dec 3, 2026 (read via releasebot.io mirror + Momentic tracker); IRS IR-2026-140, Nov 16, 2026.
# Run from repo root: python3 media/2026-12-08-morning/build.py <hero.png>
import math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); FD=os.path.join(HERE,"../../tools/fonts/")
def f(n,s): return ImageFont.truetype(FD+n,s)
IB,IM,AN="Inter-Bold.otf","Inter-Medium.otf","Anton-Regular.ttf"
W,H=1080,1350; N=6; PW=W*N
BG=(6,9,15); INK=(6,9,15); WHITE=(245,247,250); MUTED=(139,152,165); SOFT=(214,222,230); MINT=(61,245,200); RED=(255,92,92); CARD=(16,23,34); CARD2=(24,33,48)
pan=Image.new("RGBA",(PW,H),BG+(255,))
d=ImageDraw.Draw(pan)
for x in range(0,PW,40):
    for y in range(0,H,40): d.ellipse((x,y,x+2,y+2),fill=(20,28,40))
# hero on slide 1
hero=Image.open(sys.argv[1]).convert("RGBA")
hw=W; hh=int(hero.height*W/hero.width); hero=hero.resize((hw,hh),Image.LANCZOS)
hero=hero.crop((0,0,W,min(hh,860)))
mask=Image.new("L",hero.size,255); md=ImageDraw.Draw(mask)
for i in range(260):
    y=hero.height-260+i; md.line((0,y,W,y),fill=int(255*(1-i/260)))
pan.paste(hero,(0,0),mask)
d=ImageDraw.Draw(pan)

def shadow_card(w,h,r=30,fill=CARD,blur=20,off=16,alpha=150,outline=None):
    c=Image.new("RGBA",(w+90,h+90),(0,0,0,0)); sd=ImageDraw.Draw(c)
    sd.rounded_rectangle((45,45+off,45+w,45+h+off),r,fill=(0,0,0,alpha)); c=c.filter(ImageFilter.GaussianBlur(blur))
    ImageDraw.Draw(c).rounded_rectangle((45,45,45+w,45+h),r,fill=fill,outline=outline,width=3 if outline else 0); return c
def paste_rot(im,ang,cx,cy):
    r=im.rotate(ang,expand=True,resample=Image.BICUBIC); pan.alpha_composite(r,(int(cx-r.width/2),int(cy-r.height/2)))
def words(x,y,text,font,maxw,lh,col=WHITE,acc=MINT):
    """draw text with *mint* spans, wrapped, left aligned; returns y after"""
    toks=text.split(); line=[]; lines=[]
    for t in toks:
        trial=" ".join(line+[t]).replace("*","")
        if d.textlength(trial,font=font)<=maxw or not line: line.append(t)
        else: lines.append(line); line=[t]
    lines.append(line); on=False
    for ln in lines:
        xx=x
        for t in ln:
            st=t.startswith("*"); core=t.strip("*")
            if st: on=True
            d.text((xx,y),core,font=font,fill=acc if on else col)
            if t.endswith("*"): on=False
            xx+=d.textlength(core+" ",font=font)
        y+=lh
    return y
def stamp(txt,sub,ang,cx,cy,size=250,fill=MINT,ink=INK,fs=96):
    st=Image.new("RGBA",(size,size),(0,0,0,0)); sd=ImageDraw.Draw(st); sd.ellipse((6,6,size-6,size-6),fill=fill); sd.ellipse((18,18,size-18,size-18),outline=ink,width=5)
    ft=f(AN,fs); bb=sd.textbbox((0,0),txt,font=ft); tw=bb[2]-bb[0]
    ty=size*0.24 if sub else size/2-(bb[3]+bb[1])/2
    sd.text((size/2-tw/2-bb[0],ty),txt,font=ft,fill=ink)
    if sub:
        fs2=f(IB,int(size*0.1)); sd.text((size/2-sd.textlength(sub,font=fs2)/2,size*0.66),sub,font=fs2,fill=ink)
    paste_rot(st,ang,cx,cy)

# signal line + nodes
def line_y(x): return 1214+22*math.sin(x/160.0)
pts=[(x,line_y(x)) for x in range(0,PW,4)]
glow=Image.new("RGBA",(PW,H),(0,0,0,0)); gd=ImageDraw.Draw(glow); gd.line(pts,fill=MINT+(120,),width=24); glow=glow.filter(ImageFilter.GaussianBlur(14)); pan.alpha_composite(glow)
d=ImageDraw.Draw(pan); d.line(pts,fill=MINT,width=6)
for i in range(N):
    cx=i*W+W-120; cy=line_y(cx)
    d.ellipse((cx-28,cy-28,cx+28,cy+28),fill=MINT); t=f"{i+1:02d}"; ft=f(IB,22); d.text((cx-d.textlength(t,font=ft)/2,cy-13),t,font=ft,fill=INK)
logo=Image.open(os.path.join(HERE,"../../tools/logo.png")).convert("RGBA"); logo=logo.resize((54,int(54*logo.height/logo.width)),Image.LANCZOS)
for i in range(N):
    x0=i*W
    if i==0:
        sh=Image.new("RGBA",(W,170),(6,9,15,0)); sdd=ImageDraw.Draw(sh)
        for k in range(170): sdd.line((0,k,W,k),fill=(6,9,15,int(170*(1-k/170))))
        pan.alpha_composite(sh,(0,0)); pan.alpha_composite(sh,(0,0)); d=ImageDraw.Draw(pan)
    if i==0:
        hb=Image.new("RGBA",(420,90),(0,0,0,0)); ImageDraw.Draw(hb).rounded_rectangle((0,0,419,89),24,fill=(6,9,15,215)); pan.alpha_composite(hb,(48,52))
    pan.alpha_composite(logo,(x0+64,66)); d=ImageDraw.Draw(pan)
    d.text((x0+132,64),"AI Signal Daily",font=f(IB,28),fill=WHITE); d.text((x0+132,98),"@aisignaldaily.news",font=f(IM,20),fill=MUTED)
    t=f"{i+1}/{N}"; d.rounded_rectangle((x0+W-156,68,x0+W-64,114),23,fill=CARD2); d.text((x0+W-110-d.textlength(t,font=f(IB,26))/2,76),t,font=f(IB,26),fill=WHITE)
def teaser(i,text):
    x0=i*W; ft=f(IB,30); tw=d.textlength(text,font=ft)
    d.rounded_rectangle((x0+70,1118,x0+70+tw+56,1170),26,fill=CARD2,outline=MINT,width=2); d.text((x0+98,1127),text,font=ft,fill=MINT)
def foot(i,text):
    d.text((i*W+70,1278),text,font=f(IM,22),fill=MUTED)

def tag(txt,sub,w,h,fill,ink,ang,cx,cy,fs=120,subfs=30):
    """price tag card with hole"""
    c=shadow_card(w,h,r=34,fill=fill,alpha=170); cd=ImageDraw.Draw(c)
    cd.ellipse((45+38,45+h/2-22,45+82,45+h/2+22),fill=BG)
    ft=f(AN,fs); bb=cd.textbbox((0,0),txt,font=ft); th=bb[3]-bb[1]
    total=th+(subfs+18 if sub else 0); ty=45+h/2-total/2
    cd.text((45+120,ty-bb[1]),txt,font=ft,fill=ink)
    if sub: cd.text((45+124,ty+th+18),sub,font=f(IB,subfs),fill=ink)
    paste_rot(c,ang,cx,cy)
def wrap(cd,x,y,text,ft,maxw,lh,col):
    line=""
    for wd in text.split():
        if cd.textlength(line+" "+wd,font=ft)>maxw and line: cd.text((x,y),line,font=ft,fill=col); y+=lh; line=wd
        else: line=(line+" "+wd).strip()
    cd.text((x,y),line,font=ft,fill=col); return y+lh


def check(cd,x,y,ok):
    if ok:
        cd.ellipse((x,y,x+56,y+56),fill=MINT); cd.line([(x+14,y+29),(x+25,y+41),(x+43,y+16)],fill=INK,width=7)
    else:
        cd.ellipse((x,y,x+56,y+56),fill=RED); cd.line((x+17,y+17,x+39,y+39),fill=WHITE,width=7); cd.line((x+39,y+17,x+17,y+39),fill=WHITE,width=7)

# ---------- 1 cover
d.rounded_rectangle((W-200,128,W-64,160),16,fill=(0,0,0)); d.text((W-186,133),"Made with AI",font=f(IB,20),fill=SOFT)
d.rounded_rectangle((64,158,470,206),24,fill=MINT); d.text((86,165),"FREE AI, CHECKED · No. 1",font=f(IB,28),fill=INK)
d.rounded_rectangle((64,218,376,256),19,fill=(6,9,15)); d.text((84,223),"New in ChatGPT · Dec 3",font=f(IB,24),fill=WHITE)
d.rounded_rectangle((W-224,176,W-64,216),20,fill=MINT); d.text((W-206,183),"SAVE THIS",font=f(IB,24),fill=INK)
y=720
for ln in ["FREE CHATGPT NOW","ESTIMATES YOUR","*TAX REFUND* (OR BILL)."]:
    y=words(70,y,ln,f(AN,104),960,118)
d.text((70,y+16),"You can start without uploading a thing  →",font=f(IB,36),fill=MINT)
stamp("FREE","U.S. ONLY",10,900,560,size=240,fs=78)
foot(0,"Source: OpenAI, ChatGPT release notes, Dec 3, 2026")

# ---------- 2 what it is (second cover)
x0=W
d.text((x0+70,170),"ROLLING OUT IN CHATGPT SINCE DEC 3, 2026",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"MEET CHATGPT'S NEW *TAX CHECKUP.*",f(AN,100),940,110)
c=shadow_card(900,250,r=34,fill=CARD2,outline=MINT,alpha=170); cd=ImageDraw.Draw(c)
cd.text((85,58),"OPENAI'S DEC 3 RELEASE NOTES, IN SHORT",font=f(IB,26),fill=MINT)
y2=wrap(cd,85,110,"Tax Checkup helps you gather and organize your info for tax season.",f(IB,40),760,52,WHITE)
wrap(cd,85,y2+4,"It estimates what you may owe or get back.",f(IM,34),760,44,SOFT)
paste_rot(c,-2,x0+W/2,y+190)
d=ImageDraw.Draw(pan)
d.text((x0+80,y+375),"WHO GETS IT",font=f(IB,28),fill=MINT)
px=x0+80; py=y+420
for t in ["Free","Go","Plus","Pro"]:
    ft=f(AN,64); tw=d.textlength(t,font=ft)
    d.rounded_rectangle((px,py,px+tw+60,py+96),30,fill=MINT if t=="Free" else CARD2,outline=MINT,width=3); d.text((px+30,py+8),t,font=ft,fill=INK if t=="Free" else WHITE); px+=tw+84
d.text((x0+80,py+120),"All 4 plans, U.S. users. Still rolling out.",font=f(IB,34),fill=WHITE)
teaser(1,"What it will NOT do  →")
foot(1,"Source: OpenAI, ChatGPT release notes, Dec 3, 2026")

# ---------- 3 does / doesn't
x0=2*W
d.text((x0+70,170),"CHATGPT TAX CHECKUP: THE HONEST PART",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"IT ESTIMATES.",f(AN,100),940,110); y=words(x0+70,y,"IT *DOESN'T FILE.*",f(AN,100),940,110)
c=shadow_card(900,290,r=30,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
cd.text((85,62),"IT DOES",font=f(IB,28),fill=MINT)
for k,t in enumerate(["Estimate what you may owe or get back","Gather + organize your tax info","Start with no documents, no bank link"]):
    check(cd,85,104+k*66,True); cd.text((165,112+k*66),t,font=f(IB,34),fill=WHITE)
paste_rot(c,-2,x0+W/2,y+210)
c=shadow_card(900,290,r=30,fill=CARD); cd=ImageDraw.Draw(c)
cd.text((85,62),"IT DOES NOT",font=f(IB,28),fill=RED)
for k,t in enumerate(["File your tax return","Make payments","Replace a tax pro's advice"]):
    check(cd,85,104+k*66,False); cd.text((165,112+k*66),t,font=f(IB,34),fill=WHITE)
paste_rot(c,2,x0+W/2,y+520)
d=ImageDraw.Draw(pan)
teaser(2,"How to start it in 3 steps  →")
foot(2,"Source: OpenAI, ChatGPT release notes, Dec 3, 2026")

# ---------- 4 steps strip
x0=3*W
d.text((x0+70,170),"HOW TO START",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"3 STEPS. *NO UPLOAD* NEEDED.",f(AN,100),940,110)
steps=[("01","Open ChatGPT","The free plan works (U.S.)"),("02","Type: \"Run a tax checkup\"","Answer its questions"),("03","Check its numbers","against your own records")]
for k,(n,a,b) in enumerate(steps):
    c=shadow_card(900,190,r=30,fill=CARD2 if k!=1 else CARD,outline=MINT if k==1 else None); cd=ImageDraw.Draw(c)
    cd.text((80,58),n,font=f(AN,110),fill=MINT); cd.text((250,78),a,font=f(IB,42),fill=WHITE); cd.text((250,136),b,font=f(IM,32),fill=SOFT)
    paste_rot(c,(-1.5,1.5,-1)[k],x0+W/2,y+160+k*200)
d=ImageDraw.Draw(pan)
d.text((x0+80,y+700),"Not showing yet? It is still rolling out.",font=f(IM,30),fill=MUTED)
teaser(3,"Save the next slide: what to have ready  →")
foot(3,"Source: OpenAI, ChatGPT release notes, Dec 3, 2026")

# ---------- 5 SAVE card (real IRS page as proof)
x0=4*W
d.rounded_rectangle((x0+70,166,x0+290,212),23,fill=MINT); d.text((x0+92,174),"SAVE THIS",font=f(IB,28),fill=INK)
y=words(x0+70,236,"WHAT THE IRS SAYS TO *GATHER.*",f(AN,92),940,102)
shot=Image.open(os.path.join(HERE,"irs_proof.jpg")).convert("RGBA"); sw=880; shot=shot.resize((sw,int(shot.height*sw/shot.width)),Image.LANCZOS)
c=shadow_card(sw+24,shot.height+24,r=18,fill=(255,255,255),alpha=170); c.alpha_composite(shot,(57,57))
cy=y+180; paste_rot(c,-2.5,x0+W/2,cy)
d=ImageDraw.Draw(pan)
# hand-drawn style circle around the date line + callout label
d.ellipse((x0+96,cy-8,x0+306,cy+38),outline=MINT,width=5)
d.rounded_rectangle((x0+344,cy-6,x0+770,cy+34),20,fill=MINT); d.text((x0+362,cy),"← Real IRS page · Nov 16, 2026",font=f(IB,24),fill=INK)
c=shadow_card(920,300,r=34,fill=CARD); cd=ImageDraw.Draw(c)
for k,(a1,b1) in enumerate([("W-2s","from all your jobs, incl. part-time"),("1099s","from banks, marketplaces, payment apps"),("Records","of any digital asset transactions")]):
    yy=64+k*86; check(cd,85,yy+4,True); cd.text((165,yy-6),a1,font=f(AN,54),fill=MINT); cd.text((165+cd.textlength(a1+"  ",font=f(AN,54)),yy+14),b1,font=f(IM,28),fill=SOFT)
paste_rot(c,1.2,x0+W/2,y+530)
d=ImageDraw.Draw(pan)
teaser(4,"One thing to never type in  →")
foot(4,"Source: IRS, IR-2026-140, Nov 16, 2026 (screenshot of irs.gov)")

# ---------- 6 end
x0=5*W
d.text((x0+70,170),"SO, FOR YOU",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"TAX CHECKUP:",f(AN,88),940,98); y=words(x0+70,y,"AN *ESTIMATE,* NOT ADVICE.",f(AN,88),940,98)
c=shadow_card(900,190,r=30,fill=CARD2,outline=RED); cd=ImageDraw.Draw(c)
cd.text((85,60),"NEVER TYPE INTO A CHAT",font=f(IB,28),fill=RED)
cd.text((85,100),"Your full SSN or your bank login.",font=f(IB,40),fill=WHITE)
cd.text((85,154),"IRS: share sensitive info only on official, secure sites.",font=f(IM,27),fill=SOFT)
paste_rot(c,-1.5,x0+W/2,y+130)
c=shadow_card(900,200,r=34,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
cd.text((85,62),"Send this to the friend who asks you",font=f(IM,32),fill=WHITE)
cd.text((85,104),"\"what will my refund be?\" every year.",font=f(IB,38),fill=MINT)
cd.text((85,164),"Follow + comment AI: today's tools + free toolkit.",font=f(IM,30),fill=SOFT)
paste_rot(c,1.5,x0+W/2,y+355)
c=shadow_card(900,165,r=30,fill=CARD,outline=MINT); cd=ImageDraw.Draw(c)
cd.text((85,66),"NEXT TUE, DEC 15, 9:15 AM CT",font=f(IB,24),fill=MINT); cd.text((85,100),"Free AI, checked No. 2: a free AI money helper",font=f(IB,32),fill=WHITE)
cd.text((85,146),"Tomorrow 9:15 AM: Free swaps No. 8 (PDF apps)",font=f(IM,24),fill=SOFT)
paste_rot(c,-1,x0+W/2,y+580)
d=ImageDraw.Draw(pan)
rb=hero.crop((600,20,1000,330)).convert("RGBA").resize((170,132),Image.LANCZOS)
mk=Image.new("L",rb.size,0); ImageDraw.Draw(mk).ellipse((19,0,151,132),fill=255); rb.putalpha(mk)
pan.alpha_composite(rb,(x0+860,y+14)); d=ImageDraw.Draw(pan)
foot(5,"Sources: OpenAI (Dec 3, 2026); IRS (Nov 16, 2026). Not sponsored. Not tax advice.")

for i in range(N):
    pan.crop((i*W,0,(i+1)*W,H)).convert("RGB").save(os.path.join(HERE,f"{i+1:02d}.jpg"),quality=92)
print("ok")
