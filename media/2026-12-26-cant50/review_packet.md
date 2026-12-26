# Review packet: We tested it: AI can't do this (yet) No. 1, BACKUP "exactly 50 words" (Reel, 29.1 s, 1080x1920, voiced), posts Sat Dec 26, 2026, 12:30 PM CT
Same series as the main (main "100 A's" failed virality twice: 6.1, 6.3). Built from a NEW real test run today.
Frames (540 px wide): chk/f_<seconds>.jpg (20 frames). Full-res /tmp/fr/fNNNN.jpg (30 fps). Source: reel.html + timing.js + data.js (the models' real texts).
Voice (free Qwen3-TTS narrator; line starts in s):
0.08 "We asked AI for a product description in exactly 50 words. It wrote 76."
4.62 "Six tries, two Claude models. Not one hit 50."
7.92 "The small one: 72, 76, 76. The bigger one: 52, 51, 51."
14.05 "Then we added one line: number every word. Fifty. Four out of four."
18.13 "AI doesn't keep count. So make it count out loud."
21.38 "Save that line for your next listing, bio or ad."
25.03 "Next: can AI read a clock? Follow for number two."
Sound: own synthesized foley (ticks under the live word count, stamps, pops, chime) + quiet air bed, no music, -13.5 LUFS, no gaps > 0.4 s.
Evidence: ../2026-12-26-cant/log50.json + ../2026-12-26-cant/raw50/*.txt (every try reported, none discarded; each answer saved by a fresh Claude session with ONE Write call, no code; words counted with python split()). Plain prompt: Haiku 5.5 72/76/76, Sonnet 5.6 52/51/51 (0 of 6). Numbered prompt: 50/50/50/50 (4 of 4). The document on screen in ch0 = Haiku's real 76-word answer (raw50/haiku_plain_B.txt); in ch3 = Haiku's real numbered answer (raw50/haiku_num_A.txt). The paragraph text is the proof object (viewer reads the counter, not the paragraph), so it is data-nocount.
Caption: caption.txt. Instagram isAiGenerated: true (end-card clock is an AI drawing; also says Made with AI).
Series: We tested it: AI can't do this (yet) No. 1. Next promised: No. 2 "can AI read a clock?", Sat Jan 2, 12:30 PM CT.
Tag: REACH. Hook type: proof-first failure ("asked for X, got Y"). Skeleton: agent experiment + same input N outputs + worry + tested fix.
