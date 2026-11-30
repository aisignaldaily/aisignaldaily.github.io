# Free swaps No. 3 (Adobe -> free twins), OOMPH build, Mon Nov 30 2026 morning. Based on media/2026-11-29-practical/build.py, 8 slides.
# Screenshots (Playwright, Nov 30): pp_editor.png (photopea.com editor), ink_home.png (inkscape.org), p3.png (darktable.org), aff_ui.png (affinity.studio app image, crop of full-page shot).
# Run in the Higgsfield sandbox: fonts at /home/user/cmp/tools/fonts, screenshots in /home/user/fs3, output /home/user/fs3p/s1..s8.jpg
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="/home/user/cmp/tools/fonts/"
def f(n,s): return ImageFont.truetype(F+n,s)
IB,IM,AN="Inter-Bold.otf","Inter-Medium.otf","Anton-Regular.ttf"
W,H=1080,1350; N=8; PW=W*N
BG=(245,243,238); INK=(16,19,24); MUTED=(110,114,122); MINT=(61,245,200); DMINT=(0,140,108); RED=(214,64,64); CARD=(255,255,255)
OUT="/home/user/fs3p"; os.makedirs(OUT,exist_ok=True)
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
    t=f"{i+1}/8"; d.rounded_rectangle((x0+W-150,72,x0+W-70,118),23,fill=(230,227,219)); d.text((x0+W-136,80),t,font=f(IB,26),fill=INK)

# ---------- slide 1 cover: Adobe receipt stack + $0 TWINS stamp
d.rounded_rectangle((70,170,450,226),28,fill=MINT); d.text((96,180),"FREE SWAPS · No. 3",font=f(IB,30),fill=INK)
F1=f(IB,100)
d.text((70,250),"Photoshop:",font=F1,fill=INK)
d.text((70,358),"$276 a year.",font=F1,fill=RED)
xx=70; d.text((xx,466),"Its free swap: ",font=F1,fill=MUTED); xx+=d.textlength("Its free swap: ",font=F1); hl(xx,466,"$0",F1)
d.text((70,596),"4 Adobe apps, 4 free swaps.",font=f(IB,44),fill=INK)
apps=[("Photoshop","275.88"),("Illustrator","275.88"),("Lightroom","143.88"),("InDesign","275.88")]
angs=[-4,3,-3,2.5]
for k,(a,pr) in enumerate(apps):
    c=shadow_card(600,92,r=24); cd=ImageDraw.Draw(c)
    cd.text((72,62),a,font=f(IB,34),fill=INK)
    t=f"${pr}/yr"; tw=cd.textlength(t,font=f(IB,34)); tx=640-34-tw; cd.text((tx,66),t,font=f(IB,34),fill=RED); cd.line((tx-6,90,tx+tw+6,86),fill=RED,width=5)
    paste_rot(c,angs[k],380+(k%2)*30,722+k*98)
c=shadow_card(600,80,r=22,fill=INK); cd=ImageDraw.Draw(c); cd.text((72,60),"Bought one by one:",font=f(IM,30),fill=(220,224,230)); t="$971.52/yr"; cd.text((640-34-cd.textlength(t,font=f(IB,34)),56),t,font=f(IB,34),fill=MINT)
paste_rot(c,-1.5,395,1108)
st=Image.new("RGBA",(280,280),(0,0,0,0)); sd=ImageDraw.Draw(st); sd.ellipse((8,8,272,272),fill=MINT); sd.ellipse((22,22,258,258),outline=INK,width=5)
for txt,yy,fs in (("$0",50,120),("SWAPS",186,40)):
    ft=f(AN,fs); sd.text((140-sd.textlength(txt,font=ft)/2,yy),txt,font=ft,fill=INK)
paste_rot(st,-12,880,860)
d.text((70,1266),"US prices, annual plan billed monthly. Checked Nov 30, 2026.",font=f(IM,24),fill=MUTED)
d.text((70,1300),"Need all 4? Adobe's all-apps plan is $69.99/mo. Check it first.",font=f(IM,24),fill=MUTED)

# ---------- slide 2 menu
x0=W
d.text((x0+70,170),"THE BILL · CHECKED NOV 30",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"Each Adobe app",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,305),"has a ",font=f(IB,80),fill=MUTED); xx+=d.textlength("has a ",font=f(IB,80)); w=hl(xx,305,"free",f(IB,80),pad=6); d.text((xx+w+18,305),"swap.",font=f(IB,80),fill=MUTED)
twins=[("Photoshop","275.88","Photopea","free · in your browser"),("Illustrator","275.88","Inkscape","free · open-source"),("Lightroom","143.88","darktable","free · open-source"),("InDesign","275.88","Affinity","free · from Canva")]
y=470
for k,(a,pr,b,fb) in enumerate(twins):
    c=shadow_card(940,110,r=26); cd=ImageDraw.Draw(c)
    cd.text((70,70),f"{k+1:02d}",font=f(IB,26),fill=MUTED)
    cd.text((120,52),a,font=f(IB,34),fill=INK); cd.text((120,94),f"${pr}/yr",font=f(IB,26),fill=RED)
    cd.text((540,60),"→",font=f(IB,40),fill=INK)
    cd.text((610,52),b,font=f(IB,34),fill=INK)
    cd.text((610,94),fb,font=f(IB,24),fill=DMINT)
    pan.alpha_composite(c,(x0+30,y-40)); y+=136
d.text((x0+70,1020),"Yes, your PSD files open free in your browser.",font=f(IM,30),fill=INK)
d.text((x0+70,1066),"Swap 04 replaces 3 Adobe apps at once →",font=f(IB,32),fill=INK)

# ---------- slides 3-6 swaps
swaps=[
 dict(paid="Photoshop",free="Photopea",pp="$275.88/yr",l1="Photo edits?",l2=("Photopea","in a browser."),
      img="/home/user/fs3/pp_editor.png",crop=(300,190,940,560),ft="PHOTOPEA",
      body="Free online editor. Opens and saves PSD files, runs on your device, no install.",
      catch="Catch: the free version shows ads (Premium removes them).",src="Screenshot: Photopea's editor, photopea.com"),
 dict(paid="Illustrator",free="Inkscape",pp="$275.88/yr",l1="Logos + flyers?",l2=("Inkscape","draws free."),
      img="/home/user/fs3/ink_home.png",crop=(128,642,1060,862),ft="INKSCAPE",
      body="Free, open-source vector editor for logos, icons and flyers.",
      catch="Catch: different menus, so give yourself a learning week.",src="Screenshot: Inkscape's official site, inkscape.org"),
 dict(paid="Lightroom",free="darktable",pp="$143.88/yr",l1="Raw photos?",l2=("darktable","edits free."),
      img="/home/user/fs3/p3.png",crop=(260,600,955,775),ft="DARKTABLE",
      body="Free, open-source raw photo editor. Your originals stay untouched.",
      catch="Catch: no cloud sync; Lightroom edits don't carry over.",src="Screenshot: darktable's lighttable, darktable.org"),
 dict(paid="InDesign",free="Affinity",pp="$275.88/yr",l1="Layout, photo, vector:",l2=("Affinity","does all 3."),
      img="/home/user/fs3/aff_ui.png",crop=(0,0,1280,640),ft="AFFINITY",
      body="Free from Canva. Opens PSD, AI and IDML files. Mac, Windows, iPad.",
      catch="Catch: needs a free Canva account; AI tools need paid Canva.",src="Screenshot: Affinity's app, from affinity.studio"),
]
angles=[-2.5,2,-2,2.5]
for k,s in enumerate(swaps):
    x0=(k+2)*W
    pill=f"SWAP {k+1:02d}"; pw=d.textlength(pill,font=f(IB,30))+44
    d.rounded_rectangle((x0+70,170,x0+70+pw,224),27,fill=MINT); d.text((x0+92,180),pill,font=f(IB,30),fill=INK)
    d.text((x0+90+pw,180),f"{s['paid']}  →  {s['free']}",font=f(IB,30),fill=MUTED)
    FH=f(IB,84)
    d.text((x0+70,250),s['l1'],font=FH,fill=INK)
    w=hl(x0+70,348,s['l2'][0],FH,pad=6); d.text((x0+70+w+24,348),s['l2'][1],font=FH,fill=MUTED)
    im=Image.open(s['img']).convert('RGBA').crop(s['crop'])
    sc=min(880/im.width,360/im.height); im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
    PADY=max(30,(400-im.height)//2)
    c=shadow_card(im.width+24,im.height+24+2*PADY,r=30); c.alpha_composite(im,(52,52+PADY)); paste_rot(c,angles[k],x0+560,790)
    tag=shadow_card(290,112,r=24,fill=RED); td=ImageDraw.Draw(tag); td.text((66,52),s['paid'].upper(),font=f(IB,24),fill=(255,230,230)); td.text((66,80),s['pp'],font=f(IB,36),fill=CARD); paste_rot(tag,7 if k%2==0 else -7,x0+215 if k%2==0 else x0+865,540)
    tag=shadow_card(290,112,r=24,fill=MINT); td=ImageDraw.Draw(tag); td.text((66,52),s['ft'],font=f(IB,24),fill=INK); td.text((66,80),"FREE $0",font=f(IB,40),fill=INK); paste_rot(tag,-6 if k%2==0 else 6,x0+880 if k%2==0 else x0+215,1045 if k%2==0 else 1010)
    yb=1092; words=s['body'].split(); lines=[]; cur=""
    for wd in words:
        t=(cur+" "+wd).strip()
        if d.textlength(t,font=f(IM,30))>620: lines.append(cur); cur=wd
        else: cur=t
    lines.append(cur)
    for ln in lines: d.text((x0+70,yb),ln,font=f(IM,30),fill=INK); yb+=40
    d.text((x0+70,1268),s['catch'],font=f(IB,27),fill=RED)
    d.text((x0+70,1306),s['src'],font=f(IM,20),fill=MUTED)

# ---------- slide 7: switch safely (save slide)
x0=6*W
d.text((x0+70,170),"SAVE THIS · BEFORE YOU CANCEL",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"Free isn't identical.",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,305),"Switch in ",font=f(IB,80),fill=MUTED); xx+=d.textlength("Switch in ",font=f(IB,80)); w=hl(xx,305,"3 steps.",f(IB,80),pad=6)
notes=[("1","Try the free swap","for one full week",(255,245,200)),("2","Open your old files","PSD, AI or IDML files",(214,250,238)),("3","Then cancel Adobe","before your renewal date",(255,225,225))]
for k,(n,a,b,col) in enumerate(notes):
    c=shadow_card(620,190,r=20,fill=col); cd=ImageDraw.Draw(c)
    cd.ellipse((66,66,136,136),fill=INK); cd.text((101-cd.textlength(n,font=f(IB,40))/2,76),n,font=f(IB,40),fill=MINT)
    cd.text((166,70),a,font=f(IB,44),fill=INK); cd.text((166,130),b,font=f(IM,32),fill=MUTED)
    paste_rot(c,[-3,2.5,-2][k],x0+420+(k%2)*60,560+k*215)
st=Image.new("RGBA",(260,260),(0,0,0,0)); sd=ImageDraw.Draw(st); sd.ellipse((8,8,252,252),fill=INK); sd.ellipse((22,22,238,238),outline=MINT,width=5)
for txt,yy,fs in (("1 WEEK",62,56),("TEST",140,56)):
    ft=f(AN,fs); sd.text((130-sd.textlength(txt,font=ft)/2,yy),txt,font=ft,fill=MINT)
paste_rot(st,10,x0+905,1000)
d.text((x0+70,1268),"Tip: Adobe's Photography plan (Photoshop + Lightroom)",font=f(IM,24),fill=MUTED)
d.text((x0+70,1302),"is $19.99/mo on the annual plan, cheaper than both apart.",font=f(IM,24),fill=MUTED)

# ---------- slide 8: end
x0=7*W
d.rounded_rectangle((x0+70,170,x0+450,226),28,fill=MINT); d.text((x0+96,180),"FREE SWAPS · No. 3",font=f(IB,30),fill=INK)
d.text((x0+70,250),"Send this to the",font=f(IB,80),fill=INK)
d.text((x0+70,340),"friend paying Adobe",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,430),"just to make ",font=f(IB,80),fill=MUTED); xx+=d.textlength("just to make ",font=f(IB,80)); hl(xx,430,"flyers.",f(IB,80),pad=6)
btn=shadow_card(880,170,r=40,fill=INK); bd=ImageDraw.Draw(btn)
bd.text((80,66),'Comment "AI" for all 4 links',font=f(IB,46),fill=MINT); bd.text((80,130),"We DM every link + our free AI toolkit. Follow first.",font=f(IM,26),fill=(220,224,230))
paste_rot(btn,-2,x0+540,700)
nx=shadow_card(820,150,r=30,fill=CARD); nd=ImageDraw.Draw(nx)
nd.text((76,66),"NEXT · FREE SWAPS No. 4",font=f(IB,26),fill=DMINT); nd.text((76,104),"Wed Dec 2, 9:15 AM CT: video + audio apps",font=f(IB,32),fill=INK)
paste_rot(nx,2.5,x0+520,930)
chips=["Photopea","Inkscape","darktable","Affinity"]; cx=x0+90
for k,cname in enumerate(chips):
    w=d.textlength(cname,font=f(IB,24))+40
    d.rounded_rectangle((cx,1065,cx+w,1113),24,fill=MINT); d.text((cx+20,1076),cname,font=f(IB,24),fill=INK); cx+=w+14
d.text((x0+70,1268),"Save it for your next Adobe renewal email.",font=f(IB,28),fill=INK)
d.text((x0+70,1306),"Sources: adobe.com plans page + each free app's official site, Nov 30, 2026. Not sponsored.",font=f(IM,20),fill=MUTED)

# seams: next chips
for i in range(1,N):
    sx=i*W; lab={3:"logos next →",4:"raw photos next →",5:"3-in-1 next →",6:"3 steps next →"}.get(i,"next  →"); fz=f(IB,26 if i in (3,4,5,6) else 28)
    tw=int(d.textlength(lab,font=fz)); cw=max(250,tw+64); c=shadow_card(cw,70,r=35,fill=INK); cd=ImageDraw.Draw(c); cd.text((40+(cw-tw)//2,59),lab,font=fz,fill=MINT); pan.alpha_composite(c,(sx-cw-50,1120))
pan=pan.convert("RGB")
for i in range(N): pan.crop((i*W,0,(i+1)*W,H)).save(f"{OUT}/s{i+1}.jpg",quality=90)
strip=pan.resize((PW//4,H//4)); strip.save(f"{OUT}/strip.jpg",quality=80)
print("ok")
