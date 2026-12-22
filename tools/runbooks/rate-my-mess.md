# Runbook: "We tested it: Rate my mess" No. 1, Sun Dec 27, 2026, 12:30 PM

Approved by Raheel Dec 19, 2026 ("1 and 2 I like and we can add", then "Yes"). Plan = tools/STYLE.md Planned queue item 61. Read CLAUDE.md, tools/STYLE.md (PRE-FLIGHT, KNOWN MISTAKES, DEC 11 + DEC 14 banners, item 61) and tools/slots/midday.md first.

## Inputs (Raheel's hand-only photos)
Raheel is asked to send 3 photos: (1) one fridge shelf, (2) a junk drawer, (3) a cable pile. Hand-only if a hand appears; NO faces, no reflections of people, no labels/brands in the hero area, no mail, addresses, screens or documents. They are saved by Claude in `media/2026-12-27-mess/` when he sends them in chat. A run also checks Gmail for photo attachments from Raheel. Check every photo yourself; blur or crop anything personal (labels, mail, faces, screens) before use.

## Start
1. Claim `claims/2026-12-27-midday.txt` (stop if it exists; the regular midday run stops when it sees this claim). Gmail PAUSE and Buffer isDisconnected checks as in the shop runbook.
2. If fewer than 2 usable photos exist: do NOT post this series today. Run the normal midday slot as a broad story (Viral claim, checked / Wild but true / AI news with REAL PROOF) through the full process, tell Raheel once by email "Rate my mess needs your photos; it moved to the next free Sunday 12:30" and update item 61. Never use stock or invented photos for "his" mess.

## The test
A fresh helper agent (Claude Sonnet 5.5 for the roast, say the model on screen) looks at each photo and returns: a score out of 10, a funny but kind roast of the OBJECTS only (never a person, never insults about someone's life), and ONE real 10-second fix (the actual action to do). Save raw outputs to `media/2026-12-27-mess/log.json`; do not edit them. Reel text shows the real words, shortened with "..." only.

## Reel (15-30 s, 9:16, voiced with the briefing narrator (Qwen3-TTS, free; STYLE.md banner), Kokoro fallback; dark console + real photo)
Frame 1 = the real photo already moving (slow push-in) with the score stamp landing ("3/10"), hook "AI rated my fridge 3/10." (picture + text + voice agree). Then the roast line, the fix, a second photo with a different score, end card with scoreboard + a concrete promise: "Next: send me YOUR mess" is NOT allowed unless a real keyword payoff exists; use "Next: we rate a messier one." (We tested it, core series). Caption line 1 = "Send this to the roommate who never cleans.", "Voice: AI-generated", "How we made it:" list, max 3 hashtags. isAiGenerated false (real photos, no AI imagery). No bakery props, no income claims. Word budget gate, captions, sound.py foley, Earshot, no music.
Four checks, flex pass 6.6, main + backup per POSTING GUARANTEE. Buffer 12:30 PM CT. Log scores in tools/REVIEW_LOG.md, update item 61 + CLAUDE.md Queued, build_slots, commit, pull --rebase, push. Email Raheel only if something went wrong.
