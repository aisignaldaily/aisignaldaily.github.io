# Free swaps No. 6 (invoice apps), Sun Dec 6 2026 morning. Based on media/2026-12-04-morning/build.py, 8 slides, paper theme, connected line.
# Images: see image prep below (official pages, fetched with Playwright in the Higgsfield sandbox, Dec 4).
# Run in the Higgsfield sandbox: fonts at /home/user/cmp/tools/fonts, images in /home/user/fs5, output /home/user/fs5p/s1..s8.jpg
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="/home/user/cmp6/tools/fonts/"
def f(n,s): return ImageFont.truetype(F+n,s)
IB,IM,AN="Inter-Bold.otf","Inter-Medium.otf","Anton-Regular.ttf"
W,H=1080,1350; N=8; PW=W*N
BG=(245,243,238); INK=(16,19,24); MUTED=(110,114,122); MINT=(61,245,200); DMINT=(0,140,108); RED=(214,64,64); CARD=(255,255,255)
IMG="/home/user/fs6/"; OUT="/home/user/fs6p"; os.makedirs(OUT,exist_ok=True)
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

# --- image prep (official pages, fetched with Playwright in the Higgsfield sandbox, Dec 6, scale 1.5 at 1440 wide):
# wave_p = waveapps.com/invoicing hero (New Invoice editor; bill-to demo name blurred); zoho_p = zoho.com/us/invoice phone app screen (demo name blurred, no hand);
# square_p = squareup.com/us/en/invoices iPad invoice list (customer names blurred); ninja_p = invoiceninja.com Free plan card
def prep(name,box,blurs,out):
    im=Image.open(IMG+name).convert("RGB").crop(box)
    for b in blurs: im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(12)),b[:2])
    im.save(IMG+out)
prep("wave_p.png",(1175,196,2039,1053),[(209,496,600,640),(125,110,280,190)],"wave_c.png")
prep("zoho_p.png",(905,1613,1276,2329),[(20,115,300,180)],"zoho_c.png")
prep("square_p.png",(506,918,1647,1782),[(330,390,640,800)],"square_c.png")
prep("ninja_p.png",(186,884,614,1430),[],"ninja_c.png")
WAV=(IMG+"wave_c.png",None); ZOH=(IMG+"zoho_c.png",None); SQR=(IMG+"square_c.png",None); NIN=(IMG+"ninja_c.png",None)

def invoice_card(w,h):
    c=shadow_card(w,h,r=20,fill=CARD); cd=ImageDraw.Draw(c); X=40+50; Y=40+50
    cd.text((X,Y),"INVOICE",font=f(AN,64),fill=INK); cd.text((X+w-330,Y+14),"No. 0042",font=f(IB,30),fill=MUTED)
    cd.text((X,Y+100),"Bill to: Your client",font=f(IM,28),fill=MUTED)
    for j,(a,b) in enumerate([("Kitchen repair","$420"),("Parts","$85"),("Call-out","$60")]):
        yy=Y+170+j*62; cd.line((X,yy-12,X+w-100,yy-12),fill=(232,230,224),width=2)
        cd.text((X,yy),a,font=f(IM,32),fill=INK); cd.text((X+w-100-cd.textlength(b,font=f(IB,32)),yy),b,font=f(IB,32),fill=INK)
    yy=Y+170+3*62+10; cd.rectangle((X,yy,X+w-100,yy+70),fill=(240,238,232)); cd.text((X+20,yy+16),"TOTAL",font=f(IB,32),fill=INK); cd.text((X+w-120-cd.textlength("$565",font=f(IB,40)),yy+12),"$565",font=f(IB,40),fill=INK)
    return c

# ---------- slide 1 cover
d.rounded_rectangle((70,170,450,226),28,fill=MINT); d.text((96,180),"FREE SWAPS · No. 6",font=f(IB,30),fill=INK)
F1=f(IB,92)
d.text((70,250),"Sending invoices",font=F1,fill=INK)
xx=70; d.text((xx,350),"costs",font=F1,fill=INK); xx+=d.textlength("costs ",font=F1); w=hl(xx,350,"$0",F1); d.text((xx+w+26,350),"with",font=F1,fill=INK)
d.text((70,450),"these 4 apps.",font=F1,fill=INK)
paste_rot(invoice_card(600,520),-5,380,860)
paste_rot(stamp("PAID","$0 APP",210,INK,MINT,MINT,76,22,40,138),-14,150,1190)
for k,(a,p_,yy,ang) in enumerate([("FRESHBOOKS LITE","$23/mo",640,6),("QUICKBOOKS SIMPLE START","$38/mo",800,-5),("HONEYBOOK STARTER","$36/mo",960,5)]):
    tag=shadow_card(340,112,r=24,fill=RED); td=ImageDraw.Draw(tag); td.text((60,52),a,font=f(IB,22 if len(a)<20 else 18),fill=(255,230,230)); td.text((66,80),p_,font=f(IB,40),fill=CARD); paste_rot(tag,ang,880,yy)
d.text((70,1265),"Lowest plans, billed monthly, regular price (FreshBooks shows 80% off for 3 months",font=f(IM,22),fill=MUTED)
d.text((70,1297),"right now). Official pricing pages, checked Dec 6, 2026. Not sponsored.",font=f(IM,22),fill=MUTED)

# ---------- slide 2 menu
x0=W
d.text((x0+70,170),"THE BILL · CHECKED DEC 6",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"Paying just to invoice?",font=f(IB,74),fill=INK)
xx=x0+70; d.text((xx,300),"4 ",font=f(IB,74),fill=MUTED); xx+=d.textlength("4 ",font=f(IB,74)); w=hl(xx,300,"free",f(IB,74),pad=6); d.text((xx+w+18,300),"swaps.",font=f(IB,74),fill=MUTED)
for k,(a,pr_) in enumerate([("FreshBooks Lite","$23/mo"),("QuickBooks Simple Start","$38/mo"),("HoneyBook Starter","$36/mo")]):
    c=shadow_card(300,110,r=26); cd=ImageDraw.Draw(c); cd.text((64,54),a,font=f(IB,22 if len(a)>16 else 26),fill=INK); cd.text((64,90),pr_,font=f(IB,32),fill=RED)
    paste_rot(c,[-2,2,-2][k],x0+200+k*340,470)
rows=[("Want unlimited invoices?","01"),("Want auto payment reminders?","02"),("Already take cards at a counter?","03"),("Only a handful of clients?","04")]
y=600
for k,(a,n) in enumerate(rows):
    c=shadow_card(940,96,r=24); cd=ImageDraw.Draw(c)
    cd.text((70,64),n,font=f(IB,26),fill=MUTED); cd.text((124,58),a,font=f(IB,34),fill=INK)
    cd.text((720,56),"→",font=f(IB,40),fill=INK); cd.rounded_rectangle((790,54,920,110),20,fill=MINT); cd.text((838,52),"?",font=f(IB,46),fill=INK)
    pan.alpha_composite(c,(x0+30,y-40)); y+=118
d.text((x0+70,1080),"Each answer is a $0 app. 01 is next →",font=f(IB,32),fill=INK)
d.text((x0+70,1270),"Fair note: these paid apps do much more (books, proposals, payroll).",font=f(IM,20),fill=MUTED)
d.text((x0+70,1300),"This is for people who mainly send invoices. US prices, checked Dec 6, 2026.",font=f(IM,20),fill=MUTED)

# ---------- slides 3-6 swaps
swaps=[
 dict(free="Wave Starter",l1="Unlimited invoices?",l2=("Wave","is $0."),img=WAV,ft="WAVE STARTER",pill="SWAP 01",mw=880,mh=430,vs=("FRESHBOOKS","$23/mo"),
      body="Unlimited invoices, estimates and bookkeeping on the free Starter plan.",
      catch="Catch: cards cost 2.9% + $0.60; auto reminders need Pro ($190/yr).",src="Image: Wave invoice editor, waveapps.com (demo name blurred)"),
 dict(free="Zoho Invoice",l1="Auto reminders?",l2=("Zoho Invoice","is $0."),img=ZOH,ft="ZOHO INVOICE",pill="SWAP 02",mw=330,mh=560,vs=("QUICKBOOKS","$38/mo"),
      body="Forever-free: recurring invoices, automatic payment reminders, quotes.",
      catch="Catch: yearly invoice cap; data deleted after 180 days inactive.",src="Image: Zoho Invoice phone app, zoho.com/us/invoice (name blurred)"),
 dict(free="Square Invoices",l1="Take cards already?",l2=("Square","is $0/mo."),img=SQR,ft="SQUARE",pill="SWAP 03",mw=880,mh=430,vs=("HONEYBOOK","$36/mo"),
      body="Square Free plan: invoices, recurring invoices, estimates, contracts.",
      catch="Catch: paying online costs you 3.3% + 30¢ per invoice paid by card.",src="Image: Square Invoices list, squareup.com (names blurred)"),
 dict(free="Invoice Ninja Free",l1="Just a few clients?",l2=("Invoice Ninja","is $0."),img=NIN,ft="INVOICE NINJA",pill="SWAP 04",mw=420,mh=560,vs=("FRESHBOOKS","$23/mo"),
      body="Free plan: 5 clients, unlimited invoicing, your logo, recurring invoices.",
      catch="Catch: max 5 clients; auto reminders need Pro ($14/mo).",src="Image: Invoice Ninja Free plan card, invoiceninja.com"),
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

# ---------- slide 7: pick + switch (save slide)
x0=6*W
d.text((x0+70,170),"SAVE THIS · PICK + SWITCH SAFELY",font=f(IB,26),fill=DMINT)
d.text((x0+70,215),"Which free one",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,305),"fits ",font=f(IB,80),fill=MUTED); xx+=d.textlength("fits ",font=f(IB,80)); hl(xx,305,"your week?",f(IB,80),pad=6)
notes=[("Lots of invoices","Wave",(228,232,255)),("Want reminders","Zoho Invoice",(214,250,238)),("Card reader at a counter","Square",(255,245,200)),("5 clients or fewer","Invoice Ninja",(255,225,225))]
for k,(a,b,col) in enumerate(notes):
    c=shadow_card(440,130,r=20,fill=col); cd=ImageDraw.Draw(c)
    cd.text((66,58),a,font=f(IM,28),fill=MUTED); cd.text((66,96),"→ "+b,font=f(IB,38),fill=INK)
    paste_rot(c,[-2.5,2,1.5,-2][k],x0+290+(k%2)*500,520+(k//2)*165)
ck=shadow_card(940,330,r=26,fill=CARD); cd=ImageDraw.Draw(ck)
cd.text((70,58),"SWITCH SAFELY IN 4 STEPS",font=f(IB,24),fill=DMINT)
for j,tx in enumerate(["1. Export clients + unpaid invoices","2. Import clients into the free app","3. Send yourself one test invoice"]):
    cd.text((70,100+j*56),tx,font=f(IB,32),fill=INK)
cd.text((70,268),"4. Keep old PDFs for taxes, then cancel",font=f(IB,32),fill=RED)
paste_rot(ck,1,x0+540,1000)
d.text((x0+70,1300),"Card fees come out of each payment. Bank transfer or check can cost less.",font=f(IM,22),fill=MUTED)

# ---------- slide 8: end
x0=7*W
d.rounded_rectangle((x0+70,170,x0+450,226),28,fill=MINT); d.text((x0+96,180),"FREE SWAPS · No. 6",font=f(IB,30),fill=INK)
d.text((x0+70,250),"Send this to the",font=f(IB,80),fill=INK)
d.text((x0+70,340),"friend paying",font=f(IB,80),fill=INK)
xx=x0+70; d.text((xx,430),"just to ",font=f(IB,80),fill=MUTED); xx+=d.textlength("just to ",font=f(IB,80)); hl(xx,430,"invoice.",f(IB,80),pad=6)
btn=shadow_card(880,170,r=40,fill=INK); bd=ImageDraw.Draw(btn)
bd.text((80,66),'Comment "AI" for all 4 links',font=f(IB,46),fill=MINT); bd.text((80,130),"We DM every link + our free AI toolkit. Follow first.",font=f(IM,26),fill=(220,224,230))
paste_rot(btn,-2,x0+540,700)
nx=shadow_card(840,150,r=30,fill=CARD); nd=ImageDraw.Draw(nx)
nd.text((76,66),"NEXT · FREE SWAPS No. 7",font=f(IB,26),fill=DMINT); nd.text((76,104),"Wed Dec 9, 9:15 AM CT: PDF apps",font=f(IB,32),fill=INK)
paste_rot(nx,2.5,x0+520,930)
chips=["Wave","Zoho Invoice","Square","Invoice Ninja"]; cx=x0+90
for k,cname in enumerate(chips):
    w=d.textlength(cname,font=f(IB,24))+40
    d.rounded_rectangle((cx,1065,cx+w,1113),24,fill=MINT); d.text((cx+20,1076),cname,font=f(IB,24),fill=INK); cx+=w+14
d.text((x0+70,1268),"Save it for your next invoice-app renewal email.",font=f(IB,28),fill=INK)
d.text((x0+70,1306),"Sources: FreshBooks, QuickBooks, HoneyBook, Wave, Zoho, Square, Invoice Ninja, Dec 6, 2026.",font=f(IM,20),fill=MUTED)

labs={1:"4 swaps next →",2:"the unlimited one next →",3:"auto reminders next →",4:"card readers next →",5:"tiny client list next →",6:"pick yours next →",7:"links + what's next →"}
for i in range(1,N-1+1):
    if i not in labs: continue
    sx=i*W; lab=labs[i]; fz=f(IB,26)
    tw=int(d.textlength(lab,font=fz)); cw=max(250,tw+64); c=shadow_card(cw,70,r=35,fill=INK); cd=ImageDraw.Draw(c); cd.text((40+(cw-tw)//2,59),lab,font=fz,fill=MINT); pan.alpha_composite(c,(sx-cw-50,1120))
pan=pan.convert("RGB")
for i in range(N): pan.crop((i*W,0,(i+1)*W,H)).save(f"{OUT}/s{i+1}.jpg",quality=90)
pan.resize((PW//4,H//4)).save(f"{OUT}/strip.jpg",quality=80)
print("ok")
