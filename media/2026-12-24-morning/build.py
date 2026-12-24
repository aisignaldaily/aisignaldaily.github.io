# Free swaps No. 9 (new Windows laptop: antivirus, PC cleaner, driver updater), Thu Dec 24 2026 morning.
# Based on media/2026-12-09-morning/build.py (paper theme, connected line, 7 slides). All code-made, 0 credits.
# Run locally: python3 media/2026-12-24-morning/build.py  -> media/2026-12-24-morning/s1..s7.jpg
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(HERE,"../../tools/fonts/")
def f(n,s): return ImageFont.truetype(F+n,s)
IB,IM,AN="Inter-Bold.otf","Inter-Medium.otf","Anton-Regular.ttf"
W,H=1080,1350; N=7; PW=W*N
BG=(245,243,238); INK=(16,19,24); MUTED=(110,114,122); MINT=(61,245,200); DMINT=(0,140,108); RED=(214,64,64); CARD=(255,255,255)
OUT=HERE
pan=Image.new("RGBA",(PW,H),BG+(255,)); d=ImageDraw.Draw(pan)
for x in range(0,PW,36):
    for y in range(0,H,36): d.ellipse((x,y,x+2,y+2),fill=(225,222,214))
def shadow_card(w,h,r=34,fill=CARD,blur=18,off=14,alpha=70):
    c=Image.new("RGBA",(w+80,h+80),(0,0,0,0)); sd=ImageDraw.Draw(c)
    sd.rounded_rectangle((40,40+off,40+w,40+h+off),r,fill=(0,0,0,alpha)); c=c.filter(ImageFilter.GaussianBlur(blur))
    ImageDraw.Draw(c).rounded_rectangle((40,40,40+w,40+h),r,fill=fill); return c
def paste_rot(im,ang,cx,cy):
    r=im.rotate(ang,expand=True,resample=Image.BICUBIC); pan.alpha_composite(r,(int(cx-r.width/2),int(cy-r.height/2)))
def hl(x,y,word,font,pad=8):
    w=d.textlength(word,font=font); bb=d.textbbox((x,y),word,font=font)
    d.rectangle((x-pad,bb[1]-6,x+w+pad,bb[3]+8),fill=MINT); d.text((x,y),word,font=font,fill=INK); return w
def stamp(t1,t2,size,fill,ring,col,fs1,fs2,y1,y2):
    st=Image.new("RGBA",(size,size),(0,0,0,0)); sd=ImageDraw.Draw(st); sd.ellipse((8,8,size-8,size-8),fill=fill); sd.ellipse((22,22,size-22,size-22),outline=ring,width=5)
    for txt,yy,fs in ((t1,y1,fs1),(t2,y2,fs2)):
        ft=f(AN,fs); sd.text((size/2-sd.textlength(txt,font=ft)/2,yy),txt,font=ft,fill=col)
    return st
def price_tag(name,price,fill=RED,namecol=(255,230,230),pcol=CARD,w=360):
    tag=shadow_card(w,112,r=24,fill=fill); td=ImageDraw.Draw(tag)
    td.text((60,52),name,font=f(IB,22 if len(name)<20 else 18),fill=namecol); td.text((62,80),price,font=f(IB,36),fill=pcol); return tag
def wraptext(text,font,maxw):
    lines=[];cur=""
    for wd in text.split():
        t=(cur+" "+wd).strip()
        if d.textlength(t,font=font)>maxw and cur: lines.append(cur); cur=wd
        else: cur=t
    lines.append(cur); return lines
def line_y(x): return 1215+28*math.sin(x/170.0)
pts=[(x,line_y(x)) for x in range(0,PW,4)]
glow=Image.new("RGBA",(PW,H),(0,0,0,0)); gd=ImageDraw.Draw(glow); gd.line(pts,fill=MINT+(140,),width=26); glow=glow.filter(ImageFilter.GaussianBlur(14)); pan.alpha_composite(glow)
d=ImageDraw.Draw(pan); d.line(pts,fill=DMINT,width=7)
for i in range(N):
    cx=i*W+W//2; cy=line_y(cx)
    d.ellipse((cx-30,cy-30,cx+30,cy+30),fill=INK); t=f"{i+1:02d}"; ft=f(IB,24); d.text((cx-d.textlength(t,font=ft)/2,cy-15),t,font=ft,fill=MINT)
for i in range(N):
    x0=i*W
    d.rounded_rectangle((x0+70,70,x0+120,120),12,fill=INK); d.text((x0+80,78),"((·))",font=f(IB,14),fill=MINT)
    d.text((x0+135,72),"AI Signal Daily",font=f(IB,28),fill=INK); d.text((x0+135,104),"@aisignaldaily.news",font=f(IM,20),fill=MUTED)
    t=f"{i+1}/{N}"; d.rounded_rectangle((x0+W-150,72,x0+W-70,118),23,fill=(230,227,219)); d.text((x0+W-136,80),t,font=f(IB,26),fill=INK)

def robot(scale=1.0):
    s=scale; w,h=int(360*s),int(440*s)
    c=Image.new("RGBA",(w,h),(0,0,0,0)); dd=ImageDraw.Draw(c)
    S=lambda *v: tuple(int(a*s) for a in v)
    dd.line(S(180,20,180,62),fill=INK,width=int(8*s)); dd.ellipse(S(164,4,196,36),fill=MINT,outline=INK,width=int(5*s))
    dd.rounded_rectangle(S(70,60,290,210),int(46*s),fill="white",outline=INK,width=int(7*s))
    dd.rounded_rectangle(S(98,92,262,180),int(30*s),fill=INK)
    dd.ellipse(S(130,116,162,148),fill=MINT); dd.ellipse(S(198,116,230,148),fill=MINT)
    dd.arc(S(150,136,210,170),20,160,fill=MINT,width=int(6*s))
    dd.rounded_rectangle(S(95,222,265,380),int(34*s),fill="white",outline=INK,width=int(7*s))
    dd.rounded_rectangle(S(140,262,220,300),int(12*s),fill=MINT,outline=INK,width=int(4*s))
    dd.line(S(95,270,40,330),fill=INK,width=int(14*s)); dd.line(S(265,270,318,318),fill=INK,width=int(14*s))
    dd.rounded_rectangle(S(118,380,158,430),int(10*s),fill=INK); dd.rounded_rectangle(S(202,380,242,430),int(10*s),fill=INK)
    return c

def laptop_gift(w=600):
    """Generic code-drawn laptop with a gift bow (no brand, no real UI)."""
    h=int(w*0.78); c=Image.new("RGBA",(w+80,h+80),(0,0,0,0)); cd=ImageDraw.Draw(c)
    sx0,sy0,sx1,sy1=90,40,w-10,int(h*0.72)
    cd.rounded_rectangle((sx0,sy0,sx1,sy1),26,fill=INK)
    cd.rounded_rectangle((sx0+22,sy0+22,sx1-22,sy1-18),12,fill=(232,246,242))
    # screen content: a big shield with a check (generic, not a product UI)
    mx=(sx0+sx1)//2; my=(sy0+sy1)//2
    shield=[(mx,my-95),(mx+82,my-62),(mx+70,my+40),(mx,my+95),(mx-70,my+40),(mx-82,my-62)]
    cd.polygon(shield,fill=DMINT); cd.line([(mx-34,my),(mx-8,my+28),(mx+40,my-30)],fill=CARD,width=14)
    cd.text((sx0+40,sy1-62),"$0 · built in",font=f(IB,26),fill=DMINT)
    # base
    cd.polygon([(sx0-40,sy1+4),(sx1+40,sy1+4),(sx1+70,sy1+46),(sx0-70,sy1+46)],fill=(200,198,190))
    cd.rounded_rectangle((mx-60,sy1+10,mx+60,sy1+22),6,fill=(170,168,160))
    # ribbon + bow
    cd.rectangle((sx1-120,sy0,sx1-90,sy1),fill=RED)
    bx,by=sx1-105,sy0
    cd.ellipse((bx-70,by-40,bx,by+10),fill=RED,outline=(160,40,40),width=4); cd.ellipse((bx,by-40,bx+70,by+10),fill=RED,outline=(160,40,40),width=4)
    cd.ellipse((bx-16,by-24,bx+16,by+6),fill=(180,40,40))
    return c

def quote_card(w,h,url,kicker,lines,foot,fs=44):
    c=shadow_card(w,h,r=26,fill=CARD); cd=ImageDraw.Draw(c); X=40+44; Y=40+36
    cd.rounded_rectangle((X,Y,X+w-88,Y+52),26,fill=(236,234,228)); cd.text((X+26,Y+12),url,font=f(IM,24),fill=MUTED)
    cd.text((X,Y+88),kicker,font=f(IB,22),fill=DMINT)
    for j,ln in enumerate(lines): cd.text((X,Y+128+j*int(fs*1.32)),ln,font=f(IB,fs),fill=INK)
    cd.text((X,Y+h-100),foot,font=f(IM,26),fill=MUTED)
    return c

def score_card(w,h):
    c=shadow_card(w,h,r=26,fill=CARD); cd=ImageDraw.Draw(c); X=40+44; Y=40+36
    cd.text((X,Y),"AV-TEST LAB · OCT 2026",font=f(IB,24),fill=DMINT)
    cd.text((X,Y+40),"Microsoft Defender (home)",font=f(IB,38),fill=INK)
    for j,(lab) in enumerate(["Protection","Performance","Usability"]):
        yy=Y+112+j*78; cd.text((X,yy),lab,font=f(IM,32),fill=MUTED)
        for k in range(6): cd.rounded_rectangle((X+260+k*44,yy+4,X+296+k*44,yy+36),8,fill=DMINT)
        cd.text((X+540,yy-2),"6/6",font=f(IB,36),fill=INK)
    cd.rounded_rectangle((X,Y+356,X+300,Y+410),27,fill=MINT); cd.text((X+26,Y+366),"TOP PRODUCT",font=f(IB,30),fill=INK)
    return c

# ---------- slide 1 cover
d.rounded_rectangle((70,170,450,226),28,fill=MINT); d.text((96,180),"FREE SWAPS · No. 9",font=f(IB,30),fill=INK)
F1=f(IB,80)
d.text((70,250),"New Windows laptop?",font=F1,fill=INK)
F2=f(IB,70); xx=70; d.text((xx,346),"Don't pay for these",font=F2,fill=INK); xx+=d.textlength("Don't pay for these ",font=F2); hl(xx,346,"3 apps.",F2)
d.text((70,448),"Windows 11 already does these jobs for $0.",font=f(IB,44),fill=DMINT)
paste_rot(laptop_gift(560),-4,370,830)
paste_rot(stamp("$0","BUILT IN",200,INK,MINT,MINT,84,24,32,132),-14,555,600)
for k,(a,p_,yy,ang) in enumerate([("NORTON 360 DELUXE","renews $109.99/yr",640,6),("CCLEANER PROFESSIONAL","$44.95",800,-5),("DRIVER BOOSTER PRO","$19.95/yr (sale)",960,5)]):
    paste_rot(price_tag(a,p_,w=380),ang,838,yy)
paste_rot(robot(0.36),8,170,1090)
d.text((70,1265),"US prices on norton.com (renewal), ccleaner.com, iobit.com (sale price),",font=f(IM,22),fill=MUTED)
d.text((70,1297),"checked Dec 24, 2026. Not sponsored.",font=f(IM,22),fill=MUTED)

# ---------- slide 2 twist + menu
x0=W
d.text((x0+70,170),"BEFORE YOU PAY · THE TWIST",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"That antivirus trial",font=f(IB,72),fill=INK)
xx=x0+70; d.text((xx,300),"switches ",font=f(IB,72),fill=INK); xx+=d.textlength("switches ",font=f(IB,72)); w_=hl(xx,300,"Windows'",f(IB,72),pad=6)
d.text((x0+70,385),"own antivirus off.",font=f(IB,72),fill=INK)
qc=quote_card(900,330,"learn.microsoft.com · Defender docs","MICROSOFT'S OWN DOCS SAY:",['"If you install another antivirus','product, Microsoft Defender','Antivirus automatically disables itself."'],"",fs=34)
paste_rot(qc,-2,x0+540,660)
rows=[("Virus protection?","01"),("Clean up space?","02"),("Update drivers?","03")]
y=872
for k,(a,n) in enumerate(rows):
    c=shadow_card(940,80,r=22); cd=ImageDraw.Draw(c)
    cd.text((70,58),n,font=f(IB,26),fill=MUTED); cd.text((124,52),a,font=f(IB,32),fill=INK)
    cd.text((700,48),"→",font=f(IB,38),fill=INK); cd.rounded_rectangle((770,50,920,100),20,fill=MINT); cd.text((808,54),"$0",font=f(IB,36),fill=INK)
    pan.alpha_composite(c,(x0+30,y-40)); y+=92
d.text((x0+70,1268),"The trial still protects you. Don't want to pay? See slide 6.",font=f(IB,24),fill=INK)
d.text((x0+70,1302),"Source: learn.microsoft.com, Defender in the Windows Security app.",font=f(IM,20),fill=MUTED)

# ---------- slides 3-5 swaps
swaps=[
 dict(free="Microsoft Defender",l1="Antivirus?",l2=("Defender:","$0."),pill="SWAP 01",card="score",vs=("NORTON 360 DELUXE","renews $109.99/yr"),ft="WINDOWS SECURITY",
      body="Built into Windows 11, on by default when no other antivirus is installed. Start → Windows Security.",
      catch="Catch: no VPN, cloud backup or ID monitoring like Norton's bundle.",src="Scores: av-test.org, Oct 2026 · Price: us.norton.com/pricing, Dec 24"),
 dict(free="Storage Sense",l1="Clean up space?",l2=("Storage Sense:","$0."),pill="SWAP 02",card="q",vs=("CCLEANER PROFESSIONAL","$44.95"),ft="STORAGE SENSE",
      q=("support.microsoft.com · free up space","MICROSOFT SAYS STORAGE SENSE",['"can automatically free up','drive space for you by getting rid','of items that you don\'t need."'],"Settings → System → Storage → Storage Sense"),
      body="Turn it on: it clears temporary files and the Recycle Bin on a schedule.",
      catch="Catch: it frees space; it doesn't make a new laptop faster.",src="Quote: support.microsoft.com · Price: ccleaner.com, Dec 24"),
 dict(free="Windows Update",l1="Update drivers?",l2=("Windows Update:","$0."),pill="SWAP 03",card="path",vs=("DRIVER BOOSTER PRO","$19.95/yr (sale)"),ft="WINDOWS UPDATE",
      q=("support.microsoft.com · drivers","MICROSOFT SAYS:",['"Windows 11 uses Windows Update','to install recommended drivers','automatically."'],"Extras: Windows Update → Advanced → Optional updates"),
      body="Drivers keep your screen, Wi-Fi and printer working. Optional extras: the 3 taps above.",
      catch="Catch: rare hardware? Get the driver from the maker's own site.",src="Quote: support.microsoft.com · Price: iobit.com (1 PC), Dec 24"),
]
angles=[-2.5,2,-2]
for k,s in enumerate(swaps):
    x0=(k+2)*W
    pill=s['pill']; pw=d.textlength(pill,font=f(IB,30))+44
    d.rounded_rectangle((x0+70,170,x0+70+pw,224),27,fill=MINT); d.text((x0+92,180),pill,font=f(IB,30),fill=INK)
    d.text((x0+90+pw,180),"→  "+s['free'],font=f(IB,30),fill=MUTED)
    FH=f(IB,78)
    d.text((x0+70,250),s['l1'],font=FH,fill=INK)
    w=hl(x0+70,342,s['l2'][0],FH,pad=6); d.text((x0+70+w+24,342),s['l2'][1],font=FH,fill=MUTED)
    if s['card']=="score": c=score_card(720,440); paste_rot(c,angles[k],x0+500,700)
    elif s['card']=="q": c=quote_card(820,420,*s['q'],fs=38); paste_rot(c,angles[k],x0+500,700)
    else:
        d.text((x0+70,470),"MICROSOFT SAYS:",font=f(IB,22),fill=DMINT)
        for j,ln in enumerate(['"Windows 11 uses Windows','Update to install recommended','drivers automatically."']):
            d.text((x0+70,502+j*38),ln,font=f(IB,29),fill=INK)
        steps=[("1","Settings","Windows Update"),("2","Advanced","options"),("3","Optional","updates")]
        cents=[(x0+200,770),(x0+530,840),(x0+860,770)]
        for j,(n,a,b) in enumerate(steps):
            c=shadow_card(270,200,r=26,fill=CARD if j<2 else (214,250,238)); cd=ImageDraw.Draw(c)
            cd.ellipse((60,58,112,110),fill=INK); cd.text((86-cd.textlength(n,font=f(IB,30))/2,64),n,font=f(IB,30),fill=MINT)
            cd.text((64,130),a,font=f(IB,34),fill=INK); cd.text((64,172),b,font=f(IM,26),fill=MUTED)
            paste_rot(c,[-4,3,-3][j],*cents[j])
        for j in range(2):
            (ax,ay),(bx,by)=cents[j],cents[j+1]
            d.line([(ax+150,ay+(by-ay)*0.3),(bx-150,by-(by-ay)*0.3)],fill=DMINT,width=8)
    paste_rot(price_tag(s["vs"][0],s["vs"][1],w=380),[7,-7,7][k],x0+840,[470,560,560][k])
    paste_rot(price_tag(s['ft'],"FREE $0",fill=MINT,namecol=INK,pcol=INK,w=300),-6,x0+860,[985,985,1035][k])
    yb=[990,990,1010][k]
    for ln in wraptext(s['body'],f(IM,30),600): d.text((x0+70,yb),ln,font=f(IM,30),fill=INK); yb+=40
    d.text((x0+70,1262),s['catch'],font=f(IB,26),fill=RED)
    d.text((x0+70,1302),s['src'],font=f(IM,20),fill=MUTED)

# ---------- slide 6 save slide: 3-minute setup checklist + fair is fair
x0=5*W
d.text((x0+70,170),"SAVE THIS · 4-STEP SETUP",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"Do this before",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,305),"you pay ",font=f(IB,80),fill=MUTED); xx+=d.textlength("you pay ",font=f(IB,80)); hl(xx,305,"anyone.",f(IB,80),pad=6)
ck=shadow_card(940,420,r=26,fill=CARD); cd=ImageDraw.Draw(ck)
items=["Don't want the trial? Uninstall it (Settings → Apps)","Open Windows Security: virus protection on?","Turn on Storage Sense (Settings → System → Storage)","Run Windows Update, then Optional updates"]
for j,tx in enumerate(items):
    yy=74+j*88; cd.rounded_rectangle((70,yy,112,yy+42),10,outline=DMINT,width=5); cd.line([(78,yy+22),(90,yy+34),(106,yy+10)],fill=DMINT,width=6)
    cd.text((134,yy+4),tx,font=f(IB,29),fill=INK)
paste_rot(ck,-1,x0+540,660)
L=shadow_card(440,190,r=24,fill=(255,236,236)); ld=ImageDraw.Draw(L)
ld.text((64,64),"PAY IF YOU WANT",font=f(IB,24),fill=RED); ld.text((64,100),"VPN + backup +",font=f(IB,32),fill=INK); ld.text((64,140),"identity monitoring",font=f(IB,32),fill=INK)
paste_rot(L,-3,x0+300,1010)
R=shadow_card(440,190,r=24,fill=(228,232,255)); rd=ImageDraw.Draw(R)
rd.text((64,64),"ON A MAC?",font=f(IB,24),fill=(60,70,160)); rd.text((64,100),"XProtect malware",font=f(IB,32),fill=INK); rd.text((64,140),"checks: built in",font=f(IB,32),fill=INK)
paste_rot(R,3,x0+780,1010)
d.text((x0+70,1300),"Sources: learn.microsoft.com, support.microsoft.com, support.apple.com, Dec 24.",font=f(IM,20),fill=MUTED)

# ---------- slide 7 end
x0=6*W
d.rounded_rectangle((x0+70,170,x0+450,226),28,fill=MINT); d.text((x0+96,180),"FREE SWAPS · No. 9",font=f(IB,30),fill=INK)
d.text((x0+70,250),"Send this to whoever",font=f(IB,74),fill=INK)
d.text((x0+70,334),"opens a new laptop",font=f(IB,74),fill=INK)
hl(x0+70,418,"tomorrow.",f(IB,74),pad=6)
btn=shadow_card(880,170,r=40,fill=INK); bd=ImageDraw.Draw(btn)
bd.text((80,66),'Comment "AI" for all the links',font=f(IB,44),fill=MINT); bd.text((80,130),"We DM every link + our free AI toolkit. Follow first.",font=f(IM,26),fill=(220,224,230))
paste_rot(btn,-2,x0+540,690)
nx=shadow_card(840,150,r=30,fill=CARD); nd=ImageDraw.Draw(nx)
nd.text((76,66),"NEXT · FREE SWAPS No. 10",font=f(IB,26),fill=DMINT); nd.text((76,104),"New phone edition · Mon Dec 28, 9:15 AM CT",font=f(IB,30),fill=INK)
paste_rot(nx,2.5,x0+500,920)
paste_rot(robot(0.5),-6,x0+905,960)
chips=["Defender","Storage Sense","Windows Update"]; cx=x0+90
for k,cname in enumerate(chips):
    w=d.textlength(cname,font=f(IB,24))+40
    d.rounded_rectangle((cx,1065,cx+w,1113),24,fill=MINT); d.text((cx+20,1076),cname,font=f(IB,24),fill=INK); cx+=w+14
d.text((x0+70,1268),"Follow: twice a week we find a paid app you already have free.",font=f(IB,28),fill=INK)
d.text((x0+70,1306),"Sources: norton.com, ccleaner.com, iobit.com, av-test.org, microsoft.com, Dec 24.",font=f(IM,20),fill=MUTED)

labs={1:"the twist next →",2:"is Windows' own enough? →",3:"the $44.95 app next →",4:"the $19.95 app next →",5:"4-step setup next →",6:"links + what's next →"}
for i in range(1,N):
    sx=i*W; lab=labs[i]; fz=f(IB,26)
    tw=int(d.textlength(lab,font=fz)); cw=max(250,tw+64); c=shadow_card(cw,70,r=35,fill=INK); cd=ImageDraw.Draw(c); cd.text((40+(cw-tw)//2,59),lab,font=fz,fill=MINT); pan.alpha_composite(c,(sx-cw-50,1120))
pan=pan.convert("RGB")
for i in range(N):
    pan.crop((i*W,0,(i+1)*W,H)).save(f"{OUT}/s{i+1}.jpg",quality=90)
pan.resize((PW//4,H//4)).save(f"{OUT}/strip.jpg",quality=80)
print("ok")
