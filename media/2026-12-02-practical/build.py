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
def shadowbox(im, box, fill, r=30):
    x0, y0, x1, y1 = box
    sh = Image.new("RGBA", (x1-x0+80, y1-y0+80), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((40, 52, x1-x0+40, y1-y0+52), r, fill=(0, 0, 0, 90)); sh = sh.filter(ImageFilter.GaussianBlur(20)); im.paste(sh, (x0-40, y0-40), sh)
    ImageDraw.Draw(im).rounded_rectangle(box, r, fill=fill)
def trycard(im, d, y, lines, h, label="TRY THIS", foot=None):
    x0, x1 = 60, W-60; shadowbox(im, (x0, y, x1, y+h), INK)
    lw = d.textlength(label, font=B(28)); d.rounded_rectangle((x0+36, y+34, x0+36+lw+44, y+86), 24, fill=MINT); d.text((x0+58, y+44), label, font=B(28), fill=INK)
    yy = y+118; inb = False
    for l in lines:
        xx = x0+40
        for ch in l:
            if ch == "[": inb = True
            d.text((xx, yy), ch, font=M(38), fill=MINT if inb else (255, 255, 255)); xx += d.textlength(ch, font=M(38))
            if ch == "]": inb = False
        yy += 56
    if foot: d.text((x0+40, y+h-58), foot, font=M(28), fill=(170, 176, 184))
def tag(d, x, y, text, fill="white"):
    w = d.textlength(text, font=B(26)); d.rounded_rectangle((x, y, x+w+36, y+48), 24, fill=fill, outline=INK, width=2); d.text((x+18, y+10), text, font=B(26), fill=INK)

S = []
# 1 COVER
im, d = base(1)
d.rounded_rectangle((W-60-190, 60, W-60, 112), 26, fill=MINT); d.text((W-60-95, 86), "SAVE THIS", font=B(28), fill=INK, anchor="mm")
y = 150; d.text((60, y), "Set it once.", font=B(88), fill=INK); y += 104
hl(d, 60, y, [("Gemini does ", False), ("3 chores", True)], B(88)); y += 104
d.text((60, y), "every week.", font=B(88), fill=GREY); y += 118
d.text((60, y), "Dec 2: Tasks in Gemini is free in 190 countries", font=M(32), fill=GREY)
card(im, os.path.join(HERE, "robot.jpg"), 470, 4, (775, 880))
card(im, os.path.join(HERE, "off_crop.jpg"), 560, -5, (355, 820))
stamp(im, "FREE · 190 COUNTRIES", (360, 1060), -7, 44)
d.rounded_rectangle((640, 1100, 1000, 1146), 22, fill=INK); d.text((660, 1108), "Robot: Made with AI", font=M(26), fill="white")
d.text((60, 1150), "Left: Google's official page", font=M(26), fill=GREY)
d.text((60, 1210), "Mon, Fri, Sun · swipe →", font=B(30), fill=INK); S.append(im)

# 2 SECOND COVER: chat vs task
im, d = base(2)
y = 150; d.text((60, y), "Dec 2: free in 190 countries", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Gemini can now ", False)], B(70)); y += 84
hl(d, 60, y, [("work ", False), ("on a schedule.", True)], B(70)); y += 112
note(im, (70, 450, 470, 790), ["You ask.", "It answers once.", "Then it waits", "for you."], -5, fill=(228, 228, 226), title="CHAT", font=M(36))
note(im, (560, 440, 1000, 800), ["Runs again and", "again by itself.", "Pings you when", "results are ready."], 4, fill=(190, 250, 230), title="TASK", font=M(36))
d.text((482, 560), "→", font=B(90), fill=INK)
card(im, os.path.join(HERE, "sched_crop.jpg"), 780, -2, (540, 1000))
d.rounded_rectangle((60, 1112, 700, 1158), 22, fill=INK); d.text((80, 1120), "Google's own example: runs every Monday", font=M(26), fill="white")
swipe(d, "Monday chore first  →"); S.append(im)

# 3 MONDAY
im, d = base(3)
y = 150; d.text((60, y), "Chore 1 · Monday", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Your inbox, as a ", False), ("to-do list.", True)], B(66)); y += 80
d.text((60, y), "Before you open a single email.", font=M(36), fill=GREY); y += 80
trycard(im, d, y, ["\"Every Monday at 9:00 AM, scan my", "inbox and review my emails from the", "past week. Give me a quick recap", "of the most important updates and", "a prioritized to-do list for this week.\""], 470, label="GOOGLE'S OWN EXAMPLE", foot="Quoted from Google's Tasks page (shortened)")
tag(d, 60, y+500, "Needs: Gmail connected")
note(im, (500, 830, 1000, 1060), ["1. Reply to landlord", "2. Send invoice #12", "3. Book dentist"], 4, fill=(255, 236, 150), title="EXAMPLE OUTPUT", font=M(32))
strip(d, 1); swipe(d, "Friday: your calendar  →"); S.append(im)

# 4 FRIDAY
im, d = base(4)
y = 150; d.text((60, y), "Chore 2 · Friday", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Next week, ", False), ("prepped.", True)], B(66)); y += 80
d.text((60, y), "No more Monday surprises.", font=M(36), fill=GREY); y += 80
trycard(im, d, y, ["\"Every Friday at 4 PM, look at my", "calendar for [next week]. List every", "meeting, what I need to prepare", "for each one, and any [clashes].\""], 420, label="OUR PROMPT · COPY IT", foot="Swap the [mint words] for your own")
tag(d, 60, y+450, "Needs: Google Calendar connected")
note(im, (470, 862, 1010, 1082), ["Tue 10 AM client call:", "bring the price list", "Thu: 2 meetings clash!"], -3, fill=(190, 250, 230), title="EXAMPLE OUTPUT", font=M(32))
strip(d, 2); swipe(d, "Sunday: bills + renewals  →"); S.append(im)

# 5 SUNDAY
im, d = base(5)
y = 150; d.text((60, y), "Chore 3 · Sunday", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Never miss a ", False), ("due date.", True)], B(66)); y += 80
d.text((60, y), "Bills and renewals hide in email.", font=M(36), fill=GREY); y += 80
trycard(im, d, y, ["\"Every Sunday at 6 PM, check my", "Gmail for bills, renewals and", "deadlines due in the next [14 days].", "List them by date, with the amount", "if the email shows it.\""], 470, label="OUR PROMPT · COPY IT", foot="This prompt only reads. It pays nothing.")
tag(d, 60, y+500, "Needs: Gmail connected")
note(im, (440, 830, 1010, 1060), ["Dec 9  Phone bill", "Dec 12 Car insurance renews", "Dec 15 Domain renewal"], 3, fill=(255, 255, 255), title="EXAMPLE OUTPUT", font=M(32))
strip(d, 3); swipe(d, "4 things to know first  →"); S.append(im)

# 6 WATCH OUT
im, d = base(6)
y = 150; d.text((60, y), "Watch out", font=B(32), fill=RED); y += 52
hl(d, 60, y, [("Before you ", False), ("set it", True), (" and forget it", False)], B(60)); y += 120
rules = [("Check the results", "Google's own page says: check responses for accuracy."),
         ("It reads what you connect", "Only connect Gmail/Calendar if you're OK with that."),
         ("Where + who", "18+, personal Google account. Not in Europe yet."),
         ("It asks first", "Google says it pauses for your OK before big actions like sending or booking.")]
yy = y
for i, (t, b) in enumerate(rules):
    ang = [1.2, -1, 0.8, -1.2][i]; lines = wrap(d, b, M(32), 780); hgt = 70 + 44*len(lines) + 20
    c = Image.new("RGBA", (900, hgt), (255, 255, 255, 255)); cd = ImageDraw.Draw(c)
    cd.text((36, 22), f"0{i+1}  {t}", font=B(36), fill=RED if i == 1 else INK); ly = 72
    for l in lines: cd.text((36, ly), l, font=M(32), fill=INK); ly += 44
    c = c.rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", (c.width+80, c.height+80), (0, 0, 0, 0)); sh.paste(Image.new("RGBA", c.size, (0, 0, 0, 70)), (40, 50), c.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(16))
    im.paste(sh, (70-40, yy-40), sh); im.paste(c, (70, yy), c); yy += hgt + 26
swipe(d, "Your weekly cheat sheet  →"); S.append(im)

# 7 CHEAT SHEET (SAVE)
im, d = base(7)
y = 150; d.text((60, y), "Cheat sheet · screenshot this", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("Your week, ", False), ("on autopilot", True)], B(66)); y += 110
d.text((60, y), "In Gemini, switch from Chat to Task. Then:", font=M(34), fill=INK); y += 70
for i, (a, b) in enumerate([("MON 9 AM", "Inbox recap + this week's to-do list"), ("FRI 4 PM", "Next week's meetings + what to prep"), ("SUN 6 PM", "Bills + renewals due in 14 days")]):
    shadowbox(im, (60, y, W-60, y+150), "white", 24); d.rounded_rectangle((60, y, W-60, y+150), 24, outline=INK, width=3)
    d.rounded_rectangle((90, y+44, 300, y+106), 20, fill=MINT); d.text((195, y+75), a, font=B(32), fill=INK, anchor="mm")
    lines = wrap(d, b, B(36), 620); ly = y+75-len(lines)*24
    for l in lines: d.text((330, ly), l, font=B(36), fill=INK); ly += 48
    y += 178
y += 10
d.text((60, y), "Full prompts in the caption.", font=M(34), fill=GREY); y += 50
d.text((60, y), "Free in 190 countries · 18+ · not in Europe", font=M(30), fill=GREY)
swipe(d, "Who needs this most  →"); S.append(im)

# 8 SEND + NEXT
im, d = base(8)
y = 150; d.text((60, y), "Send this to", font=B(32), fill=MINTD); y += 52
hl(d, 60, y, [("the friend whose", False)], B(70)); y += 84
hl(d, 60, y, [("inbox is always ", False), ("on fire.", True)], B(70)); y += 130
for i, (a, b) in enumerate([("MON", "Inbox recap"), ("FRI", "Prep next week"), ("SUN", "Bills due soon")]):
        c = Image.new("RGBA", (470, 120), (255, 255, 255, 255)); cd = ImageDraw.Draw(c)
        cd.rounded_rectangle((20, 30, 130, 90), 18, fill=MINT); cd.text((75, 60), a, font=B(32), fill=INK, anchor="mm"); cd.text((150, 40), b, font=B(32), fill=INK)
        c = c.rotate([-4, 3, -2][i], expand=True, resample=Image.BICUBIC)
        sh = Image.new("RGBA", (c.width+80, c.height+80), (0, 0, 0, 0)); sh.paste(Image.new("RGBA", c.size, (0, 0, 0, 80)), (40, 50), c.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(16))
        x0, y0 = 70 + i*10, 520 + i*145; im.paste(sh, (x0-40, y0-40), sh); im.paste(c, (x0, y0), c)
stamp(im, "SET ONCE", (420, 470), -8, 44, MINTD)
note(im, (560, 560, 1010, 900), ["Gemini's free agent", "does the boring", "part every week."], 5, fill=(255, 236, 150), title="3 chores, set once", font=M(34))
y = 1010
d.rounded_rectangle((60, y, W-60, y+170), 28, fill=INK)
d.text((96, y+26), "Next Wed, Dec 9, 5:45 PM CT:", font=B(36), fill=MINT)
d.text((96, y+76), "Hand it off No. 2: a weekly meal", font=B(34), fill="white")
d.text((96, y+120), "plan + grocery list, set once", font=B(34), fill="white")
d.text((60, y+190), "Follow + comment AI for all 3 prompts", font=B(30), fill=MINTD)
S.append(im)

os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
for i, s in enumerate(S, 1):
    s.convert("RGB").save(os.path.join(HERE, f"out/{i:02d}.jpg"), "JPEG", quality=90, optimize=True)
print("ok", len(S))
