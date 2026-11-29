# Free swaps No. 2 (Nov 29, 2026). Renders all 9 slides with carousel.py (paper theme) + local types:
# herocard (cover with AI hero), bill2 (yearly bill), swap2 (paper swap slide with screenshot + honest catch), sheet (cheat sheet), end2.
# Usage: python3 build.py <repo/tools> spec.json hero.png
import sys,json; sys.path.insert(0,sys.argv[1]); import carousel as c
from PIL import Image, ImageDraw
HERO=sys.argv[3]
INK=(16,19,24); RED=(214,64,64)
def tone_lines(d,s,y,size):
    f=c.F(c.IB,size)
    for text,col in ((s["line1"],c.WHITE),(s["line2"],c.MUTED)):
        for ln in c.wrap(d,text,f,940):
            x=70
            for w in ln:
                ww=d.textlength(w.strip("*")+" ",font=f)
                if w.startswith("*"): d.rectangle((x-8,y+int(size*0.14),x+ww-d.textlength(" ",font=f)+8,y+int(size*1.0)),fill=c.HL); d.text((x,y),w.strip("*"),font=f,fill=c.WHITE)
                else: d.text((x,y),w.strip("*"),font=f,fill=col)
                x+=ww
            y+=int(size*1.08)
    return y
def herocard(s,n,T):
    img,d=c.layer(); y=150
    c.pill(d,70,y,s["kicker"],c.HL,INK,32,26); y+=130
    y=tone_lines(d,s,y,s.get("size",104))
    if s.get("sub"): y=c.para(d,s["sub"],y+20,40 if s.get("sub_bold") else 34,c.WHITE if s.get("sub_bold") else c.MUTED,940,False,70,font=c.IB if s.get("sub_bold") else c.IM)
    if s.get("sub2"): y=c.para(d,s["sub2"],y+4,28,c.MUTED,940,False,70)
    sz=int(min(1180-(y+20),640)); hero=Image.open(HERO).convert("RGBA").resize((sz,sz))
    m=Image.new("L",(sz,sz),0); ImageDraw.Draw(m).rounded_rectangle((0,0,sz-1,sz-1),40,fill=255); hero.putalpha(m)
    img.alpha_composite(hero,(int(c.W/2-sz/2),y+20)); d=ImageDraw.Draw(img)
    t="Made with AI"; d.text((int(c.W/2+sz/2)-d.textlength(t,font=c.F(c.IM,24)),y+30+sz),t,font=c.F(c.IM,24),fill=c.MUTED)
    return img
def bill2(s,n,T):
    img,d=c.layer(); y=150
    c.pill(d,70,y,s["kicker"],c.HL,INK,28,22); y+=110
    y=tone_lines(d,s,y,s.get("size",84))+20
    items=s["items"]; tot=sum(i["price"] for i in items)
    d.rounded_rectangle((70,y,c.W-70,y+78*len(items)+140),28,fill=c.CARD); yy=y+34
    for i in items:
        d.text((110,yy),i["name"],font=c.F(c.IB,36),fill=c.WHITE); d.text((110+d.textlength(i["name"]+"  ",font=c.F(c.IB,36)),yy+5),i.get("plan",""),font=c.F(c.IM,30),fill=c.MUTED)
        p=f'${i["price"]:g}/yr'; d.text((c.W-110-d.textlength(p,font=c.F(c.IB,36)),yy),p,font=c.F(c.IB,36),fill=RED); yy+=78
    d.line((110,yy+4,c.W-110,yy+4),fill=(200,196,186),width=2)
    t=f'${tot:,.0f}/yr'; d.text((110,yy+34),"Every year",font=c.F(c.IB,36),fill=c.WHITE); d.text((c.W-110-d.textlength(t,font=c.F(c.IB,64)),yy+18),t,font=c.F(c.IB,64),fill=c.WHITE)
    y=yy+150
    y=c.para(d,s["note"],y+10,28,c.MUTED,940,False,70)
    if s.get("teaser"): d.text((70,y+24),s["teaser"],font=c.F(c.IB,34),fill=c.ACC)
    return img
def frame(img,path,y,maxh,maxw=None):
    im=Image.open(path).convert("RGB"); maxw=maxw or c.W-140; r=min(maxw/im.width,maxh/im.height); im=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
    fr=Image.new("RGBA",(im.width+12,im.height+12),(0,0,0,0)); ImageDraw.Draw(fr).rounded_rectangle((0,0,fr.width-1,fr.height-1),20,fill=(200,196,186))
    fr.paste(im,(6,6)); img.alpha_composite(fr,(70 if fr.width>700 else int((c.W-fr.width)/2),int(y))); return y+fr.height
def swap2(s,n,T):
    img,d=c.layer(); y=150
    x=c.pill(d,70,y,f'SWAP {s["num"]}',c.HL,INK,28,22)
    d.text((x+20,y+12),f'{s["paid"]}  →  {s["free"]}',font=c.F(c.IB,32),fill=c.MUTED); y+=100
    y=c.head(d,s["headline"],y,s.get("size",96),center=False,x0=70)+14
    y=c.para(d,s["body"],y,32,c.SOFT,940,False,70)+18
    y=frame(img,s["image"],y,s.get("img_h",330))+26; d=ImageDraw.Draw(img)
    x=c.pill(d,70,y,"YOU PAY "+s["price"],RED,(255,255,255),30,22)
    for t,fill,ink in s.get("pills",[["FREE $0",None,None]]):
        x=c.pill(d,x+14,y,t,c.HL if fill is None else tuple(fill),INK if ink is None else tuple(ink),30,22)
    y+=86
    y=c.para(d,"Catch: "+s["catch"],y,29,c.WHITE,940,False,70,font=c.IB)
    y=c.para(d,s["src"],y+4,22,c.MUTED,940,False,70)
    if s.get("teaser"): d.text((70,y+16),s["teaser"],font=c.F(c.IB,32),fill=c.ACC)
    return img
def sheet(s,n,T):
    img,d=c.layer(); y=150
    c.pill(d,70,y,s["kicker"],c.HL,INK,28,22); y+=110
    y=c.head(d,s["headline"],y,s.get("size",96),center=False,x0=70)+20
    rows=s["rows"]; rh=s.get("rh",150)
    d.rounded_rectangle((70,y,c.W-70,y+rh*len(rows)+20),28,fill=c.CARD); yy=y+22
    for k,(paid,price,free,catch) in enumerate(rows):
        d.text((105,yy),paid,font=c.F(c.IB,32),fill=c.MUTED); pw=d.textlength(paid+"  ",font=c.F(c.IB,32))
        d.text((105+pw,yy+2),price,font=c.F(c.IB,28),fill=RED)
        d.text((105,yy+44),"→ "+free,font=c.F(c.IB,40),fill=c.WHITE)
        d.text((105,yy+98),catch,font=c.F(c.IM,26),fill=c.SOFT)
        if k<len(rows)-1: d.line((105,yy+rh-12,c.W-105,yy+rh-12),fill=(210,206,196),width=2)
        yy+=rh
    c.para(d,s["note"],yy+30,24,c.MUTED,940,False,70)
    return img
def end2(s,n,T):
    img,d=c.layer(); y=150
    c.pill(d,70,y,s["kicker"],c.HL,INK,28,22); y+=120
    y=tone_lines(d,s,y,s.get("size",92))+40
    d.rounded_rectangle((70,y,c.W-70,y+110),55,fill=INK); t=s["button"]; tf=c.F(c.IB,38); d.text(((c.W-d.textlength(t,font=tf))/2,y+32),t,font=tf,fill=c.BG)
    y=c.para(d,s["button_sub"],y+140,30,c.MUTED,940,False,70)+30
    d.rounded_rectangle((70,y,c.W-70,y+200),28,fill=c.CARD)
    d.text((105,y+30),"FOLLOW FOR NO. 3",font=c.F(c.IB,26),fill=c.ACC)
    c.para(d,s["follow"],y+72,34,c.WHITE,870,False,105,font=c.IB)
    return img
for k,v in dict(herocard=herocard,bill2=bill2,swap2=swap2,sheet=sheet,end2=end2).items(): c.R[k]=v
import os
def main(p):
    s=json.load(open(p)); c.set_theme(s.get("theme","dark")); T=s["total"]; n=s.get("start",1); out=s.get("outdir","."); os.makedirs(out,exist_ok=True)
    for sl in s["slides"]:
        bg,_=c.base(n,T,swipe=sl["type"] not in ("end","end2")); L=c.R[sl["type"]](sl,n,T); bb=L.getbbox() or (0,0,c.W,c.H)
        top,bot=130,c.H-140; h=bb[3]-bb[1]; y0=top if sl.get("top",True) else top+max(0,((bot-top)-h)//2)
        if bb[3]-bb[1]>bot-top: print("OVERFLOW slide",n,bb)
        bg.alpha_composite(L.crop((0,bb[1],c.W,bb[3])),(0,y0)); bg.convert("RGB").save(f"{out}/{n:02d}.jpg",quality=92,subsampling=0); n+=1
main(sys.argv[2])
