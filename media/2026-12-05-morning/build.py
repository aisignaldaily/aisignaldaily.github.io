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

def base(k, pill="THE LIST · No. 2"):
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
    d.text((60, y+8), f"{n} / 9 collected", font=B(28), fill=INK)
    x = 60; y2 = y+52
    for i in range(9):
        d.rounded_rectangle((x, y2, x+26, y2+14), 7, fill=MINTD if i < n else (220, 214, 202)); x += 33

# ---------- reusable objects ----------
NOTE_LINES = ["new sourdough sat", "took 3 tries", "starter is 4 yrs old", "8am. only 20 loaves"]
POST_LINES = ["Third time's the charm. 🍞", "", "Our new sourdough took 3 tries", "to get right. It's made with a", "starter we've fed for 4 years.", "",
              "It's out this Saturday at 8 AM.", "We're baking 20 loaves, so", "come early.", "", "See you Saturday?"]

def note_card(w=420, h=380, color=YEL, lines=NOTE_LINES, fs=34, title="owner's note"):
    c = Image.new("RGBA", (w, h), color+(255,)); d = ImageDraw.Draw(c)
    d.rectangle((0, 0, w, 34), fill=tuple(max(0, v-18) for v in color)+(255,))
    d.text((24, 52), title.upper(), font=B(22), fill=GREY)
    y = 92
    for l in lines: d.text((24, y), l, font=M(fs), fill=(40, 44, 52)); y += int(fs*1.35)
    return c

def post_card(w=560, fs=27, lines=POST_LINES, head="Sample Bakery"):
    lh = int(fs*1.4); h = 120 + lh*len(lines) + 40
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w-1, h-1), 28, fill="white", outline=(225, 220, 210), width=2)
    d.ellipse((24, 24, 84, 84), fill=MINT); d.text((54, 54), "S", font=B(30), fill=INK, anchor="mm")
    d.text((100, 30), head, font=B(28), fill=INK); d.text((100, 64), "the finished post", font=M(22), fill=GREY)
    y = 110
    for l in lines:
        if "🍞" in l: l = l.replace(" 🍞", "")
        d.text((28, y), l, font=M(fs) if not l.startswith("Third") else B(fs), fill=INK); y += lh
    return c

# ================= SLIDES =================
S = []

# 1 COVER (picture-led, before -> after on the counter)
im, d = base(1)
bg = Image.open(os.path.join(HERE, "cover_bg.jpg")).convert("RGB").resize((1080, 1350))
top = bg.crop((0, 120, 1080, 960))  # 840 tall
mask = Image.new("L", top.size, 255); md = ImageDraw.Draw(mask)
for i in range(60): md.line((0, top.height-60+i, W, top.height-60+i), fill=int(255*(1-i/60)))
im.paste(top, (0, 0), mask)
d = ImageDraw.Draw(im)
pill = "THE LIST · No. 2"; w = d.textlength(pill, font=B(28))
d.rounded_rectangle((60, 60, 60+w+44, 112), 26, fill=INK); d.text((82, 70), pill, font=B(28), fill=MINT)
d.rounded_rectangle((W-60-270, 60, W-60, 112), 26, fill=(255, 255, 255)); d.text((W-60-135, 86), "1/7 · 9 POSTS", font=B(24), fill=INK, anchor="mm")
nc = note_card(330, 300, YEL, NOTE_LINES, 27, "sample note")
place(im, nc, 6, (215, 660), 110, 20)
d = ImageDraw.Draw(im)
# arrow
d.line((390, 680, 450, 680), fill=INK, width=8); d.polygon([(450, 664), (478, 680), (450, 696)], fill=INK)
pc = post_card(500, 23, POST_LINES)
place(im, pc, -4, (745, 600), 120, 22)
stamp(im, "NOTHING INVENTED", (330, 880), -6, 30, MINTD)
d = ImageDraw.Draw(im)
d.rounded_rectangle((60, 128, 310, 168), 20, fill=(18, 22, 28)); d.text((185, 148), "Photo: Made with AI", font=B(22), fill="white", anchor="mm")
y = 960
d.text((60, y), "4 scribbled lines", font=B(76), fill=INK); y += 92
hl(d, 60, y, [("→ a ready shop post.", True)], B(76)); y += 118
d.text((60, y-6), "9 posts your shop can make this week. Free AI.", font=B(40), fill=INK)
d.rectangle((W-200, H-100, W-40, H-55), fill=PAPER); d.text((W-60, H-92), "SWIPE →", font=B(28), fill=INK, anchor="ra")
d.rectangle((60, H-92, 420, H-60), fill=PAPER); d.text((60, H-92), "@aisignaldaily.news", font=M(28), fill=GREY)
S.append(im)

# 3 MENU
im, d = base(2)
y = 150; d.text((60, y), "That bakery note = story 09 below.", font=B(30), fill=MINTD); y += 50
d.text((60, y), "Your shop already has", font=B(60), fill=INK); y += 74
hl(d, 60, y, [("9 stories", True), (" to post.", False)], B(60)); y += 96
d.text((60, y-10), "Pick ONE row this week. Try one post.", font=M(32), fill=GREY); y += 36
d.text((60, y), "All 9 work in the free plans of ChatGPT, Claude, Gemini.", font=M(28), fill=MINTD); y += 58
rows = [("ROW 1 · SHOW THE WORK", ["01 Behind the scenes", "02 Teach one thing", "03 One photo, one story"], YEL),
        ("ROW 2 · LET CUSTOMERS TALK", ["04 Review → post", "05 Customer of the week", "06 The question you always get"], PINK),
        ("ROW 3 · YOUR STORY", ["07 Why you started", "08 A mistake you fixed", "09 What's coming next"], GRN)]
for ttl, items, col in rows:
    d.rounded_rectangle((60, y, W-60, y+226), 26, fill="white", outline=INK, width=3)
    d.rounded_rectangle((60, y, W-60, y+56), 26, fill=col); d.rectangle((60, y+30, W-60, y+56), fill=col)
    d.line((60, y+56, W-60, y+56), fill=INK, width=3)
    d.text((88, y+12), ttl, font=B(28), fill=INK)
    yy = y+76
    for it in items:
        num, rest = it[:2], it[3:]
        d.text((88, yy), num, font=B(34), fill=MINTD); d.text((150, yy), rest, font=B(34), fill=INK); yy += 50
    y += 240
swipe(d, "Row 1: what you do daily →", H-172); S.append(im)

# helper for prompt chips
def trybox(d, x, y, w, text, fs=26):
    lines = wrap(d, text, M(fs), w-150)
    h = 22 + len(lines)*int(fs*1.35) + 18
    d.rounded_rectangle((x, y, x+w, y+h), 16, fill=INK)
    d.rounded_rectangle((x+14, y+14, x+110, y+50), 12, fill=MINT); d.text((x+62, y+32), "TRY", font=B(22), fill=INK, anchor="mm")
    yy = y+20
    for l in lines: d.text((x+128, yy), l, font=M(fs), fill="white"); yy += int(fs*1.35)
    return y+h

# 4 ROW 1 — sticky notes
im, d = base(3)
y = 150; d.text((60, y), "ROW 1 · SHOW THE WORK", font=B(30), fill=MINTD); y += 48
d.text((60, y), "What you do every day", font=B(58), fill=INK); y += 70
hl(d, 60, y, [("is the story.", True)], B(58))
items = [("01", "Behind the scenes", "→ “6 AM, ovens on. 40 croissants by hand.”", "Turn my notes on today's prep into a 5-line post.", YEL, -2),
         ("02", "Teach one thing", "The tip customers keep asking for.", "Turn this tip into 3 easy steps for customers.", BLU, 1.5),
         ("03", "One photo, one story", "Attach a photo you took today.", "Write a 3-line caption about what's happening here.", PINK, -1.5)]
yc = 505
for num, name, line, prompt, col, ang in items:
    c = Image.new("RGBA", (900, 236), col+(255,)); cd = ImageDraw.Draw(c)
    cd.text((30, 24), num, font=B(56), fill=MINTD); cd.text((130, 30), name, font=B(42), fill=INK)
    cd.text((130, 86), line, font=B(28) if line.startswith("→") else M(28), fill=MINTD if line.startswith("→") else (70, 74, 82))
    if line.startswith("→"): cd.text((870, 30), "SAMPLE RESULT", font=B(20), fill=GREY, anchor="ra")
    trybox(cd, 30, 134, 840, prompt, 25)
    place(im, c, ang, (540, yc), 80, 16); yc += 248
d = ImageDraw.Draw(im)
progress(d, 3, H-200)
swipe(d, "Row 2: what customers already wrote →", H-180); S.append(im)

# 5 ROW 2 — speech bubbles / review cards
im, d = base(4)
y = 150; d.text((60, y), "ROW 2 · LET CUSTOMERS TALK", font=B(30), fill=MINTD); y += 48
d.text((60, y), "Your customers already", font=B(58), fill=INK); y += 70
hl(d, 60, y, [("wrote your ", False), ("next post.", True)], B(58))
items = [("04", "Review → post", "→ “Best croissant on our street.” Thank you, Dana!", "Turn this real review into a thank-you post. Quote it exactly."),
         ("05", "Customer of the week", "Ask first. Only post with a yes.", "Write a warm post about this regular. They agreed."),
         ("06", "The question you always get", "“Do you have gluten-free?”", "Answer this customer question in a short, friendly post.")]
yc = 378
for i, (num, name, line, prompt) in enumerate(items):
    bw = 900; c = Image.new("RGBA", (bw, 250), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle((0, 0, bw-1, 224), 34, fill="white", outline=INK, width=3)
    tx = 60 if i % 2 == 0 else bw-120
    cd.polygon([(tx, 222), (tx+50, 222), (tx+10 if i % 2 == 0 else tx+40, 249)], fill="white", outline=None)
    cd.line((tx, 223, tx+10 if i % 2 == 0 else tx+40, 249), fill=INK, width=3); cd.line((tx+50, 223, tx+10 if i % 2 == 0 else tx+40, 249), fill=INK, width=3)
    cd.text((30, 22), num, font=B(50), fill=MINTD); cd.text((120, 26), name, font=B(38), fill=INK)
    cd.text((120, 78), line, font=B(27) if line.startswith("→") else M(27), fill=MINTD if line.startswith("→") else (70, 74, 82))
    if line.startswith("→"): cd.text((bw-30, 30), "SAMPLE RESULT", font=B(20), fill=GREY, anchor="ra")
    trybox(cd, 30, 124, bw-60, prompt, 24)
    place(im, c, 0, (540 + (-10 if i % 2 == 0 else 10), yc+125), 60, 14); yc += 256
d = ImageDraw.Draw(im)
progress(d, 6, H-200)
swipe(d, "Row 3: the one no competitor can copy →", H-180); S.append(im)

# 6 ROW 3 — connected timeline past / present / future
im, d = base(5)
y = 150; d.text((60, y), "ROW 3 · YOUR STORY", font=B(30), fill=MINTD); y += 48
d.text((60, y), "Past, present, next.", font=B(58), fill=INK); y += 70
hl(d, 60, y, [("Nobody else", True), (" can post these.", False)], B(44))
items = [("07", "Why you started", "THEN", "Turn my 3 reasons for opening into a short story post."),
         ("08", "A mistake you fixed", "NOW", "Write an honest post about this mistake and how we fixed it."),
         ("09", "What's coming next", "NEXT", "Turn this week's plan into a 'coming up' post with one ask.")]
lx = 120; d.line((lx, 390, lx, 1110), fill=MINTD, width=8)
yc = 380
for num, name, when, prompt in items:
    d.ellipse((lx-34, yc, lx+34, yc+68), fill=MINT, outline=INK, width=4); d.text((lx, yc+34), num, font=B(28), fill=INK, anchor="mm")
    c = Image.new("RGBA", (800, 236), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle((0, 0, 799, 235), 26, fill="white", outline=INK, width=3)
    cd.rounded_rectangle((26, 22, 26+cd.textlength(when, font=B(22))+28, 56), 16, fill=INK); cd.text((40, 26), when, font=B(22), fill=MINT)
    cd.text((26, 66), name, font=B(40), fill=INK)
    if num == "08":
        cd.text((150, 27), "→ “Sold out by 9. Now we bake twice.”", font=B(24), fill=MINTD)
        cd.text((774, 30), "SAMPLE", font=B(18), fill=GREY, anchor="ra")
    trybox(cd, 26, 118, 748, prompt, 24)
    place(im, c, 0, (lx+60+400, yc+108), 70, 14); yc += 252
d = ImageDraw.Draw(im)
progress(d, 9, H-200)
swipe(d, "Save this: 1 prompt for all 9 →", H-180); S.append(im)

# 7 SAVE SLIDE — master prompt + never rules
im, d = base(6)
y = 150; d.text((60, y), "SAVE THIS SLIDE", font=B(30), fill=MINTD); y += 48
d.text((60, y), "One prompt.", font=B(64), fill=INK); y += 78
hl(d, 60, y, [("All 9 posts.", True)], B(64)); y += 110
c = Image.new("RGBA", (960, 470), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
cd.rounded_rectangle((0, 0, 959, 469), 30, fill=INK)
cd.rounded_rectangle((30, 28, 230, 72), 14, fill=MINT); cd.text((130, 50), "COPY THIS", font=B(24), fill=INK, anchor="mm")
txt = ["I run [business] in [town].", "Turn my notes into an Instagram", "post about [story type 01-09].", "Use ONLY my facts. Under 80 words,",
       "warm, one clear ask at the end.", "My notes: [paste]"]
yy = 100
for l in txt:
    x = 34
    for part in l.replace("[", "|[").replace("]", "]|").split("|"):
        if not part: continue
        f = B(34) if part.startswith("[") else M(34)
        cd.text((x, yy), part, font=f, fill=MINT if part.startswith("[") else "white"); x += cd.textlength(part, font=f)
    yy += 58
place(im, c, -1.5, (540, y+235), 110, 20)
y += 500
d = ImageDraw.Draw(im)
d.text((60, y), "Never let AI invent:", font=B(38), fill=INK); y += 60
for t in ["Reviews or quotes", "Prices, hours or numbers", "Claims like “best in town”"]:
    d.line((70, y+8, 98, y+36), fill=RED, width=7); d.line((98, y+8, 70, y+36), fill=RED, width=7)
    d.text((124, y), t, font=M(34), fill=INK); y += 54
swipe(d, "Who to send this to →", H-170); S.append(im)

# 8 END
im, d = base(7)
y = 170; d.text((60, y), "📤", font=M(10), fill=PAPER)
d.text((60, y), "Send this to", font=B(70), fill=INK); y += 84
d.text((60, y), "the friend whose shop", font=B(70), fill=INK); y += 84
hl(d, 60, y, [("hasn't posted", True), (" since", False)], B(70)); y += 84
d.text((60, y), "the summer.", font=B(70), fill=INK); y += 130
c = Image.new("RGBA", (960, 230), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
cd.rounded_rectangle((0, 0, 959, 229), 30, fill="white", outline=INK, width=3)
cd.text((40, 36), "Follow + comment AI", font=B(46), fill=INK)
cd.text((40, 104), "We'll DM you all 9 full prompts", font=M(32), fill=GREY)
cd.text((40, 150), "+ our free AI toolkit.", font=M(32), fill=GREY)
place(im, c, -1.5, (540, y+115), 90, 18); y += 290
c = Image.new("RGBA", (960, 230), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
cd.rounded_rectangle((0, 0, 959, 229), 30, fill=MINT, outline=INK, width=3)
cd.text((40, 34), "NEXT SATURDAY · DEC 12 · 9:15 AM CT", font=B(28), fill=INK)
cd.text((40, 84), "The List No. 3: 10 free AI", font=B(44), fill=INK)
cd.text((40, 142), "helpers for holiday orders", font=B(44), fill=INK)
place(im, c, 1.5, (540, y+115), 90, 18)
d = ImageDraw.Draw(im)
d.text((60, H-160), "Source: our own prompts, tested in Claude Dec 5.", font=B(28), fill=(80, 86, 94))
S.append(im)

for i, s in enumerate(S, 1):
    s.convert("RGB").save(os.path.join(OUT, f"{i:02d}.jpg"), quality=90, subsampling=0)
print("ok", len(S))
