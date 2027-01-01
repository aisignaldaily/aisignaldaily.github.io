# See README.md. Copy of the Dec 21 sandbox script (~/qtts/gen.py). Edit LINES per post.
import sys, time, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(8)
DESIGN = "A low, slightly gravelly American male voice in his forties. Tense and controlled, quiet intensity, like a late-night intelligence briefing. Deliberate pace with suspenseful pauses, studio-quality recording."
REF = "Someone on the inside had warned him. Someone knew the plan. And when the door finally came down, the room was empty, except for one thing left on the table. A single photograph. And on the back, three words."
LINES = ["Oil change, Saturday at ten? Our test AI: ten is available. Bell already has ten.", "I'll be there Thursday at nine? It said: see you then. Dana has nine.", "A small free AI ran a made-up auto shop's inbox. Five booking messages, twenty replies.", "Sixteen of twenty offered a slot someone already had.", "So we pasted in only the open times. Still thirteen. It offered Friday. Friday is full.", "Then it couldn't book at all. It could only send a booking link. Down to seven.", "Let a real calendar do the booking. Send this to anyone letting AI book customers.", "Next Friday: can AI quote a job without making up a price?"]
step = sys.argv[1]; t0 = time.time()
if step == "design":
    m = Qwen3TTSModel.from_pretrained("m/design", device_map="cpu", dtype=torch.float32)
    wavs, sr = m.generate_voice_design(text=REF, language="English", instruct=DESIGN)
    sf.write("ref.wav", wavs[0], sr)
else:
    m = Qwen3TTSModel.from_pretrained("m/base", device_map="cpu", dtype=torch.float32)
    w, sr0 = sf.read("ref.wav")
    p = m.create_voice_clone_prompt(ref_audio=(w, sr0), ref_text=REF)
    for i, line in enumerate(LINES):
        wavs, sr = m.generate_voice_clone(text=line, language="English", voice_clone_prompt=p)
        sf.write(f"line{i}.wav", wavs[0], sr); print(i, round(len(wavs[0]) / sr, 2), "s", round(time.time() - t0), "s", flush=True)
