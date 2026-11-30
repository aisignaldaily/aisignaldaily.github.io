#!/usr/bin/env python3
"""Make an app No. 1 (Nov 30, 2026 practical carousel). Paper theme, 7 slides, 1080x1350 JPEG.
Run from this folder: python3 build.py  (needs app.png from shot.js and src_announcement.jpg)."""
import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(HERE, "../../tools/fonts")
W, H = 1080, 1350
PAPER = (246, 242, 233); INK = (18, 22, 28); GREY = (128, 134, 142); MINT = (61, 245, 200); MINTD = (16, 140, 110); RED = (226, 76, 60)
def F(n, s): return ImageFont.truetype(f"{FD}/{n}", s)
B = lambda s: F("Inter-Bold.otf", s); M = lambda s: F("Inter-Medium.otf", s); A = lambda s: F("Anton-Regular.ttf", s)
N = 7

def base(k):
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for x in range(0, W, 44):
        for y in range(0, H, 44): d.ellipse((x-2, y-2, x+2, y+2), fill=(233, 228, 217))
    # series pill (same slot every slide)
    t = "MAKE AN APP · No. 1"; w = d.textlength(t, font=B(28))
    d.rounded_rectangle((60, 60, 60+w+44, 112), 26, fill=INK); d.text((82, 70), t, font=B(28), fill=MINT)
    # footer
    d.text((60, H-92), "@aisignaldaily.news", font=M(28), fill=GREY)
    d.text((W-60, H-92), f"{k}/{N}", font=B(28), fill=INK, anchor="ra")
    return im, d

def hl(d, x, y, parts, font, gap=0):
    """parts: list of (text, highlighted). Draws one line with mint highlighter behind highlighted words."""
    for txt, on in parts:
        w = d.textlength(txt, font=font)
        if on:
            asc, desc = font.getmetrics(); d.rounded_rectangle((x-8, y+asc*0.30, x+w+8, y+asc+desc*0.55), 10, fill=MINT)
        d.text((x, y), txt, font=font, fill=INK); x += w
    return x

def card(im, src, width, angle, center, label=None, border=14):
    c = Image.open(src).convert("RGB"); r = width / c.width; c = c.resize((int(c.width*r), int(c.height*r)), Image.LANCZOS)
    fr = Image.new("RGB", (c.width+2*border, c.height+2*border), "white"); fr.paste(c, (border, border))
    fr = fr.convert("RGBA").rotate(angle, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", (fr.width+80, fr.height+80), (0, 0, 0, 0)); a = fr.split()[3]
    blk = Image.new("RGBA", fr.size, (0, 0, 0, 95)); sh.paste(blk, (40, 52), a); sh = sh.filter(ImageFilter.GaussianBlur(22))
    x, y = int(center[0]-fr.width/2), int(center[1]-fr.height/2)
    im.paste(sh, (x-40, y-40), sh); im.paste(fr, (x, y), fr)
    return (x, y, x+fr.width, y+fr.height)

def note(im, box, lines, angle, fill=(255, 236, 150), font=None, title=None):
    font = font or M(34); x0, y0, x1, y1 = box
    c = Image.new("RGBA", (x1-x0, y1-y0), fill+(255,)); d = ImageDraw.Draw(c); y = 30
    if title: d.text((30, y), title, font=B(34), fill=INK); y += 56
    for l in lines: d.text((30, y), l, font=font, fill=INK); y += int(font.size*1.38)
    c = c.rotate(angle, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", (c.width+80, c.height+80), (0, 0, 0, 0)); blk = Image.new("RGBA", c.size, (0, 0, 0, 80)); sh.paste(blk, (40, 50), c.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(18))
    im.paste(sh, (x0-40, y0-40), sh); im.paste(c, (x0, y0), c)

def stamp(im, text, center, angle=-8, size=46, color=RED):
    f = B(size); tw = int(ImageDraw.Draw(im).textlength(text, font=f))
    s = Image.new("RGBA", (tw+60, size+50), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    d.rounded_rectangle((3, 3, s.width-3, s.height-3), 14, outline=color+(255,), width=6); d.text((30, 18), text, font=f, fill=color+(255,))
    s = s.rotate(angle, expand=True, resample=Image.BICUBIC); im.paste(s, (int(center[0]-s.width/2), int(center[1]-s.height/2)), s)

def swipe(d, text):
    w = d.textlength(text, font=B(30)); x = W-60-w-40; y = H-170
    d.rounded_rectangle((x, y, W-60, y+56), 28, fill="white", outline=INK, width=3); d.text((x+20, y+11), text, font=B(30), fill=INK)

def strip(d, cur, y=H-250):
    labs = ["01 Describe", "02 Test", "03 Install"]; x = 60; w = (W-120-24)//3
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

def para(d, x, y, text, font, fill=INK, maxw=W-120, lh=1.32):
    for l in wrap(d, text, font, maxw): d.text((x, y), l, font=font, fill=fill); y += int(font.size*lh)
    return y

S = []
# 1 COVER
im, d = base(1)
d.rounded_rectangle((W-60-190, 60, W-60, 112), 26, fill=MINT); d.text((W-60-95, 86), "SAVE THIS", font=B(28), fill=INK, anchor="mm")
y = 160; hl(d, 60, y, [("Stop pricing jobs", False)], B(92)); y += 108
hl(d, 60, y, [("on a ", False), ("notepad.", True)], B(92)); y += 112
d.text((60, y), "Claude builds the app.", font=B(84), fill=GREY); y += 125
d.text((60, y), "Claude desktop app (Mac/Windows) · new Nov 24 · beta", font=M(32), fill=GREY)
card(im, os.path.join(HERE, "app.png"), 600, -4, (530, 868))
stamp(im, "NEW · NOV 24", (812, 620), -9)
d.rounded_rectangle((60, 1182, 510, 1232), 22, fill=INK); d.text((82, 1191), "Example app Claude built for us", font=M(26), fill="white")
swipe(d, "3 steps  →"); S.append(im)

# 2 SECOND COVER: what is new + real source
im, d = base(2)
y = 150; d.text((60, y), "New since Nov 24", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Claude builds it.", False)], B(76)); y += 90
hl(d, 60, y, [("You click ", False), ("Install.", True)], B(76)); y += 110
y = para(d, 60, y, "Since Nov 24, Claude can turn an artifact (a mini app it makes in the chat) into a Mac or Windows app with its own icon and window.", M(34))
card(im, os.path.join(HERE, "src_ann_crop.jpg"), 640, 3, (540, 830))
d.rounded_rectangle((60, 1182, 590, 1232), 22, fill=INK); d.text((82, 1191), "Source: Anthropic, Nov 24, 2026", font=M(26), fill="white")
swipe(d, "Step 1 is one sentence  →"); S.append(im)

# 3 STEP 1 describe (Try-this = SAVE SLIDE)
im, d = base(3)
y = 150; d.text((60, y), "01. Describe it", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Tell Claude your ", False), ("prices.", True)], B(70)); y += 84
d.text((60, y), "Not your code.", font=B(70), fill=GREY); y += 120
# try-this card
x0, y0, x1, y1 = 60, y, W-60, y+560
sh = Image.new("RGBA", (x1-x0+80, y1-y0+80), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((40, 52, x1-x0+40, y1-y0+52), 30, fill=(0, 0, 0, 90)); sh = sh.filter(ImageFilter.GaussianBlur(20)); im.paste(sh, (x0-40, y0-40), sh)
d.rounded_rectangle((x0, y0, x1, y1), 30, fill=INK)
d.rounded_rectangle((x0+36, y0+34, x0+250, y0+86), 24, fill=MINT); d.text((x0+143, y0+60), "TRY THIS", font=B(28), fill=INK, anchor="mm")
lines = ["\"Build a quote calculator for my", "[cleaning] business. Prices:", "[$50 base, $30 per bedroom,", "$20 per bathroom, deep clean +40%].", "Show the total and a button", "to copy the quote.\""]
yy = y0+120; inb = False
for l in lines:
    xx = x0+40
    for ch in l:
        if ch == "[": inb = True
        col = MINT if inb else (255, 255, 255)
        d.text((xx, yy), ch, font=M(40), fill=col); xx += d.textlength(ch, font=M(40))
        if ch == "]": inb = False
    yy += 60
d.text((x0+40, y1-62), "Full prompt in the caption · swap in your prices", font=M(28), fill=GREY)
strip(d, 1); swipe(d, "Test it before you install  →"); S.append(im)

# 4 STEP 2 test in chat: before / after
im, d = base(4)
y = 150; d.text((60, y), "02. Test it in the chat", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Fix it in ", False), ("plain words.", True)], B(70)); y += 84
d.text((60, y), "\"Add a 10% repeat-client discount.\"", font=M(38), fill=GREY); y += 80
note(im, (70, 470, 450, 820), ["3 bed + 2 bath", "deep clean?? +", "oven 30 ...", "= $2__ ?"], -6, title="BEFORE", font=M(36))
card(im, os.path.join(HERE, "app.png"), 500, 4, (740, 810))
d.rounded_rectangle((560, 470, 970, 518), 22, fill=INK); d.text((582, 478), "AFTER: example artifact", font=M(26), fill="white")
d.text((80, 900), "→", font=B(120), fill=INK)
strip(d, 2); swipe(d, "Then one menu  →"); S.append(im)

# 5 STEP 3 install
im, d = base(5)
y = 150; d.text((60, y), "03. Install it", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Share  →  ", False), ("Install as app", True)], B(70)); y += 110
y = para(d, 60, y, "Update Claude for Mac or Windows. Open your artifact, then choose \"Install as app\" from the Share menu.", M(36)); y += 30
rows = [("Its own icon + window", "opens like any other app"), ("No extra account or setup", "uses your Claude sign-in"), ("Edit the artifact", "the app updates itself")]
yy = 500
for i, (a, b) in enumerate(rows):
    x0 = 90 + i*30; ang = [-2, 1.5, -1][i]
    c = Image.new("RGBA", (820, 150), (255, 255, 255, 255)); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle((0, 0, 14, 150), 0, fill=MINT); cd.text((44, 26), a, font=B(42), fill=INK); cd.text((44, 88), b, font=M(32), fill=GREY)
    c = c.rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", (c.width+80, c.height+80), (0, 0, 0, 0)); sh.paste(Image.new("RGBA", c.size, (0, 0, 0, 80)), (40, 50), c.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(16))
    im.paste(sh, (x0-40, yy-40), sh); im.paste(c, (x0, yy), c); yy += 175
d.text((60, 1040), "Steps: Anthropic's official guide, Nov 24, 2026", font=M(28), fill=GREY)
strip(d, 3); swipe(d, "4 rules before you click  →"); S.append(im)

# 6 WATCH OUT
im, d = base(6)
y = 150; d.text((60, y), "Watch out", font=B(32), fill=RED); y += 52
hl(d, 60, y, [("Before you click ", False), ("Install", True)], B(70)); y += 130
rules = [("Beta", "Rolling out: the button may not show yet."),
         ("Online only", "Must be online + signed in to Claude."),
         ("Permissions", "Keep Default. Full access only for apps you trust."),
         ("Limits", "App requests count toward your Claude usage.")]
yy = y
for i, (t, b) in enumerate(rules):
    ang = [1.2, -1, 0.8, -1.2][i]; lines = wrap(d, b, M(32), 760); hgt = 70 + 44*len(lines) + 20
    c = Image.new("RGBA", (900, hgt), (255, 255, 255, 255)); cd = ImageDraw.Draw(c)
    cd.text((36, 22), f"0{i+1}  {t}", font=B(36), fill=RED if i == 2 else INK); ly = 72
    for l in lines: cd.text((36, ly), l, font=M(32), fill=INK); ly += 44
    c = c.rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", (c.width+80, c.height+80), (0, 0, 0, 0)); sh.paste(Image.new("RGBA", c.size, (0, 0, 0, 70)), (40, 50), c.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(16))
    im.paste(sh, (70-40, yy-40), sh); im.paste(c, (70, yy), c); yy += hgt + 30
stamp(im, "BETA · ROLLING OUT", (352, 1090), -6, 50)
swipe(d, "Your 3-step cheat sheet  →"); S.append(im)

# 7 CHEAT SHEET + SEND + NEXT
im, d = base(7)
y = 150; d.text((60, y), "Cheat sheet", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Your own app in ", False), ("3 steps", True)], B(70)); y += 120
for i, (a, b) in enumerate([("Describe it", "your prices, in one message"), ("Test it", "fix it in plain words"), ("Install it", "Share → Install as app")]):
    d.rounded_rectangle((60, y, W-60, y+120), 24, fill="white", outline=INK, width=3)
    d.ellipse((84, y+24, 156, y+96), fill=MINT); d.text((120, y+60), str(i+1), font=B(40), fill=INK, anchor="mm")
    d.text((184, y+20), a, font=B(40), fill=INK); d.text((184, y+70), b, font=M(30), fill=GREY); y += 140
y += 20
d.rounded_rectangle((60, y, W-60, y+190), 28, fill=INK)
d.text((96, y+30), "Send this to the cleaner, lawn guy", font=B(38), fill="white")
d.text((96, y+82), "or handyman still pricing jobs", font=B(38), fill="white")
d.text((96, y+134), "on a notepad.", font=B(38), fill=MINT); y += 222
d.text((60, y), "Next Mon, Dec 7, 5:45 PM CT:", font=B(34), fill=INK); y += 48
d.text((60, y), "Make an app No. 2: a \"ship today\" order tracker", font=M(32), fill=GREY); y += 58
d.text((60, y), "Follow + comment AI for the full prompt", font=B(32), fill=MINTD)
S.append(im)

os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
for i, s in enumerate(S, 1):
    s.convert("RGB").save(os.path.join(HERE, f"out/{i:02d}.jpg"), "JPEG", quality=90, optimize=True)
print("ok", len(S))
