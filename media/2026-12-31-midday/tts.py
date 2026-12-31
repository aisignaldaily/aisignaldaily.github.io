import json, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
k = Kokoro("/root/kok/kokoro-v1.0.onnx", "/root/kok/voices-v1.0.bin")
v = k.get_voice_style("am_michael")*0.7 + k.get_voice_style("am_fenrir")*0.3
L=[s.replace("AI","A.I.") for s in json.load(open('lines.json'))]
D=[]
for i,s in enumerate(L):
    a,sr=k.create(s,voice=v,speed=1.22,lang="en-us")
    nz=np.where(abs(a)>0.01)[0]; a=a[max(0,nz[0]-240):nz[-1]+600]
    sf.write(f"n{i}.wav",a,sr); D.append(round(len(a)/sr,2)); print(i,D[-1],s)
json.dump(D,open('dur.json','w')); print(sum(D))
