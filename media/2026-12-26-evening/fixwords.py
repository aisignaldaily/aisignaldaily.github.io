# correct whisper mishears, then re-chunk (<= 24 chars, break after . : ?)
import json
W=json.load(open('words.json'))
FIX={0:{},2:{'2':'too.','to':'too.','Up':'Up','up':'Up'},4:{'to':'To','no,':'no:','business':'Business','profile,':'Profile,','advanced':'Advanced'}}
REAL=["Your shop's next caller: an AI.","Google's Gemini can now phone businesses for you.","Meta's Muse calls too. Up to 20 a day, per user.","Gemini says it's an AI, on a recorded line. No payments.","To say no: Business Profile, Advanced settings, calls off.","Meta has a form too. Steps below.","Soon, your shop's AI will answer their AI."]
for i,L in enumerate(W):
  flat=[w for c in L['chunks'] for w in c]; real=REAL[i].split()
  if len(flat)==len(real):
    for w,r in zip(flat,real): w[1]=r
  else: print('WORD COUNT MISMATCH line',i,[w[1] for w in flat])
  ch=[];cur=[];n=0
  for t,w in flat:
    if cur and n+len(w)+1>27: ch.append(cur);cur=[];n=0
    cur.append([t,w]);n+=len(w)+1
    if w[-1] in '.:?': ch.append(cur);cur=[];n=0
  if cur: ch.append(cur)
  L['chunks']=ch
json.dump(W,open('words.json','w'))
