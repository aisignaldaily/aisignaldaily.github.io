# Start it with AI No. 3: composes /tmp/rec3 (untouched page, fake clock) + captions/cards -> /tmp/fr3/f%04d.jpg
import json,math,os
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/aisignaldaily.github.io/tools/fonts/'
FB=lambda s:ImageFont.truetype(R+'Inter-Bold.otf',s);FM=lambda s:ImageFont.truetype(R+'Inter-Medium.otf',s);FA=lambda s:ImageFont.truetype(R+'Anton-Regular.ttf',s)
W=json.load(open(os.path.dirname(__file__)+'/words.json'));AT=[.15,3.75,6.5,10.65,13.8];END=18.9
INK=(27,26,43);MINT=(61,245,200);HL={'broke.','bill.','live.','93','zero','button.','caption.','guide.'}
CH=[]
for i,L in enumerate(W):
    ws=[];
    for t,w in L['w']:
        if w.startswith('-') and ws: ws[-1][1]+=w; continue
        ws.append([AT[i]+t,w])
    cur=[]
    for w in ws:
        cur.append(w)
        if w[1][-1] in '.,:' or len(cur)==4: CH.append(cur);cur=[]
    if cur: CH.append(cur)
rec=json.load(open('/tmp/rec3/rec.json'));TAPS=rec['taps']
os.makedirs('/tmp/fr3',exist_ok=True)
sm=lambda x:0 if x<0 else 1 if x>1 else x*x*(3-2*x)
def back(x):
    x=min(max(x,0),1);c=1.7;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def card(lines,w,h,rot,bg=(255,253,248),fg=INK):
    im=Image.new('RGBA',(w+60,h+60),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle((36,40,w+36,h+40),34,fill=(30,20,10,90));d.rounded_rectangle((24,24,w+24,h+24),34,fill=bg,outline=INK,width=6)
    y=44
    for txt,f,col in lines: d.text((24+w/2,y),txt,font=f,fill=col or fg,anchor='ma');y+=f.size*1.22
    return im.rotate(rot,resample=Image.BICUBIC,expand=True)
C1=card([('1 PROMPT · 93 S',FB(36),(15,127,99)),('0 EDITS',FA(118),None)],640,250,3)
C2=card([('NOT IN OUR PROMPT',FB(34),(15,127,99)),('AI added it ↓',FB(64),None)],560,170,-3)
C3=card([('TOMORROW · No. 4',FB(36),(15,127,99)),('A 10-PAGE GUIDE',FA(112),None)],760,250,-2)
def put(fr,c,cx,cy,t,t0,t1):
    o=sm((t-t0)/.08)*(1-sm((t-t1)/.12))
    if o<=0: return
    s=1.45-.45*back((t-t0)/.32);c2=c.resize((int(c.width*s),int(c.height*s)))
    if o<1: a=c2.split()[3].point(lambda v:int(v*o));c2.putalpha(a)
    fr.alpha_composite(c2,(int(cx-c2.width/2),int(cy-c2.height/2+math.sin(t*2.6+t0)*6)))
BG=Image.open('/tmp/rec3/000.jpg').getpixel((8,1600))
def ytop(t):  # css top of page window
    a,b=95,330
    if t<10.9: return a
    if t<11.5: return a+(b-a)*sm((t-10.9)/.6)
    if t<12.3: return b
    if t<12.9: return b+(a-b)*sm((t-12.3)/.6)
    return a
N=round(END*30);S=2.77;TOP=560;H=1040
for i in range(N):
    t=i/30;src=Image.open('/tmp/rec3/%03d.jpg'%min(i,569))
    fr=Image.new('RGBA',(1080,1920),BG);y0=ytop(t)
    fr.paste(src.crop((0,int(y0*S),1080,int(y0*S)+H)),(0,TOP))
    d=ImageDraw.Draw(fr)
    # finger
    for tp in TAPS:
        if tp['t']-.25<=t<=tp['t']+.4:
            x,y=tp['xy'];sx=x*S;sy=TOP+(y-y0)*S;r=70*(1.3-.3*sm((t-tp['t']+.25)/.25))*(1-.2*math.exp(-((t-tp['t']-.07)/.08)**2))
            if TOP<sy<TOP+H: d.ellipse((sx-r-4,sy-r-4,sx+r+4,sy+r+4),outline=INK,width=4);d.ellipse((sx-r,sy-r,sx+r,sy+r),outline=MINT,width=11)
    # header
    d.rounded_rectangle((62,232,62+520,286),27,fill=INK);d.text((62+260,259),'START IT WITH AI · No. 3',font=FB(28),fill='white',anchor='mm')
    # caption chunk
    k=0
    for j,c in enumerate(CH):
        if t>=c[0][0]-.05: k=j
    if t>=END-.45: k=0
    x=62;f=FB(80)
    for w in CH[k]:
        on=t>=w[0]-.03 or t>=END-.45
        tw=d.textlength(w[1]+' ',font=f)
        if on and w[1] in HL:
            bw=d.textlength(w[1],font=f);d.rounded_rectangle((x-8,322,x+bw+8,420),12,fill=MINT,outline=INK,width=3)
        d.text((x,330),w[1],font=f,fill=INK if on else (27,26,43,60))
        x+=tw
    d.text((64,448),'Made with AI: page by Claude · AI voice · made-up shop',font=FM(27),fill=INK)
    put(fr,C1,560,1540,t,6.6,10.45)
    put(fr,C2,640,1205,t,11.55,12.45)
    put(fr,C3,540,1545,t,13.85,END-.05)
    fr.convert('RGB').save('/tmp/fr3/f%04d.jpg'%i,quality=92)
print(N)
