# Runbook: "How we made it" daily extra Reel, 3:15 PM CT, Thu Dec 24, 2026 - Mon Jan 5, 2027

Approved by Raheel Dec 23, 2026, 3:35 PM ("Yes"). Plan = the banner "FOLLOW FIX + HOW WE MADE IT DAILY EXTRA" at the top of tools/STYLE.md. Read CLAUDE.md, that banner, tools/STYLE.md PRE-FLIGHT + KNOWN MISTAKES + the DEC 11 / DEC 14 banners, and tools/slots/midday.md first. Episode 1 (the AI man, Dec 23 9:15 PM) is the reference build: `media/2026-12-23-extra/` (reel.html, render.js, sound.json, mix.sh, caption.txt).

## STOP-THEN-REVEAL STRUCTURE (Raheel Dec 24, 11:50 PM: "Yes ... very addicting so they continue watching and then we let them know"). Applies from Ep 2 (Fri Dec 25) and overrides the older beat order above where they conflict.
1. 0-1 s: the STRANGEST moving frame of OUR OWN AI result (never an unrelated bait clip; the weird thing IS what we teach). No text explaining it; at most a 1-3-word question card.
2. Keep them watching (1-6 s): 2-3 more strange beats from the same clip, each escalating (closer, weirder, a new detail every ~1 s), with one open-loop card ("Wait for it" is banned; use a real question: "Why can't you look away?").
3. Reveal by ~6-8 s (payoff rule): "You stopped because [reason in 5 words]" (e.g. "Wrong thing, wrong place.", "Weather can't live in a mug."), then "We made it with AI." 
4. Teach: 3 quick beats (tool, key prompt line, one trick), then the stop-reason as a one-line marketing lesson people can use ("Put one thing where it doesn't belong.").
5. End card: comment PROMPT + FOLLOW + named next episode.
6. (Raheel Dec 25, 12:12 AM, from thebranding.ai's pottery-breakdown Reel: 133K likes, 71.1K sends, 2,549 comments; studied from 14 screenshots.) NAME THE TECHNIQUE on screen as a 2-4-word concept people can save and repeat ("Wrong-place rule", "Pattern break + open loop"); voiced captions may go ONE big word at a time in the centre over full-bleed footage (their device) instead of our 3-word captions, still inside the word budget; footage never stops moving behind the words. Their opener was someone else's 123M-view clip: we NEVER do that (originality rule); our strange footage is always our own AI result.
Honesty: the reveal must say it's AI before the end (and the caption "Made with AI" + isAiGenerated); never imply the strange thing is real. Existing clips first (0 credits); NEW strange openers only after the Higgsfield refresh, each pitched to Raheel with its cost first (DISCUSS FIRST). Virality check: stop and attention must be 7+ for this series; a FAIL on "strange in frame 1" = redo.

## Start
1. Claim `claims/YYYY-MM-DD-extra.txt` (stop if it exists). Gmail PAUSE check (stop on PAUSE until RESUME). Buffer `list_channels`: stop and email Raheel if the Instagram channel isDisconnected.
2. Quiet windows: nothing within 30 min of a feed post. 3:15 PM sits between 12:30 and 5:45; if a late 12:30 post landed after 2:45 PM, move this one to 3:45 PM.
3. Credits: 0 spend. This series uses footage we already made. Never generate new video or images for it unless Raheel says so in chat.

## Episode order (the next one not yet posted; check REVIEW_LOG.md for "How we made it No.")
2. "There's a storm inside my mug." (Normal -> AI No. 3, Dec 16; media/ folder of that post) beats: 1 Raheel's real mug clip, 2 the prompt (one action, camera still, name what must not change), 3 the glitch we kept. Hook text: "My mug. Then AI."
3. RETIRED Dec 26 (skipped Dec 25 + Dec 26, 4 cuts, best 6.6; never retry; go to 4). "Close the fridge!" (Normal -> AI No. 2, Dec 17; MAGI-2 lip-sync) beats: 1 the real fridge clip, 2 one sharp frame + prompt, 3 the model's own voice (never an overlaid voice).
4. "Draw your childhood home. Walk back in." (We tested it No. 3, Dec 17; builds/old-house/) beats: 1 the sketch, 2 the one prompt to Claude, 3 the teddy it added that we never drew.
5. RETIRED Dec 28 (skipped, 2 tries, virality 6.3/6.4, attention 6; re-cut of a posted Reel reads as a rerun; never retry; go to 6). "POV: bathroom break." (Normal -> AI No. 1, Dec 7) beats: 1 the real door clip, 2 the start/end frame trick, 3 cost.
6. RETIRED Dec 29 (skipped, 2 tries, virality 6.4/6.0, attention 6; a cute price slider is not strange, and the same story as the Dec 18 post; never retry; go to 7+). "One prompt built this website." (START IT WITH AI No. 1, Dec 18; builds/dog-groomer/) beats: 1 the prompt, 2 4 min 47 s, 0 edits, 3 how to put it online free.
7. USED Dec 30 (item 71 "Watch Claude edit it": AI edits a raw voice memo; skipped, 2 tries, virality 5.4/5.6; never retry; draft + lessons media/2026-12-30-extra/notes.md).
8+. New material only: a new hand-only clip/photo from Raheel or a new 0-credit build. If none, SKIP the day quietly (no email; this is an extra slot) and log "skipped: no new material".
Never reuse one of the 6 above.

## The Reel (15-25 s, 9:16, voiced)
LESSONS FROM EP 1 (Dec 23, two review rounds): v1 (recipe first) scored 6.5 and failed; v2 passed only after (1) the most surprising/sendable beat (the glitch, the tell, the 'it added X we never asked for') landed by ~8 s, before or right after one short recipe beat; (2) proof cards were MOVING crops of the real clip, never stills; (3) the narrator never spoke over a talking AI mouth (use mouth-closed frames); (4) the end card said FOLLOW + the named next episode; (5) on-screen words stayed under the budget (cut labels, the voice carries detail). Copy media/2026-12-23-extra/reel.html, not the v1 idea.
- 0-2 s: OUR result already moving (the real AI clip/build, not a text card), hook text max 5 words, the narrator says the same idea (triple hook). Small pill "How we made him/it ↓".
- 3 numbered beats (mint number disc + 2-4-word caption + one proof card each: the prompt's key phrases, the takes/split, the zoomed tell or result). Every claim on screen must be true for that post (re-check the post's caption + REVIEW_LOG entry).
- End card: "COMMENT PROMPT" / "Template + our settings" / "HOW WE MADE IT · DAILY" / "Follow: No. N+1 tomorrow." (last episode: "Follow for what we make next.").
- Voice: Qwen3 briefing narrator (tools/qwen_tts/, ~/qtts/venv/bin/python, `unset PYTHONPATH`, model ~/qtts/m/base, ref.wav = canonical reference), lines like Ep 1 (~5 lines). Kokoro fallback. Sound: sound.py foley + air bed, ducked under the voice, -14 LUFS, no music.
- Gates: word_budget.py (max 45, 5 per element), motion_score.py, reading time, safe zones (nothing under y 1500 except the AI label line), Earshot.
- Label line "MADE WITH AI · VOICE: AI-GENERATED" when any AI visual or voice is used; isAiGenerated true when any AI visual is used.

## Caption
Line 1: send line ("Send this to the friend who ___"). Line 2: "Follow + comment PROMPT for the copy-paste template and our settings." Then "How we made it No. N:" + the 3 beats in plain words + the ungated "How we made it:" list (tools, takes, credits). Next-episode line with day + 3:15 PM CT. "Made with AI. Voice: AI-generated." Max 2-3 hashtags. Never repeat a caption sentence from the last 7 days (check Buffer sent posts).

## Payoff (must exist before posting)
Add a card for the episode to toolkit/index.html, section PROMPTS FROM OUR AI VIDEOS (#vidprompts): How (tool, length, takes, credits), Template (fill-in-the-blank, honest that it is the template version), what made it work, one honest limit. The PROMPT keyword is live in ManyChat (AI automation). If PROMPT comments pass ~20 in a day, switch the end card + caption line 2 to "Follow + comment PROMPT" so DMs go to followers (ManyChat drops to free ~Jan 9).

## Checks + posting
Four checks as usual (topic, full review, look check, independent virality check; flex pass 6.6, max 2 tries then skip quietly). Buffer Reel at 3:15 PM CT (customScheduled), shouldShareToFeed true, isAiGenerated as above. Log scores in tools/REVIEW_LOG.md with "series: How we made it No. N", reach/depth tag REACH. Commit as "AI Signal Daily", pull --rebase, build_slots, push. Email Raheel only if something went wrong (post failed, disconnect, spam flag).

## Judge (Jan 6)
Follows/day Dec 24 - Jan 5 vs the 1.2/day baseline (Dec 11-23), PROMPT comments and sends per episode. Ask Raheel for the app's Followers chart (follows vs unfollows). Keep, change or drop; record in STYLE.md.
