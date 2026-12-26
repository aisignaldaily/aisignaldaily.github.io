# Review packet: We tested it: AI can't do this (yet) No. 1 (Reel, 30.0 s, 1080x1920, voiced), posts Sat Dec 26, 2026, 12:30 PM CT
Frames (540 px wide): media/2026-12-26-cant/chk/f_<seconds>.jpg (0, 0.5, 1.3, 2.6, 4, 5.5, 7.5, 9.5, 11.5, 13, 15, 17, 19, 21.5, 23, 25, 27, 29.5). Page source (all on-screen text + timing): reel.html + timing.js.
Voice (free Qwen3-TTS narrator; line starts in s):
0.08 "Ask AI to draw a clock. Watch."
2.47 "10 past 10. Perfect. Two Claude models, two tries each."
6.65 "How many R's in refrigerator? Four. Right. A date's weekday. A word backwards. Right. And right."
12.09 "But then the easiest one. Write the letter A, exactly 100 times."
15.76 "The small model wrote 108. We asked again. 140."
19.65 "The bigger model got exactly 100. Both times."
22.63 "AI does not count. It predicts. So count what matters yourself."
26.05 "Next: can AI read a clock? Follow so you don't miss it."
Sound: own synthesized foley + quiet air bed, no music, -13.8 LUFS, no gaps > 0.4 s.
Evidence: media/2026-12-26-cant/log.json (every prompt + raw output); clocks/*.svg = the models' real answers; raw/*.txt = the A answers, counted with python (Haiku 108, 140; Sonnet 100, 100). Score 18/20.
Caption: media/2026-12-26-cant/caption.txt
Series: We tested it: AI can't do this (yet) No. 1. Next promised: No. 2 "can AI read a clock?", Sat Jan 2, 12:30 PM CT (after the reach reset week).
Tag: REACH. Hook type: challenge/demo ("Ask AI to X. Watch."). Skeleton: agent experiment + scoreboard + story loop (expect fail -> pass -> pass -> fail on the easiest).
