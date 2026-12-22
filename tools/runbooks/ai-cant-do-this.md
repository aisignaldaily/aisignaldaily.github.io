# Runbook: "We tested it: AI can't do this (yet)" No. 1, Sat Dec 26, 2026, 12:30 PM

Approved by Raheel Dec 19, 2026 ("1 and 2 I like and we can add", then "Yes"). Plan = tools/STYLE.md Planned queue item 60. Read CLAUDE.md, tools/STYLE.md (PRE-FLIGHT, KNOWN MISTAKES, DEC 11 + DEC 14 banners, item 60) and tools/slots/midday.md first.

## Start
1. Claim `claims/2026-12-26-midday.txt` (stop if it exists; the regular midday run is the AI news slot and stops when it sees this claim). Gmail PAUSE check; Buffer isDisconnected check as in the shop runbook.
2. Voice: the briefing narrator (Qwen3-TTS, free; STYLE.md NEW NARRATOR VOICE banner), Kokoro fallback. Old note: Credits: check the Higgsfield balance. Grady voice (page voice, text2speech_v2 / seed_speech, 0.3 credits per line, ~2 credits total) only if balance is 20 or more; under 20 use Kokoro (free) and send the one zero-spend email.

## The test (real, ours)
- Pick 4-5 kid-easy tasks from: count the letters in a word, draw an analog clock at 10:10 (ask for SVG, render it), say what day of the week a date falls on, repeat "A" exactly 100 times, say the third word of a given sentence backwards, a trick riddle. Run each on 2 real models (e.g. Claude Sonnet 5.5 and Claude Haiku 5.5 as fresh helper agents; say the exact model names on screen), twice (re-run once to confirm). Save every raw prompt + output in `media/2026-12-26-cant/log.json`. Judge pass/fail with plain code or by eye against the known answer. Never invent a failure, never stage one. Never use anyone else's video or a real person's likeness.
- If the AI passes everything, that is the twist ("this used to break it"): lead with the one that is hardest or funniest. Say exactly how many passed.
- Scoreboard "AI passed 3 of 5" is the follow engine; the end card promises the next set of tasks (core series name: "We tested it"), a concrete task ("Next: can it tell time on a drawn clock?").

## Reel (12-30 s, 9:16, voiced, dark console, our own code-animated console showing the real outputs)
Hook: "Ask AI to draw a clock. Watch." (picture = the real drawn result appearing in frame 1, text, voice say the same). Triple hook, frame 1 moving. Word budget gate, one reading stream, word-highlight captions, sound.py foley, Earshot check, no music. Caption: line 1 = "Send this to the friend who thinks AI is a genius.", result lines, "Voice: AI-generated", "How we made it:", max 3 hashtags. isAiGenerated false unless a photoreal AI image is used (not planned).
Run the four checks, flex pass 6.6, main + backup per POSTING GUARANTEE (backup = a broad story from the backup bank). Buffer at 12:30 PM CT. Log scores in tools/REVIEW_LOG.md, update item 60 + CLAUDE.md Queued, build_slots, commit, pull --rebase, push (see shop runbook). Email Raheel only if something went wrong.
