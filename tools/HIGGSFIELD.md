# Making media: Claude + Higgsfield (hybrid, fully cloud)

Owner's rule: use what is BEST for growth, honestly. Higgsfield = the scroll-stopping hero visual + realistic sound. Claude-made = everything that carries information (clean slides, charts, steps, real screenshots, animated text). Don't spend credits on slides people read.

Higgsfield tools are `mcp__Higgsfield_Studio__*`. Plan: Plus (~1,200 credits/month). Prices: image gpt_image_2_6 ~0.75 cr; 5 s video magi_2 (9:16) 12.5 cr (default clip model from Nov 28; seedance_2_5 35 cr only as fallback); sound mirelo_text_to_audio 20 s = 5 cr.
Budget per post (target ~1,500-2,500 credits/month total): carousel <= 8 cr, Reel <= 80 cr, mini-reel carousel <= 110 cr. Check `balance` first.
- LOW-CREDIT ALERT (Raheel's rule): when balance is at or below 20% of the plan (Plus = 1,200/month, so <= 240 credits), email raheelsohail@gmail.com ONCE, subject "AI Signal Daily - Higgsfield credits low (<N> left)", saying roughly how many days that lasts at the current rate and that he planned to upgrade to Ultra. Before emailing, check `repo/claims/credit-alert-YYYY-MM.txt`; if it exists, don't email again this month; otherwise create it, commit and push.
- Under 150 credits: use Claude-made media only (dark animated beats, no Higgsfield clips) until credits are topped up. SUPERSEDED Dec 17 (Raheel): the only hard floor is ZERO-SPEND below 20 credits (STYLE.md CREDIT DIET item 5); at 20+ the credit-diet caps apply.
- Daily budget while on Plus: about 40 credits/day total (one 5 s clip OR images only). Only ONE AI video clip (magi_2) per day across all runs (the evening Reel gets it; the midday Reel uses Higgsfield stills with slow zoom + sound instead, ~8 credits). Check today's Higgsfield `transactions` before spending.

## Content rules for every visual (never break)
- AI-generated people: no women or female figures. Men only as fictional, fully and professionally dressed people. Never AI versions/lookalikes of real people.
- Real footage/photos of real people (any gender) are fine when genuine and credited; see STYLE.md "Real people".
- No nudity, nothing vulgar, suggestive, violent, gambling, alcohol, film/TV characters.
- Label AI visuals "Made with AI" (on the media + caption) and set Instagram `isAiGenerated: true` when any AI visual is used.
- Never music. Sound = cinematic sound design / dramatic nature ambience.

## A) Carousel (default for morning + afternoon): 1 Higgsfield cover + Claude-made slides
1. Cover (slide 1) with Higgsfield, 2 calls: (a) `generate_image` gpt_image_2_6, aspect 4:5, `use_unlim:false`, prompt starts "premium 3D render, dark navy-black background (#06090F), glossy minimal objects, mint-green (#3DF5C8) glowing rim light, soft haze, hero object in the upper half, empty dark lower half for text, no people, no text, no logos. Scene: ..."; (b) same model with the first result as `medias:[{role:"image", value:<job_id>}]` adding the text: huge condensed all-caps headline (Anton/Bebas style) in the lower half with 1-2 key words in mint, short Inter-style sub line, "SWIPE →", top-left "AI Signal Daily"/"@aisignaldaily.news", top-right pill "1/N" + tiny "Made with AI". "Spell every word exactly as given. No other text."
2. Slides 2..N, choose per slide (owner compared both side by side on Nov 25: Higgsfield clearly looks better for picture/point slides; plain Claude text slides look empty):
   - **Point / "what it does" slides -> Higgsfield** (same series style + text baked in, like the cover; ~1.5 credits each). This is the default for slides 2-4.
   - **Chart, steps/how-to, exact quote, end slide -> Claude-made** with `repo/tools/carousel.py` (free, numbers always exact, never typos).
   Typical 6-slide post: cover + 2-3 Higgsfield point slides + 1-2 Claude chart/steps slides + Claude end slide = ~5-8 credits.
3. Optional real screenshot slide: in Higgsfield `sandbox_exec` use Playwright (headless Chromium) to screenshot the official announcement/product page, then show it inside a slide. Never screenshot people.
4. Hosting: slide 1 = its Higgsfield cloudfront URL. Slides 2..N: copy to `repo/media/YYYY-MM-DD-<slot>/02.jpg...`, push, wait ~90 s, use https://aisignaldaily.github.io/media/... URLs. Buffer accepts both.
5. Proofread: Read every local slide; for slide 1 curl it inside sandbox_exec and pass it via image_paths. Regenerate on any typo (max 2 tries), else use a Claude-made cover.

## B) Reel (evening): 2 Higgsfield clips + Claude animated beats + Higgsfield sound
1. Keyframe image (gpt_image_2_6, 9:16) of ONE scene, then 2 clips (`generate_video_batch`, seedance_2_5, 9:16, duration 5) that keep the SAME scene/subject, only the camera moves. Use the keyframe as reference media if the model accepts it (check `models_explore get seedance_2_5`).
2. Sound: `generate_audio` mirelo_text_to_audio, duration = Reel length (16-20 s), prompt "Cinematic sound design, no music, no melody, no voices: ..." matched to mood (big news: thunder, wind, low rumble, whooshes; calm tips: soft rain, light wind, ocean; futuristic: deep drone, electric hum, whooshes).
3. Build in Higgsfield `sandbox_exec`: `git clone --depth 1 https://github.com/aisignaldaily/aisignaldaily.github.io repo`; spec.json beats: Higgsfield clip beats (hook first, cinematic) + `"clip":"dark"` beats for facts/numbers (free animated brand background, text centered); end card. `python3 repo/tools/reel.py spec.json` → reel.mp4, cover.jpg, check_*.jpg (inspect via image_paths).
4. Upload from the sandbox: `media_upload` (reel.mp4, video/mp4) FIRST, then the PUT exactly as given in the same sandbox_exec (expect 200), then `media_confirm` type video. Public URL = the `url` from media_upload.

## C) Mini-reel carousel (optional, afternoon, when 3-4 related stories): NOT live yet
Waiting on a Buffer test of video slides in carousels. Until then, don't use.

## Fallbacks
- Higgsfield missing/erroring twice: Claude-made only (carousel.py for all slides incl. cover; reel.py with all "dark" beats, rendered locally and hosted on GitHub Pages; silent audio).
- Never post anything you have not looked at.


## D) Midday Reel (12:30 PM): lighter
Same as B but cheaper: ONE Higgsfield clip (hook) + "dark" animated beats + sound; under ~45 credits. Best for quick tools, "AI did something wild", light humor.

## E) Daily Stories (5:30 PM): free, Claude-made
`repo/tools/story.py` makes 1080x1920 cards: "newpost" (teaser of today's best post: kicker NEW POST, its headline, "Tap our profile to see it") and "question" (a "this or that" question with 2 options, "Reply in DM with your answer"). Buffer cannot add real Instagram poll stickers, so answers come as DMs (good for engagement). Post each card as Buffer Instagram type "story" (shouldShareToFeed false). 2 cards per day.

## Sandbox gotcha: Playwright for tools/explainer/render_frames.py (found Nov 27, 2026)
The sandbox has PYTHONPATH=/pkg/:/root/ and /root is unreadable, so `pip install` fails with PermissionError. Fix: `unset PYTHONPATH && pip install -q --target /home/user/pylib playwright`, then run with `PYTHONPATH=/home/user/pylib CHROME=/ms-playwright/chromium-1243/chrome-linux64/chrome python3 render_frames.py <html> <secs> <out.mp4> 30` (background it and poll; 15 s took ~9 min). GSAP is not in git: `npm pack gsap` into tools/explainer/vendor and copy gsap.min.js. Mix audio in the same sandbox, then upload with media_upload (PUT in the same command) and media_confirm.

## VIDEO CLIP PRICE TABLE (quoted Dec 4, 2026, 5 s, 9:16, free quotes via estimate_video_cost; quality NOT yet compared)
| Model | Credits (5 s) | Note |
|---|---|---|
| grok_video_v15_lite (Grok Imagine Video 1.5 Lite) | 5 | cheapest; text or first frame; 1080p upscaled |
| veo3_1_lite (Google Veo 3.1 Lite) | 6 | "fast, affordable, budget batch clips" |
| kling_4_0_flash / kling3_0_turbo / wan3_0 | 7.5 | |
| magi_2 (current default) | 12.5 (25 for 10 s) | native audio (we don't use it), 1080p only, slower renders |
| minimax_h3_max / happy_horse_video | 12.5 | |
| seedance_2_5 | 15 (480p draft) / 35 (720p) | video_edit mode needed for floor-plan test; keep for that only |
So magi_2 is NOT the cheapest. Before switching the Mon/Wed/Fri evening clip from magi_2, run ONE same-prompt test of veo3_1_lite and grok_video_v15_lite (about 11 credits) against an existing magi_2 clip (e.g. the Nov 30 robot-at-chalkboard hook) and judge with the look check. Needs Raheel's OK to spend.

### SAME-PROMPT TEST RESULT (Dec 4, 2026, 12:00 PM; 23.5 credits; one prompt: robot mascot pouring tea, text-to-video, 9:16; judged by eye by Claude, not by the independent reviewers)
| Model | Credits | Output | Look |
|---|---|---|---|
| grok_video_v15_lite | 5 | 5.0 s, 720x1280, has audio | soft, cartoon-leaning, cute, weakest detail |
| veo3_1_lite | 6 | 4 s (5 s not allowed: 4/6/8 only), 720x1280, no audio | sharpest and most realistic, best textures and steam; robot looked more mechanical/uncanny |
| magi_2 | 12.5 | 5.2 s, 1080x1920, has audio | warmest, most charming mascot, best light and colour, only true 1080p |
Verdict: magi_2 stays the default for any HERO clip (true 1080p, best mascot charm; Instagram shows low-res Reels less). Veo 3.1 Lite (about half the price) is the budget choice for realistic secondary/cutaway beats; Grok Lite only for soft cartoon b-roll. Savings are about 6 credits per clip, so do not switch the Mon/Wed/Fri hero clip. One prompt is thin evidence.
