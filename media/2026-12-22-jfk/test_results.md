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
