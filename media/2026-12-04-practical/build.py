#!/usr/bin/env python3
"""Talk to anyone No. 1 (Dec 4, 2026 practical carousel). Paper theme, 8 slides, 1080x1350 JPEG.
Google Translate live translate + Gemini 4 Live Translate (Dec 2). Run: python3 build.py"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(HERE, "../../tools/fonts")
W, H = 1080, 1350
PAPER = (246, 242, 233); INK = (18, 22, 28); GREY = (128, 134, 142); MINT = (61, 245, 200); MINTD = (16, 140, 110); RED = (226, 76, 60)
def F(n, s): return ImageFont.truetype(f"{FD}/{n}", s)
B = lambda s: F("Inter-Bold.otf", s); M = lambda s: F("Inter-Medium.otf", s)
N = 8

def base(k):
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for x in range(0, W, 44):
        for y in range(0, H, 44): d.ellipse((x-2, y-2, x+2, y+2), fill=(233, 228, 217))
    t = "TALK TO ANYONE · No. 1"; w = d.textlength(t, font=B(28))
    d.rounded_rectangle((60, 60, 60+w+44, 112), 26, fill=INK); d.text((82, 70), t, font=B(28), fill=MINT)
    d.text((60, H-92), "@aisignaldaily.news", font=M(28), fill=GREY)
    d.text((W-60, H-92), f"{k}/{N}", font=B(28), fill=INK, anchor="ra")
    return im, d

def hl(d, x, y, parts, font):
    for txt, on in parts:
        w = d.textlength(txt, font=font)
        if on:
            asc, desc = font.getmetrics(); d.rounded_rectangle((x-8, y+asc*0.30, x+w+8, y+asc+desc*0.55), 10, fill=MINT)
        d.text((x, y), txt, font=font, fill=INK); x += w
    return x

def drop(im, layer, x, y, alpha=85, blur=20, off=(0, 14)):
    P = 3*blur
    sh = Image.new("RGBA", (layer.width+2*P, layer.height+2*P), (0, 0, 0, 0))
    sh.paste(Image.new("RGBA", layer.size, (0, 0, 0, alpha)), (P+off[0], P+off[1]), layer.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(blur))
    im.paste(sh, (x-P, y-P), sh); im.paste(layer, (x, y), layer)

def card(im, src, width, angle, center, border=14):
    c = Image.open(src).convert("RGB"); r = width / c.width; c = c.resize((int(c.width*r), int(c.height*r)), Image.LANCZOS)
    fr = Image.new("RGB", (c.width+2*border, c.height+2*border), "white"); fr.paste(c, (border, border))
    fr = fr.convert("RGBA").rotate(angle, expand=True, resample=Image.BICUBIC)
    x, y = int(center[0]-fr.width/2), int(center[1]-fr.height/2); drop(im, fr, x, y, 95, 22)
    return (x, y, x+fr.width, y+fr.height)

def panel(w, h, fill, r=30, outline=None):
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle((0, 0, w-1, h-1), r, fill=fill, outline=outline, width=3 if outline else 0); return c

def stamp(im, text, center, angle=-8, size=46, color=RED):
    f = B(size); tw = int(ImageDraw.Draw(im).textlength(text, font=f))
    s = Image.new("RGBA", (tw+60, size+50), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    d.rounded_rectangle((3, 3, s.width-3, s.height-3), 14, outline=color+(255,), width=6); d.text((30, 18), text, font=f, fill=color+(255,))
    s = s.rotate(angle, expand=True, resample=Image.BICUBIC); im.paste(s, (int(center[0]-s.width/2), int(center[1]-s.height/2)), s)

def swipe(d, text):
    w = d.textlength(text, font=B(30)); x = W-60-w-40; y = H-170
    d.rounded_rectangle((x, y, W-60, y+56), 28, fill="white", outline=INK, width=3); d.text((x+20, y+11), text, font=B(30), fill=INK)

def strip(d, cur, y=H-250):
    labs = ["01 Open", "02 Pick a mode", "03 Talk"]; x = 60; w = (W-120-24)//3
    for i, l in enumerate(labs):
        on = (i+1 == cur); d.rounded_rectangle((x, y, x+w, y+64), 18, fill=MINT if on else "white", outline=INK, width=3)
        d.text((x+w/2, y+32), l, font=B(28), fill=INK, anchor="mm"); x += w+12

def wrap(d, text, font, maxw):
    out, cur = [], ""
    for wd in text.split():
        t = (cur+" "+wd).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: out.append(cur); cur = wd
    out.append(cur); return out

def tag(d, x, y, text, fill="white"):
    w = d.textlength(text, font=B(26)); d.rounded_rectangle((x, y, x+w+36, y+48), 24, fill=fill, outline=INK, width=2); d.text((x+18, y+10), text, font=B(26), fill=INK)

def phone(top, bottom, w=520, h=900, label="example"):
    """Phone lying flat: top half reads upside down for the person across the table."""
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w-1, h-1), 70, fill=(28, 32, 40))
    sx0, sy0, sx1, sy1 = 22, 22, w-22, h-22
    d.rounded_rectangle((sx0, sy0, sx1, sy1), 54, fill="white")
    mid = h//2
    d.rectangle((sx0+30, mid-3, sx1-30, mid+3), fill=MINT)
    # bottom half (viewer)
    y = mid+40; d.text((sx0+36, y), "ENGLISH", font=B(24), fill=MINTD); y += 44
    for l in bottom: d.text((sx0+36, y), l, font=B(40), fill=INK); y += 54
    # top half rendered then rotated 180
    th = Image.new("RGBA", (sx1-sx0, mid-sy0), (0, 0, 0, 0)); td = ImageDraw.Draw(th)
    yy = 40; td.text((36, yy), "ESPAÑOL", font=B(24), fill=MINTD); yy += 44
    for l in top: td.text((36, yy), l, font=B(40), fill=INK); yy += 54
    th = th.rotate(180); c.paste(th, (sx0, sy0), th)
    d.rounded_rectangle((w//2-130, h-110, w//2+130, h-62), 24, fill=(240, 240, 240)); d.text((w//2, h-86), "Face to face", font=B(26), fill=INK, anchor="mm")
    if label: d.text((w//2, mid+12), "", font=M(10))
    return c

S = []
TOP = ["¡Feliz Navidad!", "¿Quieres más", "café?"]
BOT = ["Merry Christmas!", "Do you want more", "coffee?"]

# 1 COVER
im, d = base(1)
y = 150; d.text((60, y), "Your in-laws don't", font=B(62), fill=GREY); y += 74
d.text((60, y), "speak English.", font=B(62), fill=GREY); y += 100
d.text((60, y), "Lay your phone", font=B(84), fill=INK); y += 100
hl(d, 60, y, [("flat.", True)], B(84)); y += 132
d.text((60, y), "They read Spanish.", font=B(44), fill=INK); y += 58
d.text((60, y), "You read English.", font=B(44), fill=INK); y += 76
d.text((60, y), "Free · Google Translate", font=M(32), fill=GREY); y += 44
d.text((60, y), "70+ languages (Google)", font=M(32), fill=GREY)
p = phone(TOP, BOT).resize((360, 623), Image.LANCZOS).rotate(-10, expand=True, resample=Image.BICUBIC)
drop(im, p, 578, 440, 110, 26)
stamp(im, "FREE", (200, 960), -8, 64, MINTD)
d.text((60, 1070), "Phone screen = our example", font=M(26), fill=GREY)
swipe(d, "What changed  →"); S.append(im)

# 2 SECOND COVER: it just got faster
im, d = base(2)
y = 150; d.text((60, y), "Google, Dec 2, 2026", font=B(32), fill=MINTD); y += 52
d.text((60, y), "Google Translate's", font=B(68), fill=INK); y += 82
d.text((60, y), "live interpreter", font=B(68), fill=INK); y += 82
hl(d, 60, y, [("just got faster.", True)], B(68)); y += 120
card(im, os.path.join(HERE, "blog_crop.jpg"), 860, -2.5, (540, 680))
# before / after chips
c = panel(430, 230, (228, 228, 226, 255), 24); cd = ImageDraw.Draw(c)
cd.text((30, 26), "BEFORE", font=B(28), fill=GREY); cd.text((30, 70), "3+ sec", font=B(78), fill=GREY); cd.text((30, 172), "until the first words", font=M(26), fill=GREY)
c = c.rotate(3, expand=True, resample=Image.BICUBIC); drop(im, c, 60, 860, 70, 16)
c = panel(430, 230, (190, 250, 230, 255), 24); cd = ImageDraw.Draw(c)
cd.text((30, 26), "NOW", font=B(28), fill=MINTD); cd.text((30, 70), "under 2", font=B(78), fill=INK); cd.text((30, 172), "seconds, says Google", font=M(26), fill=INK)
c = c.rotate(-3, expand=True, resample=Image.BICUBIC); drop(im, c, 560, 850, 70, 16)
d.text((520, 960), "→", font=B(70), fill=INK, anchor="mm")
d.text((60, 1120), "Rolling out in Google Translate + Google Meet (Google blog above).", font=M(28), fill=GREY)
swipe(d, "Start it in 2 taps  →"); S.append(im)

# 3 STEP 1: open it, help page with callouts
im, d = base(3)
y = 150; d.text((60, y), "Step 1 · Open it", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Two taps. ", False), ("That's it.", True)], B(68)); y += 92
d.text((60, y), "Free Translate app → bottom → live translate", font=M(34), fill=GREY)
box = card(im, os.path.join(HERE, "help_crop.jpg"), 900, 1.5, (540, 625))
# callouts with leader lines (positions measured on the crop)
def callout(text, tip, at):
    d.line((tip, at), fill=RED, width=5); d.ellipse((tip[0]-10, tip[1]-10, tip[0]+10, tip[1]+10), fill=RED)
    w = d.textlength(text, font=B(30)); d.rounded_rectangle((at[0], at[1]-30, at[0]+w+40, at[1]+30), 26, fill=RED); d.text((at[0]+20, at[1]-18), text, font=B(30), fill="white")
callout("Tap this", (432, 559), (720, 528))
callout("Then pick a mode", (668, 592), (690, 612))
card(im, os.path.join(HERE, "f2f_crop.jpg"), 760, -1.5, (560, 950))
d.text((60, 1050), "Google Translate Help, read Dec 4, 2026", font=M(26), fill=GREY)
strip(d, 1); swipe(d, "Which mode?  →"); S.append(im)

# 4 STEP 2: pick a mode (tilted cards)
im, d = base(4)
y = 150; d.text((60, y), "Step 2 · Pick a mode", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("One app, ", False), ("4 ways", True), (" to talk", False)], B(66)); y += 110
modes = [("Face to face", "Each person reads their own language on their half of the screen.", (190, 250, 230)),
         ("Conversation", "Translations play out loud. Take turns speaking.", (255, 255, 255)),
         ("Listening", "Headphones on. Hear a speaker in your language.", (255, 255, 255)),
         ("Text only", "Read the translation. No sound.", (255, 255, 255))]
yy = y
for i, (t, b, fill) in enumerate(modes):
    lines = wrap(d, b, M(31), 820); hgt = 80 + 42*len(lines) + 16
    c = panel(950, hgt, fill+(255,), 20, outline=INK if i == 0 else None); cd = ImageDraw.Draw(c)
    cd.text((34, 22), t, font=B(40), fill=INK); ly = 78
    for l in lines: cd.text((34, ly), l, font=M(31), fill=INK); ly += 42
    c = c.rotate([-1.2, 1, -0.8, 1.2][i], expand=True, resample=Image.BICUBIC); drop(im, c, 60, yy, 70, 16); yy += hgt + 20
stamp(im, "BEST AT DINNER", (805, 353), 3, 25, MINTD)
d.text((60, yy+6), "Mode names from Google's help page", font=M(26), fill=GREY)
strip(d, 2); swipe(d, "The table trick  →"); S.append(im)

# 5 STEP 3: the table trick (top-down table)
im, d = base(5)
y = 150; d.text((60, y), "Step 3 · Face to face", font=B(32), fill=MINTD); y += 52
d.text((60, y), "Put the phone", font=B(68), fill=INK); y += 82
hl(d, 60, y, [("flat on the table.", True)], B(68)); y += 100
d.text((60, y), "Each side reads their own language.", font=M(36), fill=GREY)
# table
tb = panel(960, 540, (214, 190, 160, 255), 40); td = ImageDraw.Draw(tb)
for cx, cy in [(480, 80), (480, 460)]:
    td.ellipse((cx-90, cy-70, cx+90, cy+70), fill="white", outline=(200, 200, 200), width=4); td.ellipse((cx-55, cy-42, cx+55, cy+42), outline=(225, 225, 225), width=3)
td.text((300, 80), "THEM", font=B(30), fill=(120, 90, 60), anchor="rm"); td.text((300, 460), "YOU", font=B(30), fill=(120, 90, 60), anchor="rm")
ph = phone(TOP, BOT).resize((210, 364), Image.LANCZOS).rotate(90, expand=True)
ph = phone(TOP, BOT).resize((180, 312), Image.LANCZOS)
tb.paste(ph, (390, 114), ph)
drop(im, tb, 60, 470, 70, 18)
d.text((60, 1030), "Example screen · mic switches languages itself (Google help)", font=M(27), fill=GREY)
strip(d, 3); swipe(d, "4 things to know  →"); S.append(im)

# 6 WATCH OUT
im, d = base(6)
y = 150; d.text((60, y), "Watch out", font=B(32), fill=RED); y += 52
hl(d, 60, y, [("Before ", False), ("Christmas dinner", True)], B(64)); y += 116
rules = [("1", "Still rolling out", "Update the app. Some phones get the faster version later."),
         ("2", "Offline? Pixel only", "Offline languages work only on Pixel 9, 10 and 11, says Google."),
         ("3", "Big stuff = a human", "Doctor, lawyer, contract: use a real interpreter. (Our advice.)"),
         ("4", "Short sentences", "One idea at a time translates best. (Our tip.)")]
yy = y
for i, (ic, t, b) in enumerate(rules):
    lines = wrap(d, b, M(31), 760); hgt = 76 + 42*len(lines) + 18
    c = panel(950, hgt, (255, 255, 255, 255), 18); cd = ImageDraw.Draw(c)
    cd.ellipse((26, 24, 110, 108), fill=MINT if i != 2 else (255, 200, 190)); cd.text((68, 66), ic, font=B(40), fill=INK, anchor="mm")
    cd.text((136, 22), t, font=B(36), fill=RED if i == 2 else INK); ly = 74
    for l in lines: cd.text((136, ly), l, font=M(31), fill=INK); ly += 42
    c = c.rotate([1, -1, 0.8, -1][i], expand=True, resample=Image.BICUBIC); drop(im, c, 60, yy, 70, 16); yy += hgt + 22
swipe(d, "Your cheat sheet  →"); S.append(im)

# 7 CHEAT SHEET
im, d = base(7)
y = 150; d.text((60, y), "Cheat sheet · screenshot this", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Which mode, ", False), ("when", True)], B(66)); y += 100
c = panel(940, 840, (255, 255, 255, 255), 24); cd = ImageDraw.Draw(c)
cd.text((44, 36), "Translate app → live translate → mode", font=B(32), fill=INK)
ry = 96
for a, b in [("Dinner table", "Face to face"), ("Shop counter", "Conversation"), ("Tour or talk", "Listening"), ("Quiet room", "Text only")]:
    cd.rounded_rectangle((44, ry, 896, ry+106), 20, fill=(246, 244, 239))
    cd.text((76, ry+53), a, font=B(36), fill=INK, anchor="lm")
    cd.rounded_rectangle((520, ry+22, 870, ry+84), 18, fill=MINT); cd.text((695, ry+53), b, font=B(32), fill=INK, anchor="mm")
    ry += 120
cd.text((44, ry+10), "Say these first:", font=B(30), fill=MINTD)
cd.text((44, ry+54), "\"Nice to meet you.\"  \"This is delicious.\"", font=M(32), fill=INK)
cd.text((44, ry+100), "\"Thank you for having me.\"", font=M(32), fill=INK)
cd.text((44, 760), "Free app · 70+ languages (Google)", font=M(28), fill=GREY)
c = c.rotate(-1.5, expand=True, resample=Image.BICUBIC); drop(im, c, 62, 330, 90, 22)
d.ellipse((520, 316, 556, 352), fill=RED); d.ellipse((530, 324, 542, 336), fill=(255, 150, 140))
stamp(im, "SAVE THIS", (800, 1160), -8, 44, MINTD)
d.text((60, 1195), "Who needs this? →", font=B(32), fill=INK); S.append(im)

# 8 SEND + NEXT
im, d = base(8)
y = 150; d.text((60, y), "Send this to", font=B(32), fill=MINTD); y += 52
d.text((60, y), "the friend meeting", font=B(68), fill=INK); y += 82
d.text((60, y), "their partner's family", font=B(68), fill=INK); y += 82
hl(d, 60, y, [("this Christmas.", True)], B(68)); y += 110
p = phone(TOP, BOT).resize((250, 433), Image.LANCZOS).rotate(8, expand=True, resample=Image.BICUBIC)
drop(im, p, 660, 455, 100, 22)
d.text((790, 950), "Example screen", font=M(26), fill=GREY, anchor="mm")
c = panel(500, 330, (255, 236, 150, 255), 6); cd = ImageDraw.Draw(c)
cd.text((30, 30), "Talk to anyone, free", font=B(32), fill=INK)
for i, l in enumerate(["1. Translate app", "2. live translate", "3. Face to face", "4. Phone flat. Talk."]):
    cd.text((30, 96+i*54), l, font=M(34), fill=INK)
c = c.rotate(-4, expand=True, resample=Image.BICUBIC); drop(im, c, 60, 560, 80, 18)
y = 1000
d.rounded_rectangle((60, y, W-60, y+160), 28, fill=INK)
d.text((96, y+24), "Next Fri, Dec 11, 5:45 PM CT:", font=B(36), fill=MINT)
d.text((96, y+72), "Talk to anyone No. 2, the travel version:", font=B(32), fill="white")
d.text((96, y+112), "hotel desk, taxi, shop counter", font=B(32), fill="white")
d.text((60, y+180), "Follow + comment AI for today's free tools", font=B(30), fill=MINTD)
S.append(im)

os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
for i, s in enumerate(S, 1):
    s.convert("RGB").save(os.path.join(HERE, f"out/{i:02d}.jpg"), "JPEG", quality=90, optimize=True)
print("ok", len(S))
