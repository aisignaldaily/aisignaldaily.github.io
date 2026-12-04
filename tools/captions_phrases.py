#!/usr/bin/env python3
"""Phrase-chunked word-highlight captions for VOICED Reels (variant of tools/captions.py, Dec 4 2026).
Why: captions.py cuts every 3 words, which made lone numbers ("2."), dangling words ("BY 9:49 THE") and
over-wide lines (look check, Friday explainer Dec 4). Here YOU give the chunks (the narration script split
at phrase boundaries, one chunk per line); faster-whisper only supplies the timing. Text shown = your script.
Run in the Higgsfield sandbox:
  python3 captions_phrases.py voice.wav video.mp4 out.mp4 chunks.txt [--start 1.4] [--size 80] [--margin 460]
chunks.txt: one chunk per line, in spoken order, max ~22 characters each (fits ~820 px at size 80).
Words before --start seconds are not shown (frame-1 hook card already carries them)."""
import argparse, difflib, re, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument("voice"); ap.add_argument("video"); ap.add_argument("out"); ap.add_argument("chunks")
ap.add_argument("--start", type=float, default=0.0); ap.add_argument("--size", type=int, default=80)
ap.add_argument("--margin", type=int, default=460)
a = ap.parse_args()

NUM = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10"}
def norm(w):
    w = re.sub(r"[^a-z0-9]", "", w.lower())
    return NUM.get(w, w)

from faster_whisper import WhisperModel
segs, _ = WhisperModel("base.en", device="cpu", compute_type="int8").transcribe(a.voice, word_timestamps=True, language="en")
H = [{"n": norm(w.word), "s": float(w.start), "e": float(w.end)} for s in segs for w in s.words]
H = [h for h in H if h["n"]]

chunks = [l.split() for l in open(a.chunks, encoding="utf-8").read().splitlines() if l.strip()]
S = [{"w": w, "n": norm(w)} for c in chunks for w in c]
sm = difflib.SequenceMatcher(a=[x["n"] for x in S], b=[h["n"] for h in H], autojunk=False)
for blk in sm.get_matching_blocks():
    for k in range(blk.size):
        S[blk.a + k]["s"] = H[blk.b + k]["s"]; S[blk.a + k]["e"] = H[blk.b + k]["e"]
# interpolate unmatched words between matched neighbours
idx = [i for i, x in enumerate(S) if "s" in x]
if not idx: sys.exit("no words matched")
for i, x in enumerate(S):
    if "s" in x: continue
    p = max([j for j in idx if j < i], default=None); n = min([j for j in idx if j > i], default=None)
    if p is None: x["s"] = S[n]["s"] - 0.3 * (n - i); x["e"] = x["s"] + 0.25
    elif n is None: x["s"] = S[p]["e"] + 0.3 * (i - p - 1); x["e"] = x["s"] + 0.25
    else:
        f = (i - p) / (n - p); x["s"] = S[p]["e"] + (S[n]["s"] - S[p]["e"]) * f; x["e"] = x["s"] + 0.2
unm = len(S) - len(idx)

C, k = [], 0
for c in chunks:
    C.append(S[k:k + len(c)]); k += len(c)
C = [c for c in C if c[-1]["e"] >= a.start]

def t(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
MINT = "&H0090F5A8&"
hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: C,Montserrat,{a.size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,7,2,2,130,130,{a.margin},1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
ev = []
for ci, c in enumerate(C):
    for i, w in enumerate(c):
        st = max(w["s"], a.start) if i == 0 else w["s"]
        last = i + 1 == len(c)
        nxt = c[i + 1]["s"] if not last else (C[ci + 1][0]["s"] if ci + 1 < len(C) else w["e"] + 0.6)
        en = min(nxt, w["e"] + 0.6) if last else nxt
        if en <= st: continue
        txt = "\\h".join((f"{{\\c{MINT}}}{x['w'].upper()}{{\\c&HFFFFFF&}}" if j == i else x["w"].upper()) for j, x in enumerate(c))
        ev.append(f"Dialogue: 0,{t(st)},{t(en)},C,,0,0,0,,{txt}")
open("/tmp/cap_phr.ass", "w").write(hdr + "\n".join(ev))
print(f"{len(C)} chunks, {len(S)} words, {unm} unmatched (interpolated)")
r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", a.video, "-vf", "ass=/tmp/cap_phr.ass:fontsdir=/usr/share/fonts",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p", "-c:a", "copy", a.out])
sys.exit(r.returncode)
