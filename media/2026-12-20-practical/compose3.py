# Start it with AI No. 3, backup cut (same build): page fills the frame, real prompt line on screen, wheel buttons under the bike
import json,math,os
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/aisignaldaily.github.io/tools/fonts/'
FB=lambda s:ImageFont.truetype(R+'Inter-Bold.otf',s);FM=lambda s:ImageFont.truetype(R+'Inter-Medium.otf',s);FA=lambda s:ImageFont.truetype(R+'Anton-Regular.ttf',s)
W=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/words3.json'));AT=[.12,3.55,6.8,9.95,12.15];END=16.25
INK=(27,26,43);MINT=(61,245,200);GREEN=(15,127,99);HL={'broken.','up.','Zero','button.','job.','mechanic.','winter'}
CH=[]
for i,L in enumerate(W):
    ws=[]
    for t,w in L['w']:
        if w.startswith('-') and ws: ws[-1][1]+=w; continue
        ws.append([AT[i]+t,w])
    cur=[];sents=[]
    for w in ws:
        cur.append(w)
        if w[1][-1] in '.' : sents.append(cur);cur=[]
    if cur: sents.append(cur)
    m=[]
    for se in sents:
        if m and len(m[-1])<=2: m[-1]=m[-1]+se
        else: m.append(se)
    for se in m:
        if len(se)<=5: CH.append(se)
        else: h=(len(se)+1)//2;CH.append(se[:h]);CH.append(se[h:])
rec=json.load(open('/tmp/rec4/rec.json'));TAPS=rec['taps']
os.makedirs('/tmp/fr5',exist_ok=True)
sm=lambda x:0 if x<0 else 1 if x>1 else x*x*(3-2*x)
def back(x):
    x=min(max(x,0),1);c=1.7;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def card(lines,w,h,rot,bg=(255,253,248)):
    im=Image.new('RGBA',(w+60,h+60),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle((36,40,w+36,h+40),34,fill=(30,20,10,90));d.rounded_rectangle((24,24,w+24,h+24),34,fill=bg,outline=INK,width=6)
    y=44
    for txt,f,col in lines: d.text((24+w/2,y),txt,font=f,fill=col or INK,anchor='ma');y+=f.size*1.25
    return im.rotate(rot,resample=Image.BICUBIC,expand=True)
C1=card([('1 PROMPT · 93 S · 0 EDITS',FB(50),None)],720,86,3)
SM=card([('READY TO SEND ✓',FB(38),(255,255,255)),("Hi Flat Fix! I'd like",FB(46),(255,255,255)),('this repair: ...',FB(46),(255,255,255)),('Total: $170',FA(110),(255,255,255))],700,380,-2,bg=(47,123,255))
CP=card([('OUR PROMPT:',FB(40),GREEN),('"Bent wheel: $25"',FA(104),None)],760,220,-2)
C2=card([('AI added these ↓',FA(80),None)],600,120,-3,bg=MINT)
C3=card([('TOMORROW · No. 4',FB(38),GREEN),('A WINTER GUIDE',FA(100),None)],700,200,-2)
def put(fr,c,cx,cy,t,t0,t1):
    o=sm((t-t0)/.08)*(1-sm((t-t1)/.12))
    if o<=0: return
    s=1.45-.45*back((t-t0)/.32);c2=c.resize((int(c.width*s),int(c.height*s)))
    if o<1: c2.putalpha(c2.split()[3].point(lambda v:int(v*o)))
    fr.alpha_composite(c2,(int(cx-c2.width/2),int(cy-c2.height/2+math.sin(t*2.6+t0)*6)))
BG=Image.open('/tmp/rec4/000.jpg').getpixel((8,3300));S=3.2;X0=21
BY,BT,BB=486,1196,(160,382)   # bike region css 150-372 at screen 470; lower region at 1185
def lower(t): return 585 if 8.2<=t<9.9 else 1329 if 9.9<=t<12.1 else 350
N=round(END*30)
for i in range(N):
    t=i/30;src=Image.open('/tmp/rec4/%03d.jpg'%min(i,497))
    fr=Image.new('RGBA',(1080,1920),BG);d=ImageDraw.Draw(fr)
    d.rounded_rectangle((-20,BY-14,1100,BY+1030+14),40,fill=(255,253,248),outline=INK,width=8)
    xs=int(X0*S)
    ly=lower(t)
    if ly==350: fr.paste(src.crop((xs,int(BB[0]*S),xs+1080,int(BB[0]*S)+1030)),(0,BY))
    else:
        fr.paste(src.crop((xs,int(BB[0]*S),xs+1080,int(BB[0]*S)+710)),(0,BY))
        fr.paste(src.crop((xs,int(ly*S),xs+1080,int(ly*S)+288)),(0,BT))
        d.line((0,BT-2,1080,BT-2),fill=(230,224,210),width=3)
    for tp in TAPS:
        if tp['t']-.25<=t<=tp['t']+.4:
            x,y=tp['xy'];sx=(x-X0)*S
            sy=BY+(y-BB[0])*S if (y<382 or ly==350) else (BT+(y-ly)*S if ly<=y<=ly+90 else -999)
            r=72*(1.3-.3*sm((t-tp['t']+.25)/.25))*(1-.2*math.exp(-((t-tp['t']-.07)/.08)**2))
            if sy>0: d.ellipse((sx-r-4,sy-r-4,sx+r+4,sy+r+4),outline=INK,width=4);d.ellipse((sx-r,sy-r,sx+r,sy+r),outline=MINT,width=11)
    d.rounded_rectangle((62,262,62+520,316),27,fill=INK);d.text((62+260,289),'START IT WITH AI · No. 3',font=FB(28),fill='white',anchor='mm')
    k=0
    for j,c in enumerate(CH):
        if t>=c[0][0]-.05: k=j
    fs=80
    while d.textlength(' '.join(w[1] for w in CH[k]),font=FB(fs))>930: fs-=4
    f=FB(fs);x=62
    for w in CH[k]:
        on=t>=w[0]-.03
        if on and w[1] in HL:
            bw=d.textlength(w[1],font=f);d.rounded_rectangle((x-8,332,x+bw+8,332+fs*1.2),12,fill=MINT,outline=INK,width=3)
        d.text((x,340),w[1],font=f,fill=INK if on else (27,26,43,60));x+=d.textlength(w[1]+' ',font=f)
    d.text((64,436),'Made with AI: page by Claude · AI voice · made-up shop',font=FM(30),fill=INK)
    put(fr,C1,560,1160,t,3.6,6.7)
    put(fr,CP,540,800,t,6.75,8.35)
    put(fr,C2,600,1132,t,8.4,9.9)
    put(fr,SM,560,820,t,10.55,12.1)
    put(fr,C3,560,640,t,12.2,END+1)
    fr.convert('RGB').save('/tmp/fr5/f%04d.jpg'%i,quality=92)
print(N,[' '.join(w[1] for w in c) for c in CH])
