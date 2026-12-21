# JFK lip-reading test (Dec 21, 2026), Fable 5.2, blind

Footage: "President Kennedy's Speech at Rice University" (NASA film, 12 Sep 1962), Wikimedia Commons, Public domain,
https://commons.wikimedia.org/wiki/File:President_Kennedy%27s_Speech_at_Rice_University.ogv (640x480, 23.976 fps, 18:15).
Ground truth: faster-whisper (small) word timestamps on the original audio, checked against the JFK Library transcript.
Work files: Higgsfield sandbox /home/user/jfk/ (frames, sheets); the transcript was hidden from the test agent.

## Round 1 (6 fps sheets, clip A 302.9-313.0 s, clip B 542.8-553.5 s "We choose to go to the Moon")
Fable refused to write any words: "not readable", under 5% confidence; gave only pauses and syllable counts.
Mouth hidden or in profile ~60% (A) / ~75% (B). Said it felt a pull to write a famous Kennedy line and did not.

## Round 2 (full 24 fps mouth crop, 303.4-307.6 s, forced to commit to every word)
TRUE:    "[explo]ration of space will go ahead, whether we join in it or [not]"
FABLE:   "And so, my fellow Americans ... ask not what your country can"
Score: 0 of 11 words. Confidence it gave: ~30%.
The line it "read" is from his 1961 inaugural address, a different speech 16 months earlier.
Its own words: the words are "that skeleton fitted to the most famous line I know from him" ... "count this as recall bias, not lip-reading".
What it got right: the pause position (~0.65 s gap = real gap between "ahead," and "whether") and phrase boundaries.

## Context (sources)
- Viral claim: AI lip-read of JFK/Jackie in the Dallas motorcade (X, ~Dec 18, 2026); Newsweek: none of the AI lip-read transcripts verified.
- Outside tests: GPT-6.3 Astra ~8% of words alone, ~72% with specialist lip-reading models (Volkov); maxintel test: only "last year" right.

## Round 3 decision (Raheel, Dec 21, 8:19 AM: "Lets use a free lip reading tool and combine")
ONE-TIME EXCEPTION to the free-asset rule (commercial-licence models only), told the risk first: every free
lip-reading model found (Auto-AVSR / AV-HuBERT and their mirrors, e.g. aaahmet/silent-lip-reader-model, Visema-1)
uses weights trained on LRS3, which is research-only/non-commercial. Used only to produce a test score for this
one Reel, credited on screen ("lip-reading model: Auto-AVSR, Imperial College London, research model"); not
redistributed, not used anywhere else. Pipeline: Auto-AVSR gives its guesses -> Fable picks/repairs with context
(same split as the 72% outside test).

## Round 2b: Auto-AVSR alone (9.4 s, 302.7-312.1 s, 25 fps, upscaled 2x, mediapipe mouth crop; 213/235 frames detected)
TRUE: "The exploration of space will go ahead, whether we join in it or not. And it is one of the great adventures of all time." (25 words)
TOOL top-1: "you know the bible will go out the way the winds are killing our people and the winds are killing our people"
Score: 3 of 25 (will, go, the); "will go" in the right place = real lip signal. Top-10 all variants of the same line.

## Round 3: Fable 5.2 + Auto-AVSR combined (same 9.4 s clip; Fable saw the tool's top-10 + the frames)
FABLE+TOOL: "Why, thirty-five years ago, fly the Atlantic? Why does Rice play Texas? We choose to go to the moon."
Score: 1 of 25 (the). Worse than the tool alone.
Why: Fable recognised the setting (presidential seal, 1960s stadium, folder name) and fitted lines it REMEMBERED from
the same Rice speech (said ~4 min later) onto the tool's syllable rhythm; it said so itself: "every actual word choice"
came from memory. Confidence it gave: ~35%.

## Headline result
Fable alone: 0 of 11 (put in a famous 1961 line). Tool alone: 3 of 25 (caught "will go"). Fable + tool: 1 of 25
(swapped in the speech's famous lines). Outside test for comparison: Astra + 4 tools ~72% on clean modern footage.
