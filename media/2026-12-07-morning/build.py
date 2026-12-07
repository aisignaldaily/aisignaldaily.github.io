# Free swaps No. 7 (Microsoft 365 -> free Word/Excel/PowerPoint), Mon Dec 7 2026 morning. Based on media/2026-12-06-morning/build.py, 8 slides, paper theme, connected line.
# Images: official pages fetched with Playwright in the Higgsfield sandbox Dec 7 (scale 1.5 at 1440 wide), cropped (no logos/people):
#  c_msweb = microsoft.com free-office-online-for-the-web hero text; c_gdocs = workspace.google.com/products/docs hero headline (cropped below the product name/icon);
#  c_lo = libreoffice.org/discover/libreoffice Writer window; c_mscmp = microsoft.com compare page, Personal price block (crop 90,1060,690,1270).
# Run in the Higgsfield sandbox: fonts /home/user/cmp7/tools/fonts, images /home/user/fs7, output /home/user/fs7p/s1..s8.jpg
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="/home/user/cmp7/tools/fonts/"
def f(n,s): return ImageFont.truetype(F+n,s)
IB,IM,AN="Inter-Bold.otf","Inter-Medium.otf","Anton-Regular.ttf"
W,H=1080,1350; N=8; PW=W*N
BG=(245,243,238); INK=(16,19,24); MUTED=(110,114,122); MINT=(61,245,200); DMINT=(0,140,108); RED=(214,64,64); CARD=(255,255,255)
IMG="/home/user/fs7/"; OUT="/home/user/fs7p"; os.makedirs(OUT,exist_ok=True)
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

def doc_card(w,h):
    c=shadow_card(w,h,r=20,fill=CARD); cd=ImageDraw.Draw(c); X=40+50; Y=40+46
    cd.rounded_rectangle((X,Y,X+250,Y+46),12,fill=(232,238,250)); cd.text((X+18,Y+8),"Letter.docx",font=f(IB,26),fill=(40,70,140))
    cd.text((X,Y+80),"Dear Mr. Lopez,",font=f(IB,32),fill=INK)
    for j,wd in enumerate([0.92,0.85,0.95,0.6,0.88,0.7]):
        yy=Y+140+j*40; cd.rounded_rectangle((X,yy,X+int((w-110)*wd),yy+14),7,fill=(222,220,214))
    yy=Y+140+6*40+8; cd.text((X,yy),"Thank you,",font=f(IM,28),fill=MUTED)
    return c

# ---------- slide 1 cover
d.rounded_rectangle((70,170,450,226),28,fill=MINT); d.text((96,180),"FREE SWAPS · No. 7",font=f(IB,30),fill=INK)
F1=f(IB,88)
d.text((70,250),"Microsoft gives you",font=F1,fill=INK)
xx=70; d.text((xx,348),"Word for",font=F1,fill=INK); xx+=d.textlength("Word for ",font=F1); w=hl(xx,348,"$0.",F1)
d.text((70,452),"Your renewal: $99.99/yr.",font=f(IB,56),fill=RED)
paste_rot(doc_card(560,470),-5,360,850)
paste_rot(stamp("$0","ON THE WEB",210,INK,MINT,MINT,86,22,34,136),-14,560,670)
paste_rot(robot(0.42),8,700,1095)
for k,(a,p_,yy,ang) in enumerate([("365 PERSONAL","$99.99/yr",660,6),("365 FAMILY","$129.99/yr",820,-5),("365 PREMIUM","$199.99/yr",980,5)]):
    paste_rot(price_tag(a,p_),ang,880,yy)
d.text((70,1265),"Regular US prices, billed yearly (first-year promo right now: Personal $69.99,",font=f(IM,22),fill=MUTED)
d.text((70,1297),"Premium $139.99). microsoft.com, checked Dec 7, 2026. Not sponsored.",font=f(IM,22),fill=MUTED)

# ---------- slide 2 menu
x0=W
d.text((x0+70,170),"THE BILL · CHECKED DEC 7",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"Renewing just to type?",font=f(IB,74),fill=INK)
xx=x0+70; d.text((xx,300),"3 ",font=f(IB,74),fill=MUTED); xx+=d.textlength("3 ",font=f(IB,74)); w=hl(xx,300,"free",f(IB,74),pad=6); d.text((xx+w+18,300),"swaps.",font=f(IB,74),fill=MUTED)
paste_rot(img_card(IMG+"c_mscmp.jpg",470,155,minpad=18),-2,x0+320,505)
for k,(a,pr_) in enumerate([("365 Family","$129.99/yr"),("365 Premium","$199.99/yr")]):
    c=shadow_card(250,110,r=26); cd=ImageDraw.Draw(c); cd.text((64,54),a,font=f(IB,24),fill=INK); cd.text((64,88),pr_,font=f(IB,32),fill=RED)
    paste_rot(c,[2,-2][k],x0+700+k*215,500)
rows=[("Just need Word + Excel?","01"),("Share docs with your family?","02"),("Offline, no account at all?","03")]
y=690
for k,(a,n) in enumerate(rows):
    c=shadow_card(940,96,r=24); cd=ImageDraw.Draw(c)
    cd.text((70,64),n,font=f(IB,26),fill=MUTED); cd.text((124,58),a,font=f(IB,34),fill=INK)
    cd.text((720,56),"→",font=f(IB,40),fill=INK); cd.rounded_rectangle((790,54,920,110),20,fill=MINT); cd.text((838,52),"?",font=f(IB,46),fill=INK)
    pan.alpha_composite(c,(x0+30,y-40)); y+=118
d.text((x0+70,1052),"All 3 answers cost $0. Swipe →",font=f(IB,32),fill=INK)
d.text((x0+70,1270),"For the parent paying $99.99 a year to write a few letters.",font=f(IB,22),fill=MUTED)
d.text((x0+70,1300),"Price card: Microsoft 365 compare page, microsoft.com, Dec 7, 2026.",font=f(IM,20),fill=MUTED)

# ---------- slides 3-5 swaps
swaps=[
 dict(free="Word for the web",l1="Just Word + Excel?",l2=("Microsoft:","$0."),img="c_msweb.jpg",ft="365 FOR THE WEB",pill="SWAP 01",mw=760,mh=470,vs=("365 PERSONAL","$99.99/yr"),
      body="Word, Excel and PowerPoint in your browser, free with a Microsoft account. 5 GB cloud storage.",
      catch="Catch: online only, fewer features; files save to OneDrive.",src="Image: microsoft.com, free Microsoft 365 for the web page"),
 dict(free="Google Docs",l1="Share with family?",l2=("Google Docs:","$0."),img="c_gdocs.jpg",ft="DOCS + SHEETS",pill="SWAP 02",mw=820,mh=400,vs=("365 FAMILY","$129.99/yr"),
      body="Docs, Sheets and Slides, free with a Google account. Opens and edits Word + Excel files.",
      catch="Catch: 15 GB shared with Gmail + Photos; some layouts shift.",src="Image: workspace.google.com, Google Docs page"),
 dict(free="LibreOffice",l1="Offline, no account?",l2=("LibreOffice:","$0."),img="c_lo.jpg",ft="LIBREOFFICE",pill="SWAP 03",mw=860,mh=470,vs=("365 PREMIUM","$199.99/yr"),
      body="Free, open-source desktop apps for Windows, Mac and Linux. Version 26.8.3, Nov 12, 2026.",
      catch="Catch: no cloud storage or AI; complex Word files can shift.",src="Image: LibreOffice Writer, libreoffice.org"),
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
    c=img_card(IMG+s['img'],s['mw'],s['mh'],minpad=24)
    paste_rot(c,angles[k],x0+540,[745,700,770][k])
    vx,vy=[(x0+860,470),(x0+860,915),(x0+885,470)][k]
    paste_rot(price_tag(s["vs"][0],s["vs"][1]),[-6,-7,7][k],vx,vy)
    paste_rot(price_tag(s['ft'],"FREE $0",fill=MINT,namecol=INK,pcol=INK),-6 if k%2==0 else 6,x0+870 if k%2==0 else x0+215,[985,945,1050][k])
    bw=560; words=s['body'].split(); lines=[]; cur=""
    for wd in words:
        t=(cur+" "+wd).strip()
        if d.textlength(t,font=f(IM,30))>bw: lines.append(cur); cur=wd
        else: cur=t
    lines.append(cur)
    bx=x0+70 if k%2==0 else x0+450; yb=1040 if k!=1 else 1010
    if k==1: yb=940+70
    for ln in lines: d.text((bx,yb),ln,font=f(IM,30),fill=INK); yb+=40
    d.text((x0+70,1268),s['catch'],font=f(IB,27),fill=RED)
    d.text((x0+70,1306),s['src'],font=f(IM,20),fill=MUTED)

# ---------- slide 6: fair split (what $99.99 buys vs what free still does)
x0=5*W
d.text((x0+70,170),"FAIR IS FAIR · WHAT YOU GIVE UP",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"What $99.99 buys",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,305),"vs. what's ",font=f(IB,80),fill=MUTED); xx+=d.textlength("vs. what's ",font=f(IB,80)); hl(xx,305,"free.",f(IB,80),pad=6)
L=shadow_card(440,560,r=28,fill=(255,236,236)); ld=ImageDraw.Draw(L)
ld.text((70,70),"PAID ADDS",font=f(IB,26),fill=RED); ld.text((70,104),"$99.99/yr",font=f(IB,52),fill=RED)
for j,tx in enumerate(["Desktop apps","1 TB cloud storage","Copilot AI in the apps","5 devices at once"]):
    ld.text((70,200+j*86),"+ "+tx,font=f(IB,32 if len(tx)<20 else 28),fill=INK)
paste_rot(L,-3,x0+300,720)
R=shadow_card(440,560,r=28,fill=(214,250,238)); rd=ImageDraw.Draw(R)
rd.text((70,70),"FREE STILL DOES",font=f(IB,26),fill=DMINT); rd.text((70,104),"$0",font=f(IB,52),fill=DMINT)
for j,tx in enumerate(["Write + edit docs","Spreadsheets","Slides","Open Word files"]):
    rd.text((70,200+j*86),"✓ "+tx if False else "• "+tx,font=f(IB,32),fill=INK)
paste_rot(R,3,x0+790,720)
d.text((x0+70,1040),"Keep paying if you need the 1 TB, desktop-only",font=f(IB,30),fill=INK)
d.text((x0+70,1080),"features or Copilot. Otherwise, swap.",font=f(IB,30),fill=INK)
d.text((x0+70,1300),"Paid list: Microsoft 365 Personal plan, microsoft.com, Dec 7, 2026.",font=f(IM,20),fill=MUTED)

# ---------- slide 7: pick + switch (save slide)
x0=6*W
d.text((x0+70,170),"SAVE THIS · PICK + SWITCH SAFELY",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"Which free one",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,305),"fits ",font=f(IB,80),fill=MUTED); xx+=d.textlength("fits ",font=f(IB,80)); hl(xx,305,"your week?",f(IB,80),pad=6)
notes=[("Same Word + Excel","Word for the web",(228,232,255)),("Family shares docs","Google Docs",(214,250,238)),("No internet, no account","LibreOffice",(255,245,200)),("Need desktop apps","Office Home 2024",(255,225,225))]
for k,(a,b,col) in enumerate(notes):
    c=shadow_card(440,130,r=20,fill=col); cd=ImageDraw.Draw(c)
    cd.text((66,58),a,font=f(IM,28),fill=MUTED); cd.text((66,96),"→ "+b,font=f(IB,36 if len(b)<17 else 32),fill=INK)
    paste_rot(c,[-2.5,2,1.5,-2][k],x0+290+(k%2)*500,520+(k//2)*165)
ck=shadow_card(940,330,r=26,fill=CARD); cd=ImageDraw.Draw(ck)
cd.text((70,58),"SWITCH SAFELY IN 4 STEPS",font=f(IB,24),fill=DMINT)
for j,tx in enumerate(["1. Check your OneDrive: free is 5 GB","2. Move extra files out first","3. Open 1 key file in the free app"]):
    cd.text((70,100+j*56),tx,font=f(IB,32),fill=INK)
cd.text((70,268),"4. Turn off auto-renew before renewal day",font=f(IB,32),fill=RED)
paste_rot(ck,1,x0+540,1000)
d.text((x0+70,1268),"Office Home 2024 = $179.99 once, desktop apps, no subscription.",font=f(IM,22),fill=MUTED)
d.text((x0+70,1300),"Microsoft 365 renews at the regular price unless you cancel (microsoft.com).",font=f(IM,22),fill=MUTED)

# ---------- slide 8: end
x0=7*W
d.rounded_rectangle((x0+70,170,x0+450,226),28,fill=MINT); d.text((x0+96,180),"FREE SWAPS · No. 7",font=f(IB,30),fill=INK)
d.text((x0+70,250),"Send this to the",font=f(IB,80),fill=INK)
d.text((x0+70,340),"parent paying",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,430),"$99.99 for ",font=f(IB,80),fill=MUTED); xx+=d.textlength("$99.99 for ",font=f(IB,80)); hl(xx,430,"letters.",f(IB,80),pad=6)
btn=shadow_card(880,170,r=40,fill=INK); bd=ImageDraw.Draw(btn)
bd.text((80,66),'Comment "AI" for all 3 links',font=f(IB,46),fill=MINT); bd.text((80,130),"We DM every link + our free AI toolkit. Follow first.",font=f(IM,26),fill=(220,224,230))
paste_rot(btn,-2,x0+540,700)
nx=shadow_card(840,150,r=30,fill=CARD); nd=ImageDraw.Draw(nx)
nd.text((76,66),"NEXT · FREE SWAPS No. 8",font=f(IB,26),fill=DMINT); nd.text((76,104),"Wed Dec 9, 9:15 AM CT: PDF apps",font=f(IB,32),fill=INK)
paste_rot(nx,2.5,x0+520,930)
paste_rot(robot(0.5),-6,x0+905,960)
chips=["Word for the web","Google Docs","LibreOffice"]; cx=x0+90
for k,cname in enumerate(chips):
    w=d.textlength(cname,font=f(IB,24))+40
    d.rounded_rectangle((cx,1065,cx+w,1113),24,fill=MINT); d.text((cx+20,1076),cname,font=f(IB,24),fill=INK); cx+=w+14
d.text((x0+70,1268),"Save it for your next Microsoft 365 renewal email.",font=f(IB,28),fill=INK)
d.text((x0+70,1306),"Sources: microsoft.com, Google, libreoffice.org official pages, Dec 7, 2026.",font=f(IM,20),fill=MUTED)

labs={1:"3 swaps next →",2:"Microsoft's own next →",3:"the family one next →",4:"the offline one next →",5:"what you give up next →",6:"pick + switch next →",7:"links + what's next →"}
for i in range(1,N):
    sx=i*W; lab=labs[i]; fz=f(IB,26)
    tw=int(d.textlength(lab,font=fz)); cw=max(250,tw+64); c=shadow_card(cw,70,r=35,fill=INK); cd=ImageDraw.Draw(c); cd.text((40+(cw-tw)//2,59),lab,font=fz,fill=MINT); pan.alpha_composite(c,(sx-cw-50,1120))
pan=pan.convert("RGB")
for i in range(N):
    pan.crop((i*W,0,(i+1)*W,H)).save(f"{OUT}/s{i+1}.jpg",quality=90)
    pan.crop((i*W,0,(i+1)*W,H)).save(f"{OUT}/r{i+1}.jpg",quality=72)
pan.resize((PW//4,H//4)).save(f"{OUT}/strip.jpg",quality=80)
print("ok")
