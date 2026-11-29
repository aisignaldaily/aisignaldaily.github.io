# Free swaps No. 2, OOMPH build (practical slot, Sun Nov 29 2026), extends media/2026-11-29-morning/oomph_build.py to 9 slides.
# Run in the Higgsfield sandbox: fonts at /home/user/cmp/tools/fonts, screenshots in /home/user/fs2, output /home/user/fs2p/s1..s9.jpg
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="/home/user/cmp/tools/fonts/"
def f(n,s): return ImageFont.truetype(F+n,s)
IB,IM,AN="Inter-Bold.otf","Inter-Medium.otf","Anton-Regular.ttf"
W,H=1080,1350; N=9; PW=W*N
BG=(245,243,238); INK=(16,19,24); MUTED=(110,114,122); MINT=(61,245,200); DMINT=(0,140,108); RED=(214,64,64); CARD=(255,255,255)
OUT="/home/user/fs2p"; os.makedirs(OUT,exist_ok=True)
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
def hl(x,y,word,font,pad=8,top=None):
    # mint highlighter block behind one word, returns width
    w=d.textlength(word,font=font); bb=d.textbbox((x,y),word,font=font)
    d.rectangle((x-pad,bb[1]-6,x+w+pad,bb[3]+8),fill=MINT); d.text((x,y),word,font=font,fill=INK); return w
def line_y(x): return 1215+28*math.sin(x/170.0)
# signal line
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
    t=f"{i+1}/9"; d.rounded_rectangle((x0+W-150,72,x0+W-70,118),23,fill=(230,227,219)); d.text((x0+W-136,80),t,font=f(IB,26),fill=INK)

# ---------- slide 1 cover: receipt stack + $0 TWINS stamp
d.rounded_rectangle((70,170,450,226),28,fill=MINT); d.text((96,180),"FREE SWAPS · No. 2",font=f(IB,30),fill=INK)
F1=f(IB,104)
d.text((70,250),"Paying",font=F1,fill=INK)
x=70+d.textlength("Paying ",font=F1); hl(x,250,"$732",F1)
d.text((70,362),"a year for these?",font=F1,fill=MUTED)
d.text((70,490),"Each one has a free twin.",font=f(IB,46),fill=INK)
apps=[("Grammarly","Pro",144),("Topaz Gigapixel","",149),("Loom","Business",180),("Smallpdf","Pro",120),("Speechify","Premium",139)]
angs=[-5,3,-3,4,-2]
for k,(a,p,pr) in enumerate(apps):
    c=shadow_card(640,98,r=24); cd=ImageDraw.Draw(c)
    cd.text((72,64),a,font=f(IB,34),fill=INK); nx=72+cd.textlength(a+"  ",font=f(IB,34)); cd.text((nx,71),p,font=f(IM,24),fill=MUTED)
    t=f"${pr}/yr"; tw=cd.textlength(t,font=f(IB,34)); tx=680-34-tw; cd.text((tx,62),t,font=f(IB,34),fill=RED); cd.line((tx-6,86,tx+tw+6,82),fill=RED,width=5)
    paste_rot(c,angs[k],400+(k%2)*30,650+k*112)
st=Image.new("RGBA",(280,280),(0,0,0,0)); sd=ImageDraw.Draw(st); sd.ellipse((8,8,272,272),fill=MINT); sd.ellipse((22,22,258,258),outline=INK,width=5)
for txt,yy,fs in (("$0",50,120),("TWINS",186,40)):
    ft=f(AN,fs); sd.text((140-sd.textlength(txt,font=ft)/2,yy),txt,font=ft,fill=INK)
paste_rot(st,-12,900,880)
d.text((70,1290),"Regular prices, 1 user, billed yearly. Checked Nov 29, 2026.",font=f(IM,24),fill=MUTED)

# ---------- slide 2 menu
x0=W
d.text((x0+70,170),"THE BILL · CHECKED NOV 29",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"Paying for even one?",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,305),"It has a ",font=f(IB,80),fill=MUTED); xx+=d.textlength("It has a ",font=f(IB,80)); w=hl(xx,305,"free",f(IB,80),pad=6); d.text((xx+w+18,305),"twin.",font=f(IB,80),fill=MUTED)
twins=[("Grammarly",144,"Harper","free · grammar"),("Topaz",149,"Upscayl","free · photos"),("Loom",180,"Cap","free for personal use"),("Smallpdf",120,"Stirling PDF","free plan · PDFs"),("Speechify",139,"Edge Read aloud","free · built in")]
y=450
for k,(a,pr,b,fb) in enumerate(twins):
    c=shadow_card(940,104,r=26); cd=ImageDraw.Draw(c)
    cd.text((70,66),f"{k+1:02d}",font=f(IB,26),fill=MUTED)
    cd.text((120,60),a,font=f(IB,34),fill=INK); t=f"${pr}/yr"; tx=120+cd.textlength(a+"  ",font=f(IB,34)); cd.text((tx,66),t,font=f(IB,28),fill=RED)
    cd.text((560,58),"→",font=f(IB,40),fill=INK)
    cd.text((620,50),b,font=f(IB,32),fill=INK)
    cd.text((620,90),fb,font=f(IB,22),fill=DMINT)
    pan.alpha_composite(c,(x0+30,y-40)); y+=126
d.text((x0+70,1100),"Swap 05 is probably already on your computer →",font=f(IB,30),fill=INK)

# ---------- slides 3-7 swaps
def ui(path,maxw,maxh):
    im=Image.open(path).convert("RGBA"); s=min(maxw/im.width,maxh/im.height); return im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
swaps=[
 dict(paid="Grammarly Pro",free="Harper",pp="$144/yr",l1=("Grammar check?",None),l2=("Harper","does it free."),
      img="/home/user/fs2/home2_harper.png",crop=(311,249,1609,567),ft="HARPER",
      body="Free + open-source, from Automattic. Runs on your device, private.",
      catch="Catch: spelling + grammar only, no AI rewrites.",src="Screenshot: Harper's live editor, writewithharper.com"),
 dict(paid="Topaz Gigapixel",free="Upscayl",pp="$149/yr",l1=("Small photo?",None),l2=("Upscayl","16x bigger."),
      img="/home/user/fs2/ui_upscayl.png",ft="UPSCAYL",
      body="Free, open-source AI upscaler for Mac, Windows and Linux.",
      catch="Catch: runs on your computer, needs a Vulkan graphics card.",src="Image: Upscayl's own before/after demo, upscayl.org"),
 dict(paid="Loom Business",free="Cap",pp="$180/yr",l1=("Screen videos?",None),l2=("Cap","records free."),
      img="/home/user/fs2/ui_cap.png",ft="CAP",fv="PERSONAL $0",
      body="Open-source screen recorder: 100% free for personal use.",
      catch="Catch: work use needs a $58 one-time license.",src="Screenshot: Cap's recorder, cap.so"),
 dict(paid="Smallpdf Pro",free="Stirling PDF",pp="$120/yr",l1=("PDF chores?",None),l2=("Stirling","does 100+."),
      img="/home/user/fs2/ui_stirling.png",mh=460,pady=20,ft="STIRLING",
      body="Merge, split, compress, OCR, redact. Free plan, in the browser or as an app.",
      catch="Catch: AI tools use credits (1,000 free a month).",src="Screenshot: Stirling PDF's tool menu, stirling.com"),
 dict(paid="Speechify Premium",free="Edge Read aloud",pp="$139/yr",l1=("Hear any page",None),l2=("read aloud,","free."),
      img="/home/user/fs2/about_edge.png",crop=(0,110,1000,300),ft="EDGE",
      body="Built into Microsoft Edge: right-click a page, pick Read aloud. Natural voices.",
      catch="Catch: only inside Edge. iPhone/Mac: Spoken Content.",src="Screenshot: Microsoft's official Read aloud page"),
]
nexts=["Next: the $149 photo app →","Next: a Loom twin →","Next: 100+ PDF tools →","Next: the one you already have →","Next: switch without losing files →"]
angles=[-2.5,2,-2,2.5,-1.8]
for k,s in enumerate(swaps):
    x0=(k+2)*W
    pill=f"SWAP {k+1:02d}"; pw=d.textlength(pill,font=f(IB,30))+44
    d.rounded_rectangle((x0+70,170,x0+70+pw,224),27,fill=MINT); d.text((x0+92,180),pill,font=f(IB,30),fill=INK)
    d.text((x0+90+pw,180),f"{s['paid']}  →  {s['free']}",font=f(IB,30),fill=MUTED)
    FH=f(IB,88)
    d.text((x0+70,250),s['l1'][0],font=FH,fill=INK)
    w=hl(x0+70,348,s['l2'][0],FH,pad=6); d.text((x0+70+w+24,348),s['l2'][1],font=FH,fill=MUTED)
    im=Image.open(s['img']).convert('RGBA')
    if 'crop' in s: im=im.crop(s['crop'])
    sc=min(900/im.width,s.get('mh',370)/im.height); im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
    PADY=s.get('pady',70)
    c=shadow_card(im.width+24,im.height+24+2*PADY,r=30); c.alpha_composite(im,(52,52+PADY)); paste_rot(c,angles[k],x0+560,800)
    tag=shadow_card(290,112,r=24,fill=RED); td=ImageDraw.Draw(tag); td.text((66,52),s['paid'].split()[0].upper(),font=f(IB,24),fill=(255,230,230)); td.text((66,80),s['pp'],font=f(IB,40),fill=CARD); paste_rot(tag,7,x0+215,532)
    tag=shadow_card(290,112,r=24,fill=MINT); td=ImageDraw.Draw(tag); td.text((66,52),s['ft'],font=f(IB,24),fill=INK); fv=s.get('fv','FREE $0'); td.text((66,80 if len(fv)<9 else 86),fv,font=f(IB,40 if len(fv)<9 else 30),fill=INK); paste_rot(tag,-6,x0+880,1045)
    # body + catch
    yb=1092
    words=s['body'].split(); lines=[]; cur=""
    for wd in words:
        t=(cur+" "+wd).strip()
        if d.textlength(t,font=f(IM,30))>620: lines.append(cur); cur=wd
        else: cur=t
    lines.append(cur)
    for ln in lines: d.text((x0+70,yb),ln,font=f(IM,30),fill=INK); yb+=40
    d.text((x0+70,1268),s['catch'],font=f(IB,27),fill=RED)
    d.text((x0+70,1306),s['src'],font=f(IM,20),fill=MUTED)

# ---------- slide 8: switch safely (3 tilted sticky notes + WEEK 1 stamp)
x0=7*W
d.text((x0+70,170),"BEFORE YOU CANCEL",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"Free isn't identical.",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,305),"Switch in ",font=f(IB,80),fill=MUTED); xx+=d.textlength("Switch in ",font=f(IB,80)); w=hl(xx,305,"3 steps.",f(IB,80),pad=6)
notes=[("1","Try the free twin","for one full week",(255,245,200)),("2","Export your files","docs, videos, PDFs",(214,250,238)),("3","Then cancel","before the renewal date",(255,225,225))]
for k,(n,a,b,col) in enumerate(notes):
    c=shadow_card(600,190,r=20,fill=col); cd=ImageDraw.Draw(c)
    cd.ellipse((66,66,136,136),fill=INK); cd.text((101-cd.textlength(n,font=f(IB,40))/2,76),n,font=f(IB,40),fill=MINT)
    cd.text((166,70),a,font=f(IB,44),fill=INK); cd.text((166,130),b,font=f(IM,32),fill=MUTED)
    paste_rot(c,[-3,2.5,-2][k],x0+420+(k%2)*60,560+k*215)
st=Image.new("RGBA",(260,260),(0,0,0,0)); sd=ImageDraw.Draw(st); sd.ellipse((8,8,252,252),fill=INK); sd.ellipse((22,22,238,238),outline=MINT,width=5)
for txt,yy,fs in (("1 WEEK",62,56),("TEST",140,56)):
    ft=f(AN,fs); sd.text((130-sd.textlength(txt,font=ft)/2,yy),txt,font=ft,fill=MINT)
paste_rot(st,10,x0+900,1000)
d.text((x0+70,1268),"Note: Topaz has a Black Friday sale this week, so its price is lower now.",font=f(IM,24),fill=MUTED)

# ---------- slide 9: end
x0=8*W
d.rounded_rectangle((x0+70,170,x0+450,226),28,fill=MINT); d.text((x0+96,180),"FREE SWAPS · No. 2",font=f(IB,30),fill=INK)
d.text((x0+70,250),"Send this to the",font=f(IB,80),fill=INK)
d.text((x0+70,340),"coworker still paying",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,430),"for ",font=f(IB,80),fill=MUTED); xx+=d.textlength("for ",font=f(IB,80)); hl(xx,430,"Grammarly.",f(IB,80),pad=6)
btn=shadow_card(880,170,r=40,fill=INK); bd=ImageDraw.Draw(btn)
bd.text((80,66),'Comment "AI" for all 5 links',font=f(IB,46),fill=MINT); bd.text((80,130),"We DM every link + our free AI toolkit. Follow first.",font=f(IM,26),fill=(220,224,230))
paste_rot(btn,-2,x0+540,700)
nx=shadow_card(820,150,r=30,fill=CARD); nd=ImageDraw.Draw(nx)
nd.text((76,66),"NEXT · FREE SWAPS No. 3",font=f(IB,26),fill=DMINT); nd.text((76,104),"Mon Nov 30, 9:15 AM CT: photo + design apps",font=f(IB,32),fill=INK)
paste_rot(nx,2.5,x0+520,930)
chips=["Harper","Upscayl","Cap","Stirling PDF","Read aloud"]; cx=x0+90
for k,cname in enumerate(chips):
    w=d.textlength(cname,font=f(IB,24))+40
    if cx+w>x0+1010: break
    d.rounded_rectangle((cx,1065,cx+w,1113),24,fill=MINT); d.text((cx+20,1076),cname,font=f(IB,24),fill=INK); cx+=w+14
d.text((x0+70,1268),"📌 Save it for the next renewal email.".replace("📌 ",""),font=f(IB,28),fill=INK)
d.text((x0+70,1306),"Sources: each app's official pricing page, Nov 29, 2026. Not sponsored.",font=f(IM,20),fill=MUTED)

# seams: next chips
for i in range(1,N):
    sx=i*W; c=shadow_card(250,70,r=35,fill=INK); cd=ImageDraw.Draw(c); cd.text((72,58),"next  →",font=f(IB,28),fill=MINT); pan.alpha_composite(c,(sx-300,1120))
pan=pan.convert("RGB")
for i in range(N): pan.crop((i*W,0,(i+1)*W,H)).save(f"{OUT}/s{i+1}.jpg",quality=90)
strip=pan.resize((PW//4,H//4)); strip.save(f"{OUT}/strip.jpg",quality=80)
print("ok")
