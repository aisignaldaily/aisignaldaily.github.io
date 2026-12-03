# AI, checked No. 1: Amazon Ergo "free" catch carousel, Thu Dec 3 2026 morning (dark, connected line, 7 slides).
# Sources: aboutamazon.com/amazon-ergo (Dec 1, 2026); Anthropic API pricing (read Dec 3, 2026); tech-ish.com headline Dec 3.
# Run from repo root: python3 media/2026-12-03-morning/build.py <hero.png>
import math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); FD=os.path.join(HERE,"../../tools/fonts/")
def f(n,s): return ImageFont.truetype(FD+n,s)
IB,IM,AN="Inter-Bold.otf","Inter-Medium.otf","Anton-Regular.ttf"
W,H=1080,1350; N=7; PW=W*N
BG=(6,9,15); INK=(6,9,15); WHITE=(245,247,250); MUTED=(139,152,165); SOFT=(214,222,230); MINT=(61,245,200); RED=(255,92,92); CARD=(16,23,34); CARD2=(24,33,48)
pan=Image.new("RGBA",(PW,H),BG+(255,))
d=ImageDraw.Draw(pan)
for x in range(0,PW,40):
    for y in range(0,H,40): d.ellipse((x,y,x+2,y+2),fill=(20,28,40))
# hero on slide 1
hero=Image.open(sys.argv[1]).convert("RGBA")
hw=W; hh=int(hero.height*W/hero.width); hero=hero.resize((hw,hh),Image.LANCZOS)
hero=hero.crop((0,0,W,min(hh,860)))
mask=Image.new("L",hero.size,255); md=ImageDraw.Draw(mask)
for i in range(260):
    y=hero.height-260+i; md.line((0,y,W,y),fill=int(255*(1-i/260)))
pan.paste(hero,(0,0),mask)
d=ImageDraw.Draw(pan)

def shadow_card(w,h,r=30,fill=CARD,blur=20,off=16,alpha=150,outline=None):
    c=Image.new("RGBA",(w+90,h+90),(0,0,0,0)); sd=ImageDraw.Draw(c)
    sd.rounded_rectangle((45,45+off,45+w,45+h+off),r,fill=(0,0,0,alpha)); c=c.filter(ImageFilter.GaussianBlur(blur))
    ImageDraw.Draw(c).rounded_rectangle((45,45,45+w,45+h),r,fill=fill,outline=outline,width=3 if outline else 0); return c
def paste_rot(im,ang,cx,cy):
    r=im.rotate(ang,expand=True,resample=Image.BICUBIC); pan.alpha_composite(r,(int(cx-r.width/2),int(cy-r.height/2)))
def words(x,y,text,font,maxw,lh,col=WHITE,acc=MINT):
    """draw text with *mint* spans, wrapped, left aligned; returns y after"""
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

# signal line + nodes
def line_y(x): return 1214+22*math.sin(x/160.0)
pts=[(x,line_y(x)) for x in range(0,PW,4)]
glow=Image.new("RGBA",(PW,H),(0,0,0,0)); gd=ImageDraw.Draw(glow); gd.line(pts,fill=MINT+(120,),width=24); glow=glow.filter(ImageFilter.GaussianBlur(14)); pan.alpha_composite(glow)
d=ImageDraw.Draw(pan); d.line(pts,fill=MINT,width=6)
for i in range(N):
    cx=i*W+W-120; cy=line_y(cx)
    d.ellipse((cx-28,cy-28,cx+28,cy+28),fill=MINT); t=f"{i+1:02d}"; ft=f(IB,22); d.text((cx-d.textlength(t,font=ft)/2,cy-13),t,font=ft,fill=INK)
logo=Image.open(os.path.join(HERE,"../../tools/logo.png")).convert("RGBA"); logo=logo.resize((54,int(54*logo.height/logo.width)),Image.LANCZOS)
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
    """price tag card with hole"""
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

# ---------- 1 cover
d.rounded_rectangle((W-200,128,W-64,160),16,fill=(0,0,0)); d.text((W-186,133),"Made with AI",font=f(IB,20),fill=SOFT)
tx=Image.new("RGBA",(620,240),(0,0,0,0)); td=ImageDraw.Draw(tx); ft=f(AN,190)
td.text((310-td.textlength("FREE*",font=ft)/2,-20),"FREE*",font=ft,fill=INK)
paste_rot(tx,-34,665,385)
d=ImageDraw.Draw(pan)
d.rounded_rectangle((64,150,452,198),24,fill=MINT); d.text((86,157),"THE FINE PRINT · No. 1",font=f(IB,28),fill=INK)
y=770
for ln in ["AMAZON'S *\"FREE\"* AI","COMES WITH A BILL."]:
    y=words(70,y,ln,f(AN,104),960,124)
d.text((70,y+14),"4 catches, checked against Amazon's own page  →",font=f(IB,36),fill=MINT)
stamp("4","CATCHES",12,905,600,size=230,fs=72)
foot(0,"The claim: \"Amazon now has its own free AI model\" (tech-ish.com, Dec 3, 2026)")

# ---------- 2 CATCH 1 (second cover)
x0=W
d.text((x0+70,170),"CATCH 1 OF 4 · AMAZON ERGO, OUT DEC 1",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"FREE = THE *DOWNLOAD.* USING IT = A BILL.",f(AN,92),940,104)
tag("$0","DOWNLOAD THE MODEL",560,250,MINT,INK,-6,x0+390,y+185,fs=120,subfs=30)
c=shadow_card(640,300,r=34,fill=CARD2,outline=(60,72,90),alpha=170); cd=ImageDraw.Draw(c)
cd.ellipse((45+38,45+150-22,45+82,45+150+22),fill=BG)
cd.text((165,80),"USE IT ON AMAZON'S CLOUD",font=f(IB,28),fill=MUTED)
cd.text((165,118),"$1 in · $3 out",font=f(AN,92),fill=WHITE)
cd.text((165,240),"per 1 million tokens (a bill per use)",font=f(IM,28),fill=SOFT)
paste_rot(c,4,x0+600,y+455)
d=ImageDraw.Draw(pan)
d.text((x0+70,y+630),"1 million tokens ≈ 750,000 words of text in or out.",font=f(IB,30),fill=WHITE)
teaser(1,"Catch 2: can you even chat with it?  →")
foot(1,"Source: Amazon, \"Introducing Amazon Ergo\", Dec 1, 2026 (Bedrock price)")

# ---------- 3 CATCH 2
x0=2*W
d.text((x0+70,170),"CATCH 2 OF 4",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"IT'S *NOT* A CHAT APP.",f(AN,110),940,118)
c=shadow_card(860,200,r=30,fill=CARD); cd=ImageDraw.Draw(c)
cd.ellipse((80,85,160,165),fill=RED); cd.line((102,107,138,143),fill=WHITE,width=9); cd.line((138,107,102,143),fill=WHITE,width=9)
cd.text((190,78),"No app. No chat website.",font=f(IB,44),fill=WHITE)
wrap(cd,190,138,"Amazon released it for builders, not for chatting.",f(IM,30),620,40,SOFT)
paste_rot(c,-2.5,x0+W/2,y+150)
c=shadow_card(860,300,r=30,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
cd.ellipse((80,85,160,165),fill=MINT); cd.line([(100,126),(116,144),(142,106)],fill=INK,width=9)
cd.text((190,78),"It plugs into:",font=f(IB,44),fill=WHITE)
for k,t in enumerate(["Amazon's cloud: Bedrock + SageMaker","Coding tools: Claude Code, Codex,","OpenCode, Kiro"]):
    cd.text((190,145+k*48),t,font=f(IM,32),fill=SOFT)
paste_rot(c,2,x0+W/2+10,y+430)
d=ImageDraw.Draw(pan)
stamp("FOR","BUILDERS",-10,x0+900,y+620,size=200,fs=70)
teaser(2,"Can you run it at home instead?  →")
foot(2,"Source: Amazon, \"Introducing Amazon Ergo\", Dec 1, 2026")

# ---------- 4 CATCH 3
x0=3*W
d.text((x0+70,170),"CATCH 3 OF 4",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"*TOO BIG* FOR A LAPTOP.",f(AN,110),940,118)
c=shadow_card(880,330,r=34,fill=CARD); cd=ImageDraw.Draw(c)
cd.text((85,70),"SMALLEST DOWNLOAD OF THE MODEL",font=f(IB,28),fill=MUTED)
cd.text((85,100),"626 GB",font=f(AN,150),fill=MINT)
cd.text((85,290),"More than most laptops can store in total.",font=f(IM,30),fill=SOFT)
paste_rot(c,-3,x0+W/2,y+230)
c=shadow_card(880,220,r=30,fill=CARD2); cd=ImageDraw.Draw(c)
y2=wrap(cd,85,78,"Free to run yourself, but you bring the servers.",f(IB,40),760,52,WHITE)
wrap(cd,85,y2+6,"The easy way is Amazon's cloud: billed per use.",f(IM,32),760,42,SOFT)
paste_rot(c,2,x0+W/2,y+560)
d=ImageDraw.Draw(pan)
teaser(3,"So why use it at all? The price  →")
foot(3,"Source: Amazon's Ergo model card on Hugging Face (smallest version), Dec 2026")

# ---------- 5 CATCH 4
x0=4*W
d.text((x0+70,170),"CATCH 4 OF 4 · AMAZON'S INTERNAL TEST",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"CHEAPER, BUT IT *SCORED LOWER.*",f(AN,104),940,112)
c=shadow_card(900,430,r=34,fill=CARD); cd=ImageDraw.Draw(c)
cd.text((85,70),"Amazon's internal coding test, score out of 100",font=f(IM,28),fill=MUTED)
rows=[("Claude Opus 5.5",85.3,WHITE,(60,78,98)),("Amazon Ergo",65.4,MINT,MINT)]
for k,(lab,v,tc,bc) in enumerate(rows):
    yy=130+k*140
    cd.text((85,yy),lab,font=f(IB,38),fill=WHITE)
    bw=int(560*v/100); cd.rounded_rectangle((85,yy+54,85+bw,yy+112),14,fill=bc)
    cd.text((85+bw+20,yy+50),f"{v}",font=f(AN,60),fill=tc)
paste_rot(c,-2,x0+W/2,y+270)
d=ImageDraw.Draw(pan)
for t,yy,ang in [("About 20 points lower",y+530,3),("6x cheaper on our example job",y+620,-3)]:
    ft=f(IB,34); tw=d.textlength(t,font=ft)
    c=shadow_card(int(tw)+70,74,r=37,fill=CARD2,outline=MINT,alpha=130); cd=ImageDraw.Draw(c); cd.text((80,58),t,font=ft,fill=WHITE)
    paste_rot(c,ang,x0+330 if ang>0 else x0+640,yy)
d=ImageDraw.Draw(pan)
teaser(4,"Save the next slide: the full math  →")
foot(4,"Scores: Amazon, Dec 1, 2026 (its own internal test). Example job: next slide")

# ---------- 6 SAVE cheat sheet
x0=5*W
d.rounded_rectangle((x0+70,166,x0+290,212),23,fill=MINT); d.text((x0+92,174),"SAVE THIS",font=f(IB,28),fill=INK)
y=words(x0+70,236,"THE *REAL* PRICE TAG",f(AN,96),940,104)
c=shadow_card(940,600,r=34,fill=CARD); cd=ImageDraw.Draw(c)
cd.text((85,72),"1M tokens in + 1M out (≈ 750K words each way)",font=f(IB,28),fill=MUTED)
rows=[("Amazon Ergo","$1 in · $3 out",4,MINT),("Claude Sonnet 5.5","$2 in · $10 out",12,(60,78,98)),("Claude Opus 5.5","$4 in · $20 out",24,(60,78,98))]
for k,(lab,pr,tot,bc) in enumerate(rows):
    yy=130+k*135
    cd.text((85,yy),lab,font=f(IB,36),fill=WHITE); cd.text((450,yy+4),pr,font=f(IM,30),fill=SOFT)
    bw=int(560*tot/24); cd.rounded_rectangle((85,yy+50,85+bw,yy+100),12,fill=bc)
    cd.text((85+bw+18,yy+44),f"${tot}",font=f(AN,56),fill=MINT if k==0 else WHITE)
cd.line((85,540,900,540),fill=(40,52,68),width=2)
cd.text((85,556),"Amazon's test: Opus 85.3 · Ergo 65.4 · no Sonnet score",font=f(IM,28),fill=SOFT)
paste_rot(c,-1.5,x0+W/2,y+365)
d=ImageDraw.Draw(pan)
teaser(5,"So what changes for you?  →")
foot(5,"API list prices per 1M tokens, checked Dec 3, 2026: Amazon; Anthropic")

# ---------- 7 end
x0=6*W
d.text((x0+70,170),"SO, FOR YOU",font=f(IB,28),fill=MINT)
y=words(x0+70,214,"JUST CHATTING? *NOTHING* CHANGES.",f(AN,96),940,104)
c=shadow_card(900,250,r=30,fill=CARD); cd=ImageDraw.Draw(c)
y2=wrap(cd,85,72,"Keep your free Claude, ChatGPT or Gemini plan.",f(IB,38),760,50,WHITE)
wrap(cd,85,y2+8,"Building your own AI tool? Then Ergo is worth a test.",f(IM,31),760,42,SOFT)
paste_rot(c,-2,x0+W/2,y+185)
c=shadow_card(900,230,r=34,fill=CARD2,outline=MINT); cd=ImageDraw.Draw(c)
cd.text((85,72),"Send this to the friend who pays for AI at work:",font=f(IM,32),fill=WHITE)
cd.text((85,116),"$4 vs $24 for the same job.",font=f(IB,38),fill=MINT)
cd.text((85,180),"Follow + comment AI: we'll DM you every link.",font=f(IM,30),fill=SOFT)
paste_rot(c,1.5,x0+W/2,y+455)
c=shadow_card(900,150,r=30,fill=CARD); cd=ImageDraw.Draw(c)
cd.text((85,66),"TOMORROW 9:15 AM CT",font=f(IB,24),fill=MINT); cd.text((410,62),"Free swaps No. 5: password apps",font=f(IB,30),fill=WHITE)
cd.text((85,112),"THU DEC 10, 9:15 AM CT",font=f(IB,24),fill=MINT); cd.text((410,108),"Fine print No. 2: the next \"free\" AI",font=f(IB,30),fill=WHITE)
paste_rot(c,-1,x0+W/2,y+672)
d=ImageDraw.Draw(pan)
foot(6,"Sources: Amazon (Dec 1, 2026); Anthropic pricing (Dec 3). Not sponsored.")

for i in range(N):
    pan.crop((i*W,0,(i+1)*W,H)).convert("RGB").save(os.path.join(HERE,f"{i+1:02d}.jpg"),quality=92)
print("ok")
