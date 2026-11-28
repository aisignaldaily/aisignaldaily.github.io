# Renders this post: carousel.py + two local types: "herocard" (paper titlecard with the AI hero image) and "shot" (official screenshot slide).
import sys,json; sys.path.insert(0,sys.argv[1]); import carousel as c
from PIL import Image, ImageDraw
HERO=sys.argv[3]
def frame(img,path,y,maxh):
    im=Image.open(path).convert("RGB"); r=min((c.W-140)/im.width,maxh/im.height); im=im.resize((int(im.width*r),int(im.height*r)))
    fr=Image.new("RGBA",(im.width+12,im.height+12),(0,0,0,0)); ImageDraw.Draw(fr).rounded_rectangle((0,0,fr.width-1,fr.height-1),22,fill=(16,19,24))
    fr.paste(im,(6,6)); img.alpha_composite(fr,(int((c.W-fr.width)/2),int(y))); return y+fr.height
def herocard(s,n,T):
    img,d=c.layer(); y=150
    c.pill(d,70,y,s["kicker"],c.HL,(16,19,24),32,26); y+=130
    f=c.F(c.IB,s.get("size",112))
    for text,col in ((s["line1"],c.WHITE),(s["line2"],c.MUTED)):
        for ln in c.wrap(d,text,f,940):
            x=70
            for w in ln:
                ww=d.textlength(w.strip("*")+" ",font=f)
                if w.startswith("*"): d.rectangle((x-8,y+16,x+ww-d.textlength(" ",font=f)+8,y+int(s.get("size",112)*0.98)),fill=c.HL); d.text((x,y),w.strip("*"),font=f,fill=c.WHITE)
                else: d.text((x,y),w.strip("*"),font=f,fill=col)
                x+=ww
            y+=int(s.get("size",112)*1.06)
    if s.get("sub"): y=c.para(d,s["sub"],y+24,38,c.MUTED,940,False,70)
    sz=int(min(1170-(y+30),620)); hero=Image.open(HERO).convert("RGBA").resize((sz,sz))
    m=Image.new("L",(sz,sz),0); ImageDraw.Draw(m).rounded_rectangle((0,0,sz-1,sz-1),40,fill=255); hero.putalpha(m)
    img.alpha_composite(hero,(int(c.W/2-sz/2),y+30)); d=ImageDraw.Draw(img)
    t="Made with AI"; d.text((int(c.W/2+sz/2)-d.textlength(t,font=c.F(c.IM,24)),y+40+sz),t,font=c.F(c.IM,24),fill=c.MUTED)
    return img
def shot(s,n,T):
    img,d=c.layer(); y=150
    c.pill(d,70,y,s["kicker"],c.HL,(16,19,24),28,22); y+=110
    y=c.head(d,s["headline"],y,s.get("size",80),center=False,x0=70)+20
    y=c.para(d,s["body"],y,34,c.MUTED,940,False,70)+30
    y=frame(img,s["image"],y,560)+24; d=ImageDraw.Draw(img)
    c.para(d,s["note"],y,26,c.MUTED,940,False,70)
    return img
c.R["herocard"]=herocard; c.R["shot"]=shot
_main=c.main
spec=json.load(open(sys.argv[2]))
if spec["slides"][0]["type"]=="herocard": pass
c.main(sys.argv[2])
