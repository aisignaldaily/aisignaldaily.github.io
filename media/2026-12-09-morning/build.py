# Free swaps No. 8 (PDF apps), Wed Dec 9 2026 morning. Based on media/2026-12-07-morning/build.py, 8 slides, paper theme, connected line.
# Images: q0 = support.apple.com Preview guide (fill + sign) crop; q2 = pdfsam.org PDFsam Basic page crop. Playwright in the Higgsfield sandbox Dec 9.
#  c_lo = libreoffice.org/discover/libreoffice Writer window; c_mscmp = microsoft.com compare page, Personal price block (crop 90,1060,690,1270).
# Run in the Higgsfield sandbox: fonts /home/user/cmp9/tools/fonts, images /home/user/fs7, output /home/user/fs7p/s1..s8.jpg
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="/home/user/cmp9/tools/fonts/"
def f(n,s): return ImageFont.truetype(F+n,s)
IB,IM,AN="Inter-Bold.otf","Inter-Medium.otf","Anton-Regular.ttf"
W,H=1080,1350; N=8; PW=W*N
BG=(245,243,238); INK=(16,19,24); MUTED=(110,114,122); MINT=(61,245,200); DMINT=(0,140,108); RED=(214,64,64); CARD=(255,255,255)
IMG="/home/user/fs9/"; OUT="/home/user/fs9p"; os.makedirs(OUT,exist_ok=True)
pan=Image.new("RGBA",(PW,H),BG+(255,))
d=ImageDraw.Draw(pan)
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
def img_card(path,maxw,maxh,minpad=30):
    im=Image.open(path).convert('RGBA')
    sc=min(maxw/im.width,maxh/im.height); im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
    PADY=minpad
    c=shadow_card(im.width+24,im.height+2*PADY,r=30); c.alpha_composite(im,(52,40+PADY)); return c
def stamp(t1,t2,size,fill,ring,col,fs1,fs2,y1,y2):
    st=Image.new("RGBA",(size,size),(0,0,0,0)); sd=ImageDraw.Draw(st); sd.ellipse((8,8,size-8,size-8),fill=fill); sd.ellipse((22,22,size-22,size-22),outline=ring,width=5)
    for txt,yy,fs in ((t1,y1,fs1),(t2,y2,fs2)):
        ft=f(AN,fs); sd.text((size/2-sd.textlength(txt,font=ft)/2,yy),txt,font=ft,fill=col)
    return st
def price_tag(name,price,fill=RED,namecol=(255,230,230),pcol=CARD,w=340):
    tag=shadow_card(w,112,r=24,fill=fill); td=ImageDraw.Draw(tag)
    td.text((60,52),name,font=f(IB,22 if len(name)<20 else 18),fill=namecol); td.text((62,80),price,font=f(IB,38),fill=pcol); return tag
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
    t=f"{i+1}/8"; d.rounded_rectangle((x0+W-150,72,x0+W-70,118),23,fill=(230,227,219)); d.text((x0+W-136,80),t,font=f(IB,26),fill=INK)

def robot(scale=1.0):
    """Our robot mascot (code-drawn, from media/2026-12-06-practical/build.py, no keys)."""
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


def pdf_card(w,h):
    c=shadow_card(w,h,r=20,fill=CARD); cd=ImageDraw.Draw(c); X=40+50; Y=40+46
    cd.rounded_rectangle((X,Y,X+260,Y+46),12,fill=(255,230,230)); cd.text((X+18,Y+8),"Lease_form.pdf",font=f(IB,24),fill=(170,40,40))
    for j,lab in enumerate(["Name","Address","Date"]):
        yy=Y+80+j*62; cd.text((X,yy),lab,font=f(IM,24),fill=MUTED)
        cd.rounded_rectangle((X+130,yy-4,X+w-110,yy+36),8,outline=(200,198,190),width=3)
    cd.text((X+146,Y+82),"Sam Rivera",font=f(IB,26),fill=INK)
    yy=Y+80+3*62+20; cd.text((X,yy),"Signature",font=f(IM,24),fill=MUTED)
    cd.line((X+130,yy+44,X+w-110,yy+44),fill=INK,width=3)
    pts=[]; import math as _m
    for t in range(0,200):
        xx=X+150+t*1.6; yv=yy+22-14*_m.sin(t/9.0)*(1 if t<120 else 0.5)-(t%37)/6
        pts.append((xx,yv))
    cd.line(pts,fill=(30,60,160),width=5)
    return c

# ---------- slide 1 cover
d.rounded_rectangle((70,170,450,226),28,fill=MINT); d.text((96,180),"FREE SWAPS · No. 8",font=f(IB,30),fill=INK)
F1=f(IB,80)
d.text((70,250),"Your Mac or browser",font=F1,fill=INK)
xx=70; d.text((xx,342),"signs PDFs for",font=F1,fill=INK); xx+=d.textlength("signs PDFs for ",font=F1); hl(xx,342,"$0.",F1)
d.text((70,446),"Acrobat Pro: $239.88/yr.",font=f(IB,56),fill=RED)
paste_rot(pdf_card(560,470),-5,360,850)
paste_rot(stamp("$0","SIGNED FREE",210,INK,MINT,MINT,86,22,34,136),-14,560,670)
paste_rot(robot(0.42),8,700,1095)
for k,(a,p_,yy,ang) in enumerate([("ACROBAT PRO","$239.88/yr",660,6),("ACROBAT STANDARD","$179.88/yr",820,-5),("iLOVEPDF PREMIUM","$60/yr",980,5)]):
    paste_rot(price_tag(a,p_),ang,880,yy)
d.text((70,1265),"US prices, billed yearly (prepaid). adobe.com + ilovepdf.com pricing pages,",font=f(IM,22),fill=MUTED)
d.text((70,1297),"checked Dec 9, 2026. Not sponsored.",font=f(IM,22),fill=MUTED)

# ---------- slide 2 menu
x0=W
d.text((x0+70,170),"THE BILL · CHECKED DEC 9",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"Paying Adobe to sign?",font=f(IB,74),fill=INK)
xx=x0+70; d.text((xx,300),"3 ",font=f(IB,74),fill=MUTED); xx+=d.textlength("3 ",font=f(IB,74)); w=hl(xx,300,"free",f(IB,74),pad=6); d.text((xx+w+18,300),"swaps.",font=f(IB,74),fill=MUTED)
for k,(a,pr_) in enumerate([("Acrobat Pro","$239.88/yr"),("Acrobat Standard","$179.88/yr"),("iLovePDF Premium","$60/yr")]):
    c=shadow_card(285,110,r=26); cd=ImageDraw.Draw(c); cd.text((64,54),a,font=f(IB,24),fill=INK); cd.text((64,88),pr_,font=f(IB,32),fill=RED)
    paste_rot(c,[-2,2,-1.5][k],x0+215+k*320,500)
rows=[("Fill + sign on a Mac?","01"),("Fill + sign on any PC?","02"),("Merge, split, rotate?","03")]
y=690
for k,(a,n) in enumerate(rows):
    c=shadow_card(940,96,r=24); cd=ImageDraw.Draw(c)
    cd.text((70,64),n,font=f(IB,26),fill=MUTED); cd.text((124,58),a,font=f(IB,34),fill=INK)
    cd.text((720,56),"→",font=f(IB,40),fill=INK); cd.rounded_rectangle((790,54,920,110),20,fill=MINT); cd.text((838,52),"?",font=f(IB,46),fill=INK)
    pan.alpha_composite(c,(x0+30,y-40)); y+=118
d.text((x0+70,1052),"All 3 answers cost $0. Swipe →",font=f(IB,32),fill=INK)
d.text((x0+70,1270),"For the shop owner paying Adobe to sign and merge PDFs.",font=f(IB,22),fill=MUTED)
d.text((x0+70,1300),"Prices: adobe.com/acrobat/plans + ilovepdf.com/pricing, Dec 9, 2026.",font=f(IM,20),fill=MUTED)

def quote_card(w,h):
    c=shadow_card(w,h,r=26,fill=CARD); cd=ImageDraw.Draw(c); X=40+44; Y=40+36
    cd.rounded_rectangle((X,Y,X+w-88,Y+52),26,fill=(236,234,228)); cd.text((X+26,Y+12),"adobe.com/acrobat/online/sign-pdf",font=f(IM,24),fill=MUTED)
    cd.text((X,Y+90),"ADOBE'S OWN PAGE SAYS:",font=f(IB,22),fill=DMINT)
    for j,ln in enumerate(['"Add comments, fill in','forms, and sign PDFs','for free."']):
        cd.text((X,Y+130+j*62),ln,font=f(IB,46),fill=INK)
    cd.text((X,Y+330),"Type, draw or upload your signature.",font=f(IM,28),fill=MUTED)
    return c

# ---------- slides 3-5 swaps
swaps=[
 dict(free="Preview",l1="Sign on a Mac?",l2=("Preview:","$0."),img="c_prev.jpg",ft="BUILT INTO MAC",pill="SWAP 01",mw=760,mh=440,vs=("ACROBAT STANDARD","$179.88/yr"),
      body="Already on every Mac. Fill in form fields and add your signature with the trackpad, camera or iPhone.",
      catch="Catch: Mac only; a drawn signature, not a certified e-signature.",src="Image: Preview User Guide, support.apple.com"),
 dict(free="Adobe Fill & Sign online",l1="Sign on any PC?",l2=("Adobe online:","$0."),img=None,ft="FILL & SIGN ONLINE",pill="SWAP 02",mw=0,mh=0,vs=("ACROBAT PRO","$239.88/yr"),
      body="Adobe's own free online tool. Works in your web browser on Windows or Mac, nothing to install.",
      catch="Catch: you must sign in; asking others to sign may need a paid plan.",src="Quote: adobe.com/acrobat/online/sign-pdf, checked Dec 9, 2026"),
 dict(free="PDFsam Basic",l1="Merge or split?",l2=("PDFsam:","$0."),img="c_pdfsam.jpg",ft="PDFSAM BASIC",pill="SWAP 03",mw=860,mh=420,vs=("iLOVEPDF PREMIUM","$60/yr"),
      body="Free, open-source app: merge, split, rotate, extract pages. Offline, no watermarks. v6.0.11, Nov 19, 2026.",
      catch="Catch: no text editing; pdfsam.org also sells paid versions.",src="Image: pdfsam.org, PDFsam Basic page"),
]
angles=[-2.5,2,-2]
for k,s in enumerate(swaps):
    x0=(k+2)*W
    pill=s['pill']; pw=d.textlength(pill,font=f(IB,30))+44
    d.rounded_rectangle((x0+70,170,x0+70+pw,224),27,fill=MINT); d.text((x0+92,180),pill,font=f(IB,30),fill=INK)
    d.text((x0+90+pw,180),"→  "+s['free'],font=f(IB,30),fill=MUTED)
    FH=f(IB,84)
    d.text((x0+70,250),s['l1'],font=FH,fill=INK)
    w=hl(x0+70,348,s['l2'][0],FH,pad=6); d.text((x0+70+w+24,348),s['l2'][1],font=FH,fill=MUTED)
    c=img_card(IMG+s['img'],s['mw'],s['mh'],minpad=24) if s['img'] else quote_card(780,440)
    paste_rot(c,angles[k],x0+520,[700,720,760][k])
    vx,vy=[(x0+880,470),(x0+830,975),(x0+885,500)][k]
    paste_rot(price_tag(s["vs"][0],s["vs"][1]),[-6,-7,7][k],vx,vy)
    paste_rot(price_tag(s['ft'],"FREE $0",fill=MINT,namecol=INK,pcol=INK),-6 if k%2==0 else 6,x0+870 if k%2==0 else x0+260,[985,975,1050][k])
    bw=560; words=s['body'].split(); lines=[]; cur=""
    for wd in words:
        t=(cur+" "+wd).strip()
        if d.textlength(t,font=f(IM,30))>bw: lines.append(cur); cur=wd
        else: cur=t
    lines.append(cur)
    bx=x0+70 if k%2==0 else x0+70; yb=1040 if k!=1 else 1065
    for ln in lines: d.text((bx,yb),ln,font=f(IM,30),fill=INK); yb+=40
    d.text((x0+70,1268),s['catch'],font=f(IB,27),fill=RED)
    d.text((x0+70,1306),s['src'],font=f(IM,20),fill=MUTED)

# ---------- slide 6: fair split + the one on-screen action (A/B vote)
x0=5*W
d.text((x0+70,170),"FAIR IS FAIR · WHAT YOU GIVE UP",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"What $239.88 buys",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,305),"vs. what's ",font=f(IB,80),fill=MUTED); xx+=d.textlength("vs. what's ",font=f(IB,80)); hl(xx,305,"free.",f(IB,80),pad=6)
L=shadow_card(440,520,r=28,fill=(255,236,236)); ld=ImageDraw.Draw(L)
ld.text((70,70),"PAID ADDS",font=f(IB,26),fill=RED); ld.text((70,104),"Acrobat",font=f(IB,52),fill=RED)
for j,tx in enumerate(["Edit text + images","Scan → editable text","Redact private info","Collect signatures"]):
    ld.text((70,200+j*80),"+ "+tx,font=f(IB,30),fill=INK)
paste_rot(L,-3,x0+300,700)
R=shadow_card(440,520,r=28,fill=(214,250,238)); rd=ImageDraw.Draw(R)
rd.text((70,70),"FREE STILL DOES",font=f(IB,26),fill=DMINT); rd.text((70,104),"$0",font=f(IB,52),fill=DMINT)
for j,tx in enumerate(["Fill in forms","Add your signature","Merge + split","Rotate pages"]):
    rd.text((70,200+j*80),"• "+tx,font=f(IB,30),fill=INK)
paste_rot(R,3,x0+790,700)
vote=shadow_card(900,120,r=34,fill=INK); vd=ImageDraw.Draw(vote)
vd.text((76,58),"Comment A or B:",font=f(IB,30),fill=MINT)
vd.text((76,98),"A = I edit PDFs weekly · B = I only sign + merge",font=f(IB,30),fill=(235,238,242))
paste_rot(vote,-1.5,x0+530,1035)
d.text((x0+70,1300),"Paid list: Acrobat compare page, adobe.com, checked Dec 9, 2026.",font=f(IM,20),fill=MUTED)

# ---------- slide 7: cheat sheet + cancel safely (save slide)
x0=6*W
d.text((x0+70,170),"SAVE THIS · PICK + CANCEL SAFELY",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"Which free one",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,305),"fits ",font=f(IB,80),fill=MUTED); xx+=d.textlength("fits ",font=f(IB,80)); hl(xx,305,"your job?",f(IB,80),pad=6)
notes=[("Sign on a Mac","Preview",(228,232,255)),("Sign on Windows","Adobe online",(214,250,238)),("Merge or split","PDFsam Basic",(255,245,200)),("Edit the words","Paid still wins",(255,225,225))]
for k,(a,b,col) in enumerate(notes):
    c=shadow_card(440,130,r=20,fill=col); cd=ImageDraw.Draw(c)
    cd.text((66,58),a,font=f(IM,28),fill=MUTED); cd.text((66,96),"→ "+b,font=f(IB,36 if len(b)<15 else 32),fill=INK)
    paste_rot(c,[-2.5,2,1.5,-2][k],x0+290+(k%2)*500,520+(k//2)*165)
ck=shadow_card(940,330,r=26,fill=CARD); cd=ImageDraw.Draw(ck)
cd.text((70,58),"BEFORE YOU CANCEL ADOBE",font=f(IB,24),fill=DMINT)
for j,tx in enumerate(["1. Check your plan type in your Adobe account","2. Annual, paid monthly: after 14 days, 50% fee","3. Annual, prepaid: no refund after 14 days"]):
    cd.text((70,100+j*56),tx,font=f(IB,30),fill=INK)
cd.text((70,268),"4. Monthly plan: cancel anytime, no fee",font=f(IB,30),fill=DMINT)
paste_rot(ck,1,x0+540,1000)
d.text((x0+70,1268),"Adobe Subscription and Cancellation Terms, effective Aug 1, 2026",font=f(IM,22),fill=MUTED)
d.text((x0+70,1300),"(adobe.com/legal). California: 30% of the annual commitment instead.",font=f(IM,22),fill=MUTED)

# ---------- slide 8: end
x0=7*W
d.rounded_rectangle((x0+70,170,x0+450,226),28,fill=MINT); d.text((x0+96,180),"FREE SWAPS · No. 8",font=f(IB,30),fill=INK)
d.text((x0+70,250),"Send this to the",font=f(IB,80),fill=INK)
d.text((x0+70,340),"shop owner paying",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,430),"Adobe to ",font=f(IB,80),fill=MUTED); xx+=d.textlength("Adobe to ",font=f(IB,80)); hl(xx,430,"sign.",f(IB,80),pad=6)
btn=shadow_card(880,170,r=40,fill=INK); bd=ImageDraw.Draw(btn)
bd.text((80,66),'Comment "AI" for all 3 links',font=f(IB,46),fill=MINT); bd.text((80,130),"We DM every link + our free AI toolkit. Follow first.",font=f(IM,26),fill=(220,224,230))
paste_rot(btn,-2,x0+540,700)
nx=shadow_card(840,150,r=30,fill=CARD); nd=ImageDraw.Draw(nx)
nd.text((76,66),"NEXT · FREE SWAPS, VIDEO VERSION",font=f(IB,26),fill=DMINT); nd.text((76,104),"Reel, Wed Dec 16, 5:45 PM CT",font=f(IB,32),fill=INK)
paste_rot(nx,2.5,x0+520,930)
paste_rot(robot(0.5),-6,x0+905,960)
chips=["Preview","Adobe Fill & Sign","PDFsam Basic"]; cx=x0+90
for k,cname in enumerate(chips):
    w=d.textlength(cname,font=f(IB,24))+40
    d.rounded_rectangle((cx,1065,cx+w,1113),24,fill=MINT); d.text((cx+20,1076),cname,font=f(IB,24),fill=INK); cx+=w+14
d.text((x0+70,1268),"Save it for your next Adobe renewal email.",font=f(IB,28),fill=INK)
d.text((x0+70,1306),"Sources: adobe.com, ilovepdf.com, support.apple.com, pdfsam.org, Dec 9, 2026.",font=f(IM,20),fill=MUTED)

labs={1:"3 swaps next →",2:"the Mac one next →",3:"any PC next →",4:"merge + split next →",5:"what you give up next →",6:"cheat sheet next →",7:"links + what's next →"}
for i in range(1,N):
    sx=i*W; lab=labs[i]; fz=f(IB,26)
    tw=int(d.textlength(lab,font=fz)); cw=max(250,tw+64); c=shadow_card(cw,70,r=35,fill=INK); cd=ImageDraw.Draw(c); cd.text((40+(cw-tw)//2,59),lab,font=fz,fill=MINT); pan.alpha_composite(c,(sx-cw-50,1120))
pan=pan.convert("RGB")
for i in range(N):
    pan.crop((i*W,0,(i+1)*W,H)).save(f"{OUT}/s{i+1}.jpg",quality=90)
    pan.crop((i*W,0,(i+1)*W,H)).save(f"{OUT}/r{i+1}.jpg",quality=72)
pan.resize((PW//4,H//4)).save(f"{OUT}/strip.jpg",quality=80)
print("ok")
