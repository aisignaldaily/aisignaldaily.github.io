#!/usr/bin/env python3
"""The List No. 2 (Sat Dec 5, 2026 morning carousel). Paper theme, 8 slides, 1080x1350 JPEG.
9 story posts a small business can make with free AI. Run: python3 build.py"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(HERE, "../../tools/fonts")
OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1350
PAPER = (246, 242, 233); INK = (18, 22, 28); GREY = (118, 124, 132); MINT = (61, 245, 200); MINTD = (16, 140, 110); RED = (214, 64, 50)
YEL = (255, 236, 140); PINK = (255, 205, 210); GRN = (200, 240, 215); BLU = (200, 225, 245)
def F(n, s): return ImageFont.truetype(f"{FD}/{n}", s)
B = lambda s: F("Inter-Bold.otf", s); M = lambda s: F("Inter-Medium.otf", s)
N = 7

def base(k, pill="THE LIST · No. 3"):
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for x in range(0, W, 44):
        for y in range(0, H, 44): d.ellipse((x-2, y-2, x+2, y+2), fill=(233, 228, 217))
    w = d.textlength(pill, font=B(28))
    d.rounded_rectangle((60, 60, 60+w+44, 112), 26, fill=INK); d.text((82, 70), pill, font=B(28), fill=MINT)
    d.text((60, H-92), "@aisignaldaily.news", font=M(28), fill=GREY)
    d.text((W-60, H-92), f"{k}/{N}", font=B(28), fill=INK, anchor="ra")
    return im, d

def hl(d, x, y, parts, font, color=INK):
    for txt, on in parts:
        w = d.textlength(txt, font=font)
        if on:
            asc, desc = font.getmetrics(); d.rounded_rectangle((x-8, y+asc*0.30, x+w+8, y+asc+desc*0.55), 10, fill=MINT)
        d.text((x, y), txt, font=font, fill=color); x += w
    return x

def drop(im, layer, x, y, alpha=85, blur=20, off=(0, 14)):
    P = 3*blur
    sh = Image.new("RGBA", (layer.width+2*P, layer.height+2*P), (0, 0, 0, 0))
    sh.paste(Image.new("RGBA", layer.size, (0, 0, 0, alpha)), (P+off[0], P+off[1]), layer.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(blur))
    im.paste(sh, (x-P, y-P), sh); im.paste(layer, (x, y), layer)

def wrap(d, text, font, maxw):
    out, cur = [], ""
    for wd in text.split():
        t = (cur+" "+wd).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: out.append(cur); cur = wd
    out.append(cur); return out

def place(im, layer, angle, center, alpha=90, blur=18):
    r = layer.rotate(angle, expand=True, resample=Image.BICUBIC)
    x, y = int(center[0]-r.width/2), int(center[1]-r.height/2); drop(im, r, x, y, alpha, blur)
    return (x, y, x+r.width, y+r.height)

def stamp(im, text, center, angle=-8, size=46, color=RED):
    f = B(size); tw = int(ImageDraw.Draw(im).textlength(text, font=f))
    s = Image.new("RGBA", (tw+60, size+50), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    d.rounded_rectangle((3, 3, s.width-3, s.height-3), 14, outline=color+(255,), width=6); d.text((30, 18), text, font=f, fill=color+(255,))
    s = s.rotate(angle, expand=True, resample=Image.BICUBIC); im.paste(s, (int(center[0]-s.width/2), int(center[1]-s.height/2)), s)

def swipe(d, text, y=H-170):
    w = d.textlength(text, font=B(30)); x = W-60-w-40
    d.rounded_rectangle((x, y, W-60, y+56), 28, fill="white", outline=INK, width=3); d.text((x+20, y+11), text, font=B(30), fill=INK)

def progress(d, n, y=H-160):
    d.text((60, y+8), f"{n} / 10 collected", font=B(28), fill=INK)
    x = 60; y2 = y+52
    for i in range(10):
        d.rounded_rectangle((x, y2, x+26, y2+14), 7, fill=MINTD if i < n else (220, 214, 202)); x += 33

def trybox(d, x, y, w, text, fs=26):
    lines = wrap(d, text, M(fs), w-150)
    h = 22 + len(lines)*int(fs*1.35) + 18
    d.rounded_rectangle((x, y, x+w, y+h), 16, fill=INK)
    d.rounded_rectangle((x+14, y+14, x+110, y+50), 12, fill=MINT); d.text((x+62, y+32), "TRY", font=B(22), fill=INK, anchor="mm")
    yy = y+20
    for l in lines: d.text((x+128, yy), l, font=M(fs), fill="white"); yy += int(fs*1.35)
    return y+h
