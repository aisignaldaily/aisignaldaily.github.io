#!/usr/bin/env python3
"""AI for parents No. 1 (Dec 5, 2026 practical carousel). Paper theme, 7 slides, 1080x1350 JPEG.
Ask Family Link (Google blog, Dec 1, 2026). Needs h.jpg (blog header crop) + c.jpg (blog commands crop). Run: python3 build.py"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(HERE, "../../tools/fonts")
W, H = 1080, 1350
PAPER = (246, 242, 233); INK = (18, 22, 28); GREY = (128, 134, 142); MINT = (61, 245, 200); MINTD = (16, 140, 110); RED = (226, 76, 60)
def F(n, s): return ImageFont.truetype(f"{FD}/{n}", s)
B = lambda s: F("Inter-Bold.otf", s); M = lambda s: F("Inter-Medium.otf", s)
N = 7

def base(k):
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for x in range(0, W, 44):
        for y in range(0, H, 44): d.ellipse((x-2, y-2, x+2, y+2), fill=(233, 228, 217))
    t = "AI FOR PARENTS · No. 1"; w = d.textlength(t, font=B(28))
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
    labs = ["01 Update", "02 Open", "03 Ask"]; x = 60; w = (W-120-24)//3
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


def chatphone(msgs, w=470, h=860, title="Ask Family Link"):
    """Drawn phone, ILLUSTRATION only: parent bubbles use Google's own example words; no app replies are shown."""
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w-1, h-1), 64, fill=(28, 32, 40))
    d.rounded_rectangle((20, 20, w-20, h-20), 48, fill="white")
    d.rounded_rectangle((w//2-60, 34, w//2+60, 54), 10, fill=(28, 32, 40))
    d.text((48, 86), title, font=B(30), fill=INK); d.line((48, 136, w-48, 136), fill=(230, 230, 230), width=3)
    y = 170
    for m in msgs:
        lines = wrap(d, m, B(32), w-170); bh = 30 + 42*len(lines)
        x1 = w-44; x0 = x1 - max(d.textlength(l, font=B(32)) for l in lines) - 48
        d.rounded_rectangle((x0, y, x1, y+bh), 28, fill=MINT)
        for i, l in enumerate(lines): d.text((x0+24, y+14+i*42), l, font=B(32), fill=INK)
        y += bh + 26
    d.rounded_rectangle((40, h-120, w-40, h-60), 30, outline=(210, 210, 210), width=3); d.text((70, h-90), "Type a request...", font=M(26), fill=GREY, anchor="lm")
    return c

S = []
# 1 COVER
im, d = base(1)
y = 150; d.text((60, y), "End the dinner phone fight:", font=B(38), fill=GREY); y += 66
d.text((60, y), "Lock your kid's", font=B(76), fill=INK); y += 90
d.text((60, y), "phone for dinner.", font=B(76), fill=INK); y += 112
hl(d, 60, y, [("Just type it.", True)], B(76)); y += 130
d.text((60, y), "New from Google (Dec 1):", font=B(34), fill=INK); y += 46
d.text((60, y), "Ask Family Link", font=B(34), fill=INK); y += 46
d.text((60, y), "in the free Family Link app", font=M(32), fill=GREY)
p = chatphone(["Lock Alex's phone for dinner"]).resize((470, 860), Image.LANCZOS).rotate(-8, expand=True, resample=Image.BICUBIC)
drop(im, p, 520, 400, 110, 26)
stamp(im, "NEW · DEC 1", (230, 900), -7, 54, MINTD)
d.text((60, 1020), "Saves the 7 p.m. fight.", font=B(36), fill=INK)
d.text((60, 1180), "Drawn phone · Google's example words", font=M(24), fill=GREY)
swipe(d, "What else it does  →"); S.append(im)

# 2 SECOND COVER: before / after
im, d = base(2)
y = 150; d.text((60, y), "Google, Dec 1, 2026", font=B(32), fill=MINTD); y += 52
d.text((60, y), "Screen time rules,", font=B(66), fill=INK); y += 80
hl(d, 60, y, [("in one sentence.", True)], B(66)); y += 120
c = panel(450, 470, (228, 228, 226, 255), 28); cd = ImageDraw.Draw(c)
cd.text((34, 30), "BEFORE", font=B(32), fill=GREY)
for j, l in enumerate(["Settings", "> Controls", "> Screen time", "> Downtime", "> Edit..."]): cd.text((34 + j*14, 96 + j*66), l, font=B(38), fill=GREY)
c = c.rotate(3, expand=True, resample=Image.BICUBIC); drop(im, c, 50, y, 70, 16)
c = panel(450, 470, (190, 250, 230, 255), 28); cd = ImageDraw.Draw(c)
cd.text((34, 30), "NOW", font=B(32), fill=MINTD)
for j, l in enumerate(["\"Adjust", "downtime", "to 8 p.m.\""]): cd.text((34, 110 + j*70), l, font=B(52), fill=INK)
cd.text((34, 400), "Google's example", font=M(28), fill=INK)
c = c.rotate(-3, expand=True, resample=Image.BICUBIC); drop(im, c, 570, y-10, 70, 16)
d.text((540, y+240), "→", font=B(80), fill=INK, anchor="mm")
d.text((60, y+500), "\"Before\" = our sketch of menu digging, not real menu names.", font=M(26), fill=GREY)
card(im, os.path.join(HERE, "h.jpg"), 560, -2, (380, 1090))
d.text((700, 1060), "Ask Family Link", font=B(32), fill=INK); d.text((700, 1102), "in the free", font=M(28), fill=GREY); d.text((700, 1138), "Family Link app", font=M(28), fill=GREY)
swipe(d, "3 sentences Google says work  →"); S.append(im)

# 3 TYPE IT, IT HAPPENS
im, d = base(3)
y = 150; d.text((60, y), "Google's own examples, word for word", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Type it. ", False), ("It happens.", True)], B(68)); y += 100
p = chatphone(["Lock Alex's phone for dinner", "Adjust downtime to 8 p.m.", "Grant 30 minutes of bonus screen time"], w=560, h=740).rotate(-4, expand=True, resample=Image.BICUBIC)
drop(im, p, 60, y, 110, 24)
stamp(im, "APPLIES RIGHT AWAY", (830, y+200), 8, 30, MINTD)
d.text((660, y+300), "Google says", font=B(34), fill=INK); d.text((660, y+344), "the change", font=B(34), fill=INK); d.text((660, y+388), "happens at once.", font=B(34), fill=INK)
d.text((660, y+450), "Drawn phone,", font=M(26), fill=GREY); d.text((660, y+484), "Google's words", font=M(26), fill=GREY)
src = Image.open(os.path.join(HERE, "c.jpg")).convert("RGBA"); ov = Image.new("RGBA", src.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
od.rectangle((60, 178, 1080, 233), fill=MINT+(110,)); src = Image.alpha_composite(src, ov).convert("RGB"); src.save(os.path.join(HERE, "c_hl.jpg"))
card(im, os.path.join(HERE, "c_hl.jpg"), 900, 1, (540, 1085))
d.text((60, 1205), "Google blog, Dec 1, 2026 (highlight ours)", font=M(24), fill=GREY)
swipe(d, "Or ask it why  →"); S.append(im)

# 4 ASK IT WHY
im, d = base(4)
y = 150; d.text((60, y), "Tailored guidance", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Or just ", False), ("ask it why.", True)], B(68)); y += 96
d.text((60, y), "It reads your kid's screen-time data", font=M(34), fill=GREY); y += 46
d.text((60, y), "+ the web, then explains (Google).", font=M(34), fill=GREY); y += 80
qs = [("Why is Sam's screen time up this week?", "screen-time patterns"),
      ("How do I set up School Time?", "a Family Link tool Google names"),
      ("What do Parent-Managed Contacts do?", "a Family Link tool Google names")]
yy = y
for i, (q, n) in enumerate(qs):
    lines = wrap(d, q, B(40), 800); hgt = 40 + 52*len(lines) + 50
    c = panel(940, hgt, (255, 255, 255, 255), 22); cd = ImageDraw.Draw(c)
    for j, l in enumerate(lines): cd.text((34, 24+j*52), l, font=B(40), fill=INK)
    cd.text((34, 30+52*len(lines)), "Try asking · " + n, font=M(28), fill=MINTD)
    c = c.rotate([1, -1, 0.8][i], expand=True, resample=Image.BICUBIC); drop(im, c, 60, yy, 70, 16); yy += hgt + 26
d.text((60, yy+10), "Questions = our wording, not Google's.", font=M(28), fill=GREY)
c = panel(520, 200, (255, 236, 150, 255), 6); cd = ImageDraw.Draw(c)
cd.text((30, 28), "Our tip:", font=B(32), fill=INK); cd.text((30, 78), "ask \"why?\" before", font=M(34), fill=INK); cd.text((30, 124), "you change a rule", font=M(34), fill=INK)
c = c.rotate(-4, expand=True, resample=Image.BICUBIC); drop(im, c, 70, yy+70, 80, 18)
stamp(im, "YOU STAY THE BOSS", (800, yy+170), 6, 34, MINTD)
swipe(d, "Where to find it  →"); S.append(im)

# 5 FIND IT
im, d = base(5)
y = 150; d.text((60, y), "Before you look for it", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Who gets it ", False), ("now", True)], B(66)); y += 110
# big drawn phone hero with the 3 steps
ph = Image.new("RGBA", (500, 860), (0, 0, 0, 0)); pd = ImageDraw.Draw(ph)
pd.rounded_rectangle((0, 0, 499, 859), 66, fill=(28, 32, 40)); pd.rounded_rectangle((20, 20, 479, 839), 50, fill="white")
pd.rounded_rectangle((190, 34, 310, 54), 10, fill=(28, 32, 40))
sy = 110
for n, t1, t2 in [("01", "Update", "the Family Link app"), ("02", "Open it", "and look for it"), ("03", "Ask", "Ask Family Link")]:
    pd.rounded_rectangle((44, sy, 456, sy+200), 30, fill=MINT if n == "03" else (246, 244, 239))
    pd.text((74, sy+30), n, font=B(40), fill=MINTD if n != "03" else INK); pd.text((74, sy+84), t1, font=B(48), fill=INK); pd.text((74, sy+144), t2, font=M(28), fill=INK)
    sy += 230
ph = ph.resize((475, 817), Image.LANCZOS).rotate(-6, expand=True, resample=Image.BICUBIC); drop(im, ph, 530, 270, 110, 26)
checks = [("✓", "U.S. + English", "for now (Google)"), ("✓", "Kids supervised", "with Family Link"), ("✓", "Free app,", "updated"), ("?", "Not there yet?", "update + check back")]
yy = 330
for ic, t, b in checks:
    c = panel(440, 150, (255, 255, 255, 255), 18); cd = ImageDraw.Draw(c)
    cd.ellipse((20, 36, 92, 108), fill=MINT if ic == "✓" else (255, 236, 150)); cd.text((56, 72), ic, font=B(40), fill=INK, anchor="mm")
    cd.text((110, 34), t, font=B(34), fill=INK); cd.text((110, 82), b, font=M(28), fill=INK)
    c = c.rotate(1, expand=True, resample=Image.BICUBIC); drop(im, c, 60, yy, 60, 14); yy += 172
d.text((60, yy+10), "Google: more languages soon", font=M(26), fill=GREY)
d.text((60, yy+48), "Drawn phone, not the app", font=M(26), fill=GREY)
swipe(d, "The 1 thing it can get wrong  →"); S.append(im)

# 6 WATCH OUT
im, d = base(6)
y = 150; d.text((60, y), "Watch out", font=B(32), fill=RED); y += 52
hl(d, 60, y, [("Let it ", False), ("help", True), (", not decide", False)], B(64)); y += 116
rules = [("1", "Check it worked", "Open the setting after a change. (Our tip.)"),
         ("2", "Your data, your call", "Google: kids' screen-time data isn't used to train AI."),
         ("3", "Talk first", "Tell your kid before you lock. (Our advice.)")]
yy = y
for i, (ic, t, b) in enumerate(rules):
    c = panel(950, 140, (255, 255, 255, 255), 18); cd = ImageDraw.Draw(c)
    cd.ellipse((26, 28, 110, 112), fill=MINT if i != 0 else (255, 200, 190)); cd.text((68, 70), ic, font=B(40), fill=INK, anchor="mm")
    cd.text((136, 22), t, font=B(36), fill=RED if i == 0 else INK); cd.text((136, 76), b, font=M(31), fill=INK)
    c = c.rotate([1, -1, 0.8][i], expand=True, resample=Image.BICUBIC); drop(im, c, 60, yy, 70, 16); yy += 162
yy += 20
c = panel(420, 200, (228, 228, 226, 255), 24); cd = ImageDraw.Draw(c)
cd.text((28, 24), "AI CHANGED IT", font=B(28), fill=GREY); cd.text((28, 74), "Downtime", font=B(44), fill=INK); cd.text((28, 132), "8 p.m.?", font=B(44), fill=INK)
c = c.rotate(3, expand=True, resample=Image.BICUBIC); drop(im, c, 60, yy, 70, 16)
c = panel(420, 200, (190, 250, 230, 255), 24); cd = ImageDraw.Draw(c)
cd.text((28, 24), "YOU CHECK IT", font=B(28), fill=MINTD); cd.text((28, 74), "Settings say", font=B(44), fill=INK); cd.text((28, 132), "8 p.m. ✓", font=B(44), fill=INK)
c = c.rotate(-3, expand=True, resample=Image.BICUBIC); drop(im, c, 580, yy, 70, 16)
d.text((540, yy+105), "→", font=B(70), fill=INK, anchor="mm")
swipe(d, "6 lines to copy  →"); S.append(im)

# 7 CHEAT SHEET + SEND + NEXT
im, d = base(7)
y = 150; d.text((60, y), "Cheat sheet · screenshot this", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("6 lines to ", False), ("type tonight", True)], B(62)); y += 96
c = panel(940, 600, (255, 255, 255, 255), 24); cd = ImageDraw.Draw(c)
lines6 = [("Lock [name]'s phone for dinner", "Google"), ("Adjust downtime to 8 p.m.", "Google"), ("Grant 30 minutes of bonus screen time", "Google"),
          ("How is [name] using screen time?", "topic"), ("How do I set up School Time?", "topic"), ("How do I set up Parent-Managed Contacts?", "topic")]
ry = 30
for t, src in lines6:
    cd.rounded_rectangle((30, ry, 910, ry+82), 18, fill=(246, 244, 239))
    cd.text((56, ry+41), t, font=B(31), fill=INK, anchor="lm")
    lab = "Google's words" if src == "Google" else "Google topic"
    lw = cd.textlength(lab, font=B(22)); cd.rounded_rectangle((880-lw-28, ry+22, 892, ry+60), 18, fill=MINT if src == "Google" else (255, 236, 150))
    cd.text((880-lw-14, ry+41), lab, font=B(22), fill=INK, anchor="lm")
    ry += 94
c = c.rotate(-1.2, expand=True, resample=Image.BICUBIC); drop(im, c, 62, y, 90, 22)
y = 1000
d.text((60, y-56), "Send to the parent who fights the phone battle nightly", font=B(28), fill=INK)
d.rounded_rectangle((60, y, W-60, y+150), 28, fill=INK)
d.text((96, y+22), "Next Sat, Dec 12, 5:45 PM CT:", font=B(34), fill=MINT)
d.text((96, y+68), "AI for parents No. 2: 5 checks before", font=B(30), fill="white")
d.text((96, y+106), "your kid chats with an AI app", font=B(30), fill="white")
d.text((60, y+168), "Follow + comment AI for today's tools", font=B(28), fill=MINTD)
S.append(im)

os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
for i, s in enumerate(S, 1):
    s.convert("RGB").save(os.path.join(HERE, f"out/{i:02d}.jpg"), "JPEG", quality=90, optimize=True)
print("ok", len(S))
