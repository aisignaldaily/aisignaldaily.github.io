import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("/home/claude/kok/kokoro.onnx","/home/claude/kok/voices.bin")
L=json.load(open('lines.json'))
st=.7*k.get_voice_style("am_michael")+.3*k.get_voice_style("am_fenrir")
for i,t in enumerate(L):
    s,sr=k.create(t,voice=st,speed=0.95,lang="en-us"); sf.write(f"voice/v_{i}.wav",s,sr); print(i,round(len(s)/sr,2))
