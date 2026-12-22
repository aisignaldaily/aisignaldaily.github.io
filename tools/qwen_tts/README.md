# Free narrator voice test: Qwen3-TTS (Apache-2.0), Raheel Dec 21, 2026

INTERNAL TEST ONLY until Raheel decides to replace Grady (STYLE.md PARKING LOT P14).

Runs on CPU in the Higgsfield sandbox (0 credits). Setup that works (Dec 21):
- venv in ~/qtts, `unset PYTHONPATH`, `pip install qwen-tts soundfile huggingface_hub`, then
  `pip install --force-reinstall --no-deps "torch==2.11.0+cpu" "torchaudio==2.11.0+cpu" --index-url https://download.pytorch.org/whl/cpu`
  (newer torch has no matching CPU torchaudio).
- Models (4.3 GB each): Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign -> m/design, Qwen/Qwen3-TTS-12Hz-1.7B-Base -> m/base.
- `python gen.py design` makes ref.wav from the design prompt + reference text (~2 min on XL);
  `python gen.py clone` clones it for the narration lines (~45 s per line on XL, CPU).
- Voice design prompt: "A low, slightly gravelly American male voice in his forties. Tense and controlled, quiet intensity, like a late-night intelligence briefing. Deliberate pace with suspenseful pauses, studio-quality recording."
- Reference text: "Someone on the inside had warned him. Someone knew the plan. And when the door finally came down, the room was empty, except for one thing left on the table. A single photograph. And on the back, three words."
- Rule: a designed synthetic voice, never a clone of a real person's voice (FREE ASSET LIBRARIES rule).

## Canonical reference voice (approved Dec 21)
https://d2ol7oe51mr4n9.cloudfront.net/user_3MbUidJFDKMQU4i1XB1MVHYKxMH/c4f4eedd-1ee5-41b5-b741-88353efa021e.mp3 (15.7 s, the reference text above). Download it as ref.wav and run only `gen.py clone`; never re-run `design` for posts.
