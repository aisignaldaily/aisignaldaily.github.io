# Audio + video tooling: everything we installed or use (Dec 15, 2026)

Purpose: so Raheel never has to explain or re-install any of this. Works for AI Signal Daily AND the Muslim channel. Source details: tools/STYLE.md (SOUND DESIGN v2, WORD-HIGHLIGHT CAPTIONS, P10/P11 notes, FREE ASSET LIBRARIES banner) and tools/HIGGSFIELD.md.

## 1. Two places Claude works (they have DIFFERENT tools)
| Place | Has | Does NOT have |
|---|---|---|
| Cloud shell (this chat, scheduled runs) | ffmpeg, ffprobe, Python (numpy, scipy, Pillow, OpenCV), Node 22, Playwright 1.63 + Chromium, sharp, pptxgenjs, git | faster-whisper, Earshot, torch; cannot reach cloudfront (Higgsfield file host) or most sites (allowlist) |
| Higgsfield sandbox (`sandbox_exec`) | internet, ffmpeg + libass, Montserrat font, faster-whisper, Playwright Chromium at /ms-playwright, Python | persistent files (it can be replaced mid-job; keep work inside one call or save to repo); /root unreadable (so `unset PYTHONPATH` before pip) |

## 2. Video tools
- ffmpeg/ffprobe: encode, trim, mux. Use `-preset veryfast`. ALWAYS mux with `loudnorm=I=-14:TP=-1.5:LRA=11`.
- Playwright + Chromium: HTML to frames. `tools/explainer/render_frames.py <html> <secs> <out.mp4> 30` (GSAP bundled by `npm pack gsap` into tools/explainer/vendor). This is how Reels with animated cards are made (0 credits). It is also the only reliable way to render Arabic.
- tools/reel.py (Reel builder), tools/carousel.py (slides, dark + paper themes), tools/story.py (Stories), tools/connected.py (connected carousel), tools/motion_score.py + tools/word_budget.py (look-check gates). Fonts in tools/fonts/ (Anton, Inter, DejaVu Mono). No Arabic font yet: add Amiri or Noto Naskh Arabic for the Muslim channel.
- Higgsfield (paid credits): MAGI-2 5 s clip = 12.5 credits; Seedance 2.5 = 35 (avoid); happy_wan 13.75 (untested); Genjutsu replace-object ~7.5/s. Balance about 113 on Dec 14. CREDIT DIET applies; nothing beyond it without Raheel's yes.

## 3. Audio tools
- tools/sound.py: our own synthesized foley (pop, tick, whoosh, chime, stamp, ring, swell, click) plus beds (night, air, rain). No samples, no licences, 0 credits. `python3 tools/sound.py spec.json out.wav`.
- Earshot (github Leonxlnx/earshot, MIT; reviewed Dec 8; never use its `llm` Gemini command; no audio leaves the sandbox). Two jobs:
  1. Sound CHECK in the look check: `earshot timeline final.mp4 --cues "<times>" --detail low`. PASS = -15..-13 LUFS, true peak <= -1 dBTP, no unplanned gap over 0.4 s, every cue OK within 40 ms. Ignore its "add music" advice.
  2. REAL NATURE BEDS (no music): `from earshot.sounds import registry; y,m = registry.render('waves/sand', dur=16, seed=3, loop=False)` then write a 48 kHz WAV and use `"bed_file"` in sound.py. Approved beds: waves/sand, waves/rocks, stream/brook, wind/trees, forest/morning, night/crickets, rain/window, rain/leaves, underwater/deep, fire/camp, fridge/hum, city/distant, room_tone/quiet. Story-to-bed map: STYLE.md SOUND DESIGN v2 item 9.
  - Setup (Higgsfield sandbox, about 3 min plus about 1.1 GB models, once per 24 h): `unset PYTHONPATH; python3 -m venv /home/user/ext/es`; install torch (CPU index) and `pip install -e "earshot[listen,measure,images]"` from a clone. Local venv without torch works for registry.render. If it cannot install, note "earshot: skipped" and check loudness with ffmpeg ebur128.
- Voice: Higgsfield `generate_audio`, model `text2speech_v2`, variant `seed_speech`, preset voice "Grady" id e2a2d2e6-9ed2-59cd-82af-feaa27f8a678 (backup "Arthur" 30fc8796-ceb6-4a66-b3a7-4a145ef7f346), about 0.3 credits per 25-word line. Never pitch-shift. Kokoro-82M was tested and rejected (flat questions). Muslim channel: NO AI voice for scripture.
- Captions: `tools/captions.py voice.wav video.mp4 out.mp4` (faster-whisper base.en + ffmpeg/libass; word-highlight, 3 words at a time; Higgsfield sandbox only; merges split numbers).
- Free sound/asset libraries (all 0 credits, log each file's URL + licence in the post folder's assets.txt): Mixkit (free clips + sound effects, 1-2 s beats, never music, one request at a time, skip "Restricted"), Poly Haven (CC0 HDRIs/textures/3D; send a User-Agent header), ambientCG (CC0; needs acg-download.struffelproductions.com allowed in claude.ai Settings > Capabilities), Hugging Face (open models, commercial licence only, no people/faces/voice clones), Wikimedia Commons (CC0 images). Openverse API (CC0 sound effects only, exclude Jamendo): blocked until api.openverse.org is allowed. REALSFX: unknown licence, do not use.
- Loudness rule for every video: -14 LUFS (+-1), true peak under -1.5 dB. A Reel that skipped loudnorm went out at -18.8 LUFS on Dec 7.

## 4. Known gotchas (each cost us time)
- Sandbox: `pip install` fails with PermissionError until `unset PYTHONPATH`; use `--target /home/user/pylib` for Playwright.
- Sandbox stdout truncates big outputs: pass files via `image_paths` (<=512 KiB) or media_upload + PUT + media_confirm; never print base64.
- Sandbox can be replaced mid-render: do renders in one call or back up frames; sleeps of 85-110 s returned Bad Gateway.
- Chrome on Raheel's laptop is signed in as @allyzent, not @aisignaldaily.news: confirm the account before reading insights.
- Muslim channel extras: no music, no AI recitation, Arabic through Chromium and an Arabic font only.

## 5. One-shot bootstrap (cloud shell)
Run `bash tools/setup_av.sh` from the repo or toolkit: it checks ffmpeg/Playwright/Chromium, installs missing Python packages, and prints what still needs the Higgsfield sandbox. It installs nothing risky and never touches secrets.
