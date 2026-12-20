"""Normal -> AI No. 4 (mug goes shop-ready). 0 credits: 2.5D motion on our own stills, code only. python3 build.py [t1,t2,..]"""
import cv2, numpy as np, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30
I='/usr/share/fonts/opentype/inter/'
F=lambda n,s: ImageFont.truetype(I+n+'.otf',s)
INK=(20,24,30); MINT=(61,245,200); PAPER=(250,247,240)
rd=lambda p: cv2.imread(p)[:,:,::-1].copy()
PAD=60
def place(img,scale,ox,oy):
    """image scaled, its top-left at (ox,oy) of the 1080x1920 stage; returns stage with PAD border, reflected where missing"""
    M=np.float32([[scale,0,ox+PAD],[0,scale,oy+PAD]])
    o=cv2.warpAffine(img,M,(W+2*PAD,H+2*PAD),flags=cv2.INTER_LANCZOS4 if scale>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT_101)
    if scale>1:
        b=cv2.GaussianBlur(o,(0,0),2.2); o=cv2.addWeighted(o,1.55,b,-.55,0)
    return o
def depth(polys,sigma=14):
    d=np.full((H+2*PAD,W+2*PAD),.15,np.float32)
    g=np.linspace(0,.35,H+2*PAD,dtype=np.float32)[:,None]; d+=g
    for p,v in polys:
        m=np.zeros_like(d); cv2.fillPoly(m,[np.int32(np.array(p)+PAD)],1.); m=cv2.GaussianBlur(m,(0,0),sigma); d=d*(1-m)+v*m
    return d
# --- sources
marble=place(rd('src/marble.jpg'),1.4,-157,250)
cafe0=rd('src/cafe.jpg')
def soft(im,box,s):
    x0,y0,x1,y1=box; r=im[y0:y1,x0:x1].astype(np.float32); b=cv2.GaussianBlur(r,(0,0),s)
    m=np.zeros(r.shape[:2],np.float32); k=14; m[k:-k,k:-k]=1; m=cv2.GaussianBlur(m,(0,0),6)[...,None]; im[y0:y1,x0:x1]=(r*(1-m)+b*m).astype(np.uint8)
soft(cafe0,(715,225,895,395),5); soft(cafe0,(270,0,360,160),4)
# AI notebook gibberish: soften the handwriting only
nb=np.zeros(cafe0.shape[:2],np.float32); cv2.fillPoly(nb,[np.int32([[585,850],[735,822],[800,880],[640,905]])],1.); cv2.fillPoly(nb,[np.int32([[800,815],[894,790],[894,870],[830,850]])],1.)
nb=cv2.GaussianBlur(nb,(0,0),5)[...,None]; cafe0=(cafe0*(1-nb)+cv2.medianBlur(cv2.GaussianBlur(cafe0,(0,0),7),21)*nb).astype(np.uint8)
cafe=place(cafe0,1.714,-330,0)
sh0=rd('src/shelf.jpg'); t=np.zeros(sh0.shape[:2],np.uint8); cv2.fillPoly(t,[np.int32([[220,786],[296,780],[300,832],[224,842]])],255)
sh0=cv2.inpaint(sh0,t,7,cv2.INPAINT_TELEA)
def shelfstage(off): return place(sh0,1.714,off,0)
SHW=cv2.resize(sh0,None,fx=1.714,fy=1.714,interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(SHW,(0,0),2.2); SHW=cv2.addWeighted(SHW,1.55,b,-.55,0)
real=place(rd('../mug-test/mug_plain_real.jpg'),.831,-306,-207)
label=place(rd('../mug-test/mug_label_real.jpg'),.831,-306,-207)
mugM=[(128,740),(764,740),(1000,850),(985,1200),(770,1400),(640,1520),(250,1520),(135,900)]
dM=depth([(mugM,.85)]); mugR=[(130,719),(766,735),(1080,650),(1080,1400),(760,1280),(640,1489),(260,1489),(140,900)]
dR=depth([(mugR,.85)]); mugC=[(66,800),(655,800),(870,900),(860,1100),(600,1400),(520,1525),(200,1525),(80,1000)]
dC=depth([(mugC,.9),([(630,1500),(1080,1300),(1080,1920),(900,1780)],.95)])
gy,gx=np.mgrid[0:H,0:W].astype(np.float32)
def cam(img,d,z,px,py=0,cy=1080):
    """zoom z about (540,cy) + parallax px,py by depth"""
    x=(gx-540)/z+540; y=(gy-cy)/z+cy
    dd=cv2.warpAffine(d,np.float32([[1,0,-PAD],[0,1,-PAD]]),(W,H))-.5
    return cv2.remap(img,np.float32(x+PAD+dd*px),np.float32(y+PAD+dd*py),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
# --- steam: tileable noise scrolled upward
rs=np.random.default_rng(4); n=sum(cv2.resize(rs.random((2**k*2,2**k)).astype(np.float32),(600,1200),interpolation=cv2.INTER_CUBIC)/2**(k-2) for k in (2,3,4,5)); n=(n-n.min())/(n.max()-n.min())
def steam(fr,t,cx,base,w,h,a):
    yy=(np.arange(h)+int(t*130))%1200; xx=np.arange(w); tex=n[yy][:, (xx*600//w)]
    tex=np.clip((tex-.5)*3.2,0,1); v=np.linspace(0,1,h)[:,None]; wob=np.sin(np.linspace(0,5,h)+t*2.2)[:,None]*.18
    u=np.linspace(-1,1,w)[None]; m=np.exp(-((u-wob)/(.5-.15*v))**2*1.6)*np.sin(np.pi*np.clip(v*.97+.03,0,1))**.8
    al=cv2.GaussianBlur((tex*m*a).astype(np.float32),(0,0),7)[...,None]
    y0=base-h; x0=cx-w//2; r=fr[y0:base,x0:x0+w].astype(np.float32); fr[y0:base,x0:x0+w]=(r+(255-r)*al).astype(np.uint8)
# drifting window light
lg=np.zeros((H//4,W//2),np.float32)
for k in range(4): cv2.fillPoly(lg,[np.int32([[60+k*120,0],[130+k*120,0],[-60+k*120,H//4],[-130+k*120,H//4]])],1.)
lg=cv2.GaussianBlur(lg,(0,0),14)
def light(fr,t,a=.13):
    s=cv2.warpAffine(lg,np.float32([[1,0,-45+34*np.sin(t*.8)],[0,1,0]]),(W//2,H//4)); s=cv2.resize(s[:,:W//4+10],(W,H))[...,None]
    return np.clip(fr*(1-a*.55+a*1.5*s),0,255).astype(np.uint8)
ease=lambda x: 1-(1-np.clip(x,0,1))**3
io=lambda x: (lambda c: c*c*(3-2*c))(np.clip(x,0,1))
# --- text cards (paper sticker, ink, one mint highlight)
def card(lines,hl,size=104,rot=0,badge=None):
    f=F('Inter-Black',size); d=ImageDraw.Draw(Image.new('RGB',(9,9))); lh=int(size*1.16)
    ws=[d.textlength(l,font=f) for l in lines]; bw=int(max(ws))+88; bh=lh*len(lines)+56; L=(150 if badge else 0)
    im=Image.new('RGBA',(bw+L+80,bh+80),(0,0,0,0)); sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([40,52,40+bw+L,52+bh],34,fill=(0,0,0,105)); im=sh.filter(ImageFilter.GaussianBlur(16))
    d=ImageDraw.Draw(im); d.rounded_rectangle([40,40,40+bw+L,40+bh],34,fill=PAPER+(255,))
    if badge:
        d.ellipse([72,40+bh/2-54,180,40+bh/2+54],fill=INK+(255,)); d.text((126,40+bh/2),badge,font=F('Inter-Black',66),fill=MINT+(255,),anchor='mm')
    for i,l in enumerate(lines):
        x=84+L; y=64+i*lh
        if hl in l:
            a=d.textlength(l[:l.index(hl)],font=f); b_=d.textlength(hl,font=f); d.rounded_rectangle([x+a-10,y+size*.16,x+a+b_+10,y+size*1.12],12,fill=MINT+(255,))
        d.text((x,y),l,font=f,fill=INK+(255,))
    if rot: im=im.rotate(rot,Image.BICUBIC,expand=True)
    return im
def chip(txt,bg,fg,size=34):
    f=F('Inter-Bold',size); w=int(ImageDraw.Draw(Image.new('RGB',(9,9))).textlength(txt,font=f)); im=Image.new('RGBA',(w+44,size+30),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,w+43,size+29],(size+30)//2,fill=bg); d.text((22,(size+30)/2),txt,font=f,fill=fg,anchor='lm'); return im
SER=chip('NORMAL → AI  ·  No. 4',(20,24,30,235),(255,255,255,255)); MWA=chip('MADE WITH AI',MINT+(255,),INK+(255,)); RP=chip('REAL PHOTO',PAPER+(255,),INK+(255,)); RPL=chip('REAL PHOTO + CODE',PAPER+(255,),INK+(255,))
AIp=chip('AI',MINT+(255,),INK+(255,),46); REp=chip('REAL',PAPER+(255,),INK+(255,),46)
C1=card(['This product','doesn\'t exist.'],'doesn\'t exist',110); C2=card(['One blank mug.'],'blank',100)
C3=card(['Add a label.'],'label',100,badge='1'); C6=card(['Buying? Ask for','a real photo.'],'real photo',100); CE=card(['Three shop photos.','All fake.'],'All fake',88); C7=card(['Send to someone who','shops online.'],'shops online',75); C8=card(['Tomorrow: AI\'s','made-up facts.'],'made-up facts',96)
def put(pil,im,cx,y,a=1.):
    if a<1: im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*a)))
    pil.paste(im,(int(cx-im.width/2),int(y)),im)
TX=515; TY=340
def prompt(t):
    s='Ask AI: remove the hand'; k=int(np.clip(t/.8,0,1)*len(s)); im=Image.new('RGBA',(920,330),(0,0,0,0)); d=ImageDraw.Draw(im)
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([40,52,880,282],34,fill=(0,0,0,110)); im=sh.filter(ImageFilter.GaussianBlur(16)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([40,40,880,270],34,fill=INK+(255,)); d.ellipse([72,101,180,209],fill=MINT+(255,)); d.text((126,155),'2',font=F('Inter-Black',66),fill=INK+(255,),anchor='mm')
    f=F('Inter-Bold',70); l1=s[:k][:14]; l2=s[:k][15:]; d.text((215,66),l1,font=f,fill=(255,255,255,255)); d.text((215,152),l2,font=f,fill=MINT+(255,))
    if int(t*4)%2==0 or k<len(s):
        l,y=(l2,152) if k>14 else (l1,66); x=215+d.textlength(l,font=f)+6; d.rectangle([x,y+10,x+6,y+78],fill=(255,255,255,255))
    return im
def photo(img,w,cap,cx=.5):
    h=int(w*1.2); r=Image.fromarray(img).resize((w,h),Image.LANCZOS); im=Image.new('RGBA',(w+130,h+190),(0,0,0,0)); ImageDraw.Draw(im).rectangle([50,62,w+90,h+142],fill=(0,0,0,130)); im=im.filter(ImageFilter.GaussianBlur(16)); d=ImageDraw.Draw(im)
    d.rectangle([45,45,w+85,h+130],fill=(255,255,255,255)); im.paste(r,(65,65)); c=chip(cap,MINT+(255,) if cap=='AI' else INK+(255,),INK+(255,) if cap=='AI' else (255,255,255,255),40); im.paste(c,(int(65+w*cx-c.width//2),h+42 if cap!='AI' else 85),c); return im
def crop(s,x0,y0,w): return s[PAD+y0:PAD+y0+int(w*1.2),PAD+x0:PAD+x0+w]
PA=photo(crop(marble,40,560,960),430,'AI',.14); PB=photo(crop(cafe,0,620,950),430,'AI',.86); PR=photo(crop(real,30,560,1050),520,'REAL')
# --- timeline
T_WIN,T_HALF,T_FULL=.5,1.1,3.0; B=3.0; C=5.4; D=7.8; DW=9.9; EC=11.1; E1=12.0; E2=13.2; G=14.6; S=18.1; X=21.6; END=24.5
def zoomH(t): return 1.0+.03*np.clip(t/3,0,1)+.13*io((t-B-.3)/1.8) if t<C else (1.16+.1*io((t-C)/1.9) if t<D else 1.26-.18*io((t-D)/1.5))
STF=ImageFont.truetype('../../tools/fonts/Anton-Regular.ttf',150)
def stampimg():
    im=Image.new('RGBA',(430,250),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle([12,12,418,238],22,fill=INK+(255,),outline=MINT+(255,),width=12); d.text((215,128),'FAKE',font=STF,fill=MINT+(255,),anchor='mm'); return im.rotate(11,Image.BICUBIC,expand=True)
ST=stampimg()
def stamp(p,u,x,y):
    if u<0: return
    k=1+1.1*(1-ease(u/.16)); im=ST if k<1.01 else ST.resize((int(ST.width*k),int(ST.height*k)),Image.BICUBIC); put(p,im,x,y-im.height/2,min(1,u/.06+.2))
def divider(fr,x,t):
    x=int(x)
    if 0<x<W: cv2.rectangle(fr,(x-5,0),(x+5,H),MINT,-1); cv2.circle(fr,(x,1330),46,MINT,-1,cv2.LINE_AA); cv2.arrowedLine(fr,(x-2,1330),(x-28,1330),INK,7,cv2.LINE_AA,tipLength=.5); cv2.arrowedLine(fr,(x+2,1330),(x+28,1330),INK,7,cv2.LINE_AA,tipLength=.5)
def mar(t,z,px): fr=cam(marble,dM,z,px); fr=light(fr,t); steam(fr,t,430,800,420,470,.5); return fr
def shelf(t,u):
    off=int(170+u*290); z=1.0+.03*u; y=SHW[:1920]; fr=y[:, off:off+W] if y.shape[0]==H else cv2.resize(y[:,off:off+W],(W,H)); return cv2.warpAffine(fr,cv2.getRotationMatrix2D((540,1100),0,z),(W,H),borderMode=cv2.BORDER_REFLECT)
def frame(t):
    chipR=MWA
    if t<C:
        z=zoomH(t); px=26*np.sin(t*1.5); 
        x=W+10
        if t>T_WIN: x=W+10-(W+10-452)*ease((t-T_WIN)/.6)+ (28*np.sin((t-T_HALF)*5) if t>T_HALF else 0)
        if t>T_FULL-.1: x=x-(x+20)*io((t-T_FULL+.1)/.4)
        R=cam(real,dR,z,px) if x<W else None
        if x>0:
            A=mar(t,z,px)
            fr=A if R is None else np.where((gx<x)[...,None],A,R).astype(np.uint8)
        else: fr=R
        fr=fr.copy(); divider(fr,x,t); p=Image.fromarray(fr)
        if T_WIN+.12<t<T_FULL-.05: put(p,AIp,x-130,1300); put(p,REp,x+150,1300)
        if t<B+.12: put(p,C1,TX,TY,1-io((t-B+.08)/.2)); chipR=MWA if t<T_WIN+.12 else (None if t>T_WIN+.12 else MWA)
        else: put(p,C2,TX-1000*(1-ease((t-B-.1)/.28)),TY+7*np.sin(t*2.4)); chipR=RP
    elif t<DW+.4:
        z=zoomH(t); px=26*np.sin(t*1.5); fr=cam(label,dR,z,px); u=(t-C-.35)/1.3; chipR=RPL
        if u<1:
            yl=700+ (1500-700)*io(u); P_=cam(real,dR,z,px); fr=np.where((gy<yl)[...,None],fr,P_).astype(np.uint8)
            if u>0: y=int(yl); fr=fr.copy(); ov=fr.copy(); cv2.rectangle(ov,(90,y-60),(810,y),MINT,-1); fr=cv2.addWeighted(ov,.22,fr,.78,0); cv2.rectangle(fr,(90,y-5),(810,y+5),MINT,-1)
        if t>DW-.02:
            x=W-(W+20)*io((t-DW)/.4); A=mar(t,z,px); fr=np.where((gx<x)[...,None],fr,A).astype(np.uint8); divider(fr,x,t)
            if t>DW+.2: chipR=MWA
        fr=np.ascontiguousarray(fr); p=Image.fromarray(fr)
        if t<D: put(p,C3,TX-1000*(1-ease((t-C)/.28)),TY+7*np.sin(t*2.4))
        else: put(p,prompt(t-D-.1),TX-1000*(1-ease((t-D)/.25)),TY)
    elif t<E1:
        p=Image.fromarray(mar(t,1.08+.03*(t-DW-.4),26*np.sin(t*1.5))); stamp(p,t-EC-.3,775,1330)
        if t<EC: put(p,prompt(3),TX,TY,1-io((t-EC+.15)/.15))
        else: put(p,CE,TX-1000*(1-ease((t-EC)/.25)),TY)
    elif t<E2:
        fr=cam(cafe,dC,1.1-.06*ease((t-E1)/1.2),-34*np.cos((t-E1)*2)); steam(fr,t,330,820,360,400,.45); p=Image.fromarray(fr); put(p,CE,TX,TY); stamp(p,t-E1-.3,770,1330)
    elif t<G:
        p=Image.fromarray(shelf(t,(t-E2)/5.2).copy()); put(p,CE,TX,TY,1-io((t-G+.2)/.2)); stamp(p,t-E2-.3,775,1330)
    elif t<S:
        u=t-G; bg=cv2.GaussianBlur(cv2.resize(shelf(t,.25),(270,480)),(0,0),9); bg=cv2.resize(bg,(W,H)); p=Image.fromarray((bg*.62).astype(np.uint8)); s=lambda k:1-ease((u-k)/.45)
        put(p,PA.rotate(8+1.5*np.sin(t*1.7),Image.BICUBIC,expand=True),265-900*s(.05),690+10*np.sin(t*1.9)); put(p,PB.rotate(-8-1.5*np.sin(t*1.6),Image.BICUBIC,expand=True),790+900*s(.2),700+10*np.sin(t*2.1+1))
        put(p,PR.rotate(-2+1.6*np.sin(t*1.8+2),Image.BICUBIC,expand=True),520,860+1300*s(.75)+8*np.sin(t*2.2)); put(p,C6,TX-1000*s(0),TY+6*np.sin(t*2.4)); chipR=MWA
    elif t<X:
        p=Image.fromarray(shelf(t,(t-S)/3.9+.05).copy()); put(p,C7,TX-1000*(1-ease((t-S)/.28)),TY+6*np.sin(t*2.4))
    else:
        u=t-X; fr=cam(cafe,dC,1.16+.05*u/3,-34*np.cos(u*1.6),cy=1250); steam(fr,t,330,820,360,400,.45)
        if t>END-.35:
            x=W-(W+20)*io((t-END+.35)/.34); fr=np.ascontiguousarray(np.where((gx<x)[...,None],fr,mar(0,1.,0)).astype(np.uint8)); divider(fr,x,t)
        p=Image.fromarray(fr); put(p,C8,TX-1000*(1-ease(u/.28)),TY+6*np.sin(t*2.4),1-io((t-END+.25)/.2))
    p.paste(SER,(60,262),SER); 
    if chipR: p.paste(chipR,(935-chipR.width,262),chipR)
    return np.asarray(p)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]!='seg':
        fs=[cv2.resize(frame(float(x)),(405,720),interpolation=cv2.INTER_AREA) for x in sys.argv[1].split(',')]
        cv2.imwrite('/tmp/sheet.jpg',np.concatenate(fs,1)[:,:,::-1]); sys.exit()
    N=int(END*FPS); k=int(sys.argv[2]); a,b=(0,N//2) if k==0 else (N//2,N)
    pr=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p /tmp/seg{k}.mp4',shell=True,stdin=subprocess.PIPE)
    for i in range(a,b): pr.stdin.write(frame(i/FPS).tobytes())
    pr.stdin.close(); pr.wait()
