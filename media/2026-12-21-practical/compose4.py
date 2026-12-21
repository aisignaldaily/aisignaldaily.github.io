# Start it with AI No. 3, Dec 21 retry (silent, zero-spend): fix list STYLE.md item 62
import json,math,os,sys
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/aisignaldaily.github.io/tools/fonts/'
FB=lambda s:ImageFont.truetype(R+'Inter-Bold.otf',s);FM=lambda s:ImageFont.truetype(R+'Inter-Medium.otf',s);FA=lambda s:ImageFont.truetype(R+'Anton-Regular.ttf',s)
INK=(27,26,43);MINT=(61,245,200);GREEN=(15,127,99)
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/fr6'
# headline beats: start, end, text, highlighted words
HB=[(0.0,2.9,"One prompt built this.",{"One","prompt"}),
    (2.9,5.8,"Customers tap what's broken.",{"broken."}),
    (5.8,9.8,"We never asked for wheel buttons.",{"never"}),
    (9.8,12.6,"It added them anyway.",{"anyway."}),
    (12.6,16.0,"One tap texts the whole job.",{"texts"}),
    (16.0,20.0,"Send this to anyone who fixes things.",{"fixes","things."})]
END=20.0
rec=json.load(open('/tmp/rec5/rec.json'));TAPS=rec['taps']
os.makedirs(OUT,exist_ok=True)
sm=lambda x:0 if x<0 else 1 if x>1 else x*x*(3-2*x)
def back(x):
    x=min(max(x,0),1);c=1.7;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def card(lines,w,h,rot,bg=(255,253,248)):
    im=Image.new('RGBA',(w+60,h+60),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle((36,40,w+36,h+40),34,fill=(30,20,10,90));d.rounded_rectangle((24,24,w+24,h+24),34,fill=bg,outline=INK,width=6)
    y=44
    for txt,f,col in lines: d.text((24+w/2,y),txt,font=f,fill=col or INK,anchor='ma');y+=f.size*1.25
    return im.rotate(rot,resample=Image.BICUBIC,expand=True)
W_=(255,255,255)
C1=card([('1 PROMPT · 93 S · 0 EDITS',FB(50),None)],720,86,3,bg=MINT)
CP=card([('OUR PROMPT SAID:',FB(40),GREEN),('"Bent wheel: $25"',FA(100),None),('No buttons asked for.',FB(40),None)],760,270,-2)
C2=card([('AI added these ↓',FA(80),None)],600,120,-3,bg=MINT)
SM=card([('READY TO SEND ✓',FB(38),W_),("Hi Flat Fix! I'd like",FB(46),W_),('this repair: ...',FB(46),W_),('Total: $170',FA(110),W_)],700,380,-2,bg=(47,123,255))
C3=card([('TOMORROW · No. 4',FB(40),GREEN),('ONE PROMPT ->',FA(84),None),('A 10-PAGE GUIDE',FA(84),None)],800,320,-2)
def put(fr,c,cx,cy,t,t0,t1):
    o=sm((t-t0)/.08)*(1-sm((t-t1)/.12))
    if o<=0: return
    s=1.45-.45*back((t-t0)/.32);c2=c.resize((int(c.width*s),int(c.height*s)))
    if o<1: c2.putalpha(c2.split()[3].point(lambda v:int(v*o)))
    fr.alpha_composite(c2,(int(cx-c2.width/2),int(cy-c2.height/2+math.sin(t*2.6+t0)*6)))
S=3.0;X0=15;BY=560;BH=925;OFF=12
src0=Image.open('/tmp/rec5/000.jpg');BG=src0.getpixel((10,src0.height-30))
# crop top (css) per chapter, with smooth pans
KEY=[(0,150),(5.8,370),(12.6,1100),(16.0,150)]
def top(t):
    v=KEY[0][1]
    for k,(tk,y) in enumerate(KEY[1:],1):
        p=sm((t-tk)/.35);v=v+(y-KEY[k-1][1])*p if t>=tk else v
    return v
N=round(END*30);NS=len([f for f in os.listdir('/tmp/rec5') if f.endswith('.jpg')])
for i in range(N):
    t=i/30;src=Image.open('/tmp/rec5/%03d.jpg'%min(i+OFF,NS-1))
    fr=Image.new('RGBA',(1080,1920),BG);d=ImageDraw.Draw(fr)
    d.rounded_rectangle((-20,BY-14,1100,BY+BH+14),40,fill=(255,253,248),outline=INK,width=8)
    ty=top(t);xs=int(X0*S)
    fr.paste(src.crop((xs,int(ty*S),xs+1080,int(ty*S)+BH)),(0,BY))
    for tp0 in TAPS:
        tp=dict(tp0,t=tp0['t']-OFF/30)
        if tp['t']-.25<=t<=tp['t']+.4:
            x,y=tp['xy'];sx=(x-X0)*S;sy=BY+(y-ty)*S
            r=72*(1.3-.3*sm((t-tp['t']+.25)/.25))*(1-.2*math.exp(-((t-tp['t']-.07)/.08)**2))
            if BY<sy<BY+BH: d.ellipse((sx-r-4,sy-r-4,sx+r+4,sy+r+4),outline=INK,width=4);d.ellipse((sx-r,sy-r,sx+r,sy+r),outline=MINT,width=11)
    # header pill + chapter dots
    d.rounded_rectangle((62,258,62+520,312),27,fill=INK);d.text((62+260,285),'START IT WITH AI · No. 3',font=FB(28),fill='white',anchor='mm')
    ch=max(j for j,b in enumerate(HB) if t>=b[0])
    for j in range(6):
        cx=640+j*34;d.ellipse((cx-9,276,cx+9,294),fill=MINT if j<=ch else (255,255,255),outline=INK,width=3)
    d.text((62,324),'Made with AI: page by Claude · made-up shop',font=FM(28),fill=INK)
    # headline: whole sentence, words fade in fast, highlighted words on mint
    b=HB[ch];words=b[2].split();fs=66
    f=FB(fs);lines=[[]];
    for w in words:
        trial=' '.join(lines[-1]+[w])
        if lines[-1] and d.textlength(trial,font=f)>940: lines.append([w])
        else: lines[-1].append(w)
    y=366;k=0
    for L in lines:
        x=62
        for w in L:
            on=ch==0 or t>=b[0]+k*0.06;k+=1
            bw=d.textlength(w,font=f)
            if on and w in b[3]: d.rounded_rectangle((x-8,y-6,x+bw+8,y+fs*1.12),12,fill=MINT,outline=INK,width=3)
            d.text((x,y),w,font=f,fill=INK if on else (27,26,43,40));x+=d.textlength(w+' ',font=f)
        y+=fs*1.17
    # mint wipe on chapter change
    for tk in (5.8,12.6,16.0):
        p=(t-tk)/.3
        if 0<=p<=1: wx=int(-200+1480*sm(p));d.rectangle((wx-160,BY,wx,BY+BH),fill=MINT)
    put(fr,C1,540,606,t,-0.4,5.8)
    put(fr,CP,540,715,t,5.95,9.8)
    put(fr,C2,560,1195,t,6.6,12.6)
    put(fr,SM,560,870,t,12.95,16.0)
    put(fr,C3,540,1310,t,16.3,END+1)
    fr.convert('RGB').save(OUT+'/f%04d.jpg'%i,quality=92)
print(N)
