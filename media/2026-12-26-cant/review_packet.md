# Review packet: We tested it: AI can't do this (yet) No. 1, TRY 2 (Reel, 29.8 s, 1080x1920, voiced), posts Sat Dec 26, 2026, 12:30 PM CT
Try 1 (clock-first cut, try1/) scored virality 6.1, full review 6.2, look check FAIL. Try 2 = failure first, method line fixed, labels fixed, safe zones fixed, one highlight per line, no hidden card text.
Frames (540 px wide): chk/f_<seconds>.jpg (20 frames). Full-res: /tmp/fr/fNNNN.jpg (30 fps). Page source: reel.html + timing.js.
Voice (free Qwen3-TTS narrator; line starts in s):
0.08 "We asked AI to write the letter A exactly 100 times. It wrote 140."
4.94 "Its first try? 108. Same small Claude model."
8.61 "Yet it drew a perfect clock, found the four R's in refrigerator, and named the right weekday."
13.57 "The bigger Claude model? Exactly 100. Both times."
17.19 "Why? AI predicts the next letter. It doesn't keep count. Sometimes it lands on 100."
21.94 "So word limits, order quantities, totals: count them yourself."
25.54 "Next: can AI read a clock? Follow for number two."
Sound: own synthesized foley (ticks under the A-stream, stamps, chimes, pops) + quiet air bed, no music, -14.1 LUFS, no gaps > 0.4 s.
Evidence: log.json (every prompt + raw output); clocks/*.svg = the models' real answers; raw/*.txt = A answers saved straight to file by each fresh session, counted with python (Haiku 108 then 140; Sonnet 100, 100). Score 18/20. Note: the A-stream on screen is the same count of A's redrawn in our own window (not a product screenshot).
Caption: caption.txt. Instagram isAiGenerated: true (the clocks are AI drawings).
Series: We tested it: AI can't do this (yet) No. 1. Next promised: No. 2 "can AI read a clock?", Sat Jan 2, 12:30 PM CT.
Tag: REACH. Hook type: proof-first failure ("asked for X, got Y"). Skeleton: agent experiment + same input 2 outputs + worry + fix.
