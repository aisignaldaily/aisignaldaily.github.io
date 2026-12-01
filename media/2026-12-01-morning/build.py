# AI shopping scams, worry + fix carousel, Tue Dec 1 2026 morning (dark theme, connected signal line, 7 slides).
# Source: Malwarebytes Labs, Nov 17, 2026 (survey Mar 2026, 1,500 adults, US/UK/DE/AT/CH).
# Run from repo root: python3 media/2026-12-01-morning/build.py <hero.png>  -> media/2026-12-01-morning/01.jpg..07.jpg
import math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); FD=os.path.join(HERE,"../../tools/fonts/")
def f(n,s): return ImageFont.truetype(FD+n,s)
IB,IM,AN="Inter-Bold.otf","Inter-Medium.otf","Anton-Regular.ttf"
W,H=1080,1350; N=7; PW=W*N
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
        pan.alpha_composite(sh,(0,0)); d=ImageDraw.Draw(pan)
    pan.alpha_composite(logo,(x0+64,66)); d=ImageDraw.Draw(pan)
    d.text((x0+132,64),"AI Signal Daily",font=f(IB,28),fill=WHITE); d.text((x0+132,98),"@aisignaldaily.news",font=f(IM,20),fill=MUTED)
    t=f"{i+1}/{N}"; d.rounded_rectangle((x0+W-156,68,x0+W-64,114),23,fill=CARD2); d.text((x0+W-110-d.textlength(t,font=f(IB,26))/2,76),t,font=f(IB,26),fill=WHITE)
def teaser(i,text):
    x0=i*W; ft=f(IB,30); tw=d.textlength(text,font=ft)
    d.rounded_rectangle((x0+70,1118,x0+70+tw+56,1170),26,fill=CARD2,outline=MINT,width=2); d.text((x0+98,1127),text,font=ft,fill=MINT)
def foot(i,text):
    d.text((i*W+70,1278),text,font=f(IM,22),fill=MUTED)

# ---------- 1 cover
x0=0
pan_ai=f(IB,20); d.rounded_rectangle((W-200,128,W-64,160),16,fill=(0,0,0)); d.text((W-186,133),"Made with AI",font=pan_ai,fill=SOFT)
d.rounded_rectangle((70,618,560,668),25,fill=MINT); d.text((94,626),"HOLIDAY SCAM WATCH · 2026",font=f(IB,28),fill=INK)
F1=f(AN,92)
y=688
for ln in [["AI SHOPPING SCAMS:"],["*42%* OF GEN Z SAY"],["THEY'VE HAD ONE."],["BOOMERS: *9%.*"]]:
    y=words(70,y,ln[0],F1,960,98)
d.text((70,y+20),"Do these 4 checks before you buy  →",font=f(IB,42),fill=MINT)
stamp("42%","GEN Z",-12,885,540,size=240,fs=76)
foot(0,"Malwarebytes survey (1,500 adults, US/UK/DE/AT/CH, Mar 2026), published Nov 17, 2026")

# ---------- 2 chart (second cover)
x0=W
d.text((x0+70,170),"MALWAREBYTES SURVEY · 2026",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"NOT JUST GEN Z: *28%* OF ALL SHOPPERS",f(AN,92),940,100)
c=shadow_card(900,520,r=34,fill=CARD); cd=ImageDraw.Draw(c)
rows=[("Gen Z",42),("Millennials",30),("Gen X",22),("Boomers+",9)]
for k,(lab,v) in enumerate(rows):
    yy=45+50+k*112
    cd.text((85,yy+8),lab,font=f(IB,36),fill=WHITE)
    bx=330; bw=int(330*v/42); cd.rounded_rectangle((bx,yy,bx+bw,yy+62),14,fill=MINT if k==0 else (60,78,98))
    t=f"{v}%"; cd.text((bx+bw+18,yy+6),t,font=f(AN,48),fill=MINT if k==0 else WHITE)
cd.text((85,45+50+4*112+6),"Say they've experienced an AI-related shopping scam in the past year",font=f(IM,24),fill=MUTED)
paste_rot(c,-2.5,x0+W/2,y+330)
d=ImageDraw.Draw(pan)
stamp("4.7X","GEN Z RATE",8,x0+968,y+100,size=170,fs=56)
teaser(1,"It starts with a store that looks real  →")
foot(1,"Source: Malwarebytes Labs, Nov 17, 2026 (survey: Mar 2026, 5 countries)")

# ---------- 3 how the fake works
x0=2*W
d.text((x0+70,170),"HOW THE FAKES WORK NOW",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"THE WHOLE STORE IS *FAKE*",f(AN,96),960,104)
cards=[("01","A store built with AI","Looks real. Ads in your feed.",-3),("02","AI photos + AI reviews","Products + 5-star reviews that never existed.",2.5),("03","Big names, copied","Most faked: Amazon, Walmart, Temu, Costco, Steam.",-2)]
for k,(num,ti,sub,ang) in enumerate(cards):
    c=shadow_card(860,190,r=28,fill=CARD if k!=1 else CARD2); cd=ImageDraw.Draw(c)
    cd.rounded_rectangle((75,75,165,165),20,fill=MINT); cd.text((120-cd.textlength(num,font=f(AN,54))/2,82),num,font=f(AN,54),fill=INK)
    cd.text((195,72),ti,font=f(IB,44),fill=WHITE)
    yy=132; ft=f(IM,30); line=""
    for wd in sub.split():
        if cd.textlength(line+" "+wd,font=ft)>650 and line: cd.text((195,yy),line,font=ft,fill=SOFT); yy+=40; line=wd
        else: line=(line+" "+wd).strip()
    cd.text((195,yy),line,font=ft,fill=SOFT)
    paste_rot(c,ang,x0+W/2+(k%2)*20-10,y+165+k*220)
d=ImageDraw.Draw(pan)
teaser(2,"Then this text lands on your phone  →")
foot(2,"Source: Malwarebytes Labs, Nov 17, 2026 (retailer data Nov 2025-Oct 2026)")

# ---------- 4 the delivery-fee text
x0=3*W
d.text((x0+70,170),"AFTER CYBER MONDAY",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"THE TEXT TO *IGNORE* THIS WEEK",f(AN,96),940,104)
ph=shadow_card(640,490,r=48,fill=(20,26,36),outline=(60,72,90)); pd=ImageDraw.Draw(ph)
pd.text((85,80),"Messages",font=f(IB,28),fill=MUTED); pd.text((560,80),"EXAMPLE",font=f(IB,22),fill=MINT)
pd.rounded_rectangle((85,140,610,450),34,fill=(44,52,66))
msg=["Your package could not be","delivered. Pay a $1.99","redelivery fee within","48 hours or it will be","returned: [link]"]
for k,m in enumerate(msg): pd.text((115,162+k*54),m,font=f(IM,33),fill=WHITE)
paste_rot(ph,-4,x0+420,y+290)
d=ImageDraw.Draw(pan)
flags=[("Tiny fee",y+150),("48-hour clock",y+290),("Link in a text",y+430)]
for t,yy in flags:
    ft=f(IB,32); tw=d.textlength(t,font=ft)
    c=shadow_card(int(tw)+60,70,r=35,fill=RED,alpha=120); cd=ImageDraw.Draw(c); cd.text((75,57),t,font=ft,fill=WHITE)
    paste_rot(c,5,x0+860,yy)
d=ImageDraw.Draw(pan)
d.text((x0+70,y+605),"Don't tap. Open the carrier's app or type its site yourself.",font=f(IB,30),fill=WHITE)
teaser(3,"Save the next slide: the 30-second check  →")
foot(3,"Scam pattern: Malwarebytes Labs, Nov 17, 2026. Message is our example.")

# ---------- 5 SAVE: 30-second check
x0=4*W
d.rounded_rectangle((x0+70,166,x0+290,212),23,fill=MINT); d.text((x0+92,174),"SAVE THIS",font=f(IB,28),fill=INK)
y=words(x0+70,236,"THE *30-SECOND* CHECK",f(AN,104),940,112)
chk=[("Type the store's address yourself","Never tap the ad or the link in a text."),("Google Lens the product photo","Same photo on lots of random shops? Red flag."),("Search: store name + \"scam\"","Read reviews that are NOT on the store's own site."),("Pay by credit card","Never Zelle, wire or gift cards for a purchase.")]
c=shadow_card(940,700,r=34,fill=CARD); cd=ImageDraw.Draw(c)
for k,(a,b) in enumerate(chk):
    yy=45+40+k*165
    cd.ellipse((80,yy,150,yy+70),fill=MINT); t=f"{k+1:02d}"; cd.text((115-cd.textlength(t,font=f(AN,40))/2,yy+8),t,font=f(AN,40),fill=INK)
    cd.text((180,yy-2),a,font=f(IB,40),fill=WHITE); cd.text((180,yy+52),b,font=f(IM,29),fill=SOFT)
    if k<3: cd.line((180,yy+118,940,yy+118),fill=(40,52,68),width=2)
paste_rot(c,-1.5,x0+W/2,y+380)
d=ImageDraw.Draw(pan)
teaser(4,"Already paid a fake store?  →")
foot(4,"Sources: Malwarebytes Labs (Nov 17, 2026); Chase via Money.com (Nov 4); FTC")

# ---------- 6 already paid
x0=5*W
d.text((x0+70,170),"ALREADY PAID?",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"DO THESE 3 THINGS *TODAY*",f(AN,100),940,108)
st=[("Call your card company","Use the number on the back of your card. Dispute the charge."),("Change that password","If you logged in on the fake site."),("Report it (US)","ReportFraud.ftc.gov takes a few minutes.")]
for k,(a,b) in enumerate(st):
    c=shadow_card(880,165,r=28,fill=CARD if k%2==0 else CARD2); cd=ImageDraw.Draw(c)
    cd.text((80,68),f"{k+1}",font=f(AN,86),fill=MINT)
    cd.text((160,72),a,font=f(IB,42),fill=WHITE)
    ft=f(IM,29); yy=128; line=""
    for wd in b.split():
        if cd.textlength(line+" "+wd,font=ft)>700 and line: cd.text((160,yy),line,font=ft,fill=SOFT); yy+=38; line=wd
        else: line=(line+" "+wd).strip()
    cd.text((160,yy),line,font=ft,fill=SOFT)
    paste_rot(c,[2,-2.5,1.5][k],x0+W/2,y+120+k*210)
d=ImageDraw.Draw(pan)
stamp("FAST","= BETTER",-10,x0+870,y-70,size=180,fs=58)
teaser(5,"Who needs this most?  →")
foot(5,"Card disputes: your card issuer. Reporting: U.S. FTC.")

# ---------- 7 end
x0=6*W
d.text((x0+70,190),"SEND THIS TO",font=f(IB,32),fill=MINT)
y=words(x0+70,240,"THE *GEN Z* SHOPPER WHO BUYS FROM SOCIAL ADS",f(AN,100),940,108)
y=words(x0+70,y+22,"...or the parent who forwards you every \"deal\" link.",f(IM,36),940,48,col=SOFT)
c=shadow_card(900,300,r=34,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
cd.text((85,78),"Follow + comment AI",font=f(IB,46),fill=MINT)
cd.text((85,140),"We'll DM you today's links (Google Lens,",font=f(IM,34),fill=WHITE)
cd.text((85,186),"FTC report) + our free AI toolkit.",font=f(IM,34),fill=WHITE)
cd.text((85,252),"One keyword. Real links. No spam.",font=f(IM,26),fill=MUTED)
paste_rot(c,-2,x0+W/2,y+210)
d=ImageDraw.Draw(pan)
c=shadow_card(900,150,r=30,fill=CARD); cd=ImageDraw.Draw(c)
cd.text((85,66),"TOMORROW 9:15 AM CT",font=f(IB,24),fill=MINT); cd.text((400,62),"Free swaps No. 4",font=f(IB,30),fill=WHITE)
cd.text((85,112),"MON DEC 7, 12:30 PM CT",font=f(IB,24),fill=MINT); cd.text((400,108),"We asked AI No. 2: spot an AI photo",font=f(IB,30),fill=WHITE)
paste_rot(c,1.5,x0+W/2,y+470)
d=ImageDraw.Draw(pan)
foot(6,"Source: Malwarebytes Labs, Nov 17, 2026. Not sponsored.")

for i in range(N):
    pan.crop((i*W,0,(i+1)*W,H)).convert("RGB").save(os.path.join(HERE,f"{i+1:02d}.jpg"),quality=92)
print("ok")
