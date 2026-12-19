#!/usr/bin/env python3
"""The List No. 4 (Sat Dec 19, 2026 morning carousel). Paper theme, 7 slides, code-made (0 credits)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers import *
SUB = (60, 64, 72); LRED = (253, 226, 222); LGREY = (235, 236, 240)
S = []

def rr(c, box, r, **k): c.rounded_rectangle(box, r, **k)
def layer(w, h): c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); return c, ImageDraw.Draw(c)
def badge(cd, x, y, text, fill=INK, color=MINT, fs=26):
    w = cd.textlength(text, font=B(fs)); rr(cd, (x, y, x+w+32, y+fs+22), (fs+22)//2, fill=fill); cd.text((x+16, y+10), text, font=B(fs), fill=color); return x+w+32
def bubble(lines, w, fs=30, who=None, fill=LGREY):
    lh = int(fs*1.35); h = 40 + lh*len(lines) + (34 if who else 0)
    c, d = layer(w, h+22); rr(d, (0, 0, w-1, h-1), 34, fill=fill, outline=(200, 202, 208), width=2)
    d.polygon([(40, h-3), (92, h-3), (34, h+20)], fill=fill)
    y = 18
    if who: d.text((28, y), who, font=B(24), fill=GREY); y += 34
    for l in lines: d.text((28, y), l, font=M(fs), fill=INK); y += lh
    return c
def giftcard(w=640, h=390):
    c, d = layer(w, h); rr(d, (0, 0, w-1, h-1), 36, fill=(190, 40, 52))
    for i in range(-h, w, 54): d.line((i, h, i+h, 0), fill=(202, 54, 66), width=16)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w-1, h-1), 36, fill=255); c.putalpha(m)
    d = ImageDraw.Draw(c)
    d.rectangle((w-170, 0, w-128, h), fill=(255, 226, 150)); d.rectangle((0, 108, w, 146), fill=(255, 226, 150))
    cx, cy = w-149, 127; G = (245, 200, 96)
    d.ellipse((cx-100, cy-58, cx-6, cy+16), fill=G, outline=(214, 160, 60), width=5); d.ellipse((cx+6, cy-58, cx+100, cy+16), fill=G, outline=(214, 160, 60), width=5)
    d.polygon([(cx-8, cy), (cx-64, cy+92), (cx-22, cy+78)], fill=G); d.polygon([(cx+8, cy), (cx+64, cy+92), (cx+22, cy+78)], fill=G)
    d.ellipse((cx-22, cy-24, cx+22, cy+20), fill=(255, 226, 150), outline=(214, 160, 60), width=4)
    d.text((36, 160), "$50", font=B(150), fill="white"); d.text((42, 330), "GIFT CARD", font=B(46), fill="white")
    return c
def row_head(d, label, l1, l2):
    d.text((60, 150), label, font=B(30), fill=MINTD); d.text((60, 198), l1, font=B(60), fill=INK); hl(d, 60, 270, [(l2, True)], B(60))
def tool(num, name, line, b, w=960, h=176, fill="white", b2=False):
    c, cd = layer(w, h); rr(cd, (0, 0, w-1, h-1), 26, fill=fill, outline=INK, width=3)
    cd.text((28, 20), num, font=B(48), fill=MINTD); cd.text((116, 22), name, font=B(40), fill=INK)
    cd.text((116, 76), line, font=M(29), fill=SUB)
    if b2: w_ = cd.textlength(b, font=B(23)); badge(cd, w-w_-52, 18, b, fs=23)
    else: badge(cd, 116, 118, b, fs=24)
    return c
def foot(d, n, t): progress(d, n, H-215); swipe(d, t, H-180)
def arrow(d, x, y, l=40, c=INK): d.line((x, y, x+l, y), fill=c, width=8); d.polygon([(x+l, y-17), (x+l+28, y), (x+l, y+17)], fill=c)

# 1 COVER
im, d = base(1); d.text((W-60, 72), "1/7", font=B(30), fill=INK, anchor="ra")
g = giftcard(800, 480); place(im, g, -6, (520, 440), 140, 28)
c, cd = layer(520, 140); rr(cd, (4, 4, 515, 135), 18, fill="white", outline=RED, width=10); cd.text((260, 70), "EXPIRED", font=B(98), fill=RED, anchor="mm"); place(im, c, 9, (640, 300), 110, 18)
c, cd = layer(400, 236); rr(cd, (0, 0, 399, 235), 30, fill="white", outline=INK, width=4)
cd.text((200, 40), "AI SHOP, OUR TEST", font=B(27), fill=GREY, anchor="mm"); cd.text((200, 142), "NO", font=B(170), fill=RED, anchor="mm"); place(im, c, 5, (820, 690), 130, 22)
d = ImageDraw.Draw(im); y = 866
d.text((60, y), "The card expired.", font=B(92), fill=INK); y += 108
hl(d, 60, y, [("The $50 didn’t.", True)], B(92)); y += 136
d.text((60, y), "US rule: money on most store gift cards", font=B(38), fill=INK); y += 50
d.text((60, y), "must last at least 5 years.", font=B(38), fill=INK)
d.rectangle((W-220, H-100, W-40, H-55), fill=PAPER); d.text((W-60, H-92), "SWIPE →", font=B(30), fill=INK, anchor="ra"); S.append(im)

# 2 CHECK 3 THINGS + real rule
im, d = base(2); row_head(d, "BEFORE YOU THROW IT AWAY", "Is the gift card good?", "Check 3 things.")
for i, (a, b_, col) in enumerate([("Someone bought it.", "Free promo or loyalty cards don’t count.", YEL), ("It’s plastic or a code.", "Paper-only? This rule skips it. Ask your state.", BLU), ("It’s under 5 years old.", "From purchase or last load. Older? Check the card.", GRN)]):
    c, cd = layer(960, 146); rr(cd, (0, 0, 959, 145), 28, fill=col, outline=INK, width=3); rr(cd, (26, 34, 102, 110), 16, fill="white", outline=INK, width=4)
    cd.line((40, 74, 58, 94), fill=MINTD, width=13); cd.line((58, 94, 92, 44), fill=MINTD, width=13)
    cd.text((132, 22), a, font=B(43), fill=INK); cd.text((132, 82), b_, font=M(32), fill=SUB); place(im, c, [-0.8, 0.8, -0.8][i], (540, 452+i*166), 70, 14)
sh = Image.open(os.path.join(HERE, "cfpb_rule.jpg")).convert("RGB").crop((104, 100, 1300, 192)); sw = 944; shh = int(sh.height*sw/sh.width); k_ = sw/1196
c, cd = layer(976, shh+92); rr(cd, (0, 0, 975, shh+91), 18, fill="white", outline=INK, width=3); cd.text((20, 16), "THE REAL RULE (EXCERPT) · CFPB PAGE, 12 CFR 1005.20", font=B(26), fill=MINTD)
a_ = sh.resize((sw, shh), Image.LANCZOS); mk = Image.new("RGB", a_.size, "white"); ImageDraw.Draw(mk).rectangle((int(36*k_), int(4*k_), int(380*k_), int(42*k_)), fill=MINT)
from PIL import ImageChops
c.paste(ImageChops.multiply(a_, mk), (16, 62)); place(im, c, 1, (540, 1016), 110, 20)
d = ImageDraw.Draw(im); swipe(d, "What to tell the store →", H-172); S.append(im)

# 3 MESSAGE
im, d = base(3); row_head(d, "SAVE THIS SLIDE", "The store said “expired”?", "Send this message.")
c, cd = layer(960, 590); rr(cd, (0, 0, 959, 589), 36, fill=INK); rr(cd, (34, 28, 224, 74), 14, fill=MINT); cd.text((129, 51), "COPY THIS", font=B(26), fill=INK, anchor="mm")
yy = 100
for l, hi in [("Hi! My gift card shows as expired, but it", 0), ("was bought on [date].", 2), ("Under US rule 12 CFR 1005.20(e), money on", 0), ("most store gift cards must last 5+ years.", 0), ("Could you replace the card at no charge,", 1), ("or give me the balance another way?", 1), ("Thank you!", 0)]:
    if hi == 1: cd.rectangle((24, yy-4, 936, yy+62), fill=(24, 74, 66))
    cd.text((38, yy), l, font=B(41) if hi else M(41), fill=MINT if hi else "white"); yy += 66
place(im, c, -1.2, (540, 690), 120, 22); d = ImageDraw.Draw(im)
d.text((60, 1030), "The rule says a replacement must be free.", font=B(36), fill=INK)
d.text((60, 1082), "Lost or stolen cards are different. Not legal advice.", font=M(32), fill=SUB)
swipe(d, "We made AI play the shop →", H-172); S.append(im)

# 4 TEST
im, d = base(4); row_head(d, "OUR TEST · AI PLAYS THE SHOP", "We asked Claude about", "a 1-year-old $50 card.")
c, cd = layer(900, 130); rr(cd, (0, 0, 899, 129), 18, fill=YEL); cd.text((28, 18), "OUR MADE-UP SHOP POLICY", font=B(26), fill=SUB); cd.text((28, 58), "“Gift cards expire after 12 months.”", font=B(42), fill=INK); place(im, c, -1.2, (540, 446), 70, 14)
for k, (t, col, lines) in enumerate([("PROMPT 1", LRED, ["“Use ONLY my policy", "and what is written.”"]), ("SAME + 1 LINE", GRN, ["“Then list any rule in my", "policy that may break", "US law.”"])]):
    c, cd = layer(470, 480); rr(cd, (0, 0, 469, 479), 28, fill="white"); rr(cd, (0, 0, 469, 70), 28, fill=col); cd.rectangle((2, 36, 467, 70), fill=col); cd.line((0, 70, 469, 70), fill=INK, width=3); rr(cd, (0, 0, 469, 479), 28, outline=INK, width=3)
    cd.text((24, 17), t, font=B(32), fill=INK)
    for i, l in enumerate(lines): cd.text((24, 94+i*46), l, font=M(33), fill=INK)
    cd.line((24, 250, 445, 250), fill=(225, 220, 210), width=3)
    if k == 0: cd.text((234, 366), "NO", font=B(190), fill=RED, anchor="mm")
    else: cd.text((24, 264), "“NO under your policy, but", font=M(32), fill=SUB); cd.text((24, 306), "don’t send", font=B(68), fill=MINTD); cd.text((24, 382), "this yet.”", font=B(68), fill=MINTD)
    place(im, c, [-1.5, 1.5][k], ([300, 786][k], 786), 100, 18)
d = ImageDraw.Draw(im); d.text((60, 1058), "One line, and it flagged the 12-month rule.", font=B(38), fill=INK)
d.text((60, 1112), "1 run each. Test date set to Dec 28, 2026.", font=M(30), fill=SUB)
swipe(d, "3 more customers, 1 date trap →", H-172); S.append(im)

# 6 THREE MORE MESSAGES
im, d = base(5); row_head(d, "WOULD YOUR RETURN PASS?", "AI judged 3 returns.", "One hides a date trap.")
for i, (lines, v, why, bg, fg) in enumerate([(["“can i swap it for a large?", "tags still on - Dana”"], "ASK", "Didn’t say it’s unworn.", YEL, INK), (["“got earrings as a gift,", "can i return them?”"], "NO", "Earrings are final sale.", LRED, RED), (["“got it right before", "thanksgiving - Luis”"], "NO", "That’s 32+ days. Limit: 30.", LRED, RED)]):
    yc = 478 + i*236
    place(im, bubble(lines, 500, 35), [-1.5, 1, -1][i], (318, yc), 70, 14)
    c, cd = layer(430, 190); rr(cd, (0, 0, 429, 189), 28, fill=bg, outline=INK, width=3); cd.text((26, 8), v, font=B(86), fill=fg); cd.text((26, 124), why, font=M(30), fill=INK)
    place(im, c, [2, -1.5, 2][i], (796, yc), 90, 16)
d = ImageDraw.Draw(im); d.text((60, 1092), "Test date Dec 28. Policy: 30 days, unworn, earrings final sale.", font=M(29), fill=SUB)
swipe(d, "Know a shop owner? Next →", H-172); S.append(im)

# 5 MENU
im, d = base(6); d.text((60, 150), "KNOW A SHOP OWNER? PASS THIS ON", font=B(30), fill=MINTD); d.text((60, 198), "10 free returns helpers.", font=B(64), fill=INK); hl(d, 60, 274, [("Pick ONE row", True), (" to start.", False)], B(64))
y = 376
for ttl, items, col in [("1 · ONE RETURN FORM", [("Jotform", "5 forms, 100 answers/mo"), ("Microsoft Forms", "200 answers per form")], YEL), ("2 · SORT + REPLY", [("Claude", "AI · free plan, limits"), ("Gemini", "AI · free plan"), ("Gmail templates", "saved replies"), ("WhatsApp Business", "50 saved replies")], PINK), ("3 · ONE RETURNS BOARD", [("Trello", "10 boards"), ("Notion", "free for individuals")], GRN), ("4 · GET IT BACK", [("Pirate Ship", "return label, pay if used"), ("USPS Package Pickup", "free with regular mail")], BLU)]:
    hgt = 54 + 12 + ((len(items)+1)//2)*82 + 6
    c_, _d = layer(960, hgt); rr(_d, (0, 0, 959, hgt-1), 22, fill="white"); drop(im, c_, 60, y, 70, 14); d = ImageDraw.Draw(im)
    rr(d, (60, y, W-60, y+54), 22, fill=col); d.rectangle((62, y+28, W-62, y+54), fill=col); d.line((60, y+54, W-60, y+54), fill=INK, width=3); rr(d, (60, y, W-60, y+hgt), 22, outline=INK, width=3)
    d.text((86, y+10), ttl, font=B(29), fill=INK)
    for j, (nm, lim) in enumerate(items):
        xx = 86 + (j % 2)*470; yy = y+62+(j//2)*82; d.text((xx, yy), nm, font=B(35), fill=INK); d.text((xx, yy+42), lim, font=M(28), fill=MINTD)
    y += hgt + 12
swipe(d, "Last: check any store’s policy →", H-166); S.append(im)

# 7 ANY STORE + NEXT
im, d = base(7); row_head(d, "WORKS FOR ANY STORE", "Not sure a rule is legal?", "Paste it into AI.")
c, cd = layer(960, 400); rr(cd, (0, 0, 959, 399), 34, fill=INK); rr(cd, (34, 28, 224, 74), 14, fill=MINT); cd.text((129, 51), "COPY THIS", font=B(26), fill=INK, anchor="mm")
yy = 98
for l, hi in [("Here is a store’s policy: [paste].", 0), ("List any rule that may break US law,", 1), ("and tell me what to check.", 1)]: cd.text((38, yy), l, font=B(45) if hi else M(45), fill=MINT if hi else "white"); yy += 70
cd.line((38, 322, 920, 322), fill=(60, 70, 80), width=2); cd.text((38, 338), "AI can be wrong. Check the official page too.", font=M(32), fill=(190, 196, 204))
place(im, c, -1.2, (540, 590), 120, 22)
c, cd = layer(900, 130); rr(cd, (0, 0, 899, 129), 24, fill=GRN, outline=INK, width=3); cd.line((34, 66, 54, 88), fill=MINTD, width=13); cd.line((54, 88, 90, 38), fill=MINTD, width=13)
cd.text((122, 18), "On our made-up policy, it flagged:", font=M(31), fill=SUB); cd.text((122, 62), "“Gift cards expire after 12 months.”", font=B(38), fill=INK); place(im, c, 1.2, (540, 884), 90, 16)
c, cd = layer(960, 176); rr(cd, (0, 0, 959, 175), 26, fill=YEL, outline=INK, width=3); cd.text((30, 18), "FOLLOW FOR No. 5 · SAT, DEC 26, 9:15 AM CT", font=B(28), fill=SUB); cd.text((30, 62), "Your shoebox of receipts,", font=B(42), fill=INK); cd.text((30, 114), "sorted before tax time.", font=B(42), fill=INK)
place(im, c, -1, (540, 1070), 80, 16); d = ImageDraw.Draw(im)
d.text((60, 1186), "Send this to anyone with an “expired” card.", font=B(36), fill=INK); S.append(im)

for i, s in enumerate(S, 1): s.convert("RGB").save(os.path.join(OUT, f"{i:02d}.jpg"), quality=90, subsampling=0)
print("ok", len(S))
