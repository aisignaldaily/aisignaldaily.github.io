#!/usr/bin/env python3
"""The List No. 4 (Sat Dec 19, 2026 morning carousel). Paper theme, 9 slides, code-made (0 credits)."""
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
im, d = base(1)
rr(d, (W-60-330, 60, W-60, 112), 26, fill="white", outline=INK, width=2); d.text((W-60-165, 86), "10 FREE HELPERS", font=B(26), fill=INK, anchor="mm")
place(im, giftcard(700, 420), -7, (540, 520), 130, 26)
place(im, bubble(["“my gift card says expired??", "can i still use it”"], 560, 34, "CUSTOMER"), 2, (345, 226), 80, 14)
c, cd = layer(430, 236); rr(cd, (0, 0, 429, 235), 30, fill="white", outline=INK, width=4)
cd.text((28, 22), "CLAUDE’S ANSWER", font=B(27), fill=GREY); cd.text((215, 142), "NO", font=B(176), fill=RED, anchor="mm")
place(im, c, 5, (800, 742), 130, 22)
d = ImageDraw.Draw(im); y = 884
d.text((60, y), "AI said NO to a $50", font=B(84), fill=INK); y += 96
d.text((60, y), "gift card.", font=B(84), fill=INK); y += 100
hl(d, 60, y, [("US rule: 5 years.", True)], B(84)); y += 122
d.text((60, y), "Our made-up shop’s policy said 12 months. Our test.", font=M(28), fill=GREY)
d.rectangle((W-220, H-100, W-40, H-55), fill=PAPER); d.text((W-60, H-92), "SWIPE →", font=B(30), fill=INK, anchor="ra"); S.append(im)

# 2 TEST
im, d = base(2)
d.text((60, 150), "WHY AI SAID NO", font=B(30), fill=MINTD)
d.text((60, 198), "It obeyed our shop rule.", font=B(60), fill=INK); hl(d, 60, 270, [("The rule was the problem.", True)], B(60))
c, cd = layer(900, 112); rr(cd, (0, 0, 899, 111), 18, fill=YEL); cd.text((28, 16), "OUR MADE-UP POLICY SAID", font=B(24), fill=SUB); cd.text((28, 50), "“Gift cards expire after 12 months.”", font=B(38), fill=INK)
place(im, c, -1.5, (540, 426), 70, 14)
for k, (t, col, lines, big, bc) in enumerate([("PROMPT 1", LRED, ["“Use ONLY my policy", "and what is written.”"], "NO", RED), ("+ 1 LINE", GRN, ["“Then list any rule in my", "policy that may break", "US law.”"], "DON’T SEND", MINTD)]):
    c, cd = layer(468, 440); rr(cd, (0, 0, 467, 439), 28, fill="white", outline=INK, width=3); rr(cd, (0, 0, 467, 64), 28, fill=col); cd.rectangle((2, 34, 465, 64), fill=col); cd.line((0, 64, 467, 64), fill=INK, width=3); rr(cd, (0, 0, 467, 439), 28, outline=INK, width=3)
    cd.text((24, 14), t, font=B(30), fill=INK)
    for i, l in enumerate(lines): cd.text((24, 84+i*42), l, font=M(31), fill=INK)
    cd.line((24, 226, 443, 226), fill=(225, 220, 210), width=3); cd.text((24, 240), "Claude on the $50 card:", font=M(27), fill=SUB)
    cd.text((24, 276), big, font=B(88 if k == 0 else 62), fill=bc)
    if k: cd.text((24, 344), "THE NO YET", font=B(62), fill=bc)
    else: cd.text((24, 380), "Reason: our 12-month rule", font=M(28), fill=SUB)
    place(im, c, [-1.5, 1.5][k], ([300, 786][k], 724), 90, 18)
d = ImageDraw.Draw(im)
rr(d, (60, 968, W-60, 1128), 24, fill=INK)
d.text((90, 986), "THE US RULE", font=B(26), fill=MINT); d.text((90, 1022), "Money on most store gift cards must last", font=B(34), fill="white"); d.text((90, 1068), "5+ years. Not promo or paper-only cards.", font=B(34), fill="white")
hl(d, 60, 1146, [("Told your gift card expired? Check this first.", True)], B(33))
d.text((60, 1200), "Test date set to Dec 28, 2026. CFPB, 12 CFR 1005.20(e). Not legal advice.", font=M(25), fill=GREY)
d.rectangle((W-640, H-104, W-40, H-50), fill=PAPER); d.text((W-60, H-92), "2/9", font=B(28), fill=INK, anchor="ra"); d.text((W-130, H-94), "3 more messages it judged →", font=B(30), fill=INK, anchor="ra")
S.append(im)

# 3 THREE MORE MESSAGES
im, d = base(3); row_head(d, "SAME TEST, SAME POLICY", "3 more messages.", "One hides a date trap.")
for i, (lines, v, why, bg, fg) in enumerate([(["“can i swap it for a large?", "tags still on - Dana”"], "ASK", "She never said it’s unworn.", YEL, INK), (["“got earrings as a gift,", "can i return them?”"], "NO", "Earrings are final sale.", LRED, RED), (["“got it right before", "thanksgiving - Luis”"], "NO", "That’s 32+ days. Limit: 30.", LRED, RED)]):
    yc = 478 + i*236
    place(im, bubble(lines, 500, 35), [-1.5, 1, -1][i], (318, yc), 70, 14)
    c, cd = layer(430, 190); rr(cd, (0, 0, 429, 189), 28, fill=bg, outline=INK, width=3); cd.text((26, 8), v, font=B(86), fill=fg); cd.text((26, 124), why, font=M(30), fill=INK)
    place(im, c, [2, -1.5, 2][i], (796, yc), 90, 16)
d = ImageDraw.Draw(im); d.text((60, 1092), "Messages shortened. Policy: 30 days, unworn, tags on, receipt.", font=M(27), fill=GREY)
swipe(d, "10 free helpers, one page →", H-172); S.append(im)

# 4 MENU
im, d = base(4)
d.text((60, 150), "AFTER-CHRISTMAS RETURNS", font=B(30), fill=MINTD); d.text((60, 198), "10 free helpers.", font=B(64), fill=INK); hl(d, 60, 274, [("Pick ONE row", True), (" to start.", False)], B(64))
y = 386
rows = [("ROW 1 · ONE RETURN FORM", ["01 Jotform", "02 Microsoft Forms"], YEL), ("ROW 2 · SORT + REPLY", ["03 Claude", "04 Gemini", "05 Gmail templates", "06 WhatsApp Business"], PINK),
        ("ROW 3 · ONE RETURNS BOARD", ["07 Trello", "08 Notion"], GRN), ("ROW 4 · GET IT BACK", ["09 Pirate Ship", "10 USPS Pickup"], BLU)]
for ttl, items, col in rows:
    hgt = 58 + 20 + ((len(items)+1)//2)*52 + 12
    rr(d, (60, y, W-60, y+hgt), 22, fill="white", outline=INK, width=3); rr(d, (60, y, W-60, y+56), 22, fill=col); d.rectangle((62, y+28, W-62, y+56), fill=col); d.line((60, y+56, W-60, y+56), fill=INK, width=3); rr(d, (60, y, W-60, y+hgt), 22, outline=INK, width=3)
    d.text((86, y+11), ttl, font=B(29), fill=INK)
    for j, it in enumerate(items):
        xx = 86 + (j % 2)*460; yy = y+74+(j//2)*52; d.text((xx, yy), it[:2], font=B(33), fill=MINTD); d.text((xx+54, yy), it[3:], font=B(33), fill=INK)
    y += hgt + 16
d.text((60, y+6), "Honest count: 2 are AI chatbots. 8 are regular tools.", font=M(30), fill=SUB)
swipe(d, "Row 1: the question to ask first →", H-172); S.append(im)

# 4 ROW 1 form
im, d = base(5); row_head(d, "ROW 1 · ONE RETURN FORM", "No more “what’s your", "order number?”")
place(im, tool("01", "Jotform", "Build the form once, share one link.", "Free: 5 forms · 100 answers a month", h=138, b2=True), -0.7, (540, 448), 60, 14)
place(im, tool("02", "Microsoft Forms", "Same job with a Microsoft account.", "Free: 200 answers per form", h=138, b2=True), 0.7, (540, 608), 60, 14)
c, cd = layer(820, 350); rr(cd, (0, 0, 819, 349), 24, fill="white", outline=INK, width=3); rr(cd, (0, 0, 819, 20), 10, fill=MINTD)
cd.text((30, 34), "RETURN REQUEST", font=B(28), fill=INK); cd.text((790, 38), "sample form", font=M(24), fill=GREY, anchor="ra")
for i, (a, b_) in enumerate([("Order number", "1042"), ("Date bought", "Dec 14"), ("I want to", "Swap for a large")]):
    yy = 82 + i*62; cd.text((30, yy+8), a, font=M(28), fill=SUB); rr(cd, (270, yy, 790, yy+50), 10, fill=(246, 246, 248), outline=(200, 202, 208), width=2); cd.text((288, yy+8), b_, font=B(28), fill=INK)
rr(cd, (22, 272, 797, 332), 14, fill=MINT); rr(cd, (36, 284, 72, 320), 6, fill="white", outline=INK, width=3); cd.line((43, 302, 52, 312), fill=MINTD, width=6); cd.line((52, 312, 68, 289), fill=MINTD, width=6)
cd.text((90, 284), "Not worn, tags still on  ← ask this", font=B(29), fill=INK)
place(im, c, -1.5, (540, 910), 100, 20); d = ImageDraw.Draw(im); foot(d, 2, "Row 2: let AI sort the pile →"); S.append(im)

# 5 ROW 2 sort + reply
im, d = base(6); row_head(d, "ROW 2 · SORT + REPLY", "Never type the same", "reply twice.")
place(im, bubble(["“Has the sweater been worn,", "other than trying it on?”"], 720, 42, "CLAUDE’S QUESTION FOR DANA · OUR TEST", GRN), -1.5, (440, 480), 90, 18)
its = [("03", "Claude", "Sorts the pile,\ndrafts replies.", "Free · usage limits"), ("04", "Gemini", "Same job with a\nGoogle account.", "Free plan"), ("05", "Gmail templates", "Saved email replies\n(on a computer).", "Free"), ("06", "WhatsApp Business", "Type “/” to send\na saved reply.", "Free · 50 replies")]
for i, (n, nm, l, b_) in enumerate(its):
    c, cd = layer(468, 236); rr(cd, (0, 0, 467, 235), 26, fill=[PINK, YEL, BLU, "white"][i], outline=INK, width=3)
    cd.text((22, 20), n, font=B(36), fill=MINTD); cd.text((76, 21), nm, font=B(35), fill=INK); cd.multiline_text((22, 76), l, font=M(31), fill=SUB, spacing=8); badge(cd, 22, 172, b_, fs=25)
    place(im, c, 0, ([294, 786][i % 2], 730 + (i//2)*254), 60, 12)
d = ImageDraw.Draw(im); foot(d, 6, "Row 3: nobody gets forgotten →"); S.append(im)

# 6 ROW 3 board
im, d = base(7); row_head(d, "ROW 3 · ONE RETURNS BOARD", "Who’s waiting on you?", "See it in 2 seconds.")
c, cd = layer(980, 420); rr(cd, (0, 0, 979, 419), 26, fill=(28, 92, 84))
for i, (h_, col, cards) in enumerate([("ASK FIRST", YEL, [("Dana", "swap for a large"), ("Priya", "don’t send NO yet")]), ("SAY NO", PINK, [("Luis", "scarf, 32+ days"), ("Earrings", "final sale")]), ("DONE", GRN, [])]):
    x = 22 + i*316; rr(cd, (x, 22, x+304, 398), 18, fill=(238, 236, 230)); rr(cd, (x+12, 34, x+292, 82), 12, fill=col); cd.text((x+26, 44), h_, font=B(27), fill=INK)
    for j, (a, b_) in enumerate(cards):
        yy = 96+j*140; rr(cd, (x+12, yy, x+292, yy+126), 14, fill="white", outline=(200, 202, 208), width=2); cd.text((x+28, yy+18), a, font=B(32), fill=INK); cd.text((x+28, yy+66), b_, font=M(27), fill=SUB)
    if not cards: rr(cd, (x+12, 96, x+292, 222), 14, outline=(170, 172, 178), width=3); cd.text((x+152, 159), "drag it here", font=M(27), fill=GREY, anchor="mm")
place(im, c, -1.5, (540, 572), 110, 22)
d = ImageDraw.Draw(im); d.text((W-60, 794), "Sample board from our 4 test messages", font=M(26), fill=GREY, anchor="ra")
place(im, tool("07", "Trello", "One card per return. Drag it when it moves.", "Free: 10 boards · unlimited cards", h=130, b2=True), 0, (540, 900), 60, 12)
place(im, tool("08", "Notion", "A returns table next to your policy.", "Free for individuals", h=130, b2=True), 0, (540, 1044), 60, 12)
foot(d, 8, "Row 4: pay only if it comes back →"); S.append(im)

# 7 ROW 4 parcel
im, d = base(8); row_head(d, "ROW 4 · GET IT BACK", "Pay for the label", "only if they use it.")
c, cd = layer(700, 380); rr(cd, (0, 0, 699, 379), 20, fill=(214, 170, 118), outline=(150, 108, 62), width=4); cd.rectangle((310, 3, 390, 376), fill=(236, 206, 160)); cd.line((310, 3, 310, 376), fill=(196, 152, 100), width=3); cd.line((390, 3, 390, 376), fill=(196, 152, 100), width=3)
place(im, c, -4, (440, 590), 120, 24)
c, cd = layer(400, 300); rr(cd, (0, 0, 399, 299), 12, fill="white", outline=INK, width=3); cd.rectangle((0, 0, 399, 56), fill=INK); cd.text((20, 12), "RETURN LABEL", font=B(30), fill=MINT)
cd.text((20, 72), "FROM  Dana", font=B(28), fill=INK); cd.text((20, 110), "TO  your shop", font=B(28), fill=INK); cd.text((20, 150), "sample", font=M(24), fill=GREY)
x = 20
for i in range(44):
    ww = [3, 6, 4, 9, 3, 5][(i*7+i//3) % 6]
    if x+ww > 380: break
    cd.rectangle((x, 190, x+ww, 280), fill=INK); x += ww+[4, 3, 6][i % 3]
place(im, c, 5, (690, 560), 120, 20)
c, cd = layer(500, 92); rr(cd, (3, 3, 496, 88), 14, fill="white", outline=RED, width=6); cd.text((250, 46), "NOT SENT BACK = $0", font=B(42), fill=RED, anchor="mm"); place(im, c, 4, (330, 764), 90, 14)
place(im, tool("09", "Pirate Ship", "USPS return labels. Ask support to turn them on.", "Free software · you pay postage", h=130, b2=True), 0, (540, 908), 60, 12)
place(im, tool("10", "USPS Package Pickup", "Your carrier collects it. No post office line.", "Free with regular mail", h=130, b2=True), 0, (540, 1050), 60, 12)
d = ImageDraw.Draw(im); foot(d, 10, "Last: the exact prompt to copy →"); S.append(im)

# 8 SAVE + NEXT
im, d = base(9)
d.text((60, 150), "SAVE THIS SLIDE", font=B(30), fill=MINTD); d.text((60, 198), "The returns prompt,", font=B(60), fill=INK); hl(d, 60, 270, [("with the line that fixed it.", True)], B(60))
c, cd = layer(960, 560); rr(cd, (0, 0, 959, 559), 30, fill=INK); rr(cd, (30, 26, 220, 70), 14, fill=MINT); cd.text((125, 48), "COPY THIS", font=B(26), fill=INK, anchor="mm")
yy = 92
for l in ["Sort these return messages into a table: name,", "item, what they want, answer (YES, NO or ASK),", "why. Use ONLY my policy and what is written.", "If anything is missing or unclear, write ASK.", "Never guess."]:
    cd.text((34, yy), l, font=M(36), fill="white"); yy += 52
rr(cd, (22, yy+6, 937, yy+112), 14, fill=MINT); cd.text((36, yy+12), "Then list any rule in my policy that may", font=B(38), fill=INK); cd.text((36, yy+58), "break US law.", font=B(38), fill=INK); yy += 126
cd.text((34, yy), "Today: [date]  Policy: [paste]  Messages: [paste]", font=M(33), fill=MINT)
place(im, c, -1, (540, 660), 110, 20); d = ImageDraw.Draw(im)
d.text((60, 966), "AI can miss a rule. Check the law page before you act.", font=M(32), fill=INK)
c, cd = layer(960, 130); rr(cd, (0, 0, 959, 129), 26, fill=YEL, outline=INK, width=3); cd.text((30, 16), "NEXT · SAT DEC 26 · 9:15 AM CT", font=B(27), fill=SUB); cd.text((30, 58), "No. 5: a shoebox of receipts → one clean list", font=B(38), fill=INK)
place(im, c, 1, (540, 1092), 80, 16); d = ImageDraw.Draw(im)
d.text((60, 1186), "Send this to a friend who runs a shop.", font=B(36), fill=INK); S.append(im)

for i, s in enumerate(S, 1): s.convert("RGB").save(os.path.join(OUT, f"{i:02d}.jpg"), quality=90, subsampling=0)
print("ok", len(S))
