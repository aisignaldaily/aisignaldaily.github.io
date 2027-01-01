# word timings for captions: faster-whisper word stamps mapped onto our script words (sandbox)
import json,subprocess
from faster_whisper import WhisperModel
m=WhisperModel('base.en',device='cpu',compute_type='int8')
L=json.load(open('lines.json'));W=[];lens=[]
for i,line in enumerate(L):
  d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'v/{i}.wav']).decode());lens.append(round(d,2))
  segs,_=m.transcribe(f'v/{i}.wav',word_timestamps=True,language='en')
  ws=[w for s in segs for w in s.words];toks=line.split()
  if ws:
    st=[w.start for w in ws]
    out=[[round(st[min(len(st)-1,round(k*len(st)/len(toks)))],2),t] for k,t in enumerate(toks)]
  else: out=[[round(d*k/len(toks),2),t] for k,t in enumerate(toks)]
  W.append(out);print(i,d,len(ws),len(toks))
json.dump(W,open('words.json','w'));json.dump(lens,open('lens.json','w'))
