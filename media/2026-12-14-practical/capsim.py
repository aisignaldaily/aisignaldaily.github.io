# Local preview of tools/captions.py output (same grouping/style) for reviewer frames only; the posted file gets the real burn in the sandbox.
import re,sys,os
from PIL import Image,ImageDraw,ImageFont
S="One@0.00 prompt@0.26 built@0.52 this@0.86 app.@1.08 It@1.68 shows@1.72 who@1.92 still@2.16 owes@2.38 you@2.56 money.@2.72 My@3.36 prompt,@3.38 who@4.08 owes@4.24 me,@4.44 how@4.98 much,@5.10 and@5.68 when@5.74 it's@5.88 due.@6.06 Tap@6.62 paid,@6.72 and@7.50 the@7.56 red@7.64 total@7.78 drops.@8.02 A@8.88 week@8.96 later,@9.08 it@9.76 flags@9.80 the@10.02 next@10.28 late@10.46 payers@10.70 on@11.12 its@11.22 own.@11.34 Send@11.88 this@12.04 to@12.26 the@12.46 friend@12.54 chasing@12.72 late@13.10 invoices.@13.40"
W=[(w.split('@')[0],float(w.split('@')[1])) for w in S.split()]
ends=[W[i+1][1] if i+1<len(W) else 13.9 for i in range(len(W))]
ch=[];cur=[]
for i,(w,s) in enumerate(W):
    cur.append(i)
    if len(cur)==3 or re.search(r"[.!?:]$",w): ch.append(cur);cur=[]
if cur: ch.append(cur)
F=ImageFont.truetype([l for l in os.popen("fc-list : file | grep -i 'montserrat/Montserrat\\[wght\\]'").read().split(':')][0].strip(),84)
F.set_variation_by_name('Bold')
def draw(img,t):
    for c in ch:
        if W[c[0]][1]<=t<ends[c[-1]]:
            act=[i for i in c if W[i][1]<=t<ends[i]]
            words=[W[i][0].upper() for i in c]
            d=ImageDraw.Draw(img);txt=" ".join(words);tw=d.textlength(txt,font=F);x=(1080-tw)/2;y=1460-84
            for i,wd in zip(c,words):
                col=(168,245,144) if i in act else (255,255,255)
                d.text((x,y),wd,font=F,fill=col,stroke_width=7,stroke_fill=(0,0,0));x+=d.textlength(wd+" ",font=F)
    return img
os.makedirs('rv',exist_ok=True)
for t in [float(a) for a in sys.argv[1:]]:
    f=f"fr/f{min(503,round(t*30)):04d}.png";im=draw(Image.open(f).convert('RGB'),t);im.save(f"rv/t{t:05.2f}.jpg",quality=85)
