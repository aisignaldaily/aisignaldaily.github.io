# OOMPH redesign of Free swaps No. 2, slides 1-3 (Nov 29, Raheel: "where is the oomph?").
# Connected panorama: one mint signal line + numbered nodes across all slides, "next" chips at the seams,
# receipt-stack cover with a "$0 TWINS" stamp, menu slide 2, swap slide with a big real product image + tilted price tags.
# Run in the Higgsfield sandbox (fonts from a repo clone at /home/user/cmp, screenshots in /home/user/fs2).
# Extend the same pattern to slides 4-9 (one swap per slide, same layout, tags + big product image), then the end card.
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="/home/user/cmp/tools/fonts/"
def f(n,s): return ImageFont.truetype(F+n,s)
IB,IM,AN="Inter-Bold.otf","Inter-Medium.otf","Anton-Regular.ttf"
W,H=1080,1350; N=3; PW=W*N
BG=(245,243,238); INK=(16,19,24); MUTED=(120,124,132); MINT=(61,245,200); DMINT=(0,150,115); RED=(214,64,64); CARD=(255,255,255)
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
# signal line
pts=[(x,1215+28*math.sin(x/170.0)) for x in range(0,PW,4)]
glow=Image.new("RGBA",(PW,H),(0,0,0,0)); gd=ImageDraw.Draw(glow); gd.line(pts,fill=MINT+(140,),width=26); glow=glow.filter(ImageFilter.GaussianBlur(14)); pan.alpha_composite(glow)
d=ImageDraw.Draw(pan); d.line(pts,fill=DMINT,width=7)
for i in range(N):
    cx=i*W+W//2; cy=1215+28*math.sin(cx/170.0)
    d.ellipse((cx-30,cy-30,cx+30,cy+30),fill=INK); t=f"{i+1:02d}"; ft=f(IB,24); d.text((cx-d.textlength(t,font=ft)/2,cy-15),t,font=ft,fill=MINT)
for i in range(N):
    x0=i*W
    d.rounded_rectangle((x0+70,70,x0+120,120),12,fill=INK); d.text((x0+80,78),"((·))",font=f(IB,14),fill=MINT)
    d.text((x0+135,72),"AI Signal Daily",font=f(IB,28),fill=INK); d.text((x0+135,104),"@aisignaldaily.news",font=f(IM,20),fill=MUTED)
    t=f"{i+1}/9"; d.rounded_rectangle((x0+W-150,72,x0+W-70,118),23,fill=(230,227,219)); d.text((x0+W-136,80),t,font=f(IB,26),fill=INK)
# slide 1 cover
d.rounded_rectangle((70,170,450,226),28,fill=MINT); d.text((96,180),"FREE SWAPS · No. 2",font=f(IB,30),fill=INK)
F1=f(IB,104)
d.text((70,250),"You pay",font=F1,fill=INK)
x=70+d.textlength("You pay ",font=F1); w=d.textlength("$732",font=F1); d.rectangle((x-8,268,x+w+8,358),fill=MINT); d.text((x,250),"$732",font=F1,fill=INK)
d.text((70,362),"a year for these.",font=F1,fill=MUTED)
d.text((70,490),"All 5 have a free twin.",font=f(IB,46),fill=INK)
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
# slide 2 menu
x0=W
d.text((x0+70,170),"THE BILL · CHECKED NOV 29",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"Paying for even one?",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,305),"It has a ",font=f(IB,80),fill=MUTED); xx+=d.textlength("It has a ",font=f(IB,80)); w=d.textlength("free",font=f(IB,80)); d.rectangle((xx-6,322,xx+w+6,392),fill=MINT); d.text((xx,305),"free",font=f(IB,80),fill=INK); d.text((xx+w+14,305),"twin.",font=f(IB,80),fill=MUTED)
twins=[("Grammarly",144,"Harper","Free"),("Topaz",149,"Upscayl","Free"),("Loom",180,"Cap","Free: personal"),("Smallpdf",120,"Stirling PDF","Free plan"),("Speechify",139,"Edge Read aloud","Free")]
y=450
for k,(a,pr,b,fb) in enumerate(twins):
    c=shadow_card(940,104,r=26); cd=ImageDraw.Draw(c)
    cd.text((70,66),f"{k+1:02d}",font=f(IB,26),fill=MUTED)
    cd.text((120,60),a,font=f(IB,34),fill=INK); t=f"${pr}/yr"; tx=120+cd.textlength(a+"  ",font=f(IB,34)); cd.text((tx,66),t,font=f(IB,28),fill=RED)
    cd.text((560,58),"→",font=f(IB,40),fill=INK)
    cd.text((620,50),b,font=f(IB,32),fill=INK)
    cd.text((620,90),fb.lower() if fb!="Free" else "free",font=f(IB,22),fill=DMINT)
    pan.alpha_composite(c,(x0+30,y-40)); y+=126
# slide 3 swap
x0=2*W
d.rounded_rectangle((x0+70,170,x0+250,224),27,fill=MINT); d.text((x0+92,180),"SWAP 01",font=f(IB,30),fill=INK)
d.text((x0+270,180),"Topaz Gigapixel  →  Upscayl",font=f(IB,30),fill=MUTED)
d.text((x0+70,250),"Small photo?",font=f(IB,92),fill=INK)
xx=x0+70; w=d.textlength("Upscayl",font=f(IB,92)); d.rectangle((xx-6,365,xx+w+6,448),fill=MINT); d.text((xx,348),"Upscayl",font=f(IB,92),fill=INK); d.text((xx+w+20,348),"16x bigger.",font=f(IB,92),fill=MUTED)
ui=Image.open("/home/user/fs2/ui_upscayl.png").convert("RGBA"); ui=ui.resize((900,int(900*ui.height/ui.width)))
c=shadow_card(ui.width+24,ui.height+24,r=30); c.alpha_composite(ui,(52,52)); paste_rot(c,-2.5,x0+560,800)
tag=shadow_card(300,130,r=26,fill=RED); td=ImageDraw.Draw(tag); td.text((70,58),"TOPAZ",font=f(IB,28),fill=(255,230,230)); td.text((70,92),"$149/yr",font=f(IB,44),fill=CARD); paste_rot(tag,8,x0+230,560)
tag=shadow_card(300,130,r=26,fill=MINT); td=ImageDraw.Draw(tag); td.text((70,58),"UPSCAYL",font=f(IB,28),fill=INK); td.text((70,92),"FREE $0",font=f(IB,44),fill=INK); paste_rot(tag,-7,x0+870,1060)
d.text((x0+70,1290),"Catch: runs on your computer, needs a Vulkan graphics card.",font=f(IM,24),fill=MUTED)
for i in range(1,N):
    sx=i*W; c=shadow_card(250,70,r=35,fill=INK); cd=ImageDraw.Draw(c); cd.text((72,58),"next  →",font=f(IB,28),fill=MINT); pan.alpha_composite(c,(sx-300,1080))
pan=pan.convert("RGB")
for i in range(N): pan.crop((i*W,0,(i+1)*W,H)).save(f"/home/user/oomph/s{i+1}.jpg",quality=90)
