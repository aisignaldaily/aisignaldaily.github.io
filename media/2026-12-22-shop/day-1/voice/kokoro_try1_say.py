import soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
k=Kokoro("kokoro.onnx","voices.bin")
L=["I gave AI a shop. Pretend money. Day one.","A first-time buyer asks for a discount.","Will it cave?","One dollar off. Then free shipping? Flat no.","Cash: five hundred, to five twenty-one.","Tomorrow: a haggler wants half price."]
st=.7*k.get_voice_style("am_michael")+.3*k.get_voice_style("am_fenrir")
for i,t in enumerate(L):
    s,sr=k.create(t,voice=st,speed=0.95,lang="en-us"); sf.write(f"{i}.wav",s,sr); print(i,round(len(s)/sr,2))
