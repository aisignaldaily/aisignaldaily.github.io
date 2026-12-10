# The fine print No. 2: Google Pomelli "free" promo videos, 4 catches. Thu Dec 10 2026 morning (dark, connected line, 7 slides).
# Based on media/2026-12-03-morning/build.py (No. 1). Hero = No. 1's price-tag image (series anchor, Made with AI, 0 credits).
# Proof crops (mint highlights added by us, marked on slide): Playwright in the Higgsfield sandbox, Dec 10 2026:
#   blog.google ".../google-labs/pomelli-features-update/" (Dec 7, 2026) headline; support.google.com/labs/answer/16715058 (Get started:
#   usage limits FAQ, Workspace FAQ, Review your images); /answer/19039819 (Promo Videos: Business Profile first); /answer/17090488 (Business Profile:
#   Google Business Profile box, "To opt out, uncheck the box"; demo business name covered).
# Run in the sandbox: python3 build.py <repo_dir> <img_dir> <out_dir>
import math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
REPO,IMG,OUT=sys.argv[1],sys.argv[2],sys.argv[3]; os.makedirs(OUT,exist_ok=True)
FD=os.path.join(REPO,"tools/fonts/")
def f(n,s): return ImageFont.truetype(FD+n,s)
IB,IM,AN="Inter-Bold.otf","Inter-Medium.otf","Anton-Regular.ttf"
W,H=1080,1350; N=7; PW=W*N
BG=(6,9,15); INK=(6,9,15); WHITE=(245,247,250); MUTED=(139,152,165); SOFT=(214,222,230); MINT=(61,245,200); RED=(255,92,92); CARD=(16,23,34); CARD2=(24,33,48)
pan=Image.new("RGBA",(PW,H),BG+(255,))
d=ImageDraw.Draw(pan)
for x in range(0,PW,40):
    for y in range(0,H,40): d.ellipse((x,y,x+2,y+2),fill=(20,28,40))
hero=Image.open(os.path.join(REPO,"media/2026-12-03-morning/hero.jpg")).convert("RGBA")
hh=int(hero.height*W/hero.width); hero=hero.resize((W,hh),Image.LANCZOS).crop((0,0,W,min(hh,820)))
mask=Image.new("L",hero.size,255); md=ImageDraw.Draw(mask)
for i in range(300):
    y=hero.height-300+i; md.line((0,y,W,y),fill=int(255*(1-i/300)))
pan.paste(hero,(0,0),mask); d=ImageDraw.Draw(pan)

def shadow_card(w,h,r=30,fill=CARD,blur=20,off=16,alpha=150,outline=None):
    c=Image.new("RGBA",(w+90,h+90),(0,0,0,0)); sd=ImageDraw.Draw(c)
    sd.rounded_rectangle((45,45+off,45+w,45+h+off),r,fill=(0,0,0,alpha)); c=c.filter(ImageFilter.GaussianBlur(blur))
    ImageDraw.Draw(c).rounded_rectangle((45,45,45+w,45+h),r,fill=fill,outline=outline,width=3 if outline else 0); return c
def paste_rot(im,ang,cx,cy):
    r=im.rotate(ang,expand=True,resample=Image.BICUBIC); pan.alpha_composite(r,(int(cx-r.width/2),int(cy-r.height/2)))
def words(x,y,text,font,maxw,lh,col=WHITE,acc=MINT):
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
def shot(path,w,ang,cx,cy,label,crop=None,cover=None,circle=None):
    """official page screenshot on a white card + small source label; returns card height"""
    im=Image.open(os.path.join(IMG,path)).convert("RGBA")
    if crop: im=im.crop(crop)
    if cover:
        cd0=ImageDraw.Draw(im)
        for box,col in cover: cd0.rectangle(box,fill=col)
    if circle:
        cd0=ImageDraw.Draw(im); x1,y1,x2,y2=circle
        for k in range(3): cd0.ellipse((x1-k*3,y1-k*2,x2+k*3,y2+k*2),outline=RED,width=9)
    sc=(w-36)/im.width; im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
    c=shadow_card(w,im.height+36+50,r=22,fill=(255,255,255),alpha=170)
    c.alpha_composite(im,(45+18,45+18))
    cd=ImageDraw.Draw(c); cd.text((45+20,45+im.height+28),label,font=f(IB,22),fill=(90,98,110))
    paste_rot(c,ang,cx,cy); return im.height+86

# signal line + nodes + header
def line_y(x): return 1214+22*math.sin(x/160.0)
pts=[(x,line_y(x)) for x in range(0,PW,4)]
glow=Image.new("RGBA",(PW,H),(0,0,0,0)); gd=ImageDraw.Draw(glow); gd.line(pts,fill=MINT+(120,),width=24); glow=glow.filter(ImageFilter.GaussianBlur(14)); pan.alpha_composite(glow)
d=ImageDraw.Draw(pan); d.line(pts,fill=MINT,width=6)
for i in range(N):
    cx=i*W+W-120; cy=line_y(cx)
    d.ellipse((cx-28,cy-28,cx+28,cy+28),fill=MINT); t=f"{i+1:02d}"; ft=f(IB,22); d.text((cx-d.textlength(t,font=ft)/2,cy-13),t,font=ft,fill=INK)
logo=Image.open(os.path.join(REPO,"tools/logo.png")).convert("RGBA"); logo=logo.resize((54,int(54*logo.height/logo.width)),Image.LANCZOS)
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
def tag(txt,sub,w,h,fill,ink,ang,cx,cy,fs=120,subfs=30):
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
def chip(t,ang,cx,cy,outline=MINT,fs=34):
    global d
    ft=f(IB,fs); tw=d.textlength(t,font=ft)
    c=shadow_card(int(tw)+70,74,r=37,fill=CARD2,outline=outline,alpha=130); cd=ImageDraw.Draw(c); cd.text((80,58),t,font=ft,fill=WHITE)
    paste_rot(c,ang,cx,cy); d=ImageDraw.Draw(pan)

# ---------- 1 cover
d.rounded_rectangle((W-200,128,W-64,160),16,fill=(0,0,0)); d.text((W-186,133),"Made with AI",font=f(IB,20),fill=SOFT)
tx=Image.new("RGBA",(620,240),(0,0,0,0)); td=ImageDraw.Draw(tx); ft=f(AN,190)
td.text((310-td.textlength("FREE*",font=ft)/2,-20),"FREE*",font=ft,fill=INK)
paste_rot(tx,-34,665,385)
d=ImageDraw.Draw(pan)
d.rounded_rectangle((64,150,452,198),24,fill=MINT); d.text((86,157),"THE FINE PRINT · No. 2",font=f(IB,28),fill=INK)
shot("m_blog_head.png",560,4,330,560,"blog.google · Google Labs · Dec 7, 2026")
d=ImageDraw.Draw(pan)
y=760
for ln in ["GOOGLE'S *FREE* SHOP-VIDEO","MAKER: *4 CATCHES.*"]:
    y=words(70,y,ln,f(AN,100),960,118)
d.text((70,y+12),"Photos in, promo video out. Checked on Google's pages  →",font=f(IB,31),fill=MINT)
stamp("4","CATCHES",12,905,630,size=230,fs=72)
foot(0,"Pomelli (Google Labs) added promo videos on Dec 7, 2026. Not sponsored.")

# ---------- 2 CATCH 1
x0=W
d.text((x0+70,170),"GOOGLE'S PROMO-VIDEO MAKER · CATCH 1 OF 4",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"POMELLI IS FREE. *FOR NOW.*",f(AN,104),940,114)
tag("$0","TODAY · ENGLISH · AGES 18+",600,230,MINT,INK,-5,x0+380,y+150,fs=112,subfs=28)
h=shot("m_limits.png",900,2,x0+W/2+10,y+430,"Google Labs Help: \"Are there usage limits or pricing?\" (highlights ours)",crop=(0,30,1228,240))
d=ImageDraw.Draw(pan)
d.text((x0+70,y+600),"Several hundred, images + videos combined. Caps can change.",font=f(IB,30),fill=WHITE)
teaser(1,"Catch 2: the video isn't step 1  →")
foot(1,"Sources: blog.google, Dec 7, 2026; support.google.com/labs (checked Dec 10, 2026)")

# ---------- 3 CATCH 2
x0=2*W
d.text((x0+70,170),"CATCH 2 OF 4 · STEP 1 IS YOUR SHOP",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"POMELLI READS *YOUR BUSINESS* FIRST.",f(AN,92),940,102)
shot("m_profile_first.png",620,-3,x0+380,y+125,"Promo Videos help page (highlights ours)",crop=(0,44,1296,192))
d=ImageDraw.Draw(pan)
shot("m_gbp.png",680,2,x0+600,y+440,"Google's own screenshot: shown ticked (marks ours)",crop=(0,0,1256,800),
     cover=[((750,640,1150,700),(38,38,38)),((215,700,460,748),(38,38,38))],circle=(145,662,232,750))
d=ImageDraw.Draw(pan)
stamp("TICKED",None,-12,x0+150,y+440,size=200,fill=RED,fs=54)
d=ImageDraw.Draw(pan)
teaser(2,"Catch 3: your work email may not get in  →")
foot(2,"Source: support.google.com/labs Promo Videos + Business Profile pages (Dec 10, 2026)")

# ---------- 4 CATCH 3
x0=3*W
d.text((x0+70,170),"CATCH 3 OF 4 · WHO CAN USE IT",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"YOUR *WORK EMAIL* MAY BE BLOCKED.",f(AN,92),940,102)
c=shadow_card(880,190,r=30,fill=CARD); cd=ImageDraw.Draw(c)
cd.ellipse((80,80,160,160),fill=RED); cd.line((102,102,138,138),fill=WHITE,width=9); cd.line((138,102,102,138),fill=WHITE,width=9)
cd.text((190,72),"Google Workspace (work) email?",font=f(IB,40),fill=WHITE)
wrap(cd,190,128,"Errors? Your Google Admin may need to let you in.",f(IM,30),650,40,SOFT)
paste_rot(c,-2,x0+W/2,y+125)
c=shadow_card(880,170,r=30,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
cd.ellipse((80,75,160,155),fill=MINT); cd.line([(100,116),(116,134),(142,96)],fill=INK,width=9)
cd.text((190,72),"A personal @gmail.com works.",font=f(IB,40),fill=WHITE)
cd.text((190,128),"Google: \"always available\"",font=f(IM,30),fill=SOFT)
paste_rot(c,2,x0+W/2,y+310)
shot("m_workspace.png",760,-2,x0+W/2,y+490,"Google Labs Help: Workspace FAQ (highlights ours)",crop=(0,40,1296,200))
d=ImageDraw.Draw(pan)
chip("English only",3,x0+230,y+625); chip("Ages 18+",-3,x0+520,y+628)
teaser(3,"Catch 4: Google's own warning  →")
foot(3,"Source: support.google.com/labs/answer/16715058 + Dec 7 blog post (Dec 10, 2026)")

# ---------- 5 CATCH 4
x0=4*W
d.text((x0+70,170),"CATCH 4 OF 4 · GOOGLE'S OWN WARNING",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"AI CAN *CHANGE YOUR PRODUCT.*",f(AN,92),940,102)
shot("m_review.png",840,-1.5,x0+W/2,y+240,"Google Labs Help: \"Review your images\" (highlights ours)",crop=(0,0,1230,472))
d=ImageDraw.Draw(pan)
for t,cx,ang in [("Colors",x0+190,-4),("Logos",x0+420,3),("Textures",x0+690,-2)]:
    chip(t,ang,cx,y+485,outline=RED,fs=40)
c=shadow_card(900,120,r=30,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
cd.text((85,62),"Our fix: watch every scene before you post.",font=f(IB,38),fill=WHITE)
cd.text((85,110),"Google: review AI images before publishing.",font=f(IM,26),fill=SOFT)
paste_rot(c,1,x0+W/2,y+595)
d=ImageDraw.Draw(pan)
teaser(4,"Save the next slide: the checklist  →")
foot(4,"Source: support.google.com/labs/answer/16715058 (checked Dec 10, 2026)")

# ---------- 6 SAVE checklist
x0=5*W
d.rounded_rectangle((x0+70,166,x0+290,212),23,fill=MINT); d.text((x0+92,174),"SAVE THIS",font=f(IB,28),fill=INK)
y=words(x0+70,236,"THE *FINE PRINT* CHECKLIST",f(AN,92),940,100)
d.text((x0+70,y+26),"Ask it of any \"free\" AI. Pomelli's answers:",font=f(IB,30),fill=SOFT)
c=shadow_card(940,640,r=34,fill=CARD); cd=ImageDraw.Draw(c)
rows=[("Free for how long?","\"currently\""),("How many uses?","\"several hundred\""),("Which account gets in?","@gmail.com always"),
      ("What does it pull in?","site + Business Profile"),("Can it change my stuff?","yes: check it"),("Who adds the AI label?","you (opt-in)*")]
for k,(q,a) in enumerate(rows):
    yy=78+k*98
    cd.rounded_rectangle((85,yy,145,yy+60),14,fill=MINT); cd.text((115-cd.textlength(f"{k+1:02d}",font=f(IB,26))/2,yy+15),f"{k+1:02d}",font=f(IB,26),fill=INK)
    cd.text((170,yy+10),q,font=f(IB,36),fill=WHITE)
    ft=f(IB,28); aw=cd.textlength(a,font=ft); cd.text((45+940-60-aw,yy+16),a,font=ft,fill=MINT)
    if k<5: cd.line((170,yy+82,45+940-60,yy+82),fill=(36,46,62),width=2)
paste_rot(c,-1,x0+W/2,y+430)
d=ImageDraw.Draw(pan)
d.text((x0+70,1060),"* Google's AI watermark is opt-in, for exported images.",font=f(IM,24),fill=MUTED)
teaser(5,"So, should your shop try it?  →")
foot(5,"Answers from Google Labs Help + blog.google (checked Dec 10, 2026)")

# ---------- 7 verdict + action + next
x0=6*W
d.text((x0+70,170),"THE VERDICT",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"WORTH IT? *YES, $0.*",f(AN,104),940,112)
c=shadow_card(900,205,r=30,fill=CARD); cd=ImageDraw.Draw(c)
cd.text((85,66),"Do 2 things first:",font=f(IB,36),fill=WHITE)
cd.text((85,122),"1. Untick \"Include your Google Business Profile\".",font=f(IM,30),fill=SOFT)
cd.text((85,170),"2. Watch every scene, then label it as AI.",font=f(IM,30),fill=SOFT)
paste_rot(c,-1.5,x0+W/2,y+195)
c=shadow_card(900,180,r=34,fill=MINT); cd=ImageDraw.Draw(c)
cd.text((85,66),"SEND THIS TO",font=f(IB,28),fill=INK)
cd.text((85,104),"the friend who runs a shop.",font=f(AN,64),fill=INK)
paste_rot(c,1.5,x0+W/2,y+450)
c=shadow_card(900,170,r=30,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
cd.text((85,64),"NEXT · THU DEC 17 · 12:30 PM CT · AS A REEL",font=f(IB,26),fill=MINT)
cd.text((85,104),"Fine print No. 3: a \"free\" AI phone app",font=f(IB,36),fill=WHITE)
cd.text((85,152),"Follow + comment AI: we'll DM you every link.",font=f(IM,26),fill=SOFT)
paste_rot(c,-1,x0+W/2,y+675)
d=ImageDraw.Draw(pan)
foot(6,"Sources: blog.google (Dec 7, 2026); Google Labs Help (Dec 10). Not sponsored.")

for i in range(N):
    pan.crop((i*W,0,(i+1)*W,H)).convert("RGB").save(os.path.join(OUT,f"s{i+1}.jpg"),quality=92)
print("ok")
