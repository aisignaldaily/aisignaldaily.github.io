# AI Signal Daily: start here

Instagram **@aisignaldaily.news**: faceless page with AI news + "AI you can use" for normal people and small-business owners. Owner: **Raheel** (raheelsohail@gmail.com, America/Chicago; all dates and times in Central Time). Goal right now: grow followers fast through **sends, saves, follows**, and later bring leads to **Allyzent AI** and **Latis AI** (our team's companies).

This file is the short brief. The full playbook is `tools/STYLE.md` (read it fully before making any post; it wins on style details). Updated Nov 28, 2026.

## Working with Raheel
- Be direct and honest, no flattery; give your own opinion and push back when something won't work.
- He wants it hands-off and fully cloud: never depend on his computer. Things that need his login (ManyChat, Instagram app settings, scheduled-task toggles) go to him as short step-by-step instructions.
- When he sends example posts: learn the pattern (why it worked, sends vs likes), add our own spin. Never copy text, visuals or clips.
- When he asks for ANY change, be a critic first, not PR. Check it against this file, `tools/STYLE.md`, `tools/REVIEW_RUBRIC.md` (benchmarks + research) and our own numbers (`tools/REVIEW_LOG.md`, weekly report rules). Then say plainly:
  1. Whether it will help followers, sends, saves or revenue, and why. Use evidence, not enthusiasm.
  2. The risks (rules, trust, credits, effort) and what it would break or contradict.
  3. A better or cheaper alternative if there is one.
  4. What you'll change and where it's recorded.
  Agree only when it's actually good; say "I don't think this works, because..." when it isn't. Then do what he decides, inside the rules.
- Every lasting decision goes into the files (this file for the summary, `tools/STYLE.md` for details) in the same session. Chat memory does not carry over; the files do.

## Rules that never break
- Every post cites its source; no rumors, leaks or "reportedly". Dates in Central Time.
- Never create AI likenesses of real people or AI women/female figures. AI men only fictional and fully, professionally dressed. Nothing nude, sexual or suggestive. No movie/TV content, gambling, alcohol, piracy.
- No income or "make money" claims. Market prices only with a source.
- Label "Made with AI" (and "Voice: AI-generated") when used; Instagram isAiGenerated true when any AI visual is used.
- No music (copyright). Never state a fixed number of posts per day.
- Write "Allyzent AI" and "Latis AI" exactly. Company mentions carry "Full disclosure: Allyzent AI / Latis AI is our team." Company posts are paused until ~400-500 followers (`tools/COMPANY_POSTS.txt`), except listed one-offs.
- Every post gets a preview email to Raheel 5 minutes before it goes out; a reply stops it; PAUSE stops everything until RESUME.

## How posting works
- Scheduled cloud tasks post through **Buffer** (org 6b06f0d4dc0cc7b427fd05ce, Instagram channel 6b06f1348541f09ecb9dc442).
  - Daily slots (CT): 9:15 morning carousel · 12:30 midday Reel · 5:45 practical carousel · 7:45 evening Reel · 8:30 Stories. The 3:45 afternoon carousel is OFF from Nov 27 (Raheel, Nov 26: quality over volume).
  - Also: hourly breaking-news watch (max 1/day) · watchdog · Monday 7:23 weekly report.
- Runs start ~88 min before the slot (7:47, 11:03, 4:17, 6:17 CT; Nov 27) so all four checks fit; never skip a check for time. Every Reel follows the STORY LOOP (care, curious, surprise, curious again; from @danishmoosaa, Nov 28), checked in the topic plan, the full review (STAY) and the virality check (attention).
- Before making a post, a run claims its slot with `claims/YYYY-MM-DD-<slot>.txt`. If the file exists, someone else owns that slot.
- **Pre-flight review:** four independent checks (the fourth, the virality check, is described under Running experiments). (1) Topic check before building: new (HARD rule: any product/feature/tool/news post needs a sourced launch or change date within 14 days; older only for What is X, Builder lessons, fact-checks of a currently viral claim, Free swaps/Price Drop with prices verified today, The List), useful to a normal person, and scored for hook/send/save/follow potential, else next fallback. (2) An independent agent scores the finished draft with `tools/REVIEW_RUBRIC.md`; bar = medium-high with hook/send/save 7+ and, for Reels, stay 7+; it also runs the 6-jobs viewer psychology check, names the hook type and judges followability (Raheel, Nov 27). Below that after 2 rounds: ship only if medium and topic was "go", otherwise fallback or skip. (3) Final look check on the exact files going to Buffer: typos, overlaps, cut-off text, safe zones, labels, one theme, our signature look (mint highlighter, mascot, series slot), cover rules, varied layouts and Reel motion all PASS, and appeal 7+, else fix and re-check once. Topic check also needs our own angle and rejects skip-list trends; full review also checks the ending, caption order and originality. Scores go in `tools/REVIEW_LOG.md`.
- Media: Higgsfield (images, voice, sound) plus code-made slides and videos.
  - Credits: ~928 at last check; keep spend small.
  - The Higgsfield sandbox has internet access. The local shell can't reach github.io or cloudfront.
- Commit as "AI Signal Daily" <aisignaldaily.news@gmail.com>. Push with `git -c push.negotiate=true push origin HEAD:main`.

## Where things live
| Path | What |
|---|---|
| `tools/STYLE.md` | full playbook: series, hooks, captions, real-people rules, voice rules, research notes, weekly rules. The ONLY file to edit. |
| `tools/slots/<slot>.md` + `tools/build_slots.py` | GENERATED short slices of STYLE.md per run (morning, midday, practical, evening, stories, breaking, friday) so runs read ~50-90% less. After ANY edit to STYLE.md run `python3 tools/build_slots.py` and commit the slices with it. Never edit slices by hand. |
| `tools/REVIEW_RUBRIC.md` / `tools/REVIEW_LOG.md` | reviewer criteria + benchmark posts / scores per post |
| `tools/carousel.py`, `tools/reel.py`, `tools/story.py` | slide, Reel and Story builders. carousel.py has two themes (dark default, "theme":"paper") + slide types titlecard and versus; example: `tools/examples/paper_theme_sample.json` |
| `tools/sound.py` | synthesized foley + ambient bed for Reels (no music); example `tools/examples/camera_world_sound.json` |
| `tools/explainer/sales_marketing.html` | code-animated explainer template (67 s, 13 scenes); copy it for industry videos |
| `tools/explainer/camera_world_demo.html` + `render_frames.py` | camera-world explainer example (15 s, GSAP bundled via npm) and the frame renderer; rules in STYLE.md "EXPLAINER DESIGN RULES" |
| `tools/radar.py` | trend radar (run in the Higgsfield sandbox) |
| `tools/HIGGSFIELD.md` | how to make media with Higgsfield + credit rules |
| `tools/MANYCHAT.txt`, `tools/COMPANY_POSTS.txt` | ManyChat keyword status, company-post switch + one-offs |
| `tools/WATCHLIST.md` | accounts to study for viral patterns (and follow from our page), grouped by what we learn from each |
| `tools/AFFILIATES.md` | affiliate programs: status, terms, approved links (rules in STYLE.md "AFFILIATE RULES") |
| `index.html` | links page (`const signals`, newest first, max 30) |
| `toolkit/` | free AI toolkit (email signup via beehiiv) |
| `blueprints/sales-marketing/` | free blueprint page (video embedded, Allyzent AI / Latis AI booking) |
| `demo/` | book a demo of Allyzent AI or Latis AI |

## Weekly signature calendar (from Nov 30)
Mon 12:30 We asked AI + fact-check · Tue 5:45 Build it / prompt chain · Wed 12:30 Built with AI demo · Thu 5:45 Build it · Fri 12:30 60-s explainer (own scheduled run) · Sat 9:15 The List · Sun 5:45 What is X carousel · Sun 7:45 Builder lessons · Mon/Wed/Fri/Sun 9:15 Free swaps. Details: STYLE.md "WEEKLY SIGNATURE CALENDAR".

## Highlights + Chrome-on routine (Nov 28)
Highlights DONE Nov 28 via Raheel's Chrome: Builders · Build it · Free swaps · News · Start here (website shows newest first; no reorder/delete on web), each holding one evergreen series Story card (`media/highlights/stories/`). "Save story to archive" was OFF and is now ON (Raheel approved), so every Story is kept. Website can't upload custom covers (crops a Story). Stories cards name their series in the kicker. Details: STYLE.md "HIGHLIGHTS".
**Chrome-on routine** (Raheel Nov 28: "don't keep asking, do it on your own", ideally daily or every other day when his computer is on): any open Chrome to-do, scan every `tools/WATCHLIST.md` account (log in its CHROME-ON SCAN LOG), up to 3 proposals in STYLE.md "WATCHLIST IDEAS", follow new watchlist accounts. View/follow only; no likes, comments, DMs or setting changes without his yes. Details: STYLE.md "CHROME-ON ROUTINE". 27 watchlist accounts followed Nov 28.
DONE Nov 29: deep scans of @growithalex, @viashaan, @justyn.ai, @kaye.creatives (all followed; numbers in WATCHLIST.md log, proposals in STYLE.md WATCHLIST IDEAS Nov 29). Routine scan of the other 26 accounts also done Nov 29, 3:30 PM: new usable idea = "Does it look AI-made?" tells + fix (worry + fix, from @canwebuildthis).
Open Chrome to-do (5): watch @shanepduggan's "Steal my $10,000/month Instagram content agent" Reel (handle not found on Nov 28; Raheel said skip until he sends the link); compare his agent steps with our pipeline, adopt only missing steps, never the income hook.

## Comment keywords (ManyChat, live)
- **AI**: today's tools + the toolkit (default CTA). The toolkit is FOLLOW-GATED: never link aisignaldaily.github.io/toolkit/ directly in captions, slides, Stories, the bio or the links page; say "Follow + comment AI". Blueprint pages are not gated. Details: STYLE.md "FOLLOW-GATE".
- **BLUEPRINT**: the blueprint page + "Book a demo".
- **DEMO**: Allyzent AI booking flow.

## What works (from research + Raheel's examples)
- Sends per reach is a top ranking signal. Every post needs an obvious "send this to ___" person.
- Winners have five things:
  - a concrete result for a specific person;
  - proof on slide 1;
  - a big number or a chain;
  - one idea per slide;
  - surprise, or a worry plus its fix.
- Losers: income bait, comment-only bait (comment-gated Reels WITH a delivered DM payoff can win), niche audiences, reposts.
- Follow trigger (hard rule): every post names its series/number and promises the next post concretely. Details: STYLE.md "FOLLOW TRIGGER".
- Carousels get ~9x the saves of single images; Reels get the most interactions. The Reel payoff must start before ~8 s.
- Our edge: our own demos and checked facts (fact-checks, verified prices) where others repost.
- Viewer psychology + hook honesty (Nov 26 study of the top AI accounts): every post does 6 jobs (stop, stay, save, send, like, follow); carousel slide 2 is a second cover; no bait phrases and no engagement ask in the hook; one keyword per post with a real payoff; originality guard (third-party clips are a supporting beat, never the post). Tests: mascot, vote series, hook-type logging, carousel mix (Try-this card, who-can-use-it line, consistent cover pattern on ~half of practical carousels; from the @claudetipsandtricks study, Nov 26; Nov 27 added named-concept titles + Try-this card on Reels; parked: loop ending, recurring hero object, own screen recordings). Details: STYLE.md "VIEWER PSYCHOLOGY".
- Visual style v2 (Nov 27): two themes chosen by series, never mixed in a post. DARK for news, breaking, Price Drop, The List, company posts; PAPER (warm off-white, two-tone sentence-case headline, numbered kicker, mint highlighter, Before/After card pair, lots of white space) for how-to/utility (Tue/Thu Build it, Free swaps, Fix it). No brand logos, people or music. Evidence: polish is table stakes, utility drives sends; test = paper vs the previous 2 weeks of dark how-tos, 10+ posts, judged Dec 21; log "theme" and "layout". Reveal stays parked; the panorama is now the CONNECTED CAROUSEL (Nov 28, Raheel): one mint signal line across all slides + a "next" card on each seam, `tools/connected.py`, for step/list carousels (max ~half of practical carousels), log "layout: connected". Details: STYLE.md "VISUAL STYLE v2" + "CONNECTED CAROUSEL".
- Sound design v2 (Nov 27): still no music. Reels may use our own synthesized foley (soft whooshes, ticks, chimes, a thud on the payoff) over a very quiet natural bed (night air, rain, room air), made with `tools/sound.py` (0 credits, no licences). Voiced Reels: narrator first, sound ducked ~12 dB. Carousels stay silent. A draft, not proven; log "sound"; judged Dec 14. Details: STYLE.md "SOUND DESIGN v2".
- Word-highlight captions (Nov 27, Raheel approved after a before/after sample): VOICED Reels only, replacing headline cards (never stacked on them); 3 words at a time, spoken word in mint; `tools/captions.py` (Higgsfield sandbox, 0 credits); log "captions: yes/no"; judged Dec 14. Details: STYLE.md "WORD-HIGHLIGHT CAPTIONS".
- **Watchdog + spam flags (Nov 29):** a spam-flag error is not a missed post: no rescue, no retry, email Raheel once; second flag in a day = remaining slots held. (Banner at the top of STYLE.md, because the watchdog task prompt could not be edited from chat.) The weekly report no longer runs Higgsfield's predictor (`tools/VIRALITY_TEST.md` banner); it checks our own virality scores against real numbers.
- **Spam-flag protocol (Nov 28, after The List No. 1 was flagged):** quiet window 30 min around every feed slot (no follows, Story bursts, settings changes, retries); Stories only in the 8:30 PM run; JPEG media pre-flight; stay under 12 API publishes per 24 h; no links, no reused caption text. If flagged: never retry the same post; after 2-3 quiet hours make ONE new post with a rewritten caption; if flagged again, stop for the day and tell Raheel. Details: STYLE.md "SPAM-FLAG PROTOCOL".
- **Proven format skeletons (Nov 28):** copy the STRUCTURE of proven winners (named list, agent experiment, ELI5, worry + fix, price change, tracker, personal system, story loop, hook openers, same input N outputs with the `variant` card), never their text/visuals/clips (copyright + Instagram's originality penalty). Every plan names its skeleton; the virality check compares against it. Details: STYLE.md "PROVEN FORMAT SKELETONS".
- **Motion moves + menu slide (Nov 29, from @notionlabs):** Reel chapters can use 4 named code-made moves (ranking countdown, explainer panel, cutout grid, headline wall); list carousels may use slide 2 as a numbered menu; how-to item slides may carry a fixed "01 | 02 | 03" step strip. Never fake product UI or invented metrics. Details: STYLE.md under VISUAL FLOW v2.
- **News clip Reels (Nov 29, Raheel wants more latest-news + clips):** for launches from the last 72 h, the company's OFFICIAL demo clip can be up to ~half a Reel, always inside our layer (hook, header, credit) plus 2+ of our own beats (what it means for you, a verified number/limit, our test, our verdict). No clips from news outlets, TV or other creators, no real-people shots while run prompts forbid them. Mon/Wed/Fri 7:45 PM + breaking. Details: STYLE.md "Originality guard".
- **Late backup window (Nov 29):** a run that misses its slot time keeps going and posts the backup when it passes all checks, if it is 90+ min from the previous and next feed posts, outside quiet windows, and no spam flag in 24 h; otherwise the draft goes to the Planned queue. Details: STYLE.md PRE-FLIGHT 2f.
- **Reading time (Nov 29, Raheel: "too fast to read"):** fast rhythm is for MOTION, never for text. Every text beat stays on screen at least 0.35 s per word + 1.0 s (silent Reels 0.4 s/word + 1.0 s), min 1.8 s, hook/payoff 2.5 s; cut words or lengthen the Reel rather than speed up. Checked beat by beat in the look check. Details: STYLE.md VISUAL FLOW v2 item 3b.
- **OOMPH BAR (Nov 29, Raheel):** the look check fails any post that does not use at least 3 named look devices (connected flow, big hero/product image, layered tilted cards with shadows, story-image cover, hit stamp/badge, menu slide/step strip, before/after split, Reel motion moves) or has slides that are mostly text on a plain background. Reference: media/samples/oomph/. Details: STYLE.md look check.
- **Recap pages are tip sheets (Nov 29, @evolving.ai "last 7 days" carousel):** never a source; every item needs its primary source + date within 14 days (checked: Riemann "solved" false, SpaceX "approved" unproven). "This week in AI, checked" (verdict stamps) parked until Dec 14. Details: STYLE.md "WATCHLIST IDEAS".
- **Deep-scan lessons (Nov 29, applied inside existing series):** (1) OBJECT-METAPHOR CHECKLIST slide for The List / What is X / Build it (one part title + 6-7 numbered rules, each an everyday object + 3-5 words; from @growithalex's 7x outlier); (2) ONE COMMAND -> ONE RESULT real screen-recording Reels for Built with AI + code-animated slots (from @viashaan 1.1M, sends >= likes; never fake UI); (3) motion move 5 RUNNING CHECKLIST side list (from @justyn.ai). Portal Reels win on the transformation by ~3 s, not the keyword (@kaye.creatives). Details: STYLE.md WATCHLIST IDEAS Nov 29.
- **Growth roadmap (Nov 29, from @kaye.creatives' "600K in 1 month" lessons):** her 12.8M-view Reel gave only 0.2% follows (2 per 1,000 views) with an 8 s watch, like ours; follows come from a RECOGNISABLE recurring format + episodes. New north-star metric in the Monday report: follows per 1,000 views. Phase 0 now (no new tests, P1 door pilot); Phase 1 at Dec 14 = ONE signature series with a recurring anchor (A "Normal -> AI" real hand/phone clip + AI version + prompt, or B robot-mascot episodes); Phase 2 optional face test (voice + hands first). EPISODE BANK for "Normal -> AI" (8 ideas: Doors, Napkin -> Real, Real or AI?, AI can't do this (yet), Decorate my door Dec 15-22, Tiny worlds, Desk -> Dream, Your business our AI ad) with a consistency kit (hand POV open, AI turn by 2-3 s, hidden robot "Find Bit", same split + prompt + cost ending, 2 fixed days) and one 15-min batch-filming list. Researched RANKED TOP 10 (Nov 29): 1 Napkin -> Real, 2 Fridge Diaries (talking leftovers + real fridge-to-recipe tool), 3 Real or AI?, 4 Doors, 5 Holiday week; AI visuals get no automatic lift on Instagram (Virlo: 0.96x vs 0.99x), so the idea carries it. Details: STYLE.md "GROWTH ROADMAP".
- Known mistakes (Nov 28): STYLE.md "KNOWN MISTAKES" lists every real mistake a run made with its fix; every run checks against it, and reviewers add new repeatable ones.
- **Visual flow v2 (Nov 28, the "oomph" fix; frame-by-frame study of @adilet.fndr's 231-247K Reels + our before/after sample):** our Reels held frames 3-6 s with ~70% empty space. Now: payoff on screen by 1.5 s, an event every 0.4-0.8 s, nothing still over 1.2 s (idle motion on every card), persistent header + numbered kicker + progress dots, the caption sentence builds top-left with the mint highlighter, big tilted object cards fill the middle, mint wipes between 3-4 chapters. Template `tools/explainer/flow_v2_sample.html`; gate `tools/motion_score.py` (look check item k). Mechanics only: no presenter, italic serif, mono "//" kicker or logos. Log "flow: v2/v1"; judged Dec 14. Details: STYLE.md "VISUAL FLOW v2".
- Visual flow v1 (Nov 27, web research, checked by the final look check, no new reviewer): Instagram shows fewer Reels that are blurry/low-res, bordered, watermarked or mostly covered by text, so every beat gives at least half the frame to a real visual; a new visual every 2-3 s tied to a new fact (4-6 shots in 10-12 s, never more than ~8); open close, widen once, close on the payoff; frame 1 already moving; moderate busyness, high contrast; real proof beats for news (AI images lower news trust); key text inside the centre band (clear of top ~250, bottom ~420, right ~130 px); carousels keep text in the same place every slide, 1/N cue, an open loop at the end of each middle slide. Details: STYLE.md "VISUAL FLOW v1".
- "What is X" beginner carousels (Nov 27, from the @vibecodingiseasy study): one beginner question per post, sourced, Sun 5:45 practical carousel (paper); saves are the goal; not a test before Dec 14. Details: STYLE.md "WHAT IS X" BEGINNER CAROUSELS".
- "What happens if..." research Reels (Nov 27, from @koen_salo's AI-towns Reel, 47.8K sends): a story type in the Mon/Wed/Fri 7:45 PM news Reel, max once a week (best Friday): a real experiment (paper or lab report, last 6 months), our own code-animated grid of identical mini-worlds, names not logos, one limit line, keyword DM with the full study. Details: STYLE.md "WHAT HAPPENS IF...".
- New formats (Nov 26): **Price Drop** (real before/after prices, try it ourselves, never "free"/"open-source" unless true) and **Viral AI claim, fact-checked** (check the claim, never attack the creator). On news-light days use the fallback list in STYLE.md "NEWS-LIGHT DAYS" instead of a weak story. From Nov 27 the list starts with a strong 2-5-day-old unposted story (dated) and then a real-person Builder lesson, before the evergreen fallbacks.

- Research v3 (Nov 27, live study of 7 accounts): one outlier carries every account, so judge formats by medians and make each Part 1 stand alone; the cartoon-presenter + italic-accent look is a sold template, so keep ours (mint highlighter, robot mascot); keyword posts put the keyword promise in caption line 2 AND the end, with the full value and one honest limit in the caption; binary vote ("Comment A or B, the majority decides Part 2"); skip GTA/trading/money trends; NO new tests until the Dec 14 report. Details: STYLE.md "RESEARCH v3".

- Our own Reel numbers (Nov 27, 4 followers): avg watch 6-8 s on every Reel, 0-1 follows. Defaults: payoff on screen by second 3, a concrete number first, real person's name second (person vs no-person is open until Dec 14), 10-12 s news/tool Reels, end card names series + next part. Details: STYLE.md "OUR OWN REEL NUMBERS".

## Running experiments (the Monday report decides)
- **Voice:** explainers and how-tos are always voiced ("Grady"). News Reels are voiced Mon/Wed/Fri only, as the test.
- **Hashtags:** max 3; zero on Tue/Thu/Sat. Log "hashtags: N".
- **Virality check (Raheel Nov 28, replaces Higgsfield's predictor, which was slow and blind to a better opening):** a FOURTH independent check after the look check, for EVERY post: a fresh agent that sees only the final frames/slides + caption, calibrated on our benchmark winners, scores stop, hook, attention (story loop), payoff, send, save, look, follow 1-10. Must be MEDIUM-HIGH (avg 7+ with stop/hook/attention/send 7+), HIGH (avg 8+, none under 7) or a FLEX PASS (Nov 29: avg 6.8+, nothing under 6, at most one of stop/hook/attention/send at 6; logged as "flex pass"). Below = redo with a NEW agent, max 2 tries; then the backup topic goes through the same full process; if that fails too or time runs out, skip the slot and email Raheel. Never post below medium-high. The topic check also scores the PLANNED hook/attention/look (7+ each) before building. Details: STYLE.md PRE-FLIGHT 2f + 2b.
- **Watchlist scan (weekly):** the Monday report scans `tools/WATCHLIST.md` accounts via public web sources and adds up to 3 PROPOSALS (never live rules) to STYLE.md "Watchlist ideas"; live Chrome scans whenever Raheel's computer is on (CHROME-ON ROUTINE).
- **Clip test (from Nov 27):** the evening Reel uses one Higgsfield video clip only Mon/Wed/Fri, model `magi_2` (12.5 credits, from Nov 28; Seedance 35 credits only as fallback, after a same-prompt test); other days use free motion (official clips, screen recordings, code animation). Log "clip: yes/no". Details: STYLE.md "Clip test".

- **cookin.code test (from Sat Nov 28, 2 weeks):** a MIX with AI news, not a replacement. Code-animated "free tool, verified" Reels take the Tue/Thu/Sat 7:45 slot (6 total: per week Sat + Tue "free tool, verified" and Thu "We tested it"; news stays on Mon/Wed/Fri; style vs topic is confounded, judged Dec 14), comment keyword + DM payoff. Pivot rule: if they clearly beat our news Reels (views >= 2x median OR comments >= 1% of views), make this the main Reel style (5-6/week); if mixed keep 1-2/week; if worse drop. Details: STYLE.md "Competitor study". Tracker Reel format (0/5 to 5/5 tracker + one proof card per item + keyword DM; from @_post2all, Nov 27) is tested inside this slot; STYLE.md "TRACKER REEL".

## Queued
- Mon Nov 30, 7:45 PM news Reel CANDIDATE: fact-check "No, AI did not solve the Riemann Hypothesis" (viral claim from a big recap page; only if no stronger fresh story). STYLE.md Planned queue item 14.
- Sun Nov 29, 5:45 PM practical slot: "Free swaps No. 2" (flex pass, try-2 version) replaces What is X; publish 5:50 PM or later (24 h after the last spam flag). STYLE.md Planned queue item 12.
- Sun Nov 29, 7:45 PM Builder lessons: "AI agents test business ideas in parallel" (inspired by MIT Sloan's Paul Cheek Reel): exact credited quote card + OUR own recorded agent run for one small business; never their video; no income claims. Details: STYLE.md "Planned queue" item 9.
- Tue Dec 1, 5:45 PM: Allyzent AI blueprint post (sales half).
- Thu Dec 3, 5:45 PM: Latis AI blueprint post (marketing half).
- Friday explainer run (weekly, from Fri Dec 4): alternates an industry blueprint (law-firm intake first, with its own page) and a system explainer.
- PARKING LOT (STYLE.md, not scheduled): P1 "Filmed on a phone vs edited with AI" split-screen Reel (Higgsfield Editing Room), blocked on Raheel filming his bathroom door (hand only); reminders Tue Dec 1 10 AM + Wed Dec 2 6 PM. P2 "one phone photo of your product -> 5 ad-ready shots" carousel (Raheel's mug photo), week of Dec 7 or P1 backup.
- Raheel to-do: ManyChat follow-up should skip people who tapped "Book a demo"; optional Latis AI button in the BLUEPRINT flow.
