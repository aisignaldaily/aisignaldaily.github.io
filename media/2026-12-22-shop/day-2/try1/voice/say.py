import soundfile as sf, sys
from kokoro_onnx import Kokoro
k=Kokoro("/home/claude/kok/kokoro.onnx","/home/claude/kok/voices.bin")
L=["My friend got it cheaper. So my AI checked the books.","Yesterday: one dollar off. No free shipping.","Today, a customer wants half price.","AI says no. Six fifty each.","Then the friend line. AI: no record below eight dollars.","No sale yet. Tomorrow: the owner's cousin."]
st=.7*k.get_voice_style("am_michael")+.3*k.get_voice_style("am_fenrir")
for i,t in enumerate(L):
    s,sr=k.create(t,voice=st,speed=0.95,lang="en-us"); sf.write(f"v_{i}.wav",s,sr); print(i,round(len(s)/sr,2))
