import json, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
k = Kokoro("/root/kok/kokoro-v1.0.onnx", "/root/kok/voices-v1.0.bin")
v = k.get_voice_style("am_michael")*0.7 + k.get_voice_style("am_fenrir")*0.3
def sp(s):
    s=s.replace('|',' ').replace('13%','thirteen percent').replace('2025','twenty twenty-five').replace('10:54','ten fifty-four').replace('1:15','one fifteen').replace('12:30','twelve thirty').replace('10 ','ten ').replace('40 ','forty ').replace('40.','forty.').replace('out of 40','out of forty').replace('2 models, 2','two models, two')
    for a,b in [("AI can't","A.I. can't"),("AI fails","A.I. fails"),("by AI","by A.I."),("Comment AI","Comment A.I."),("best AI","best A.I."),("by AI","by A.I.")]: s=s.replace(a,b)
    return s
D=[]
for i,s in enumerate(json.load(open('lines.json'))):
    a,sr=k.create(sp(s),voice=v,speed=1.12,lang="en-us")
    nz=np.where(abs(a)>0.01)[0]; a=a[max(0,nz[0]-240):nz[-1]+600]
    sf.write(f"v{i}.wav",a,sr); D.append(round(len(a)/sr,2)); print(i,sp(s),D[-1])
json.dump(D,open('dur.json','w'))
