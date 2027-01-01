# Kokoro (free, local; Qwen3 sandbox stalled on a cold model load today) narrator am_michael .7 + am_fenrir .3 (same as Dec 31), one wav per line -> v/<i>.wav + lens.json + words.json (char-proportional word times)
import json, numpy as np, soundfile as sf, os
from kokoro_onnx import Kokoro
k = Kokoro("/root/kok/kokoro-v1.0.onnx", "/root/kok/voices-v1.0.bin")
v = k.get_voice_style("am_michael")*0.7 + k.get_voice_style("am_fenrir")*0.3
L = json.load(open('lines.json')); os.makedirs('v', exist_ok=True); D=[]; W=[]
def say(s): return s.replace("AI:","A.I.:").replace("AI ","A.I. ").replace("DMs","D.M.s")
for i, s in enumerate(L):
    a, sr = k.create(say(s), voice=v, speed=1.12, lang="en-us")
    nz=np.where(abs(a)>0.01)[0]; a=a[max(0,nz[0]-240):nz[-1]+600]
    sf.write(f"v/raw{i}.wav", a, sr); d=len(a)/sr
    toks=s.split(); w=[len(t)+2+(6 if t[-1] in '.?:,' else 0) for t in toks]; c=np.cumsum([0]+w[:-1])/sum(w)
    D.append(d); W.append([[round(float(x)*d,2),t] for x,t in zip(c,toks)])
json.dump(D, open('lens_raw.json','w')); json.dump(W, open('words_raw.json','w')); print([round(x,2) for x in D], round(sum(D),1))
