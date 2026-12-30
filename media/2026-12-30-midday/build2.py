# v2 after full review + look check (Dec 30): payoff-first hook, 2027 montage in the hook, punch-in on the top one,
# no "2x the code" beat, end card split. python3 build2.py -> silent.mp4 + gate.html. Timing from voice.json (5 lines).
import json, subprocess, os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); T = f"{HERE}/../../tools"
W, H = 1080, 1920; BG = (6, 9, 15); ACC = (61, 245, 200); WHITE = (245, 247, 250); MUTED = (150, 162, 175)
ANTON = f"{T}/fonts/Anton-Regular.ttf"; IB = f"{T}/fonts/Inter-Bold.otf"; IM = f"{T}/fonts/Inter-Medium.otf"
F = ImageFont.truetype
LOGO = Image.open(f"{T}/logo.png").convert("RGBA").resize((104, 104))
PT, PB, PH = 430, 1000, 560
V = json.load(open(f"{HERE}/voice.json")); S = V["voice"]; END = V["end"]
os.makedirs(f"{HERE}/ov2", exist_ok=True)
LABEL = "Made with AI · Voice: AI-generated · our test, Dec 30, 2026"

def hl_text(d, x, y, parts, size, font=ANTON):
    f = F(font, size)
    for t, h in parts:
        w = d.textlength(t, font=f)
        if h:
            bb = d.textbbox((x, y), t, font=f); d.rectangle((bb[0] - 10, bb[1] - 8, bb[2] + 10, bb[3] + 8), fill=ACC)
            d.text((x, y), t, font=f, fill=BG)
        else:
            d.text((x, y), t, font=f, fill=WHITE)
        x += w

def pill(d, x, y, text, size=30, fg=BG, bg=ACC, font=IB):
    f = F(font, size); w = d.textlength(text, font=f)
    d.rounded_rectangle((x, y, x + w + 36, y + size + 24), radius=(size + 24) // 2, fill=bg)
    d.text((x + 18, y + 10), text, font=f, fill=fg)

def stamp(text, size=50, rot=0):
    f = F(ANTON, size); g0 = ImageDraw.Draw(Image.new("RGBA", (1, 1))); w = g0.textlength(text, font=f)
    im = Image.new("RGBA", (int(w + 60), size + 50), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
    g.rounded_rectangle((4, 4, im.width - 4, im.height - 4), radius=14, fill=(6, 9, 15, 225), outline=ACC, width=5)
    g.text((30, 14), text, font=f, fill=ACC)
    return im.rotate(rot, expand=True, resample=Image.BICUBIC)

def put(im, st, cx, cy): im.alpha_composite(st, (int(cx - st.width / 2), int(cy - st.height / 2)))

def callout(d, lx, ly, px, py, text):
    d.line((lx, ly, px, py), fill=ACC, width=4); d.ellipse((px - 9, py - 9, px + 9, py + 9), outline=ACC, width=4)
    f = F(IB, 34); w = d.textlength(text, font=f)
    d.rounded_rectangle((lx - w / 2 - 16, ly - 26, lx + w / 2 + 16, ly + 26), radius=12, fill=(6, 9, 15, 235), outline=ACC, width=3)
    d.text((lx - w / 2, ly - 21), text, font=f, fill=WHITE)

def base(n, total, dim=None, labels=True):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((60, 214), LABEL, font=F(IM, 24), fill=MUTED)
    pill(d, 60, 256, "AI VS AI · EXTRA", 28)
    if n: d.text((822, 262), f"{n}/{total}", font=F(IB, 30), fill=MUTED)
    im.alpha_composite(LOGO, (930, 244))
    if dim == "top": d.rectangle((0, PT, W, PT + PH), fill=(0, 0, 0, 150))
    if dim == "bottom": d.rectangle((0, PB, W, PB + PH), fill=(0, 0, 0, 150))
    if labels:
        pill(d, 28, PT + 20, "FAST AI · Claude Haiku 5.5", 28, fg=WHITE, bg=(6, 9, 15))
        pill(d, 28, PB + PH - 150, "TOP AI · Claude Opus 5.5", 28, fg=WHITE, bg=(6, 9, 15))
    return im, d

N = 4; beats = []
# 1 hook (line 0)
im, d = base(1, N); hl_text(d, 60, 322, [("On your TV at ", False), ("midnight", True)], 80)
put(im, stamp("1 MIN", 54, 4), 870, PT + 330); put(im, stamp("4.5 MIN", 54, -4), 210, PB + 300)
im.save(f"{HERE}/ov2/b1.png"); beats.append((0, S[1], "b1", ["On your TV at midnight", "1 MIN", "4.5 MIN"]))
# 2 the fast one (line 1)
im, d = base(2, N, dim="bottom"); hl_text(d, 60, 322, [("The ", False), ("fast", True), (" one", False)], 80)
callout(d, 300, PT + 440, 560, PT + 515, "flat skyline")
im.save(f"{HERE}/ov2/b2.png"); beats.append((S[1], S[2], "b2", ["The fast one", "flat skyline"]))
# 3 the top one (line 2), bottom panel punched in 1.3x: x 250-1080, y 100-530 of the recording
im, d = base(3, N, dim="top"); hl_text(d, 60, 322, [("The ", False), ("top", True), (" one", False)], 80)
callout(d, 820, PB + 330, 798, PB + 190, "clock at 12")
callout(d, 640, PB + 470, 640, PB + 545, "river reflection")
im.save(f"{HERE}/ov2/b3.png"); beats.append((S[2], S[3], "b3", ["The top one", "clock at 12", "river reflection"]))
# 4 chrome -> TV (line 3)
im, d = base(4, N); hl_text(d, 60, 322, [("Open in Chrome. ", False), ("Cast it.", True)], 80)
im.save(f"{HERE}/ov2/b4.png"); beats.append((S[3], S[4] - 0.1, "b4", ["Open in Chrome. Cast it."]))
# 5 end: next episode (line 4)
im, d = base(0, N, labels=False)
d.rectangle((0, PT, W, PB + PH), fill=(6, 9, 15, 140))
d.rounded_rectangle((60, 720, 1020, 1210), radius=28, fill=(10, 14, 22, 240), outline=ACC, width=5)
d.text((104, 756), "NEXT · AI VS AI No. 5 · TONIGHT 7:45 PM CT", font=F(IB, 32), fill=ACC)
hl_text(d, 104, 830, [("11 good AIs", False)], 104); hl_text(d, 104, 950, [("vs ", False), ("1 rogue", True)], 104)
d.text((104, 1140), "Follow so you don't miss it", font=F(IB, 40), fill=WHITE)
im.save(f"{HERE}/ov2/b6.png")
im, d = base(0, N); hl_text(d, 60, 322, [("AI vs AI ", False), ("No. 5", True)], 80)
im.save(f"{HERE}/ov2/b5.png"); E2 = S[4] + 3.2
beats.append((S[4] - 0.1, E2, "b5", ["AI vs AI No. 5"])); beats.append((E2, END, "b6", ["11 good AIs", "vs 1 rogue"]))
gate = [w for x in beats for w in x[3]]
open(f"{HERE}/gate.html", "w").write("<html><body>" + "".join(f"<div>{g}</div>" for g in gate) + "".join(
    f"<div class='credit'>{c}</div>" for c in [LABEL, "AI VS AI · EXTRA", "FAST AI · Claude Haiku 5.5", "TOP AI · Claude Opus 5.5",
    "NEXT · AI VS AI No. 5 · TONIGHT 7:45 PM CT", "Follow so you don't miss it"]) + "</body></html>")

# panel tracks: (source start, duration[, zoom]) segments, back to back
h1 = S[1]; seg_h = [(1.3, 0.9), (7.0, 0.85), (13.5, 0.85), (19.5, 0.9), (31.0, 9.9)]
seg_o = [(2.75, 0.85), (7.25, 1.0), (12.0, 0.9), (17.25, 1.35), (24.0, 9.9)]
def trim_to(segs, total):
    out, t = [], 0
    for s0, du in segs:
        du = min(du, total - t); out.append((s0, du)); t += du
        if t >= total - 1e-6: break
    return out
hook_h = trim_to(seg_h, h1); hook_o = trim_to(seg_o, h1)
rest = END - h1
tail_h = [(23.5, rest)]                     # haiku 2027 lands ~1 s into "the fast one"
b3s, b3d = S[2], S[3] - S[2]
o_after = hook_o[-1][0] + hook_o[-1][1]         # opus keeps playing through "the fast one"
tail_o = [(o_after, b3s - h1), (30.0, b3d, "zoom"), (19.0, END - S[3])]
def track(inp, segs, name):
    parts, labs = [f"[{inp}:v]split={len(segs)}" + "".join(f"[{name}s{i}]" for i in range(len(segs)))], []
    for i, sg in enumerate(segs):
        s0, du = sg[0], sg[1]; z = len(sg) > 2
        vf = f"[{name}s{i}]trim=start={s0:.3f}:duration={du:.3f},setpts=PTS-STARTPTS"
        vf += ",crop=830:430:250:100,scale=1080:560" if z else ""; vf += ",setsar=1"
        parts.append(vf + f"[{name}{i}]"); labs.append(f"[{name}{i}]")
    parts.append("".join(labs) + f"concat=n={len(labs)}:v=1:a=0,fps=30[{name}]"); return parts
fc = track(1, hook_h + tail_h, "h") + track(2, hook_o + tail_o, "o")
fc += [f"[0:v][h]overlay=0:{PT}:shortest=0[a0]", f"[a0][o]overlay=0:{PB}[a1]"]
args = ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x06090f:s={W}x{H}:r=30:d={END}",
        "-i", f"{HERE}/frames/haiku.mp4", "-i", f"{HERE}/frames/opus.mp4"]
for _, _, n, _ in beats: args += ["-loop", "1", "-framerate", "30", "-t", str(END), "-i", f"{HERE}/ov2/{n}.png"]
last = "a1"
for i, (st, en, n, _) in enumerate(beats):
    k = i + 3; fi = 0.18
    fin = f"fade=t=in:st={st:.2f}:d={fi}:alpha=1," if st > 0 else ""
    fout = f",fade=t=out:st={en - fi:.2f}:d={fi}:alpha=1" if en < END else ""
    fc.append(f"[{k}:v]format=rgba,{fin.rstrip(',')}{fout}[ov{i}]".replace("rgba,[", "rgba[").replace("rgba,,", "rgba,"))
    yy = f"'-14*(t-{st:.2f})'" if n == "b6" else "0"
    fc.append(f"[{last}][ov{i}]overlay=0:{yy}:enable='between(t,{st:.2f},{en:.2f})'[c{i}]"); last = f"c{i}"
args += ["-filter_complex", ";".join(fc), "-map", f"[{last}]", "-t", str(END), "-r", "30",
         "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", f"{HERE}/silent.mp4"]
subprocess.run(args, check=True); print("silent.mp4", END, [(round(a, 2), round(c, 2), n) for a, c, n, _ in beats])
