# run in sandbox: python3 words.py -> words.json (faster-whisper word times, chunks <= 24 chars, break on punctuation)
import json,soundfile as sf
from faster_whisper import WhisperModel
m=WhisperModel("base.en",compute_type="int8")
out=[]
for i in range(8):
  f=f"x25_{i}.wav";d=sf.info(f).duration
  segs,_=m.transcribe(f,word_timestamps=True)
  ws=[(round(w.start,2),w.word.strip()) for s in segs for w in s.words]
  ch=[];cur=[];n=0
  for t,w in ws:
    if cur and n+len(w)+1>24: ch.append(cur);cur=[];n=0
    cur.append([t,w]);n+=len(w)+1
    if w[-1] in '.:?': ch.append(cur);cur=[];n=0
  if cur: ch.append(cur)
  out.append(dict(len=round(d,2),chunks=ch))
json.dump(out,open("words.json","w"));print(json.dumps(out)[:3000])
