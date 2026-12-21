# Backup Dec 21 5:45 PM: Wild but true bonus "Same AI. Two countries. Opposite results." (silent, dark, code-made + real page crops)
import math,os,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R=os.path.expanduser('~/bk21/repo/tools/fonts/');D=os.path.expanduser('~/bk21/')
FB=lambda s:ImageFont.truetype(R+'Inter-Bold.otf',s);FM=lambda s:ImageFont.truetype(R+'Inter-Medium.otf',s);FA=lambda s:ImageFont.truetype(R+'Anton-Regular.ttf',s)
BG=(13,15,22);INK=(27,26,43);MINT=(61,245,200);WH=(245,246,250);GREY=(150,156,170);RED=(255,92,92);PANEL=(26,29,40)
OUT=sys.argv[1] if len(sys.argv)>1 else D+'frb'
HB=[(0.0,3.4,"Same AI. Two countries. Opposite results.","Opposite results."),
    (3.4,7.0,"U.S. teachers got AI tools. Scores rose.","Scores rose."),
    (7.0,10.0,"Middle-school math gained most.","gained most."),
    (10.0,13.4,"Turkey tried it. No gain.","No gain."),
    (13.4,17.0,"Kids of weaker teachers did worse.","did worse."),
    (17.0,20.6,"The gap: 2 years vs 10 weeks.","2 years"),
    (20.6,24.4,"Send this to a teacher you know.","a teacher")]
END=24.4
sm=lambda x:0 if x<0 else 1 if x>1 else x*x*(3-2*x)
def back(x):
    x=min(max(x,0),1);c=1.7;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def card(lines,w,h,rot,bg=(255,253,248),fg=INK):
    im=Image.new('RGBA',(w+60,h+60),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle((36,40,w+36,h+40),30,fill=(0,0,0,140));d.rounded_rectangle((24,24,w+24,h+24),30,fill=bg,outline=INK,width=5)
    y=44
    for txt,f,col in lines: d.text((24+w/2,y),txt,font=f,fill=col or fg,anchor='ma');y+=f.size*1.25
    return im.rotate(rot,resample=Image.BICUBIC,expand=True)
def put(fr,c,cx,cy,t,t0,t1):
    o=sm((t-t0)/.08)*(1-sm((t-t1)/.12))
    if o<=0: return
    s=1.4-.4*back((t-t0)/.32);c2=c.resize((int(c.width*s),int(c.height*s)))
    if o<1: c2.putalpha(c2.split()[3].point(lambda v:int(v*o)))
    fr.alpha_composite(c2,(int(cx-c2.width/2),int(cy-c2.height/2+math.sin(t*2.4+t0)*5)))
# proof tiles from the real article (cropped at sentence starts), with a mint highlight band on given line range
def tile(name,crop,hl,w=900):
    im=Image.open(D+name).convert('RGB');im=im.crop(crop);s=w/im.width;im=im.resize((w,int(im.height*s)))
    ov=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(ov)
    for (y0,y1) in hl: d.rectangle((0,int(y0*s),w,int(y1*s)),fill=(61,245,200,95))
    im=Image.alpha_composite(im.convert('RGBA'),ov)
    fr=Image.new('RGBA',(w+40,im.height+90),(0,0,0,0));d=ImageDraw.Draw(fr)
    d.rounded_rectangle((8,14,w+36,im.height+86),22,fill=(0,0,0,150));d.rounded_rectangle((0,0,w+28,im.height+72),22,fill=WH,outline=MINT,width=5)
    fr.paste(im,(14,14));d.text((18,im.height+26),'Source: The Hechinger Report, Dec 14, 2026',font=FM(26),fill=INK)
    return fr
T007=tile('p007.png',(0,0,983,902),[(325,455)],w=820)   # "achievement had improved almost 0.07 standard deviations"
T015=tile('p015.png',(0,0,983,601),[(0,150),(300,375),(450,525)])
TTK=tile('pturk.png',(0,0,983,827),[(330,470),(485,640)])
C_SC=card([('ABOUT AS BIG AS',FB(40),(15,127,99)),('SHRINKING CLASSES',FA(88),None)],780,200,-2)
C_DIFF=card([('U.S.: 2 YEARS',FA(88),None),('TURKEY: 10 WEEKS',FA(88),None)],760,260,2,bg=MINT)
C_NEXT=card([('TONIGHT 7:45 PM · VIRAL CLAIM, CHECKED',FB(34),(15,127,99)),('Does 1 ChatGPT question',FA(70),None),('drink a bottle of water?',FA(70),None)],880,280,-2)
C_FOOT=card([('Districts chose to buy it.',FB(36),None),('Not a lab trial.',FB(36),None)],560,120,3,bg=MINT)
def bars(fr,t,cy=1000,h=720):
    d=ImageDraw.Draw(fr);x0=90;w=900
    d.rounded_rectangle((x0,cy-h//2,x0+w,cy+h//2),28,fill=PANEL)
    d.text((x0+40,cy-h//2+30),'TEST SCORES vs. SCHOOLS WITHOUT THE AI',font=FB(30),fill=GREY)
    base=cy+h//2-120;d.line((x0+40,base,x0+w-40,base),fill=GREY,width=4)
    g=sm((t+1.0)/2.2);bh=int(280*g)
    d.rounded_rectangle((x0+120,base-bh,x0+380,base),16,fill=MINT)
    d.text((x0+250,base-bh-20),'+0.07' if g>0.2 else '',font=FA(84),fill=WH,anchor='md')
    flat=6+int(4*math.sin(t*9))*(1 if t<2.5 else 0)
    d.rounded_rectangle((x0+520,base-flat,x0+780,base),6,fill=RED)
    d.text((x0+650,base-40),'0' if g>0.2 else '',font=FA(84),fill=WH,anchor='md')
    d.text((x0+250,base+20),'U.S., 2 YEARS',font=FB(34),fill=WH,anchor='ma');d.text((x0+650,base+20),'TURKEY, 10 WEEKS',font=FB(34),fill=WH,anchor='ma')
    d.text((x0+250,base+64),'average, in std. dev.',font=FM(24),fill=GREY,anchor='ma');d.text((x0+650,base+64),'average gain',font=FM(24),fill=GREY,anchor='ma')
os.makedirs(OUT,exist_ok=True)
N=round(END*30)
for i in range(N):
    t=i/30;ch=max(j for j,b in enumerate(HB) if t>=b[0]);b=HB[ch]
    fr=Image.new('RGBA',(1080,1920),BG);d=ImageDraw.Draw(fr)
    # subtle moving grid
    off=int(t*20)%60
    for y in range(500+off,1500,60): d.line((0,y,1080,y),fill=(20,23,32),width=2)
    if ch==0: bars(fr,t)
    elif ch==1:
        put(fr,T007,540,960,t,3.45,7.0);put(fr,C_FOOT,700,1445,t,4.6,7.0)
    elif ch==2:
        put(fr,T015,540,880,t,7.05,10.0);put(fr,C_SC,540,1330,t,7.7,10.0)
    elif ch in (3,4):
        put(fr,TTK,540,960,t,10.05,17.0)
        if ch==4:
            s=sm((t-13.5)/.3);d.rectangle((90,1395,90+int(880*s),1405),fill=RED)
    elif ch==5:
        bars(fr,t-17.0+2.0,cy=860,h=600);put(fr,C_DIFF,540,1320,t,17.4,20.6)
    else:
        bars(fr,3.0,cy=760,h=480) if False else None
        put(fr,C_NEXT,540,1000,t,20.9,END+1)
    # header
    d.rounded_rectangle((62,258,62+400,312),27,fill=MINT);d.text((62+200,285),'WILD BUT TRUE · BONUS',font=FB(28),fill=INK,anchor='mm')
    for j in range(len(HB)):
        cx=500+j*32;d.ellipse((cx-9,276,cx+9,294),fill=MINT if j<=ch else BG,outline=MINT,width=3)
    words=b[2].split();hl=b[3].split();fs=70
    while fs>54 and d.textlength(b[2],font=FB(fs))>930: fs-=2
    f=FB(fs);lines=[[]]
    for w in words:
        if lines[-1] and d.textlength(' '.join(lines[-1]+[w]),font=f)>930: lines.append([w])
        else: lines[-1].append(w)
    hs=[k for k in range(len(words)) if words[k:k+len(hl)]==hl][0]
    y=340;k=0
    for L in lines:
        x=62;pos=[]
        for w in L: pos.append((x,w,k));x+=d.textlength(w+' ',font=f);k+=1
        hw=[p for p in pos if hs<=p[2]<hs+len(hl)]
        if hw and (ch==0 or t>=b[0]+hw[-1][2]*0.06):
            x1=hw[0][0];x2=hw[-1][0]+d.textlength(hw[-1][1],font=f)
            d.rounded_rectangle((x1-8,y-6,x2+8,y+fs*1.12),12,fill=MINT)
        for x,w,kk in pos:
            on=ch==0 or t>=b[0]+kk*0.06
            hlw=hs<=kk<hs+len(hl) and hw
            d.text((x,y),w,font=f,fill=(INK if hlw else WH) if on else (60,64,78))
        y+=fs*1.17
    for tk in [h[0] for h in HB[1:]]:
        p=(t-tk)/.3
        if 0<=p<=1: wx=int(-200+1480*sm(p));d.rectangle((wx-160,520,wx,1480),fill=MINT)
    fr.convert('RGB').save(OUT+'/f%04d.jpg'%i,quality=90)
print(N)
