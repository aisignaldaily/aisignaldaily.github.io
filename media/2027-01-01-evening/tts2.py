# Kokoro (free, local; Qwen3 sandbox stalled today) narrator am_michael .7 + am_fenrir .3, one wav per line -> n<i>.wav + dur.json
import json, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("/root/kok/kokoro-v1.0.onnx", "/root/kok/voices-v1.0.bin")
v = k.get_voice_style("am_michael")*0.7 + k.get_voice_style("am_fenrir")*0.3
L = [s.replace('|',' ').replace("AI versus AI","A.I. versus A.I.").replace("AI teams","A.I. teams").replace("That's the last AI","That's the last A.I.").replace("AIs","A.I.s").replace("AI,","A.I.,").replace("AI ","A.I. ").replace("AI.","A.I.").replace("AI?","A.I.?").replace("AI's","A.I.'s") for s in json.load(open('lines.json'))]
D=[]
for i, s in enumerate(L):
    if i not in (0,1,3,4): D.append(json.load(open('dur_old.json'))[2]); continue
    a, sr = k.create(s, voice=v, speed=1.15, lang="en-us")
    import numpy as np
    nz=np.where(abs(a)>0.01)[0]; a=a[max(0,nz[0]-240):nz[-1]+600]
    sf.write(f"n{i}.wav", a, sr); D.append(round(len(a)/sr,2)); print(i, s, D[-1])
json.dump(D, open('dur.json','w'))
