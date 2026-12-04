# Free swaps No. 5 (password apps), Fri Dec 4 2026 morning. Based on media/2026-12-02-morning/build.py, 8 slides, paper theme, connected line.
# Images: see image prep below (official pages, fetched with Playwright in the Higgsfield sandbox, Dec 4).
# Run in the Higgsfield sandbox: fonts at /home/user/cmp/tools/fonts, images in /home/user/fs5, output /home/user/fs5p/s1..s8.jpg
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="/home/user/cmp/tools/fonts/"
def f(n,s): return ImageFont.truetype(F+n,s)
IB,IM,AN="Inter-Bold.otf","Inter-Medium.otf","Anton-Regular.ttf"
W,H=1080,1350; N=8; PW=W*N
BG=(245,243,238); INK=(16,19,24); MUTED=(110,114,122); MINT=(61,245,200); DMINT=(0,140,108); RED=(214,64,64); CARD=(255,255,255)
IMG="/home/user/fs5/"; OUT="/home/user/fs5p"; os.makedirs(OUT,exist_ok=True)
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
def img_card(path,crop,maxw,maxh,minpad=30,boxh=None):
    im=Image.open(path).convert('RGBA')
    if crop: im=im.crop(crop)
    sc=min(maxw/im.width,maxh/im.height); im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
    bh=boxh or im.height+2*minpad; PADY=max(minpad,(bh-im.height)//2)
    c=shadow_card(im.width+24,im.height+2*PADY,r=30); c.alpha_composite(im,(52,40+PADY)); return c
def stamp(t1,t2,size,fill,ring,col,fs1,fs2,y1,y2):
    st=Image.new("RGBA",(size,size),(0,0,0,0)); sd=ImageDraw.Draw(st); sd.ellipse((8,8,size-8,size-8),fill=fill); sd.ellipse((22,22,size-22,size-22),outline=ring,width=5)
    for txt,yy,fs in ((t1,y1,fs1),(t2,y2,fs2)):
        ft=f(AN,fs); sd.text((size/2-sd.textlength(txt,font=ft)/2,yy),txt,font=ft,fill=col)
    return st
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

# --- image prep (official images, Dec 4): apple_hero = support.apple.com Passwords hero (iPhone part, app icons blurred);
# google = passwords.google page (headline only, logo cropped out); proton = proton.me/pass/pricing Proton Free card (icon covered);
# kpx = keepassxc.org screenshot "password generator"
ap=Image.open(IMG+"apple_hero.png").convert("RGB").crop((1088,70,1392,690))
ic=ap.crop((25,250,75,620)).filter(ImageFilter.GaussianBlur(9)); ap.paste(ic,(25,250)); em=ap.crop((75,240,300,600)).filter(ImageFilter.GaussianBlur(3.2)); ap.paste(em,(75,240)); ap.save(IMG+"apple_phone.png")
pr=Image.open(IMG+"proton_price.png").convert("RGB").crop((20,30,335,620)); ImageDraw.Draw(pr).rectangle((15,70,60,112),fill=(255,255,255)); pr.save(IMG+"proton_card.png")
ipd=Image.open(IMG+"apple_hero.png").convert("RGB").crop((40,150,990,700)); bl=ipd.crop((250,455,820,525)).filter(ImageFilter.GaussianBlur(10)); ipd.paste(bl,(250,455)); ipd.save(IMG+"apple_ipad.png")
APL=(IMG+"apple_phone.png",None); IPD=(IMG+"apple_ipad.png",None); GPM=(IMG+"gpm.png",(330,230,1110,560)); PRO=(IMG+"proton_card.png",None); KPX=(IMG+"kpx_gen.png",(40,130,740,520))

# ---------- slide 1 cover
d.rounded_rectangle((70,170,450,226),28,fill=MINT); d.text((96,180),"FREE SWAPS · No. 5",font=f(IB,30),fill=INK)
F1=f(IB,92)
d.text((70,250),"You already have",font=F1,fill=INK)
xx=70; w=hl(xx,350,"a free",F1); d.text((xx+w+26,350),"password",font=F1,fill=INK)
d.text((70,450),"manager.",font=F1,fill=INK)
big=shadow_card(560,250,r=30,fill=MINT); bd=ImageDraw.Draw(big); bd.text((76,74),"ALREADY ON YOUR PHONE",font=f(IB,28),fill=INK); bd.text((76,116),"or free to get:",font=f(IM,30),fill=INK); bd.text((76,160),"4 swaps, $0",font=f(IB,70),fill=INK); paste_rot(big,-4,340,940)
tag=shadow_card(330,112,r=24,fill=RED); td=ImageDraw.Draw(tag); td.text((66,52),"DASHLANE PREMIUM",font=f(IB,24),fill=(255,230,230)); td.text((66,80),"$65.04/yr",font=f(IB,40),fill=CARD); paste_rot(tag,6,330,650)
tag=shadow_card(330,112,r=24,fill=RED); td=ImageDraw.Draw(tag); td.text((66,52),"KEEPER PERSONAL",font=f(IB,24),fill=(255,230,230)); td.text((66,80),"$42.99/yr",font=f(IB,40),fill=CARD); paste_rot(tag,-5,380,790)
paste_rot(stamp("$0","4 SWAPS",280,INK,MINT,MINT,112,28,44,186),-12,840,760)
d.text((70,1265),"Prices: Dashlane Premium + Keeper Personal, official pricing pages, billed yearly,",font=f(IM,24),fill=MUTED)
d.text((70,1299),"checked Dec 4, 2026. Not sponsored.",font=f(IM,24),fill=MUTED)

# ---------- slide 2 menu
x0=W
d.text((x0+70,170),"THE BILL · CHECKED DEC 4",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"2 paid password apps.",font=f(IB,74),fill=INK)
xx=x0+70; d.text((xx,300),"4 ",font=f(IB,74),fill=MUTED); xx+=d.textlength("4 ",font=f(IB,74)); w=hl(xx,300,"free",f(IB,74),pad=6); d.text((xx+w+18,300),"swaps.",font=f(IB,74),fill=MUTED)
for k,(a,pr_) in enumerate([("Dashlane Premium","$65.04/yr"),("Keeper Personal","$42.99/yr")]):
    c=shadow_card(440,110,r=26); cd=ImageDraw.Draw(c); cd.text((70,54),a,font=f(IB,30),fill=INK); cd.text((70,92),pr_,font=f(IB,30),fill=RED)
    paste_rot(c,[-2,2][k],x0+290+k*500,470)
rows=[("Only iPhone, iPad or Mac?","01"),("Android phone or Chrome?","02"),("iPhone AND Android at home?","03"),("Laptop only, fully offline?","04")]
y=600
for k,(a,n) in enumerate(rows):
    c=shadow_card(940,96,r=24); cd=ImageDraw.Draw(c)
    cd.text((70,64),n,font=f(IB,26),fill=MUTED); cd.text((124,58),a,font=f(IB,34),fill=INK)
    cd.text((720,56),"→",font=f(IB,40),fill=INK); cd.rounded_rectangle((790,54,920,110),20,fill=MINT); cd.text((838,52),"?",font=f(IB,46),fill=INK)
    pan.alpha_composite(c,(x0+30,y-40)); y+=118
d.text((x0+70,1080),"1 of these is likely already on your phone. 01 is next →",font=f(IB,32),fill=INK)
d.text((x0+70,1270),"Dashlane: Premium, $5.42/mo billed yearly. Keeper: Personal, billed yearly.",font=f(IM,20),fill=MUTED)
d.text((x0+70,1300),"US prices from dashlane.com and keepersecurity.com, checked Dec 4, 2026.",font=f(IM,20),fill=MUTED)

# ---------- slides 3-6 swaps
swaps=[
 dict(free="Passwords (Apple)",l1="iPhone, iPad, Mac?",l2=("Passwords","is built in."),img=APL,ft="PASSWORDS",pill="SWAP 01",mw=300,mh=520,vs=("DASHLANE","$65.04/yr"),
      body="Apple's free app saves logins and warns about reused ones.",
      catch="Catch: Apple devices only; needs iOS 18 / macOS Sequoia or later.",src="Image: Passwords app on iPhone, support.apple.com (list blurred)"),
 dict(free="Google Password Manager",l1="Android or Chrome?",l2=("Google's","is built in."),img=GPM,ft="GOOGLE PM",pill="SWAP 02",mw=880,mh=380,vs=("DASHLANE","$65.04/yr"),
      body="Free, built into Chrome on every platform and every Android app.",
      catch="Catch: one Google account holds it all. Turn on 2-step login.",src="Image: passwords.google (Google Password Manager page)"),
 dict(free="Proton Pass Free",l1="iPhone AND Android?",l2=("Proton Pass","is $0."),img=PRO,ft="PROTON PASS",pill="SWAP 03",mw=330,mh=560,vs=("KEEPER","$42.99/yr"),
      body="Free plan: unlimited logins and devices, phone + computer + browser.",
      catch="Catch: sharing, file attachments + full 2FA authenticator are paid (Plus).",src="Image: Proton Free plan card, proton.me/pass/pricing"),
 dict(free="KeePassXC",l1="Laptop only, offline?",l2=("KeePassXC","is free."),img=KPX,ft="KEEPASSXC",pill="SWAP 04",mw=880,mh=430,vs=("KEEPER","$42.99/yr"),
      body="Free, open-source vault file on your computer. 30k+ GitHub stars.",
      catch="Catch: no official phone app; you back up the file yourself.",src="Image: KeePassXC password generator, keepassxc.org"),
]
angles=[-2.5,2,-2,2.5]
for k,s in enumerate(swaps):
    x0=(k+2)*W
    pill=s['pill']; pw=d.textlength(pill,font=f(IB,30))+44
    d.rounded_rectangle((x0+70,170,x0+70+pw,224),27,fill=MINT); d.text((x0+92,180),pill,font=f(IB,30),fill=INK)
    d.text((x0+90+pw,180),"→  "+s['free'],font=f(IB,30),fill=MUTED)
    FH=f(IB,84)
    d.text((x0+70,250),s['l1'],font=FH,fill=INK)
    w=hl(x0+70,348,s['l2'][0],FH,pad=6); d.text((x0+70+w+24,348),s['l2'][1],font=FH,fill=MUTED)
    c=img_card(s['img'][0],s['img'][1],s['mw'],s['mh'],minpad=24)
    tall=s['mh']>500
    paste_rot(c,angles[k],x0+(400 if tall else 560),(770 if tall else 760))
    if tall:
        tag=shadow_card(300,112,r=24,fill=RED); td=ImageDraw.Draw(tag); td.text((66,52),s["vs"][0],font=f(IB,24),fill=(255,230,230)); td.text((66,80),s["vs"][1],font=f(IB,36),fill=CARD); paste_rot(tag,6,x0+820,610)
        tag=shadow_card(300,112,r=24,fill=MINT); td=ImageDraw.Draw(tag); td.text((66,52),s['ft'],font=f(IB,24),fill=INK); td.text((66,80),"FREE $0",font=f(IB,40),fill=INK); paste_rot(tag,-6,x0+830,800)
        bx,bw=x0+640,380
    else:
        tag=shadow_card(300,112,r=24,fill=RED); td=ImageDraw.Draw(tag); td.text((66,52),s["vs"][0],font=f(IB,24),fill=(255,230,230)); td.text((66,80),s["vs"][1],font=f(IB,36),fill=CARD); paste_rot(tag,7 if k%2==0 else -7,x0+215 if k%2==0 else x0+865,540)
        tag=shadow_card(300,112,r=24,fill=MINT); td=ImageDraw.Draw(tag); td.text((66,52),s['ft'],font=f(IB,24),fill=INK); td.text((66,80),"FREE $0",font=f(IB,40),fill=INK); paste_rot(tag,-6 if k%2==0 else 6,x0+880 if k%2==0 else x0+215,1010)
        bx,bw=x0+70,620
    yb=1080 if not tall else 930; words=s['body'].split(); lines=[]; cur=""
    for wd in words:
        t=(cur+" "+wd).strip()
        if d.textlength(t,font=f(IM,30))>(bw if tall else 600): lines.append(cur); cur=wd
        else: cur=t
    lines.append(cur)
    if not tall and k%2==1: bx=x0+400
    for ln in lines: d.text((bx,yb),ln,font=f(IM,30),fill=INK); yb+=40
    d.text((x0+70,1268),s['catch'],font=f(IB,27),fill=RED)
    d.text((x0+70,1306),s['src'],font=f(IM,20),fill=MUTED)

# ---------- slide 7: pick yours + switch safely (save slide)
x0=6*W
d.text((x0+70,170),"SAVE THIS · PICK + SWITCH SAFELY",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"Which free one",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,305),"fits ",font=f(IB,80),fill=MUTED); xx+=d.textlength("fits ",font=f(IB,80)); hl(xx,305,"your devices?",f(IB,80),pad=6)
notes=[("Only Apple devices","Passwords",(228,232,255)),("Android + Chrome","Google PM",(214,250,238)),("Apple AND Android","Proton Pass",(255,245,200)),("Laptop, offline","KeePassXC",(255,225,225))]
for k,(a,b,col) in enumerate(notes):
    c=shadow_card(440,130,r=20,fill=col); cd=ImageDraw.Draw(c)
    cd.text((66,58),a,font=f(IM,28),fill=MUTED); cd.text((66,96),"→ "+b,font=f(IB,38),fill=INK)
    paste_rot(c,[-2.5,2,1.5,-2][k],x0+290+(k%2)*500,520+(k//2)*165)
ck=shadow_card(940,330,r=26,fill=CARD); cd=ImageDraw.Draw(ck)
cd.text((70,58),"SWITCH SAFELY IN 4 STEPS",font=f(IB,24),fill=DMINT)
for j,tx in enumerate(["1. Export from your old app","2. Import into the free one","3. Test 5 logins"]):
    cd.text((70,100+j*56),tx,font=f(IB,32),fill=INK)
cd.text((70,268),"4. DELETE the export file, then cancel",font=f(IB,32),fill=RED)
paste_rot(ck,1,x0+540,1000)
d.text((x0+70,1300),"Export files hold every password unencrypted. Never email or upload them.",font=f(IM,22),fill=MUTED)

# ---------- slide 8: end
x0=7*W
d.rounded_rectangle((x0+70,170,x0+450,226),28,fill=MINT); d.text((x0+96,180),"FREE SWAPS · No. 5",font=f(IB,30),fill=INK)
d.text((x0+70,250),"Send this to the",font=f(IB,80),fill=INK)
d.text((x0+70,340),"person who uses",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,430),"one ",font=f(IB,80),fill=MUTED); xx+=d.textlength("one ",font=f(IB,80)); hl(xx,430,"password.",f(IB,80),pad=6)
btn=shadow_card(880,170,r=40,fill=INK); bd=ImageDraw.Draw(btn)
bd.text((80,66),'Comment "AI" for all 4 links',font=f(IB,46),fill=MINT); bd.text((80,130),"We DM every link + our free AI toolkit. Follow first.",font=f(IM,26),fill=(220,224,230))
paste_rot(btn,-2,x0+540,700)
nx=shadow_card(840,150,r=30,fill=CARD); nd=ImageDraw.Draw(nx)
nd.text((76,66),"NEXT · FREE SWAPS No. 6",font=f(IB,26),fill=DMINT); nd.text((76,104),"Sun Dec 6, 9:15 AM CT: invoice apps",font=f(IB,32),fill=INK)
paste_rot(nx,2.5,x0+520,930)
chips=["Passwords","Google PM","Proton Pass","KeePassXC"]; cx=x0+90
for k,cname in enumerate(chips):
    w=d.textlength(cname,font=f(IB,24))+40
    d.rounded_rectangle((cx,1065,cx+w,1113),24,fill=MINT); d.text((cx+20,1076),cname,font=f(IB,24),fill=INK); cx+=w+14
d.text((x0+70,1268),"Save it for your next password-app renewal email.",font=f(IB,28),fill=INK)
d.text((x0+70,1306),"Sources: Dashlane, Keeper, Proton, Apple, Google + keepassxc.org, Dec 4, 2026. Not sponsored.",font=f(IM,20),fill=MUTED)

# seams: teaser chips
labs={1:"4 swaps next →",2:"the iPhone one next →",3:"Android's next →",4:"mixed phones next →",5:"the offline one next →",6:"pick yours next →",7:"links + what's next →"}
for i in range(1,N):
    sx=i*W; lab=labs[i]; fz=f(IB,26)
    tw=int(d.textlength(lab,font=fz)); cw=max(250,tw+64); c=shadow_card(cw,70,r=35,fill=INK); cd=ImageDraw.Draw(c); cd.text((40+(cw-tw)//2,59),lab,font=fz,fill=MINT); pan.alpha_composite(c,(sx-cw-50,1120))
pan=pan.convert("RGB")
for i in range(N): pan.crop((i*W,0,(i+1)*W,H)).save(f"{OUT}/s{i+1}.jpg",quality=90)
pan.resize((PW//4,H//4)).save(f"{OUT}/strip.jpg",quality=80)
print("ok")
