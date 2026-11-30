#!/usr/bin/env python3
"""On-screen word budget gate for Reels (STYLE.md VISUAL FLOW v2 item 3c, Nov 29, 2026). 0 credits, stdlib only.
Usage: python3 tools/word_budget.py reel.html --secs 25 [--voiced] [--silent]
Counts the words a viewer must READ on screen (all visible text in the Reel HTML; <script>/<style> skipped;
elements with class "credit" or attribute data-nocount are skipped: use them only for the tiny source/label line).
Voiced Reels (default): budget = 1.5 words per second of Reel (max 45, Raheel Nov 29: up to 35 s is for reading time, not more words), max 5 words per text element.
Silent Reels: budget = 2.7 words per second (~40 words in 15 s), max 8 words per text element.
Voice captions burned in by captions.py are NOT in the HTML, so they are never counted.
Also warns if the page script holds long quoted strings (text injected by JS is not counted; move it into HTML).
Exit code 1 on any FAIL, so a run can use it as a gate (look check item l)."""
import sys, re, argparse
from html.parser import HTMLParser

ap = argparse.ArgumentParser(); ap.add_argument("html"); ap.add_argument("--secs", type=float, required=True)
ap.add_argument("--silent", action="store_true"); ap.add_argument("--voiced", action="store_true")
a = ap.parse_args()
rate, per_el = (2.7, 8) if a.silent else (1.5, 5)
VOID = {"br", "img", "hr", "input", "meta", "link", "source", "wbr"}

class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.stack = []; s.skip = 0; s.blocks = []; s.cur = []
    def handle_starttag(s, t, at):
        if t in VOID: return
        at = dict(at); cls = (at.get("class") or "").split()
        sk = t in ("script", "style") or "credit" in cls or "data-nocount" in at
        s.flush(); s.stack.append(sk); s.skip += sk
    def handle_endtag(s, t):
        if t in VOID or not s.stack: return
        s.flush(); s.skip -= s.stack.pop()
    def handle_data(s, d):
        if not s.skip and d.strip(): s.cur.append(d)
    def flush(s):
        txt = " ".join(" ".join(s.cur).split())
        if txt: s.blocks.append(txt)
        s.cur = []

src = open(a.html, encoding="utf-8").read()
p = P(); p.feed(src); p.flush()
words = lambda t: len([w for w in re.split(r"\s+", t) if re.search(r"[A-Za-z0-9]", w)])
total = sum(words(b) for b in p.blocks); budget = min(round(rate * a.secs), 45 if not a.silent else 60)
fails = []
if total > budget: fails.append(f"TOTAL {total} words > budget {budget} ({rate}/s x {a.secs:g} s)")
long_ = [b for b in p.blocks if words(b) > per_el]
for b in long_: fails.append(f"ELEMENT {words(b)} words > {per_el}: \"{b[:70]}\"")
js = " ".join(re.findall(r"<script[^>]*>(.*?)</script>", src, re.S))
jsl = [m for m in re.findall(r"[\"'`]([^\"'`\n]{30,})[\"'`]", js) if len(m.split()) >= 5]
mode = "silent" if a.silent else "voiced"
print(f"word_budget ({mode}): {total}/{budget} words on screen, {len(p.blocks)} text elements, "
      f"{len(long_)} over {per_el} words -> {'FAIL' if fails else 'PASS'}")
for f in fails: print("  " + f)
if jsl: print(f"  WARN: {len(jsl)} long strings inside <script> are not counted; move on-screen text into HTML")
sys.exit(1 if fails else 0)
