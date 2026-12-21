# Start it with AI No. 3, Dec 21 retry try 2 (silent, zero-spend): no overlays on page text, panels per chapter
import json,math,os,sys
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/aisignaldaily.github.io/tools/fonts/'
FB=lambda s:ImageFont.truetype(R+'Inter-Bold.otf',s);FM=lambda s:ImageFont.truetype(R+'Inter-Medium.otf',s);FA=lambda s:ImageFont.truetype(R+'Anton-Regular.ttf',s)
INK=(27,26,43);MINT=(61,245,200);GREEN=(15,127,99);CREAM=(255,253,248);W_=(255,255,255)
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/fr7'
# chapter: start, end, headline, highlighted phrase, source-time shift, panel
HB=[(0.0,3.4,"Tap what's broken. Get a price.","price.",0.4,'bike'),
    (3.4,6.8,"One prompt built it. Zero edits.","Zero edits.",0.4,'bike'),
    (6.8,10.6,"It added buttons on its own.","on its own.",0.9,'wheel'),
    (10.6,14.0,"One tap texts the whole job.","texts",1.8,'text'),
    (14.0,17.8,"Send this to anyone who fixes things.","fixes things.",2.4,'end')]
END=17.8
rec=json.load(open('/tmp/rec5/rec.json'));TAPS=rec['taps']
NS=len([f for f in os.listdir('/tmp/rec5') if f.endswith('.jpg')])
os.makedirs(OUT,exist_ok=True)
sm=lambda x:0 if x<0 else 1 if x>1 else x*x*(3-2*x)
def back(x):
    x=min(max(x,0),1);c=1.7;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def card(lines,w,h,rot,bg=CREAM):
    im=Image.new('RGBA',(w+60,h+60),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle((36,40,w+36,h+40),34,fill=(30,20,10,90));d.rounded_rectangle((24,24,w+24,h+24),34,fill=bg,outline=INK,width=6)
    y=44
    for txt,f,col in lines: d.text((24+w/2,y),txt,font=f,fill=col or INK,anchor='ma');y+=f.size*1.25
    return im.rotate(rot,resample=Image.BICUBIC,expand=True)
C1=card([('1 AI PROMPT BUILT THIS',FB(48),None)],640,74,3,bg=MINT)
CP=card([('OUR PROMPT SAID:',FB(42),GREEN),('"Bent wheel: $25"',FA(94),None)],800,210,-2)
C2=card([('AI ADDED THESE ↓',FA(72),None)],560,100,-3,bg=MINT)
CT=card([('TOTAL  $145 → $170',FA(64),None)],520,90,2,bg=MINT)
C3=card([('TOMORROW · No. 4',FB(38),GREEN),('1 PROMPT → A 10-PAGE GUIDE',FA(62),None)],820,150,-2)
SMSL=["READY TO SEND ✓","Hi Flat Fix! I'd like","this repair: ...","Total: $170"]
def sms(n):  # n lines visible (typed)
    fs=[FB(38),FB(48),FB(48),FA(112)];lines=[(SMSL[i],fs[i],W_) for i in range(n)]
    return card(lines,720,390,-2,bg=(47,123,255))
def put(fr,c,cx,cy,t,t0,t1,pop=True):
    o=sm((t-t0)/.08)*(1-sm((t-t1)/.12))
    if o<=0: return
    s=1.45-.45*back((t-t0)/.32) if pop else 1;c2=c.resize((int(c.width*s),int(c.height*s)))
    if o<1: c2.putalpha(c2.split()[3].point(lambda v:int(v*o)))
    fr.alpha_composite(c2,(int(cx-c2.width/2),int(cy-c2.height/2+math.sin(t*2.6+t0)*6)))
S=3.0;X0=15;BY=560;BH=925
src0=Image.open('/tmp/rec5/000.jpg');BG=src0.getpixel((10,src0.height-30))
def crop(src,top,rows): return src.crop((int(X0*S),int(top*S),int(X0*S)+1080,int(top*S)+int(rows*S)))
def ring(d,sx,sy,st,tt):
    r=72*(1.3-.3*sm((st-tt+.25)/.25))*(1-.2*math.exp(-((st-tt-.07)/.08)**2))
    d.ellipse((sx-r-4,sy-r-4,sx+r+4,sy+r+4),outline=INK,width=4);d.ellipse((sx-r,sy-r,sx+r,sy+r),outline=MINT,width=11)
N=round(END*30)
for i in range(N):
    t=i/30;ch=max(j for j,b in enumerate(HB) if t>=b[0]);b=HB[ch]
    st=min(t+b[4],(NS-1)/30-6/30);src=Image.open('/tmp/rec5/%03d.jpg'%min(NS-1,round(st*30)))
    fr=Image.new('RGBA',(1080,1920),BG);d=ImageDraw.Draw(fr)
    d.rounded_rectangle((-20,BY-14,1100,BY+BH+14),40,fill=CREAM,outline=INK,width=8)
    near=[tp for tp in TAPS if tp['t']-.25<=st<=tp['t']+.4]
    if b[5]=='bike':
        top=150;fr.paste(crop(src,top,BH/S),(0,BY))
        for tp in near:
            x,y=tp['xy']
            if top<y<top+BH/S: ring(d,(x-X0)*S,BY+(y-top)*S,st,tp['t'])
        put(fr,C1,380,618,t,-0.4,3.4)
    elif b[5]=='wheel':
        fr.paste(crop(src,586,78),(0,1150))
        for tp in near:
            x,y=tp['xy']
            if 586<y<664: ring(d,(x-X0)*S,1150+(y-586)*S,st,tp['t'])
        put(fr,CP,540,740,t,6.95,10.6);put(fr,C2,540,1035,t,7.5,10.6);put(fr,CT,560,1450,t,9.55,10.6)
    elif b[5]=='text':
        fr.paste(crop(src,1326,84),(0,1180))
        for tp in near:
            x,y=tp['xy']
            if 1326<y<1410: ring(d,(x-X0)*S,1180+(y-1326)*S,st,tp['t'])
        n=0 if t<11.45 else min(4,1+int((t-11.45)/.3))
        if n: put(fr,sms(n),560,860,t,11.45,14.0,pop=(n==1))
    else:
        fr.paste(crop(src,150,225),(0,BY));d.line((0,BY+675,1080,BY+675),fill=(230,224,210),width=3)
        put(fr,C3,540,1365,t,14.3,END+1)
    # header pill + chapter dots + label
    d.rounded_rectangle((62,258,62+520,312),27,fill=INK);d.text((62+260,285),'START IT WITH AI · No. 3',font=FB(28),fill='white',anchor='mm')
    for j in range(len(HB)):
        cx=640+j*34;d.ellipse((cx-9,276,cx+9,294),fill=MINT if j<=ch else W_,outline=INK,width=3)
    d.text((62,324),'Made with AI: page by Claude · made-up shop',font=FM(28),fill=INK)
    # headline with ONE continuous highlight box
    words=b[2].split();hl=b[3].split();fs=70
    while fs>58 and d.textlength(b[2],font=FB(fs))>940: fs-=2
    f=FB(fs)
    lines=[[]]
    for w in words:
        if lines[-1] and d.textlength(' '.join(lines[-1]+[w]),font=f)>940: lines.append([w])
        else: lines[-1].append(w)
    hs=len(words)-len(hl) if words[-len(hl):]==hl else words.index(hl[0])
    y=366;k=0
    for L in lines:
        x=62;pos=[]
        for w in L: pos.append((x,w,k));x+=d.textlength(w+' ',font=f);k+=1
        hw=[p for p in pos if hs<=p[2]<hs+len(hl)]
        if hw and (ch==0 or t>=b[0]+hw[-1][2]*0.06):
            x1=hw[0][0];x2=hw[-1][0]+d.textlength(hw[-1][1],font=f)
            d.rounded_rectangle((x1-8,y-6,x2+8,y+fs*1.12),12,fill=MINT,outline=INK,width=3)
        for x,w,kk in pos:
            on=ch==0 or t>=b[0]+kk*0.06
            d.text((x,y),w,font=f,fill=INK if on else (27,26,43,40))
        y+=fs*1.17
    for tk in [h[0] for h in HB[1:]]:
        p=(t-tk)/.3
        if 0<=p<=1: wx=int(-200+1480*sm(p));d.rectangle((wx-160,BY,wx,BY+BH),fill=MINT)
    fr.convert('RGB').save(OUT+'/f%04d.jpg'%i,quality=92)
print(N)
