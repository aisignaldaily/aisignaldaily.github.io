# cut "per user" from voice line 2 (overstated: 20/day is the top plan only)
import json,subprocess
W=json.load(open('words.json'));L=W[2];flat=[w for c in L['chunks'] for w in c]
i=[k for k,w in enumerate(flat) if w[1].lower().startswith('per')]
if i:
  cut=round(flat[i[0]][0]-0.03,2);flat=flat[:i[0]];flat[-1][1]=flat[-1][1].rstrip(',')+'.'
  subprocess.run(['ffmpeg','-v','error','-y','-i','v/2.wav','-t',str(cut),'-af',f'afade=t=out:st={cut-0.08}:d=0.08','v/2t.wav'],check=True)
  subprocess.run(['mv','v/2t.wav','v/2.wav'],check=True)
  L['len']=cut;ch=[];cur=[];n=0
  for t,w in flat:
    if cur and n+len(w)+1>27: ch.append(cur);cur=[];n=0
    cur.append([t,w]);n+=len(w)+1
    if w[-1] in '.:?': ch.append(cur);cur=[];n=0
  if cur: ch.append(cur)
  L['chunks']=ch;json.dump(W,open('words.json','w'));print('cut',cut,[' '.join(w for t,w in c) for c in ch])
