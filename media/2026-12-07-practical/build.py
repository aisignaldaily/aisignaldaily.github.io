#!/usr/bin/env python3
"""Make an app No. 2 (Dec 7, 2026 practical carousel). Paper theme, 7 slides, 1080x1350 JPEG.
Run from this folder: python3 build.py  (needs app.png from shot.js, src_para.jpg + src_head.jpg (sandbox Playwright of the Anthropic article))."""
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
    t = "MAKE AN APP · No. 2"; w = d.textlength(t, font=B(28))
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

def ellipse_hand(im, box, color=RED, width=7):
    """hand-drawn style double loop (superellipse, hugs a text line)"""
    d = ImageDraw.Draw(im); x0, y0, x1, y1 = box; cx, cy = (x0+x1)/2, (y0+y1)/2; rx, ry = (x1-x0)/2, (y1-y0)/2
    for k, dr in enumerate([1.0, 1.03]):
        pts = []
        for i in range(0, 384, 4):
            t = math.radians(i + k*12); c, s_ = math.cos(t), math.sin(t)
            px = math.copysign(abs(c)**0.5, c); py = math.copysign(abs(s_)**0.5, s_)
            pts.append((cx + rx*dr*px*(1+0.012*math.sin(5*t)), cy + ry*dr*py))
        d.line(pts, fill=color, width=width, joint="curve")

def callout(d, text, anchor, label_xy, font=None):
    font = font or B(28); x, y = label_xy; w = d.textlength(text, font=font)
    d.rounded_rectangle((x, y, x+w+36, y+52), 14, fill=INK); d.text((x+18, y+10), text, font=font, fill=MINT)
    sx = x + (w+36)/2; sy = y+52 if anchor[1] > y else y
    d.line((sx, sy, anchor[0], anchor[1]), fill=INK, width=4); d.ellipse((anchor[0]-9, anchor[1]-9, anchor[0]+9, anchor[1]+9), fill=INK)

# 1 COVER: sticky notes -> app (transformation by glance)
im, d = base(1)
d.rounded_rectangle((W-60-190, 60, W-60, 112), 26, fill=MINT); d.text((W-60-95, 86), "SAVE THIS", font=B(28), fill=INK, anchor="mm")
y = 160; hl(d, 60, y, [("Sticky notes  →", False)], B(88)); y += 104
f1 = B(88)
if d.textlength("your own ship-today app.", font=f1) > W-130: f1 = B(76)
hl(d, 60, y, [("your own ", False), ("ship-today", True), (" app.", False)], f1); y += 112
d.text((60, y), "Orders or pickups, in one list. No code.", font=B(44), fill=INK); y += 66
d.text((60, y), "New in Claude: Install as app (beta) · Mac + Windows", font=M(30), fill=INK)
note(im, (66, 590, 336, 750), ["#1042 x2", "by NOON"], -8, fill=(255, 236, 150), font=M(34))
note(im, (92, 750, 352, 910), ["mug Dev??", "by 3?"], 6, fill=(255, 205, 210), font=M(34))
note(im, (66, 910, 336, 1070), ["soap set", "5pm!"], -5, fill=(200, 236, 255), font=M(34))
cb = card(im, os.path.join(HERE, "app.png"), 510, 3, (720, 840))
d = ImageDraw.Draw(im)
d.text((360, 780), "→", font=B(96), fill=INK)
d.rounded_rectangle((60, 1182, 560, 1232), 22, fill=INK); d.text((82, 1191), "Example app Claude built for us", font=M(26), fill="white")
swipe(d, "3 steps  →"); S.append(im)

# 2 SECOND COVER: Anthropic's own example (real screenshot + circle + callouts)
im, d = base(2)
y = 150; d.text((60, y), "Not our idea. Anthropic's.", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Their own example:", False)], B(70)); y += 84
hl(d, 60, y, [("a ", False), ("ship-today", True), (" app.", False)], B(70)); y += 104
card(im, os.path.join(HERE, "src_head.jpg"), 560, -5, (380, 640))
_sp = Image.open(os.path.join(HERE, "src_para.jpg")).convert("RGB"); ellipse_hand(_sp, (22, 230, 1100, 320), width=8); _sp.save(os.path.join(HERE, "src_para_circled.jpg"), quality=92)
pb = card(im, os.path.join(HERE, "src_para_circled.jpg"), 850, 2, (545, 900))
d = ImageDraw.Draw(im)
# highlighted phrase sits on line 4 of the paragraph crop, right part
pw = pb[2]-pb[0]; ph = pb[3]-pb[1]
d = ImageDraw.Draw(im)
callout(d, "Their words · Nov 24, 2026", (pb[0]+int(pw*0.25), pb[1]+int(ph*0.95)), (60, 1090))
callout(d, "Highlight: ours", (pb[0]+int(pw*0.70), pb[1]+int(ph*0.95)), (720, 1090), font=B(26))
d.text((60, 1172), "Source: Anthropic's official article", font=M(26), fill=GREY)
swipe(d, "Copy our prompt  →"); S.append(im)

# 3 STEP 1 describe (Try-this = SAVE SLIDE)
im, d = base(3)
y = 150; d.text((60, y), "01. Describe it", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Paste your orders.", False)], B(70)); y += 84
hl(d, 60, y, [("Claude builds the ", False), ("list.", True)], B(70)); y += 116
x0, y0, x1, y1 = 60, y, W-60, y+600
sh = Image.new("RGBA", (x1-x0+80, y1-y0+80), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((40, 52, x1-x0+40, y1-y0+52), 30, fill=(0, 0, 0, 90)); sh = sh.filter(ImageFilter.GaussianBlur(20)); im.paste(sh, (x0-40, y0-40), sh)
d.rounded_rectangle((x0, y0, x1, y1), 30, fill=INK)
d.rounded_rectangle((x0+36, y0+34, x0+250, y0+86), 24, fill=MINT); d.text((x0+143, y0+60), "TRY THIS", font=B(28), fill=INK, anchor="mm")
lines = ["\"Build a 'Ship today' tracker for my", "[candle] shop. Here are today's orders:", "[paste: order #, customer name, item,", "ship-by time]. Add a checkbox for", "shipped, turn late ones red, and", "show how many are left.\""]
yy = y0+120; inb = False
for l in lines:
    xx = x0+40
    for ch in l:
        if ch == "[": inb = True
        col = MINT if inb else (255, 255, 255)
        d.text((xx, yy), ch, font=M(40), fill=col); xx += d.textlength(ch, font=M(40))
        if ch == "]": inb = False
    yy += 60
d.text((x0+40, y1-62), "Paste from your shop's order export, or type them", font=M(28), fill=GREY)
strip(d, 1); swipe(d, "Test it before you install  →"); S.append(im)

# 4 STEP 2 test in chat: before / after
im, d = base(4)
y = 150; d.text((60, y), "02. Test it in the chat", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Fix it in ", False), ("plain words.", True)], B(70)); y += 84
d.text((60, y), "No code. Just ask, then check it.", font=M(40), fill=GREY); y += 80
bub = ["Put the late ones on top.", "Show how many are left.", "Make the boxes bigger."]
by_ = 520
for i, t in enumerate(bub):
    lines = wrap(d, t, B(34), 300); hgt = 40 + 46*len(lines)
    c = Image.new("RGBA", (360, hgt), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle((0, 0, 359, hgt-1), 30, fill=MINT); ly = 20
    for l in lines: cd.text((28, ly), l, font=B(34), fill=INK); ly += 46
    c = c.rotate([-2, 1.5, -1][i], expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", (c.width+80, c.height+80), (0, 0, 0, 0)); sh.paste(Image.new("RGBA", c.size, (0, 0, 0, 70)), (40, 50), c.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(16))
    x0 = 60 + [0, 30, 10][i]; im.paste(sh, (x0-40, by_-40), sh); im.paste(c, (x0, by_), c); by_ += hgt + 60
d = ImageDraw.Draw(im)
d.rounded_rectangle((60, 440, 420, 488), 22, fill=INK); d.text((82, 448), "Ask for changes like", font=B(26), fill="white")
card(im, os.path.join(HERE, "app_v2.png"), 460, 4, (745, 790))
d = ImageDraw.Draw(im)
d.rounded_rectangle((560, 440, 1000, 488), 22, fill=INK); d.text((582, 448), "After your changes", font=M(26), fill="white")
d.text((440, 720), "→", font=B(96), fill=INK)
strip(d, 2); swipe(d, "Then one menu  →"); S.append(im)

# 5 STEP 3 install
im, d = base(5)
y = 150; d.text((60, y), "03. Install it", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Share  →  ", False), ("Install as app", True)], B(70)); y += 110
y = para(d, 60, y, "Update Claude for Mac or Windows. Open the app Claude made, then choose \"Install as app\" from the Share menu.", M(36)); y += 30
rows = [("Its own icon + window", "opens like any other app"), ("Notifications, if you allow", "the app has to ask you first"), ("Edit it in Claude", "the app updates itself")]
yy = 500
for i, (a, b) in enumerate(rows):
    x0 = 90 + i*30; ang = [-2, 1.5, -1][i]
    c = Image.new("RGBA", (820, 150), (255, 255, 255, 255)); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle((0, 0, 14, 150), 0, fill=MINT); cd.text((44, 26), a, font=B(42), fill=INK); cd.text((44, 88), b, font=M(32), fill=GREY)
    c = c.rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", (c.width+80, c.height+80), (0, 0, 0, 0)); sh.paste(Image.new("RGBA", c.size, (0, 0, 0, 80)), (40, 50), c.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(16))
    im.paste(sh, (x0-40, yy-40), sh); im.paste(c, (x0, yy), c); yy += 175
d.text((60, 1040), "Steps: Anthropic's official guide, Nov 24, 2026", font=M(28), fill=GREY)
strip(d, 3); swipe(d, "4 catches before you install  →"); S.append(im)

# 6 WATCH OUT
im, d = base(6)
y = 150; d.text((60, y), "Watch out", font=B(32), fill=RED); y += 52
hl(d, 60, y, [("4 catches ", False), ("before you install", True)], B(64)); y += 130
rules = [("Not linked to your shop", "You paste or type each day's orders."),
         ("Online only", "Must be online + signed in to Claude."),
         ("Asks again", "Permission resets after every edit. Full access: only apps you trust."),
         ("Uses your plan", "App requests to Claude count toward your usage.")]
for i, (t, b) in enumerate(rules):
    col, row = i % 2, i // 2; cw, ch = 450, 330; x0 = 62 + col*(cw+50); y0 = y + row*(ch+34)
    c = Image.new("RGBA", (cw, ch), (253, 236, 233, 255)); cd = ImageDraw.Draw(c)
    cd.rectangle((0, 0, cw, 12), fill=RED)
    cd.text((30, 34), f"0{i+1}", font=A(84), fill=RED)
    ly = 150
    for l in wrap(cd, t, B(36), cw-60): cd.text((30, ly), l, font=B(36), fill=INK); ly += 46
    ly += 8
    for l in wrap(cd, b, M(29), cw-60): cd.text((30, ly), l, font=M(29), fill=INK); ly += 39
    c = c.rotate([1.5, -1.5, -1, 1.2][i], expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", (c.width+80, c.height+80), (0, 0, 0, 0)); sh.paste(Image.new("RGBA", c.size, (0, 0, 0, 70)), (40, 50), c.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(16))
    im.paste(sh, (x0-40, y0-40), sh); im.paste(c, (x0, y0), c)
stamp(im, "BETA · ROLLING OUT", (330, y + 2*330 + 34 + 98), -5, 42)
swipe(d, "Your 3-step cheat sheet  →"); S.append(im)

# 7 CHEAT SHEET + SEND + NEXT
im, d = base(7)
y = 150; d.text((60, y), "Cheat sheet", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Your ship-today app in ", False), ("3 steps", True)], B(62)); y += 116
for i, (a, b) in enumerate([("Describe it", "paste today's orders into the prompt"), ("Test it", "\"put the late ones on top\""), ("Install it", "Share → Install as app")]):
    d.rounded_rectangle((60, y, W-60, y+120), 24, fill="white", outline=INK, width=3)
    d.ellipse((84, y+24, 156, y+96), fill=MINT); d.text((120, y+60), str(i+1), font=B(40), fill=INK, anchor="mm")
    d.text((184, y+20), a, font=B(40), fill=INK); d.text((184, y+70), b, font=M(30), fill=GREY); y += 140
y += 20
d.rounded_rectangle((60, y, W-60, y+190), 28, fill=INK)
d.text((96, y+30), "Send this to the friend with a", font=B(38), fill="white")
d.text((96, y+82), "side business who still runs it", font=B(38), fill="white")
d.text((96, y+134), "on sticky notes.", font=B(38), fill=MINT); y += 222
d.text((60, y), "Next Mon, Dec 14, 5:45 PM CT:", font=B(34), fill=INK); y += 48
d.text((60, y), "Make an app No. 3: an unpaid-invoice tracker", font=M(32), fill=GREY); y += 58
d.text((60, y), "Save this + follow. Comment AI for today's tools", font=B(32), fill=MINTD)
card(im, os.path.join(HERE, "app_v2.png"), 210, 6, (880, 852), border=8)
stamp(im, "SAVE THIS", (860, 1196), -6, 40, color=MINTD)
S.append(im)

os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
for i, s in enumerate(S, 1):
    s.convert("RGB").save(os.path.join(HERE, f"out/{i:02d}.jpg"), "JPEG", quality=90, optimize=True)
print("ok", len(S))
