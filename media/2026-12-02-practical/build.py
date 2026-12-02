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

def drop(im, layer, x, y, alpha=85, blur=20, off=(0, 14)):
    P = 3*blur
    sh = Image.new("RGBA", (layer.width+2*P, layer.height+2*P), (0, 0, 0, 0))
    sh.paste(Image.new("RGBA", layer.size, (0, 0, 0, alpha)), (P+off[0], P+off[1]), layer.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(blur))
    im.paste(sh, (x-P, y-P), sh); im.paste(layer, (x, y), layer)

def card(im, src, width, angle, center, label=None, border=14):
    c = Image.open(src).convert("RGB"); r = width / c.width; c = c.resize((int(c.width*r), int(c.height*r)), Image.LANCZOS)
    fr = Image.new("RGB", (c.width+2*border, c.height+2*border), "white"); fr.paste(c, (border, border))
    fr = fr.convert("RGBA").rotate(angle, expand=True, resample=Image.BICUBIC)
    x, y = int(center[0]-fr.width/2), int(center[1]-fr.height/2); drop(im, fr, x, y, 95, 22)
    return (x, y, x+fr.width, y+fr.height)

def note(im, box, lines, angle, fill=(255, 236, 150), font=None, title=None):
    font = font or M(34); x0, y0, x1, y1 = box
    c = Image.new("RGBA", (x1-x0, y1-y0), fill+(255,)); d = ImageDraw.Draw(c); y = 30
    if title: d.text((30, y), title, font=B(30), fill=INK); y += 52
    for l in lines: d.text((30, y), l, font=font, fill=INK); y += int(font.size*1.38)
    c = c.rotate(angle, expand=True, resample=Image.BICUBIC); drop(im, c, x0, y0, 80, 18)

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

N = 8
def base(k):
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for x in range(0, W, 44):
        for y in range(0, H, 44): d.ellipse((x-2, y-2, x+2, y+2), fill=(233, 228, 217))
    t = "HAND IT OFF · No. 1"; w = d.textlength(t, font=B(28))
    d.rounded_rectangle((60, 60, 60+w+44, 112), 26, fill=INK); d.text((82, 70), t, font=B(28), fill=MINT)
    d.text((60, H-92), "@aisignaldaily.news", font=M(28), fill=GREY)
    d.text((W-60, H-92), f"{k}/{N}", font=B(28), fill=INK, anchor="ra")
    return im, d
def strip(d, cur, y=H-250):
    labs = ["MON", "FRI", "SUN"]; x = 60; w = (W-120-24)//3
    for i, l in enumerate(labs):
        on = (i+1 == cur); d.rounded_rectangle((x, y, x+w, y+64), 18, fill=MINT if on else "white", outline=INK, width=3)
        d.text((x+w/2, y+32), l, font=B(30), fill=INK, anchor="mm"); x += w+12
def panel(w, h, fill, r=30, outline=None):
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle((0, 0, w-1, h-1), r, fill=fill, outline=outline, width=3 if outline else 0); return c
def trycard(im, y, lines, h, label, foot):
    c = panel(W-120, h, INK); d = ImageDraw.Draw(c)
    lw = d.textlength(label, font=B(28)); d.rounded_rectangle((36, 34, 36+lw+44, 86), 24, fill=MINT); d.text((58, 44), label, font=B(28), fill=INK)
    yy = 116
    for l in lines: d.text((40, yy), l, font=M(36), fill="white"); yy += 52
    d.text((40, h-58), foot, font=M(28), fill=(170, 176, 184)); drop(im, c, 60, y, 90, 20)
def tag(d, x, y, text):
    w = d.textlength(text, font=B(26)); d.rounded_rectangle((x, y, x+w+36, y+48), 24, fill="white", outline=INK, width=2); d.text((x+18, y+10), text, font=B(26), fill=INK)
ILL = "ILLUSTRATION · not a real result"

S = []
# 1 COVER
im, d = base(1)
y = 150; d.text((60, y), "Set it once.", font=B(88), fill=INK); y += 104
hl(d, 60, y, [("Gemini does ", False), ("3 chores", True)], B(88)); y += 104
d.text((60, y), "every week.", font=B(88), fill=GREY); y += 118
d.text((60, y), "Inbox recap · meeting prep · bills due", font=B(34), fill=INK); y += 50
d.text((60, y), "Free in 190 countries from Dec 2 (rolling out)", font=M(32), fill=GREY)
card(im, os.path.join(HERE, "robot.jpg"), 450, 4, (790, 900))
card(im, os.path.join(HERE, "off_crop.jpg"), 560, -5, (350, 860))
stamp(im, "FREE · 190 COUNTRIES", (350, 1080), -7, 42)
d.rounded_rectangle((650, 1130, 1000, 1176), 22, fill=INK); d.text((670, 1138), "Robot: Made with AI", font=M(26), fill="white")
d.text((60, 1150), "Left: Google's official page", font=M(26), fill=GREY)
d.text((60, 1200), "Mon, Fri, Sun · swipe →", font=B(30), fill=INK); S.append(im)

# 2 CHAT vs TASK
im, d = base(2)
y = 150; d.text((60, y), "New: Tasks in Gemini", font=B(32), fill=MINTD); y += 52
d.text((60, y), "Gemini can now", font=B(70), fill=INK); y += 84
hl(d, 60, y, [("work ", False), ("on a schedule.", True)], B(70)); y += 112
note(im, (70, 450, 470, 790), ["You ask.", "It answers once.", "Then it waits", "for you."], -5, fill=(228, 228, 226), title="CHAT", font=M(36))
note(im, (560, 440, 1000, 800), ["Runs again and", "again by itself.", "Pings you when", "results are ready."], 4, fill=(190, 250, 230), title="TASK", font=M(36))
d.text((482, 560), "→", font=B(90), fill=INK)
card(im, os.path.join(HERE, "sched_crop.jpg"), 780, -2, (540, 1000))
d.rounded_rectangle((60, 1112, 700, 1158), 22, fill=INK); d.text((80, 1120), "Google's own example: it runs every Monday, 9 AM", font=M(26), fill="white")
swipe(d, "Monday chore first  →"); S.append(im)

# 3 MONDAY: checklist on the LEFT
im, d = base(3)
y = 150; d.text((60, y), "Chore 1 · Monday", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Your inbox, as a ", False), ("to-do list.", True)], B(66)); y += 80
d.text((60, y), "Before you open a single email.", font=M(36), fill=GREY); y += 60
trycard(im, y, ["\"Every Monday at 9:00 AM, scan my inbox", "and review my emails from the past week.", "Give me a quick recap of the most", "important updates and provide a", "suggested, prioritized to-do list for", "this week. ...\""], 490, "GOOGLE'S OWN EXAMPLE", "Quoted from Google's Tasks page (cut at ...)")
c = panel(520, 216, (255, 255, 255, 255), 22); cd = ImageDraw.Draw(c)
cd.text((28, 22), "MONDAY TO-DO", font=B(28), fill=INK)
for i, t in enumerate(["Reply to the landlord", "Send the invoice", "Book the dentist"]):
    yy = 64 + i*48; cd.rounded_rectangle((28, yy, 62, yy+34), 6, outline=INK, width=3)
    if i == 0: cd.text((34, yy-6), "✓", font=B(34), fill=MINTD)
    cd.text((80, yy), t, font=M(32), fill=INK)
c = c.rotate(-3, expand=True, resample=Image.BICUBIC); drop(im, c, 60, 846, 85, 18)
tag(d, 650, 860, "Needs: Gmail")
d.text((650, 930), ILL.split(" · ")[0], font=B(24), fill=GREY); d.text((650, 962), "not a real result", font=M(24), fill=GREY)
strip(d, 1); swipe(d, "Friday: your calendar  →"); S.append(im)

# 4 FRIDAY: calendar grid with clash on the RIGHT, prompt lower
im, d = base(4)
y = 150; d.text((60, y), "Chore 2 · Friday", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Next week, ", False), ("prepped.", True)], B(66)); y += 80
d.text((60, y), "No more Monday surprises.", font=M(36), fill=GREY)
c = panel(560, 300, (255, 255, 255, 255), 22); cd = ImageDraw.Draw(c)
days = ["MON", "TUE", "WED", "THU", "FRI"]
for i, dd in enumerate(days):
    x = 24 + i*104; cd.text((x+42, 30), dd, font=B(24), fill=GREY, anchor="mm")
    cd.line((x, 54, x, 280), fill=(225, 225, 225), width=2)
cd.rounded_rectangle((132, 90, 220, 170), 10, fill=(190, 250, 230)); cd.text((176, 130), "Call", font=B(24), fill=INK, anchor="mm")
cd.rounded_rectangle((340, 120, 428, 210), 10, fill=(255, 200, 190)); cd.rounded_rectangle((350, 160, 438, 250), 10, fill=(255, 170, 160), outline=RED, width=3)
cd.text((40, 262), "example week", font=M(22), fill=GREY)
c = c.rotate(3, expand=True, resample=Image.BICUBIC); drop(im, c, 470, 325, 85, 18)
stamp(im, "CLASH", (930, 580), -10, 40)
tag(d, 60, 400, "Needs: Google Calendar")
d.text((60, 470), "Illustration,", font=B(26), fill=GREY); d.text((60, 504), "not a real result", font=M(26), fill=GREY)
trycard(im, 690, ["\"Every Friday at 4 PM, look at my calendar", "for next week. List every meeting, what I", "need to prepare for each one, and any", "clashes.\""], 385, "OUR PROMPT · COPY IT", "Change the day or time to fit your week")
strip(d, 2); swipe(d, "Sunday: bills + renewals  →"); S.append(im)

# 5 SUNDAY: bill tickets stack on the LEFT top, prompt below
im, d = base(5)
y = 150; d.text((60, y), "Chore 3 · Sunday", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Never miss a ", False), ("due date.", True)], B(66)); y += 80
d.text((60, y), "Bills and renewals hide in email.", font=M(36), fill=GREY)
for i, (dt, t) in enumerate([("DEC 15", "Domain renewal"), ("DEC 12", "Car insurance"), ("DEC 9", "Phone bill")]):
    c = panel(470, 104, (255, 255, 255, 255), 14, outline=(210, 210, 210)); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle((18, 22, 150, 82), 12, fill=MINT); cd.text((84, 52), dt, font=B(28), fill=INK, anchor="mm"); cd.text((172, 32), t, font=B(32), fill=INK)
    c = c.rotate([5, -2, -6][i], expand=True, resample=Image.BICUBIC); drop(im, c, 70+i*24, 330+i*108, 80, 16)
stamp(im, "DUE SOON", (850, 470), 8, 40)
tag(d, 650, 530, "Needs: Gmail"); d.text((650, 590), "Illustration,", font=B(26), fill=GREY); d.text((650, 622), "not a real result", font=M(26), fill=GREY)
trycard(im, 690, ["\"Every Sunday at 6 PM, check my Gmail for", "bills, renewals and deadlines due in the", "next 14 days. List them by date, with the", "amount if the email shows it.\""], 385, "OUR PROMPT · COPY IT", "This prompt only reads. It pays nothing.")
strip(d, 3); swipe(d, "4 things to know first  →"); S.append(im)

# 6 WATCH OUT with icons
im, d = base(6)
y = 150; d.text((60, y), "Gemini Tasks: watch out", font=B(32), fill=RED); y += 52
hl(d, 60, y, [("Before you ", False), ("set it", True), (" and forget it", False)], B(60)); y += 116
rules = [("?", "Check the results", "Google says: check responses for accuracy."),
         ("@", "It reads what you connect", "Connect only what you're OK with it reading."),
         ("18+", "Who + where", "18+. Not in Europe yet. Some features need a paid plan or setup."),
         ("OK", "It asks first", "Google says it pauses for your OK before sending or booking.")]
yy = y
for i, (ic, t, b) in enumerate(rules):
    lines = wrap(d, b, M(31), 760); hgt = 76 + 42*len(lines) + 18
    c = panel(950, hgt, (255, 255, 255, 255), 18); cd = ImageDraw.Draw(c)
    cd.ellipse((26, 24, 110, 108), fill=MINT if i != 1 else (255, 200, 190)); cd.text((68, 66), ic, font=B(34 if len(ic) < 3 else 28), fill=INK, anchor="mm")
    cd.text((136, 22), t, font=B(36), fill=RED if i == 1 else INK); ly = 74
    for l in lines: cd.text((136, ly), l, font=M(31), fill=INK); ly += 42
    c = c.rotate([1, -1, 0.8, -1][i], expand=True, resample=Image.BICUBIC); drop(im, c, 60, yy, 70, 16); yy += hgt + 22
stamp(im, "CHECK IT", (300, 1130), -8, 44)
swipe(d, "Your weekly cheat sheet  →"); S.append(im)

# 7 CHEAT SHEET on a pinned, tilted paper
im, d = base(7)
y = 150; d.text((60, y), "Cheat sheet · screenshot this", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Your week, ", False), ("on autopilot", True)], B(66)); y += 100
c = panel(940, 720, (255, 255, 255, 255), 24); cd = ImageDraw.Draw(c)
cd.text((44, 40), "In Gemini, switch Chat to Task. Then:", font=B(34), fill=INK)
ry = 110
for a, b in [("MON 9 AM", "Inbox recap + this week's to-do list"), ("FRI 4 PM", "Next week's meetings + prep"), ("SUN 6 PM", "Bills + renewals due in 14 days")]:
    cd.rounded_rectangle((44, ry, 896, ry+150), 20, fill=(246, 244, 239)); cd.rounded_rectangle((70, ry+44, 270, ry+106), 18, fill=MINT); cd.text((170, ry+75), a, font=B(30), fill=INK, anchor="mm")
    ls = wrap(cd, b, B(34), 590); ly = ry+75-len(ls)*23
    for l in ls: cd.text((296, ly), l, font=B(34), fill=INK); ly += 46
    ry += 172
cd.text((44, 650), "Full prompts in the caption · Free in 190 countries · 18+", font=M(28), fill=GREY)
c = c.rotate(-1.5, expand=True, resample=Image.BICUBIC); drop(im, c, 62, 330, 90, 22)
d.ellipse((520, 316, 556, 352), fill=RED); d.ellipse((530, 324, 542, 336), fill=(255, 150, 140))
stamp(im, "SAVE THIS", (850, 1140), -8, 44, MINTD)
d.text((60, 1120), "Who needs this most? →", font=B(32), fill=INK); S.append(im)

# 8 SEND + NEXT
im, d = base(8)
y = 150; d.text((60, y), "Send this to", font=B(32), fill=MINTD); y += 52
d.text((60, y), "the business owner", font=B(70), fill=INK); y += 84
hl(d, 60, y, [("who lives in ", False), ("their inbox.", True)], B(70)); y += 130
for i, (a, b) in enumerate([("MON", "Inbox recap"), ("FRI", "Prep next week"), ("SUN", "Bills due soon")]):
    c = panel(470, 120, (255, 255, 255, 255), 0); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle((20, 30, 130, 90), 18, fill=MINT); cd.text((75, 60), a, font=B(32), fill=INK, anchor="mm"); cd.text((150, 40), b, font=B(32), fill=INK)
    c = c.rotate([-4, 3, -2][i], expand=True, resample=Image.BICUBIC); drop(im, c, 70+i*10, 520+i*145, 80, 16)
stamp(im, "SET ONCE", (420, 470), -8, 44, MINTD)
note(im, (560, 560, 1010, 900), ["Gemini's free agent", "does the boring", "part every week."], 5, fill=(255, 236, 150), title="3 chores, set once", font=M(34))
y = 990
d.rounded_rectangle((60, y, W-60, y+170), 28, fill=INK)
d.text((96, y+26), "Next Wed, Dec 9, 5:45 PM CT:", font=B(36), fill=MINT)
d.text((96, y+76), "Hand it off No. 2: a weekly meal", font=B(34), fill="white")
d.text((96, y+120), "plan + grocery list, set once", font=B(34), fill="white")
d.text((60, y+186), "Follow + comment AI for today's free tools", font=B(30), fill=MINTD)
S.append(im)

os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
for i, s in enumerate(S, 1):
    s.convert("RGB").save(os.path.join(HERE, f"out/{i:02d}.jpg"), "JPEG", quality=90, optimize=True)
print("ok", len(S))
