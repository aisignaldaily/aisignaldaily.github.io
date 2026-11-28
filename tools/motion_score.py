#!/usr/bin/env python3
"""Motion check for Reels (FLOW v2, Nov 28, 2026). 0 credits, needs ffmpeg + numpy.
Usage: python3 tools/motion_score.py video.mp4 [--still 1.2] [--thr 0.8]
Samples the video at 10 fps (small grayscale), measures how much each frame changes, then reports:
  - STILL stretches: runs longer than --still seconds where almost nothing moves (FAIL in the look check)
  - events: big changes (a new card, a cut, a word landing) and the average gap between them (target 0.4-0.8 s, max ~1.2 s)
  - hook: time of the first big event (target <= 1.5 s)
  - score /10: share of 0.1 s steps with visible motion, minus penalties for still stretches
Exit code 1 if any still stretch or a late hook, so a run can use it as a gate."""
import sys, subprocess, argparse
import numpy as np
ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--still", type=float, default=1.2)
ap.add_argument("--thr", type=float, default=0.3); ap.add_argument("--event", type=float, default=1.5)
a = ap.parse_args()
W, H, FPS = 108, 192, 10
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", a.video, "-vf", f"fps={FPS},scale={W}:{H},format=gray",
                      "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
f = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))           # change per 0.1 s step
moving = d > a.thr
stills, run = [], 0
for i, m in enumerate(list(moving) + [True]):
    if not m: run += 1
    else:
        if run / FPS > a.still: stills.append(((i - run) / FPS, i / FPS))
        run = 0
ev = [i / FPS for i in range(len(d)) if d[i] > a.event and (i == 0 or d[i - 1] <= a.event)]
gaps = np.diff(ev) if len(ev) > 1 else np.array([len(d) / FPS])
hook = ev[0] if ev else None
score = 10 * moving.mean() - 1.5 * len(stills)
print(f"duration {len(f)/FPS:.1f}s | motion {100*moving.mean():.0f}% of steps | events {len(ev)} | "
      f"avg gap {gaps.mean():.2f}s, max gap {gaps.max():.2f}s | first event {hook}s")
for s, e in stills: print(f"STILL {s:.1f}-{e:.1f}s ({e-s:.1f}s)  <- add a beat or idle motion here")
print(f"motion score {max(0, min(10, score)):.1f}/10  ->  {'PASS' if not stills and hook is not None and hook <= 1.5 else 'FAIL'}")
sys.exit(0 if not stills and hook is not None and hook <= 1.5 else 1)
