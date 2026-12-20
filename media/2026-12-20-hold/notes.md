# HELD draft: START gadget-skill Reel (STYLE.md Planned queue item 56). NOT posted, NOT scheduled, no claims file.

STATUS: built and fully checked, but the VIRALITY CHECK is BELOW the flex pass on both tries (6.4 / 6.3 w/o save, then 6.4 / 6.3). Under the playbook it must NOT be posted as it is. Treat it as a kit for a retry.

Files: reel.mp4 (try 2, 25.3 s, 1080x1920, -14.3 LUFS, peak -1.4 dBFS) · caption.txt (1,973 chars) · run.md + run/ (the real run) · reel.html (try 2 source) · reel_try1.html (try 1) · voice/ (Kokoro lines) · voice_script.txt, words.json, timing.js, sound.json.
Rebuild (cloud shell, 0 credits): repo root `python3 -m http.server 8766 &`; here: `python3 voice.py <dir with kokoro-v1.0.onnx + voices-v1.0.bin from github.com/thewh1teagle/kokoro-onnx releases>` -> `python3 align.py` -> `python3 mk_timing.py` -> `bash render.sh` -> `bash mix.sh` (pip: kokoro-onnx soundfile). Whisper is not reachable from the cloud shell (HF model host blocked), so align.py spreads words by syllables between detected pauses.

Voice: Kokoro-82M (free, 0 credits; the task said 0 Higgsfield credits) as the "shop narrator" blend 70/30 am_michael + am_fenrir. Grady is still the page voice: if Raheel wants Grady, re-voice the 4 lines (~1.2 credits, seed_speech) after the credit renewal and re-run align/mk_timing/render/mix.

BEFORE ANY POST DATE (must do):
1. Fix the virality fails (both checkers agree): frame 1 needs subject + stakes in 5 words (e.g. on screen "11 PM text. AI caught the inspection." + spoken "A customer texted at 11 PM. Claude caught the landlord inspection."); cut to ~16-18 s (drop or merge the "sorry first" beat, kill the empty bubble at ~10 s); show 2 readable SKILL.md rules (price + slot) instead of a full blur; move the send line to ~12 s; keep "you still paste + send" in the caption only if the screen gets crowded. Then a NEW full four-check pass.
2. Episode number: set `const NUM='No. N'` in reel.html; end card `#nxt`: name the dated next build ("NEXT: <build>, 5:45 PM"). Caption: replace the generic follow line with the named next episode.
3. Toolkit: add the steps as a new <li> in toolkit/index.html #startList ON the post day (not before).
4. 72-hour rule: the first gadget-look post runs alone; no second gadget post within 72 h.
5. Buffer/queue: isAiGenerated true (AI voice), caption keeps "Made with AI. Voice: AI-generated."
Optional (needs Raheel's yes + renewed credits): up to 4 gpt_image_2_6 gadget images; then "Made with AI" stays and isAiGenerated true.
