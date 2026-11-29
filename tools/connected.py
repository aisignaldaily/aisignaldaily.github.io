#!/usr/bin/env python3
"""CONNECTED CAROUSEL (STYLE.md "CONNECTED CAROUSEL", Nov 28, 2026): one mint signal line runs across ALL slides
(render one wide canvas, cut into 1080x1350 slides), a numbered node per step, and a "next" card that straddles each seam
so every slide visibly continues into the next. Paper theme. Usage: python3 tools/connected.py spec.json
spec = {"outdir":"out","series":"BUILD IT","handle":"@aisignaldaily.news",
        "slides":[{"title":"Your first AI hire","sub":"in 4 steps","next":"swipe"},
                  {"title":"1  Pick one job","sub":"the one you hate most","next":"next: the task"}, ...]}
The last slide has no "next". Body text, Try-this boxes etc. can be drawn on top afterwards (y 420-700 and 1000-1180 are free)."""
import json, math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); W,H=1080,1350
PAPER=(246,242,233); INK=(18,22,28); MINT=(61,245,200); MINTD=(20,150,120); MUT=(110,116,124)
F=lambda f,s: ImageFont.truetype(f"{HERE}/fonts/{f}",s)
def main(p):
    s=json.load(open(p)); sl=s["slides"]; N=len(sl); out=s.get("outdir","."); os.makedirs(out,exist_ok=True)
    img=Image.new("RGB",(W*N,H),PAPER); d=ImageDraw.Draw(img)
    for x in range(0,W*N,44):
        for y in range(0,H,44): d.ellipse((x-2,y-2,x+2,y+2),fill=(232,227,216))
    pts=[(i,860+120*math.sin(i/(W*N)*math.pi*3.2)+40*math.sin(i/(W*N)*math.pi*9)) for i in range(0,W*N+1,6)]
    g=Image.new("RGBA",img.size,(0,0,0,0)); ImageDraw.Draw(g).line(pts,fill=MINT+(140,),width=40,joint="curve")
    g=g.filter(ImageFilter.GaussianBlur(18)); img.paste(g,(0,0),g); d=ImageDraw.Draw(img)
    d.line(pts,fill=MINTD,width=12,joint="curve")
    for k,c in enumerate(sl):
        x0=k*W
        d.text((x0+70,150),f"{s.get('series','')}  ·  {k+1}/{N}",font=F("Inter-Bold.otf",30),fill=MUT)
        d.text((x0+70,215),c["title"],font=F("Inter-Bold.otf",104 if k==0 else 88),fill=INK)
        d.text((x0+70,345 if k==0 else 330),c.get("sub",""),font=F("Inter-Medium.otf",48),fill=MUT)
        cx=x0+W*0.55; cy=min(pts,key=lambda q:abs(q[0]-cx))[1]
        d.ellipse((cx-46,cy-46,cx+46,cy+46),fill=INK); d.ellipse((cx-34,cy-34,cx+34,cy+34),fill=MINT)
        if k: d.text((cx,cy),str(k),font=F("Inter-Bold.otf",40),fill=INK,anchor="mm")
        if c.get("next") and k<N-1:
            sx=x0+W-300; sy=cy-330 if k%2==0 else cy+110
            d.rounded_rectangle((sx,sy,sx+480,sy+150),28,fill="white",outline=INK,width=4)
            d.text((sx+28,sy+28),c["next"],font=F("Inter-Bold.otf",34),fill=INK)
            d.text((sx+330,sy+28),"→",font=F("Inter-Bold.otf",34),fill=INK)
            d.rounded_rectangle((sx+28,sy+92,sx+440,sy+110),9,fill=MINT)
        d.text((x0+70,H-110),s.get("handle","@aisignaldaily.news"),font=F("Inter-Medium.otf",28),fill=MUT)
    files=[]
    for k in range(N):
        f=f"{out}/{k+1:02d}.jpg"; img.crop((k*W,0,(k+1)*W,H)).save(f,quality=92); files.append(f)
    print(json.dumps(files))
if __name__=="__main__": main(sys.argv[1])
