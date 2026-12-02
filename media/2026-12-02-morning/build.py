# Free swaps No. 4 (video + audio apps), Wed Dec 2 2026 morning. Based on media/2026-11-30-morning/build.py, 8 slides, paper theme, connected line.
# Images (Higgsfield sandbox, Dec 2): resolve_ui = blackmagicdesign.com DaVinci Resolve 21 edit-page image cropped to the timeline (no people);
# buzz_ui = Buzz app window from the official GitHub banner; obs_ui = OBS Studio UI image on obsproject.com; shotcut_ui = Shotcut UI image on shotcut.org.
# Run in the Higgsfield sandbox: fonts at /home/user/cmp/tools/fonts, images in /home/user/fs4, output /home/user/fs4p/s1..s8.jpg
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="/home/user/cmp/tools/fonts/"
def f(n,s): return ImageFont.truetype(F+n,s)
IB,IM,AN="Inter-Bold.otf","Inter-Medium.otf","Anton-Regular.ttf"
W,H=1080,1350; N=8; PW=W*N
BG=(245,243,238); INK=(16,19,24); MUTED=(110,114,122); MINT=(61,245,200); DMINT=(0,140,108); RED=(214,64,64); CARD=(255,255,255)
IMG="/home/user/fs4/"; OUT="/home/user/fs4p"; os.makedirs(OUT,exist_ok=True)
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

RES=(IMG+"resolve_edit.jpg",(0,360,1440,800))
BUZ=(IMG+"buzz_banner.jpg",(1262,300,2195,1260))
OBS=(IMG+"obs_full.png",(318,555,1126,1225))
SHC=(IMG+"shotcut_clean.png",(328,235,1114,690))
_sc=Image.open(IMG+"shotcut_full.png").convert("RGB"); _r=(660,345,975,460); _sc.paste(_sc.crop(_r).filter(ImageFilter.GaussianBlur(14)),_r[:2]); _sc.save(IMG+"shotcut_clean.png")

# ---------- slide 1 cover: Resolve UI hero + $0 stamp
d.rounded_rectangle((70,170,450,226),28,fill=MINT); d.text((96,180),"FREE SWAPS · No. 4",font=f(IB,30),fill=INK)
F1=f(IB,92)
d.text((70,250),"Hollywood colors",font=F1,fill=INK)
d.text((70,350),"films in this app.",font=F1,fill=INK)
xx=70; d.text((xx,450),"Free version: ",font=F1,fill=MUTED); xx+=d.textlength("Free version: ",font=F1); hl(xx,450,"$0",F1)
c=img_card(RES[0],RES[1],900,276); cd=ImageDraw.Draw(c)
paste_rot(c,-3,520,760)
tag=shadow_card(330,96,r=22,fill=INK); td=ImageDraw.Draw(tag); td.text((64,56),"DaVinci Resolve",font=f(IB,34),fill=MINT); paste_rot(tag,4,300,600)
paste_rot(stamp("$0","EACH SWAP",250,MINT,INK,INK,110,34,38,162),-12,900,930)
xx=70; d.text((xx,1000),"4 paid video apps: ",font=f(IB,44),fill=INK); xx+=d.textlength("4 paid video apps: ",font=f(IB,44)); d.text((xx,1000),"$550.87/yr",font=f(IB,44),fill=RED)
d.text((70,1058),"Each has a $0 swap. #2 is AI.",font=f(IB,44),fill=INK)
d.text((70,1266),"$550.87 = if you paid for all 4. Hollywood line: Blackmagic's own claim.",font=f(IM,24),fill=MUTED)
d.text((70,1300),"US prices per year, official pricing pages, checked Dec 2, 2026.",font=f(IM,24),fill=MUTED)

# ---------- slide 2 menu (free names hidden)
x0=W
d.text((x0+70,170),"THE BILL · CHECKED DEC 2",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"4 paid video apps.",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,305),"4 ",font=f(IB,80),fill=MUTED); xx+=d.textlength("4 ",font=f(IB,80)); w=hl(xx,305,"free",f(IB,80),pad=6); d.text((xx+w+18,305),"swaps.",font=f(IB,80),fill=MUTED)
rows=[("Final Cut Pro","$129/yr","pro video edits"),("Descript","$192/yr","transcripts + subtitles"),("Camtasia","$179.88/yr","screen recording"),("Filmora","$49.99/yr","quick video edits")]
y=470
for k,(a,pr,job) in enumerate(rows):
    c=shadow_card(940,110,r=26); cd=ImageDraw.Draw(c)
    cd.text((70,70),f"{k+1:02d}",font=f(IB,26),fill=MUTED)
    cd.text((120,52),a,font=f(IB,34),fill=INK); tw=cd.textlength(a,font=f(IB,34)); cd.text((120+tw+16,58),pr,font=f(IB,28),fill=RED)
    cd.text((120,96),job,font=f(IM,24),fill=MUTED)
    cd.text((700,60),"→",font=f(IB,40),fill=INK)
    cd.rounded_rectangle((770,58,900,118),20,fill=MINT); cd.text((818,58),"?",font=f(IB,46),fill=INK)
    pan.alpha_composite(c,(x0+30,y-40)); y+=136
d.text((x0+70,1020),"Up to $550.87 a year if you paid for all 4.",font=f(IM,30),fill=INK)
d.text((x0+70,1066),"Each one has a $0 swap. 01 is next →",font=f(IB,32),fill=INK)
d.text((x0+70,1270),"Final Cut Pro: in Apple Creator Studio ($129/yr, Mac/iPad) or $299.99 one-time.",font=f(IM,20),fill=MUTED)
d.text((x0+70,1300),"Descript: Hobbyist, billed yearly. Camtasia: Essentials. Filmora: Basic.",font=f(IM,20),fill=MUTED)

# ---------- slides 3-6 swaps
swaps=[
 dict(paid="Final Cut Pro",free="DaVinci Resolve",pp="$129/yr",l1="Pro video edits?",l2=("Resolve","is free."),
      img=(RES[0],(620,360,1440,800)),ft="RESOLVE",pill="SWAP 01",
      body="Edit, color, effects + audio in one free app.",
      catch="Catch: needs a strong computer; some AI tools are in the paid Studio.",src="Image: DaVinci Resolve 21 edit page, blackmagicdesign.com"),
 dict(paid="Descript",free="Buzz",pp="$192/yr",l1="Need subtitles?",l2=("Buzz","writes them."),
      img=BUZ,ft="BUZZ",pill="SWAP 02 · AI",
      body="Free, open-source AI subtitles, made on your own computer.",
      catch="Catch: no edit-by-text like Descript; Windows shows a safety warning.",src="Image: Buzz app, from its official GitHub page"),
 dict(paid="Camtasia",free="OBS Studio",pp="$179.88/yr",l1="Screen recordings?",l2=("OBS","records free."),
      img=OBS,ft="OBS STUDIO",pill="SWAP 03",
      body="Free, open-source: records screen, webcam + mic. No watermark.",
      catch="Catch: it only records; cut the video in a free editor.",src="Image: OBS Studio, from obsproject.com"),
 dict(paid="Filmora",free="Shotcut",pp="$49.99/yr",l1="Quick edits?",l2=("Shotcut","is free."),
      img=SHC,ft="SHOTCUT",pill="SWAP 04",
      body="Free, open-source editor for Windows, Mac + Linux.",
      catch="Catch: fewer ready-made effects and templates than Filmora.",src="Image: Shotcut, from shotcut.org"),
]
angles=[-2.5,2,-2,2.5]
for k,s in enumerate(swaps):
    x0=(k+2)*W
    pill=s['pill']; pw=d.textlength(pill,font=f(IB,30))+44
    d.rounded_rectangle((x0+70,170,x0+70+pw,224),27,fill=MINT); d.text((x0+92,180),pill,font=f(IB,30),fill=INK)
    d.text((x0+90+pw,180),f"{s['paid']}  →  {s['free']}",font=f(IB,30),fill=MUTED)
    FH=f(IB,84)
    d.text((x0+70,250),s['l1'],font=FH,fill=INK)
    w=hl(x0+70,348,s['l2'][0],FH,pad=6); d.text((x0+70+w+24,348),s['l2'][1],font=FH,fill=MUTED)
    c=img_card(s['img'][0],s['img'][1],880,360,boxh=400); paste_rot(c,angles[k],x0+560,790)
    tag=shadow_card(300,112,r=24,fill=RED); td=ImageDraw.Draw(tag); td.text((66,52),s['paid'].upper(),font=f(IB,24),fill=(255,230,230)); td.text((66,80),s['pp'],font=f(IB,36),fill=CARD); paste_rot(tag,7 if k%2==0 else -7,x0+215 if k%2==0 else x0+865,540)
    tag=shadow_card(300,112,r=24,fill=MINT); td=ImageDraw.Draw(tag); td.text((66,52),s['ft'],font=f(IB,24),fill=INK); td.text((66,80),"FREE $0",font=f(IB,40),fill=INK); paste_rot(tag,-6 if k%2==0 else 6,x0+880 if k%2==0 else x0+215,1045 if k%2==0 else 1010)
    yb=1092; words=s['body'].split(); lines=[]; cur=""
    for wd in words:
        t=(cur+" "+wd).strip()
        if d.textlength(t,font=f(IM,30))>620: lines.append(cur); cur=wd
        else: cur=t
    lines.append(cur)
    for ln in lines: d.text((x0+70,yb),ln,font=f(IM,30),fill=INK); yb+=40
    d.text((x0+70,1268),s['catch'],font=f(IB,27),fill=RED)
    d.text((x0+70,1306),s['src'],font=f(IM,20),fill=MUTED)

# ---------- slide 7: pick yours (save slide)
x0=6*W
d.text((x0+70,170),"SAVE THIS · PICK YOUR SWAP",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"Which free swap",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,305),"fits ",font=f(IB,80),fill=MUTED); xx+=d.textlength("fits ",font=f(IB,80)); w=hl(xx,305,"your video?",f(IB,80),pad=6)
notes=[("Only record your screen","OBS Studio",(255,245,200)),("Need subtitles","Buzz (AI)",(214,250,238)),("Quick edits","Shotcut",(255,225,225)),("Pro edits, strong computer","DaVinci Resolve",(228,232,255))]
for k,(a,b,col) in enumerate(notes):
    c=shadow_card(700,150,r=20,fill=col); cd=ImageDraw.Draw(c)
    cd.text((76,64),a,font=f(IM,32),fill=MUTED); cd.text((76,108),"→ "+b,font=f(IB,44),fill=INK)
    paste_rot(c,[-2.5,2,-1.5,2.5][k],x0+440+(k%2)*50,520+k*170)
paste_rot(stamp("TRY IT","1 WEEK",240,INK,MINT,MINT,46,46,62,128),10,x0+930,1010)
d.text((x0+70,1266),"Before you cancel: finish one real video in the free app.",font=f(IM,24),fill=MUTED)
d.text((x0+70,1300),"Descript and Filmora also have limited free plans.",font=f(IM,24),fill=MUTED)

# ---------- slide 8: end
x0=7*W
d.rounded_rectangle((x0+70,170,x0+450,226),28,fill=MINT); d.text((x0+96,180),"FREE SWAPS · No. 4",font=f(IB,30),fill=INK)
d.text((x0+70,250),"Send this to a",font=f(IB,80),fill=INK)
d.text((x0+70,340),"friend still paying",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,430),"for video ",font=f(IB,80),fill=MUTED); xx+=d.textlength("for video ",font=f(IB,80)); hl(xx,430,"apps.",f(IB,80),pad=6)
btn=shadow_card(880,170,r=40,fill=INK); bd=ImageDraw.Draw(btn)
bd.text((80,66),'Comment "AI" for all 4 links',font=f(IB,46),fill=MINT); bd.text((80,130),"We DM every link + our free AI toolkit. Follow first.",font=f(IM,26),fill=(220,224,230))
paste_rot(btn,-2,x0+540,700)
nx=shadow_card(840,150,r=30,fill=CARD); nd=ImageDraw.Draw(nx)
nd.text((76,66),"NEXT · FREE SWAPS No. 5",font=f(IB,26),fill=DMINT); nd.text((76,104),"Fri Dec 4, 9:15 AM CT: password apps",font=f(IB,32),fill=INK)
paste_rot(nx,2.5,x0+520,930)
chips=["DaVinci Resolve","Buzz","OBS Studio","Shotcut"]; cx=x0+90
for k,cname in enumerate(chips):
    w=d.textlength(cname,font=f(IB,24))+40
    d.rounded_rectangle((cx,1065,cx+w,1113),24,fill=MINT); d.text((cx+20,1076),cname,font=f(IB,24),fill=INK); cx+=w+14
d.text((x0+70,1268),"Save it for your next subscription renewal email.",font=f(IB,28),fill=INK)
d.text((x0+70,1306),"Sources: official pricing pages + each free app's official site, Dec 2, 2026. Not sponsored.",font=f(IM,20),fill=MUTED)

# seams: teaser chips
labs={1:"4 swaps next →",2:"Hollywood's app next →",3:"the AI one next →",4:"screen recorder next →",5:"simple editor next →",6:"pick yours next →",7:"links + what's next →"}
for i in range(1,N):
    sx=i*W; lab=labs[i]; fz=f(IB,26)
    tw=int(d.textlength(lab,font=fz)); cw=max(250,tw+64); c=shadow_card(cw,70,r=35,fill=INK); cd=ImageDraw.Draw(c); cd.text((40+(cw-tw)//2,59),lab,font=fz,fill=MINT); pan.alpha_composite(c,(sx-cw-50,1120))
pan=pan.convert("RGB")
for i in range(N): pan.crop((i*W,0,(i+1)*W,H)).save(f"{OUT}/s{i+1}.jpg",quality=90)
pan.resize((PW//4,H//4)).save(f"{OUT}/strip.jpg",quality=80)
print("ok")
