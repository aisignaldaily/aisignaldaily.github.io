# Builds slide 1: paper titlecard with the Higgsfield robot image as the hero (instead of the card stack).
import sys,json; sys.path.insert(0,sys.argv[1]); import carousel as c
from PIL import Image, ImageDraw
spec=json.load(open(sys.argv[2])); c.set_theme("paper"); s=spec["slides"][0]
def tc(s,n,T):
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
    hero=Image.open(sys.argv[3]).convert("RGBA"); sz=min(1200-(y+30), 640); hero=hero.resize((sz,sz))
    m=Image.new("L",(sz,sz),0); ImageDraw.Draw(m).rounded_rectangle((0,0,sz-1,sz-1),40,fill=255); hero.putalpha(m)
    img.alpha_composite(hero,(int(c.W/2-sz/2),y+30))
    d.text((c.W-70-d.textlength("Made with AI",font=c.F(c.IM,24)),y+40+sz),"Made with AI",font=c.F(c.IM,24),fill=c.MUTED)
    return img
c.R["titlecard"]=tc
spec["slides"]=[s]; json.dump(spec,open("/tmp/cov.json","w")); c.main("/tmp/cov.json")
