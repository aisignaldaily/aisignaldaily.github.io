# Midday Dec 30, 2026: Haiku 5.5 vs Opus 5.5 fireworks Reel. python3 build.py -> silent.mp4 + gate.html
# Beat times come from voice.json (start of each voice line) written by mk_timing.py.
import json, subprocess, os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); T = f"{HERE}/../../tools"
W, H = 1080, 1920; BG = (6, 9, 15); ACC = (61, 245, 200); WHITE = (245, 247, 250); MUTED = (150, 162, 175); DARK = (14, 18, 28)
ANTON = f"{T}/fonts/Anton-Regular.ttf"; IB = f"{T}/fonts/Inter-Bold.otf"; IM = f"{T}/fonts/Inter-Medium.otf"
F = ImageFont.truetype
LOGO = Image.open(f"{T}/logo.png").convert("RGBA").resize((104, 104))
PT, PB, PH = 440, 975, 520          # top panel y, bottom panel y, panel height
V = json.load(open(f"{HERE}/voice.json")); S = V["voice"]; END = V["end"]
HOFF, OOFF = 1.0, 2.8               # source offset into each recording (both show their 2027 on frame 1)
os.makedirs(f"{HERE}/ov", exist_ok=True)

def hl_text(d, x, y, parts, size, font=ANTON):
    """parts = [(text, highlighted)], drawn left to right; mint block behind highlighted words."""
    f = F(font, size)
    for t, h in parts:
        w = d.textlength(t, font=f)
        if h:
            bb = d.textbbox((x, y), t, font=f); d.rectangle((bb[0] - 10, bb[1] - 8, bb[2] + 10, bb[3] + 8), fill=ACC)
            d.text((x, y), t, font=f, fill=BG)
        else:
            d.text((x, y), t, font=f, fill=WHITE)
        x += w
    return x

def pill(d, x, y, text, size=30, fg=BG, bg=ACC, font=IB):
    f = F(font, size); w = d.textlength(text, font=f)
    d.rounded_rectangle((x, y, x + w + 36, y + size + 24), radius=(size + 24) // 2, fill=bg)
    d.text((x + 18, y + 10), text, font=f, fill=fg); return x + w + 36

def stamp(d, cx, cy, text, size=46, rot=0):
    f = F(ANTON, size); w = d.textlength(text, font=f)
    im = Image.new("RGBA", (int(w + 60), size + 50), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
    g.rounded_rectangle((4, 4, im.width - 4, im.height - 4), radius=14, fill=(6, 9, 15, 225), outline=ACC, width=5)
    g.text((30, 14), text, font=f, fill=ACC)
    im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    return im, (int(cx - im.width / 2), int(cy - im.height / 2))

def callout(d, lx, ly, px, py, text):
    d.line((lx, ly, px, py), fill=ACC, width=4); d.ellipse((px - 9, py - 9, px + 9, py + 9), outline=ACC, width=4)
    f = F(IB, 32); w = d.textlength(text, font=f)
    d.rounded_rectangle((lx - w / 2 - 16, ly - 24, lx + w / 2 + 16, ly + 24), radius=12, fill=(6, 9, 15, 230), outline=ACC, width=3)
    d.text((lx - w / 2, ly - 19), text, font=f, fill=WHITE)

def base(n, total, dim=None):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pill(d, 60, 262, "AI VS AI · EXTRA", 28)
    d.text((822, 268), f"{n}/{total}", font=F(IB, 30), fill=MUTED)
    im.alpha_composite(LOGO, (930, 248))
    if dim == "top": d.rectangle((0, PT, W, PT + PH), fill=(0, 0, 0, 150))
    if dim == "bottom": d.rectangle((0, PB, W, PB + PH), fill=(0, 0, 0, 150))
    # panel labels (always)
    pill(d, 28, PT + 20, "FAST AI · Claude Haiku 5.5", 28, fg=WHITE, bg=(6, 9, 15))
    pill(d, 28, PB + PH - 76, "TOP AI · Claude Opus 5.5", 28, fg=WHITE, bg=(6, 9, 15))
    d.text((60, 1506), "Made with AI · Voice: AI-generated · our test, Dec 30, 2026", font=F(IM, 24), fill=MUTED)
    return im, d

beats = []   # (start, end, png, words list for the gate)
N = 5
b = [S[0], S[1], S[2], S[3], S[4], S[5]]
# B1 hook
im, d = base(1, N); hl_text(d, 60, 330, [("Same ", False), ("prompt.", True)], 76)
s1, p1 = stamp(d, 880, PT + 330, "1 MIN", 50, 4); im.alpha_composite(s1, p1)
s2, p2 = stamp(d, 200, PB + 330, "4.5 MIN", 50, -4); im.alpha_composite(s2, p2)
im.save(f"{HERE}/ov/b1.png"); beats.append((0, b[1], "b1", ["Same prompt.", "1 MIN", "4.5 MIN"]))
# B2 fireworks vs new year's eve
im, d = base(2, N); hl_text(d, 60, 340, [("Fireworks vs ", False), ("New Year's Eve", True)], 72)
im.save(f"{HERE}/ov/b2.png"); beats.append((b[1], b[2], "b2", ["Fireworks vs New Year's Eve"]))
# B3 the fast one
im, d = base(3, N, dim="bottom"); hl_text(d, 60, 340, [("The ", False), ("fast", True), (" one", False)], 72)
callout(d, 300, PT + 440, 540, PT + 500, "flat skyline")
im.save(f"{HERE}/ov/b3.png"); beats.append((b[2], b[3], "b3", ["The fast one", "flat skyline"]))
# B4 the top one
im, d = base(4, N, dim="top"); hl_text(d, 60, 340, [("The ", False), ("top", True), (" one", False)], 72)
callout(d, 800, PB + 340, 862, PB + 212, "clock at 12")
im.save(f"{HERE}/ov/b4.png"); beats.append((b[3], b[4], "b4", ["The top one", "clock at 12"]))
# B5 2x the code
im, d = base(5, N); hl_text(d, 60, 340, [("2x", True), (" the code", False)], 72)
s3, p3 = stamp(d, W / 2, (PT + PH + PB) / 2, "ONE TRY. NO FIXES.", 52, -2); im.alpha_composite(s3, p3)
im.save(f"{HERE}/ov/b5.png"); beats.append((b[4], b[5], "b5", ["2x the code", "ONE TRY. NO FIXES."]))
# END card
im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rectangle((0, PT, W, PB + PH), fill=(6, 9, 15, 105))
pill(d, 60, 262, "AI VS AI · EXTRA", 28); im.alpha_composite(LOGO, (930, 248))
hl_text(d, 80, 620, [("Cast to your TV", False)], 92); hl_text(d, 80, 730, [("at ", False), ("midnight", True)], 92)
d.text((60, 1506), "Made with AI · Voice: AI-generated · our test, Dec 30, 2026", font=F(IM, 24), fill=MUTED)
im.save(f"{HERE}/ov/end1.png"); im2 = im.copy(); d = ImageDraw.Draw(im2); im = im2
d.rounded_rectangle((70, 1040, 1010, 1300), radius=26, fill=(14, 18, 28, 240), outline=ACC, width=4)
d.text((110, 1070), "NEXT · TONIGHT, 7:45 PM CT", font=F(IB, 34), fill=ACC)
d.text((110, 1130), "AI vs AI No. 5", font=F(ANTON, 100), fill=WHITE)
d.text((60, 1506), "Made with AI · Voice: AI-generated · our test, Dec 30, 2026", font=F(IM, 24), fill=MUTED)
im.save(f"{HERE}/ov/end2.png"); beats.append((b[5], S[6] - 0.1, "end1", ["Cast to your TV", "at midnight"])); beats.append((S[6] - 0.1, END, "end2", ["AI vs AI No. 5"]))
# panel label words count once
gate = [w for x in beats for w in x[3]]
open(f"{HERE}/gate.html", "w").write("<html><body>" + "".join(f"<div>{g}</div>" for g in gate) +
    "<div class='credit'>Made with AI · Voice: AI-generated · our test, Dec 30, 2026</div><div class='credit'>AI VS AI · EXTRA</div><div class='credit'>FAST AI · Claude Haiku 5.5</div><div class='credit'>TOP AI · Claude Opus 5.5</div><div class='credit'>NEXT · TONIGHT, 7:45 PM CT</div></body></html>")

# ffmpeg composite
args = ["ffmpeg", "-v", "error", "-y",
        "-f", "lavfi", "-i", f"color=c=0x06090f:s={W}x{H}:r=30:d={END}",
        "-ss", str(HOFF), "-i", f"{HERE}/frames/haiku.mp4", "-ss", str(OOFF), "-i", f"{HERE}/frames/opus.mp4", "-ss", str(4.0 + S[2]), "-i", f"{HERE}/frames/haiku.mp4"]
for _, _, n, _ in beats: args += ["-loop", "1", "-framerate", "30", "-t", str(END), "-i", f"{HERE}/ov/{n}.png"]
fc = [f"[1:v]crop=1080:{PH}:0:20,setpts=PTS-STARTPTS[h]", f"[2:v]crop=1080:{PH}:0:20,setpts=PTS-STARTPTS[o]",
      f"[3:v]crop=1080:{PH}:0:20,setpts=PTS-STARTPTS+{S[2]}/TB[h2]",
      f"[0:v][h]overlay=0:{PT}:shortest=0[a0]", f"[a0][o]overlay=0:{PB}[a1]", f"[a1][h2]overlay=0:{PT}:enable='gte(t,{S[2]})'[a2]"]
last = "a2"
for i, (st, en, n, _) in enumerate(beats):
    k = i + 4; fi = 0.18
    fin = f"fade=t=in:st={st:.2f}:d={fi}:alpha=1," if st > 0 else ""
    fc.append(f"[{k}:v]format=rgba,{fin}fade=t=out:st={max(en - fi, st):.2f}:d={fi}:alpha=1[ov{i}]")
    fc.append(f"[{last}][ov{i}]overlay=0:0:enable='between(t,{st:.2f},{en:.2f})'[c{i}]"); last = f"c{i}"
args += ["-filter_complex", ";".join(fc), "-map", f"[{last}]", "-t", str(END), "-r", "30",
         "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", f"{HERE}/silent.mp4"]
subprocess.run(args, check=True); print("silent.mp4", END, [(round(a, 2), round(c, 2), n) for a, c, n, _ in beats])
