#!/usr/bin/env python3
"""The List No. 3 (Sat Dec 12, 2026 morning carousel). Paper theme, 7 slides, 1080x1350 JPEG, code-made (0 credits).
10 free helpers for holiday orders. Run: python3 build.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers import *

N_ = 7
def B2(k):
    im, d = base(k)
    return im, d

# ---------- the real test (Claude, Dec 12): 4 sample DMs -> order list ----------
DMS = [("hiii can I get 2 dozen sugar", "cookies for the 20th?? pickup after 4"),
       ("Maria - 1 pecan pie pls,", "Sat the 23rd morning"),
       ("still doing gingerbread kits?", "need 3 for friday"),
       ("add 1 more dozen cookies", "to mine! - Jen")]
ROWS = [("?", "Sugar cookies", "2 doz", "Dec 20, 4+", "ASK: name"),
        ("Maria", "Pecan pie", "1", "Sat 23rd?", "ASK: Dec 23 is a Wed"),
        ("?", "Gingerbread kit", "3", "Fri ?", "ASK: name + which Fri"),
        ("Jen", "+ Sugar cookies", "+1 doz", "?", "ASK: same as order 1?")]

def dm_bubble(l1, l2, w=430, fs=24):
    c = Image.new("RGBA", (w, 104), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w-1, 103), 30, fill=(235, 236, 240), outline=(205, 206, 212), width=2)
    d.text((22, 18), l1, font=M(fs), fill=INK); d.text((22, 54), l2, font=M(fs), fill=INK)
    return c

def sheet_card(w=560, fs=21, rows=ROWS, title="ORDER LIST · made by Claude"):
    rh = 92; h = 70 + 46 + rh*len(rows) + 20
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w-1, h-1), 22, fill="white", outline=INK, width=3)
    d.rounded_rectangle((0, 0, w-1, 62), 22, fill=GRN); d.rectangle((0, 34, w-1, 62), fill=GRN); d.line((0, 62, w, 62), fill=INK, width=3)
    d.text((20, 16), title, font=B(24), fill=INK)
    cols = [18, 96, 262, 330]
    for x, t in zip(cols, ["NAME", "ITEM", "QTY", "PICKUP"]): d.text((x, 76), t, font=B(17), fill=GREY)
    y = 116
    for name, item, q, when, ask in rows:
        d.line((14, y-6, w-14, y-6), fill=(225, 220, 210), width=2)
        d.text((cols[0], y), name, font=B(fs), fill=RED if name == "?" else INK)
        d.text((cols[1], y), item, font=M(fs), fill=INK); d.text((cols[2], y), q, font=M(fs), fill=INK)
        d.text((cols[3], y), when, font=M(fs), fill=RED if "?" in when else INK)
        aw = d.textlength(ask, font=B(18))
        d.rounded_rectangle((cols[1], y+36, cols[1]+aw+22, y+68), 12, fill=(253, 226, 222)); d.text((cols[1]+11, y+41), ask, font=B(18), fill=RED)
        y += rh
    return c

def badge(cd, x, y, text, fill=INK, color=MINT, fs=24):
    w = cd.textlength(text, font=B(fs)); cd.rounded_rectangle((x, y, x+w+32, y+fs+22), (fs+22)//2, fill=fill); cd.text((x+16, y+10), text, font=B(fs), fill=color)
    return x+w+32

def row_head(d, k, label, l1, l2hl, l2rest=""):
    y = 150; d.text((60, y), label, font=B(30), fill=MINTD); y += 48
    d.text((60, y), l1, font=B(58), fill=INK); y += 70
    hl(d, 60, y, [(l2hl, True), (l2rest, False)], B(58))

S = []

# 1 COVER: before (4 DMs) -> after (Claude's order list)
im, d = base(1)
d.rounded_rectangle((W-60-300, 60, W-60, 112), 26, fill="white", outline=INK, width=2); d.text((W-60-150, 86), "1/7 · 10 FREE TOOLS", font=B(24), fill=INK, anchor="mm")
d.text((60, 140), "BEFORE: 4 order DMs", font=B(26), fill=GREY)
yy = 190
for i, (a, b) in enumerate(DMS):
    place(im, dm_bubble(a, b, 450, 23), [-3, 2, -2, 3][i], (290, yy+52), 70, 12); yy += 128
d = ImageDraw.Draw(im)
d.line((520, 420, 548, 420), fill=INK, width=8); d.polygon([(548, 404), (574, 420), (548, 436)], fill=INK)
d.text((W-60, 140), "AFTER: 1 list", font=B(26), fill=MINTD, anchor="ra")
place(im, sheet_card(470, 19), 2.5, (800, 470), 120, 22)
stamp(im, "“SAT 23RD” IS A WED. ASK.", (780, 800), -6, 30, RED)
d = ImageDraw.Draw(im)
y = 900
d.text((60, y), "Holiday order DMs", font=B(80), fill=INK); y += 96
hl(d, 60, y, [("→ one clean list.", True)], B(80)); y += 120
d.text((60, y-4), "+ 9 more free helpers for the holiday rush.", font=B(38), fill=INK); y += 52
d.text((60, y), "Our test in Claude, Dec 12 · sample DMs", font=M(26), fill=GREY)
d.rectangle((W-220, H-100, W-40, H-55), fill=PAPER); d.text((W-60, H-92), "SWIPE →", font=B(28), fill=INK, anchor="ra")
S.append(im)

# 2 MENU
im, d = base(2)
y = 150; d.text((60, y), "HOLIDAY ORDERS", font=B(30), fill=MINTD); y += 50
d.text((60, y), "10 free helpers.", font=B(64), fill=INK); y += 78
hl(d, 60, y, [("Pick ONE row", True), (" this week.", False)], B(64)); y += 104
# flow strip (the visual)
steps = ["ORDERS", "REPLIES", "LIST", "PICKUP"]; sx = 60; sw = 222
for i, s in enumerate(steps):
    d.rounded_rectangle((sx, y, sx+sw-30, y+70), 35, fill=MINT if i == 0 else "white", outline=INK, width=3)
    d.text((sx+(sw-30)//2, y+35), s, font=B(30), fill=INK, anchor="mm")
    if i < 3: d.polygon([(sx+sw-24, y+22), (sx+sw-4, y+35), (sx+sw-24, y+48)], fill=INK)
    sx += sw + 12
y += 100
rows = [("ROW 1 · TAKE ORDERS", ["01 Tally", "02 Google Forms", "03 Square Online"], YEL),
        ("ROW 2 · REPLY TO DMs FAST", ["04 ChatGPT", "05 Claude", "06 Meta Business Suite"], PINK),
        ("ROW 3 · KEEP ONE LIST", ["07 Google Sheets", "08 Airtable"], GRN),
        ("ROW 4 · BOOK PICKUPS", ["09 Google Calendar", "10 Calendly"], BLU)]
for ttl, items, col in rows:
    hgt = 56 + 22 + ((len(items)+1)//2)*48 + 8
    d.rounded_rectangle((60, y, W-60, y+hgt), 22, fill="white", outline=INK, width=3)
    d.rounded_rectangle((60, y, W-60, y+52), 22, fill=col); d.rectangle((60, y+26, W-60, y+52), fill=col); d.line((60, y+52, W-60, y+52), fill=INK, width=3)
    d.text((86, y+10), ttl, font=B(27), fill=INK)
    for j, it in enumerate(items):
        xx = 86 + (j % 2)*460; yy = y+70 + (j//2)*48
        d.text((xx, yy), it[:2], font=B(30), fill=MINTD); d.text((xx+52, yy), it[3:], font=B(30), fill=INK)
    y += hgt + 14
swipe(d, "Row 1: get orders out of DMs →", H-172); S.append(im)

# 3 ROW 1 tilted notes
im, d = base(3)
row_head(d, 3, "ROW 1 · TAKE ORDERS", "Stop taking orders", "in 4 apps.")
items = [("01", "Tally", "An order form with a pickup-date box.", "Free: unlimited forms + answers", YEL, -2),
         ("02", "Google Forms", "Quick form. Answers land in a Sheet.", "Free with a Google account", BLU, 1.5),
         ("03", "Square Online", "A shop page for pickup orders.", "$0/mo · 3.3% + 30¢ per online sale", PINK, -1.5)]
yc = 500
for num, name, line, b, col, ang in items:
    c = Image.new("RGBA", (920, 220), col+(255,)); cd = ImageDraw.Draw(c)
    cd.text((30, 26), num, font=B(56), fill=MINTD); cd.text((130, 30), name, font=B(46), fill=INK)
    cd.text((130, 92), line, font=M(30), fill=(60, 64, 72))
    badge(cd, 130, 146, b)
    place(im, c, ang, (540, yc), 80, 16); yc += 238
d = ImageDraw.Draw(im)
progress(d, 3, H-215)
swipe(d, "Row 2: answer DMs in seconds →", H-180); S.append(im)

# 4 ROW 2 speech bubbles
im, d = base(4)
row_head(d, 4, "ROW 2 · REPLY TO DMs FAST", "“Still taking orders?”", "Reply in seconds.")
items = [("04", "ChatGPT", "Drafts a warm reply to “do you deliver?”", "Free plan"),
         ("05", "Claude", "Turns messy DMs into one order list.", "Free plan · usage limits"),
         ("06", "Meta Business Suite", "Keyword auto-replies (rules, not AI).", "Free · 5 keywords per auto-reply")]
yc = 378
for i, (num, name, line, b) in enumerate(items):
    bw = 920; c = Image.new("RGBA", (bw, 250), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle((0, 0, bw-1, 216), 34, fill="white", outline=INK, width=3)
    tx = 60 if i % 2 == 0 else bw-120; tip = tx+10 if i % 2 == 0 else tx+40
    cd.polygon([(tx, 214), (tx+50, 214), (tip, 245)], fill="white")
    cd.line((tx, 215, tip, 245), fill=INK, width=3); cd.line((tx+50, 215, tip, 245), fill=INK, width=3)
    cd.text((30, 24), num, font=B(50), fill=MINTD); cd.text((120, 26), name, font=B(42), fill=INK)
    cd.text((120, 86), line, font=M(29), fill=(60, 64, 72))
    badge(cd, 120, 138, b)
    place(im, c, 0, (540 + (-10 if i % 2 == 0 else 10), yc+125), 60, 14); yc += 256
d = ImageDraw.Draw(im)
progress(d, 6, H-215)
swipe(d, "Row 3: one list, zero lost orders →", H-180); S.append(im)

# 5 ROW 3 spreadsheet
im, d = base(5)
row_head(d, 5, "ROW 3 · KEEP ONE LIST", "Every order.", "One list.")
items = [("07", "Google Sheets", "One row per order: name, item, pickup, paid.", "Free with a Google account"),
         ("08", "Airtable", "Same list + a view sorted by pickup day.", "Free: 1,000 records per base")]
yc = 372
for num, name, line, b in items:
    c = Image.new("RGBA", (960, 200), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle((0, 0, 959, 199), 26, fill="white", outline=INK, width=3)
    cd.text((30, 24), num, font=B(50), fill=MINTD); cd.text((120, 28), name, font=B(42), fill=INK)
    cd.text((120, 86), line, font=M(28), fill=(60, 64, 72)); badge(cd, 120, 134, b)
    place(im, c, 0, (540, yc+100), 60, 14); yc += 214
# mini sheet proof
t = Image.new("RGBA", (900, 290), (0, 0, 0, 0)); td = ImageDraw.Draw(t)
td.rounded_rectangle((0, 0, 899, 289), 18, fill="white", outline=INK, width=3)
cx = [24, 200, 450, 700]; td.rectangle((3, 3, 896, 60), fill=GRN); td.line((0, 60, 900, 60), fill=INK, width=3)
for x, h_ in zip(cx, ["NAME", "ITEM", "PICKUP", "PAID?"]): td.text((x, 16), h_, font=B(26), fill=INK)
data = [("Maria", "Pecan pie", "Wed Dec 23", "✓"), ("Jen", "3 doz cookies", "Sun Dec 20", "✓"), ("Sam", "Gingerbread x3", "Fri Dec 18", "—")]
yy = 82
for r in data:
    for x, v in zip(cx, r): td.text((x, yy), v, font=M(28) if v not in "✓—" else B(30), fill=MINTD if v == "✓" else INK)
    yy += 68; td.line((10, yy-14, 890, yy-14), fill=(225, 220, 210), width=2)
place(im, t, -2, (540, 975), 90, 18)
d = ImageDraw.Draw(im)
d.text((W-60, 806), "SAMPLE LIST · after you ASK", font=B(22), fill=GREY, anchor="ra")
progress(d, 8, H-215)
swipe(d, "Row 4: end “when can I pick up?” →", H-180); S.append(im)

# 6 ROW 4 timeline
im, d = base(6)
row_head(d, 6, "ROW 4 · BOOK PICKUPS", "They pick the time.", "You stop texting.")
lx = 120; d.line((lx, 400, lx, 724), fill=MINTD, width=8)
items = [("09", "Google Calendar", "A booking page with your pickup hours.", ["Free booking page", "Email reminders = paid"]),
         ("10", "Calendly", "Customers pick a pickup slot.", ["Free: 1 event type", "Unlimited bookings"])]
yc = 400
for num, name, line, bs in items:
    d.ellipse((lx-34, yc, lx+34, yc+68), fill=MINT, outline=INK, width=4); d.text((lx, yc+34), num, font=B(28), fill=INK, anchor="mm")
    c = Image.new("RGBA", (800, 240), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle((0, 0, 799, 239), 26, fill="white", outline=INK, width=3)
    cd.text((28, 26), name, font=B(44), fill=INK); cd.text((28, 90), line, font=M(28), fill=(60, 64, 72))
    x = 28
    for j, b_ in enumerate(bs): x = badge(cd, x, 150, b_, INK if ("paid" not in b_) else (253, 226, 222), MINT if ("paid" not in b_) else RED, 23) + 14
    place(im, c, 0, (lx+60+400, yc+112), 70, 14); yc += 290
# pickup slot chips (visual)
d = ImageDraw.Draw(im)
y = 1010; d.text((60, y), "Sat Dec 19 pickups:", font=B(30), fill=INK); y += 52
x = 60
for s, taken in [("10:00", True), ("10:30", True), ("11:00", False), ("11:30", False)]:
    d.rounded_rectangle((x, y, x+220, y+62), 31, fill=(225, 220, 210) if taken else MINT, outline=INK, width=3)
    d.text((x+110, y+31), s + (" taken" if taken else " open"), font=B(24), fill=INK, anchor="mm"); x += 236
progress(d, 10, H-215)
swipe(d, "Last: the exact prompt from slide 1 →", H-180); S.append(im)

# 7 SAVE + END
im, d = base(7)
y = 150; d.text((60, y), "SAVE THIS SLIDE", font=B(30), fill=MINTD); y += 48
d.text((60, y), "The prompt that cleaned", font=B(56), fill=INK); y += 68
hl(d, 60, y, [("our 4 DMs.", True)], B(56)); y += 92
c = Image.new("RGBA", (960, 400), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
cd.rounded_rectangle((0, 0, 959, 399), 30, fill=INK)
cd.rounded_rectangle((30, 26, 230, 70), 14, fill=MINT); cd.text((130, 48), "COPY THIS", font=B(24), fill=INK, anchor="mm")
txt = ["Turn these order messages into a table:", "name, item, quantity, pickup date.", "Use ONLY what is written. If anything",
       "is missing or unclear, write ASK.", "Never guess. Messages: [paste]"]
yy = 94
for l in txt:
    x = 34
    for part in l.replace("[", "|[").replace("]", "]|").split("|"):
        if not part: continue
        f = B(33) if (part.startswith("[") or part in ("ASK.",)) else M(33)
        cd.text((x, yy), part, font=f, fill=MINT if part.startswith("[") else "white"); x += cd.textlength(part, font=f)
    yy += 58
place(im, c, -1.5, (540, y+200), 110, 20)
y += 430
d = ImageDraw.Draw(im)
d.line((68, y+22, 82, y+36), fill=MINTD, width=7); d.line((82, y+36, 104, y+6), fill=MINTD, width=7)
d.text((124, y), "Read every order before you confirm it.", font=M(32), fill=INK); y += 70
c = Image.new("RGBA", (960, 200), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
cd.rounded_rectangle((0, 0, 959, 199), 30, fill=MINT, outline=INK, width=3)
cd.text((36, 26), "NEXT SAT · DEC 19 · 9:15 AM CT", font=B(28), fill=INK)
cd.text((36, 74), "The List No. 4: free helpers", font=B(42), fill=INK)
cd.text((36, 128), "for the after-Christmas returns rush", font=B(36), fill=INK)
place(im, c, 1.5, (540, y+100), 90, 18); y += 230
d = ImageDraw.Draw(im)
d.text((60, y), "📤 Send this to the friend whose shop runs on DMs.", font=B(30), fill=INK) if False else None
d.text((60, y), "Send this to the friend whose shop", font=B(32), fill=INK); y += 44
hl(d, 60, y, [("runs on DMs.", True)], B(32))
S.append(im)

for i, s in enumerate(S, 1):
    s.convert("RGB").save(os.path.join(OUT, f"{i:02d}.jpg"), quality=90, subsampling=0)
print("ok", len(S))
