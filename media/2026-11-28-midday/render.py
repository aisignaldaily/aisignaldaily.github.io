#!/usr/bin/env python3
# Midday Reel Nov 28, 2026: AI shopping agents (FLOW v2 mechanics with Higgsfield stills). Frames piped to ffmpeg.
import math, subprocess, json, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
R = "repo/tools/"
IB = R + "fonts/Inter-Bold.otf"; IM = R + "fonts/Inter-Medium.otf"; AN = R + "fonts/Anton-Regular.ttf"
F = ImageFont.truetype
BG = (6, 9, 15); MINT = (61, 245, 200); WHITE = (245, 247, 250); MUTED = (150, 162, 175); INK = (12, 16, 24)
LOGO = Image.open(R + "logo.png").convert("RGBA")
LOGO.putdata([(r, g, b, 0) if max(r, g, b) < 40 else (r, g, b, a) for r, g, b, a in LOGO.getdata()])

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def back(x):
    x = max(0, min(1, x)); c = 1.4; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

# ---------- timeline ----------
CH = [  # start, end, image, kicker
    (0.0, 3.6, "i0.png", "01 / 03 · THE TEST"),
    (3.6, 6.8, "i1.png", "02 / 03 · WHAT WENT WRONG"),
    (6.8, 10.6, "i2.png", "03 / 03 · BEFORE CYBER MONDAY"),
    (10.6, 12.8, None, ""),
]
TOTAL = 12.8
SENT = [  # sentence per chapter: words, highlighted words, start time, word gap
    ("In a test, AI shoppers bought the wrong stuff.", {"wrong", "stuff."}, -0.6, 0.05),
    ("Many skipped the right question.", {"right", "question."}, 3.75, 0.12),
    ("3 checks before AI pays.", {"AI", "pays."}, 6.95, 0.12),
    ("Send this to the friend letting AI shop on Monday.", {"AI", "shop"}, 10.62, 0.05),
]

# ---------- backgrounds ----------
bgs = {}
for s, e, img, _ in CH:
    if img:
        im = Image.open(img).convert("RGB")
        sc = max(W / im.width, H / im.height) * 1.14
        im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
        bgs[img] = im
grad = Image.new("L", (1, H))
for y in range(H):
    v = 235 if y < 300 else (235 - (y - 300) * 0.32 if y < 900 else 40)
    if y > 1500: v = 40 + (y - 1500) * 0.35
    grad.putpixel((0, y), int(max(0, min(235, v))))
grad = grad.resize((W, H)); shade = Image.new("RGB", (W, H), BG)

def background(t):
    for s, e, img, _ in CH:
        if s <= t < e or (e == TOTAL and t >= s):
            if img is None:
                b = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(b)
                cx = 540 + 120 * math.sin(t * 1.3); cy = 760 + 80 * math.cos(t)
                g = Image.new("RGB", (W, H), BG); gd = ImageDraw.Draw(g)
                gd.ellipse((cx - 520, cy - 520, cx + 520, cy + 520), fill=(16, 64, 54))
                g = g.filter(ImageFilter.GaussianBlur(160))
                ph = bgs["i2.png"]; z = 1.10 + 0.04 * (t - s); cw, chh = ph.width / z, ph.height / z
                fr = ph.crop((int((ph.width - cw) / 2), int((ph.height - chh) * 0.6), int((ph.width + cw) / 2), int((ph.height - chh) * 0.6 + chh))).resize((W, H), Image.BILINEAR)
                return Image.blend(g, fr, 0.33)
            im = bgs[img]; p = (t - s) / (e - s)
            z = 1.04 + 0.12 * p  # push-in
            cw, chh = im.width / (1.14) / z * 1.0, im.height / 1.14 / z
            cw, chh = W * (im.width / W) / z / 1.0, H * (im.height / H) / z
            cw = im.width / z; chh = im.height / z
            x0 = (im.width - cw) / 2 + 14 * math.sin(t * 0.9); y0 = (im.height - chh) * 0.55
            fr = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + chh))).resize((W, H), Image.BILINEAR)
            return Image.composite(shade, fr, grad)
    return Image.new("RGB", (W, H), BG)

# ---------- persistent stage ----------
def stage(c, d, t):
    lg = LOGO.resize((54, 54)); c.paste(lg, (70, 262), lg)
    d.text((136, 270), "AI Signal Daily", font=F(IB, 32), fill=WHITE)
    chip = "CYBER MONDAY CHECK"; f = F(IB, 24); w = d.textlength(chip, font=f)
    d.rounded_rectangle((930 - w - 36, 264, 930, 314), 25, outline=MINT, width=3); d.text((930 - w - 18, 274), chip, font=f, fill=MINT)
    for s, e, img, k in CH:
        if s <= t < e and k:
            a = 1 if s == 0 else ease((t - s) / 0.25)
            d.text((70 - 40 * (1 - a), 345), k, font=F(IB, 30), fill=MINT)
            idx = CH.index((s, e, img, k))
            for j in range(3):
                x = 70 + j * 30
                d.ellipse((x, 395, x + 16, 411), fill=MINT if j <= idx else (60, 70, 82))
    # made with AI label
    if t < 10.6:
        f = F(IM, 24); d.rounded_rectangle((70, 1446, 70 + d.textlength("Made with AI", font=f) + 28, 1484), 19, fill=(0, 0, 0))
        d.text((84, 1452), "Made with AI", font=f, fill=MUTED)

def sentence(c, d, t, txt, hi, t0, gap, y0=440, size=72):
    f = F(IB, size); words = txt.split(); x, y = 70, y0; lh = int(size * 1.22)
    for i, w in enumerate(words):
        ww = d.textlength(w, font=f); sp = d.textlength(" ", font=f)
        if x + ww > 940: x = 70; y += lh
        ta = t0 + i * gap
        if t >= ta:
            a = ease((t - ta) / 0.18); dy = int(26 * (1 - a))
            if w in hi:
                ext = sp if (i + 1 < len(words) and words[i + 1] in hi) else 0
                hw = (ww + ext) * ease((t - ta - 0.05) / 0.25)
                d.rectangle((x - 8, y + 4 + dy, x - 8 + hw + 16, y + lh - 6 + dy), fill=MINT)
                d.text((x, y + dy), w, font=f, fill=INK if hw > ww * 0.6 else WHITE)
            else:
                d.text((x, y + dy), w, font=f, fill=WHITE)
        x += ww + sp

# ---------- cards ----------
def card(w, h, draw_fn, fill=(250, 250, 248)):
    pad = 40; im = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((pad + 8, pad + 16, pad + w + 8, pad + h + 16), 34, fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(14)); im.alpha_composite(sh)
    cd = Image.new("RGBA", (w, h), (0, 0, 0, 0)); dd = ImageDraw.Draw(cd)
    dd.rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=fill + (255,)); draw_fn(dd, w, h)
    im.alpha_composite(cd, (pad, pad)); return im

def c_43(d, w, h):
    fa = F(AN, 210); d.text((46, 14), "43%", font=fa, fill=INK); xr = 46 + d.textlength("43%", font=fa) + 34
    d.text((xr, 62), "of Visa's", font=F(IB, 46), fill=INK); d.text((xr, 117), "shopping", font=F(IB, 46), fill=INK)
    d.text((xr, 172), "tries failed", font=F(IB, 46), fill=(200, 40, 60))
    d.text((50, 288), "Visa lab test of 22 AIs · Nov 5", font=F(IM, 28), fill=(110, 118, 128))
def c_still(d, w, h):
    d.text((44, 30), "Over half of those failed tries", font=F(IB, 46), fill=WHITE)
    d.text((44, 90), "still bought something.", font=F(IB, 46), fill=MINT)
def c_q(d, w, h):
    d.text((44, 28), "NEVER ASKED", font=F(IB, 28), fill=(200, 40, 60))
    d.text((44, 78), "“Is this TV good", font=F(IB, 54), fill=INK); d.text((44, 146), "for gaming?”", font=F(IB, 54), fill=INK)
def c_res(d, w, h):
    d.text((44, 30), "Result: many wrong purchases", font=F(IB, 42), fill=WHITE)
    d.text((44, 90), "TV, laptop, hair tool · Fortune, Nov 27", font=F(IM, 28), fill=MUTED)
def chk(n, a, b):
    def fn(d, w, h):
        d.ellipse((34, 40, 104, 110), fill=MINT); d.text((69, 75), str(n), font=F(AN, 50), fill=INK, anchor="mm")
        d.text((130, 30), a, font=F(IB, 44), fill=INK)
        if b: d.text((130, 86), b, font=F(IM, 30), fill=(90, 98, 110))
    return fn
def c_send(d, w, h):
    d.text((44, 30), "Follow: tonight 7:45 PM,", font=F(IB, 40), fill=WHITE)
    d.text((44, 84), "Free tool, verified No. 1", font=F(IB, 40), fill=MINT)
def c_cheat(d, w, h):
    d.text((40, 24), "SCREENSHOT THIS", font=F(IB, 26), fill=MINT)
    for i, l in enumerate(["1  Make it ask first", "2  Say your must-haves", "3  Approve before it pays"]):
        d.text((40, 70 + i * 52), l, font=F(IB, 38), fill=WHITE)
def c_src(d, w, h):
    d.text((36, 22), "Source: Fortune (Nov 27) · Visa test (Nov 5)", font=F(IM, 28), fill=MUTED)

DARK = (18, 24, 34)
CARDS = [  # img, t_in, t_out, x, y, angle, from(dx)
    (card(840, 340, c_43), 0.12, 3.6, 70, 820, -2.5, 1),
    (card(800, 160, c_still, DARK), 1.6, 3.6, 150, 1210, 1.5, -1),
    (card(800, 250, c_q), 4.25, 6.8, 80, 820, 2.0, 1),
    (card(820, 160, c_res, DARK), 5.4, 6.8, 120, 1140, -1.5, -1),
    (card(860, 160, chk(1, "Make it ask first", "“Ask me 3 questions before you pick”")), 7.35, 10.6, 60, 760, -1.5, 1),
    (card(860, 160, chk(2, "Say your must-haves", "“55-inch TV that works with PS5”")), 8.05, 10.6, 90, 970, 1.2, -1),
    (card(860, 160, chk(3, "Approve before it pays", "“Never buy without my OK. Max $500”")), 8.75, 10.6, 60, 1180, -1.0, 1),
    (card(820, 160, c_send, DARK), 10.9, 13.0, 70, 880, -1.5, 1),
    (card(780, 90, c_src, DARK), 11.0, 13.0, 70, 1085, 1.0, -1),
    (card(780, 240, c_cheat, DARK), 10.75, 13.0, 90, 1215, -1.0, 1),
]
CARDS = [(im.rotate(ang, resample=Image.BICUBIC, expand=True), a, b, x, y, ang, fr) for im, a, b, x, y, ang, fr in CARDS]
STAMP = None

def frame(t):
    c = background(t).convert("RGBA"); d = ImageDraw.Draw(c)
    stage(c, d, t)
    for txt, hi, t0, gap in SENT:
        nxt = [s for s in SENT if s[2] > t0]
        tend = nxt[0][2] if nxt else 99
        if (t0 <= t or t0 < 0) and t < tend: sentence(c, d, t, txt, hi, t0, gap, y0=440 if t0 < 10 else 470, size=72 if t0 < 10 else 68)
    for i, (im, a, b, x, y, ang, fr) in enumerate(CARDS):
        if a <= t < b:
            p = back((t - a) / 0.35); dx = int(fr * 1100 * (1 - p))
            bob = int(7 * math.sin((t - a) * 2.6 + i)); c.alpha_composite(im, (max(-200, x - 40 + dx), y - 40 + bob))
    # mint wipe between chapters
    for tw in (3.6, 6.8, 10.6):
        if tw - 0.18 <= t < tw + 0.18:
            p = (t - tw + 0.18) / 0.36; x = int(-W + p * 2 * W)
            d.rectangle((x, 0, x + W, H), fill=MINT)
    return c.convert("RGB")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "check":
        for tt in [float(v) for v in sys.argv[2:]]: frame(tt).save(f"chk_{tt:05.2f}.jpg", quality=85)
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "video.mp4"], stdin=subprocess.PIPE)
    for k in range(int(TOTAL * FPS)): p.stdin.write(frame(k / FPS).tobytes())
    p.stdin.close(); p.wait(); print("done")
