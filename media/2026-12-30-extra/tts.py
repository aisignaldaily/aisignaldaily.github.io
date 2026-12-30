# Kokoro (free, local) for the made-up detailer's raw voice memo (am_puck) and the narrator (am_michael .7 + am_fenrir .3).
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("/root/kok/kokoro-v1.0.onnx", "/root/kok/voices-v1.0.bin")
mode = sys.argv[1]
if mode == "memo":
    S = ["Hey, it's Marco.", "Mobile car detailing.", "I come to you.", "Your driveway, your office, wherever you are.", "Inside and out, about two hours.", "Dog hair?", "Coffee spills?", "I've seen worse.", "Text me a photo of your car, and I'll send you a price the same day."]
    gaps = [0.9, 1.1, 0.7, 1.3, 1.2, 0.5, 0.9, 1.4, 0.0]  # raw phone-memo dead air between sentences
    out = [np.zeros(int(24000*0.6))]; t = 0.6; segs = []
    for s, g in zip(S, gaps):
        a, sr = k.create(s, voice="am_puck", speed=1.0, lang="en-us")
        segs.append({"text": s, "start": round(t, 3), "end": round(t + len(a)/sr, 3)}); out += [a, np.zeros(int(sr*g))]; t += len(a)/sr + g
    out.append(np.zeros(int(24000*0.5))); y = np.concatenate(out); sf.write("memo_raw.wav", y, 24000)
    json.dump({"duration": round(len(y)/24000, 3), "sentences": segs}, open("memo_sentences.json", "w"), indent=1); print(len(y)/24000)
else:
    v = k.get_voice_style("am_michael")*0.7 + k.get_voice_style("am_fenrir")*0.3
    L = json.load(open(sys.argv[2]))
    for i, s in enumerate(L):
        a, sr = k.create(s, voice=v, speed=0.95, lang="en-us"); sf.write((sys.argv[3] if len(sys.argv)>3 else "n")+f"{i}.wav", a, sr); print(i, round(len(a)/sr, 2))
