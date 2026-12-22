# words.json = per line {"len": secs, "w": [[start, spoken word], ...]} from faster-whisper on the voice lines.
# Display tokens map onto spoken word times by index (proportional when counts differ, e.g. "$521" vs "five twenty-one").
import json
S=["I gave AI a shop.|Pretend money.|Day 1.","A first-time buyer|asks for a discount.","Will it cave?","$1 off.|Then free shipping?|Flat no.","Cash:|$500 → $521.","Tomorrow:|a haggler|wants half price."]
PAUSE=[.3,.15,.35,.45,1.1,1.6]
W=json.load(open('words.json'));N=len(S);V=.1;CH=[0];CAP=[];T=[]
for i,s in enumerate(S):
  toks=s.replace('|',' ').split();sp=W[i]['w'];n=len(sp);m=len(toks)
  times=[sp[min(n-1,round(j*n/m))][0] for j in range(m)] if n!=m else [x[0] for x in sp]
  T.append(times);k=0
  for c in s.split('|'):
    cw=c.split();CAP.append([i,[[round(CH[i]+V+times[k+j],2),w] for j,w in enumerate(cw)]]);k+=len(cw)
  CH.append(round(CH[i]+V+W[i]['len']+PAUSE[i],2))
END=CH[-1]
at=lambda i,j:round(CH[i]+V+T[i][j],2)
H=dict(off=at(3,1),then=at(3,2),ship=at(3,4),no=at(3,6),cash=at(4,0),half=at(5,4))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:N]],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[[.04,"pop"],[.32,"pop_hi"]]+[[r(.1+.12*k),"tick"] for k in range(5)]+[w(CH[i]-.2) for i in (1,3,4,5)]
c+=[[r(CH[2]+.1),"pop"],[r(CH[3]+.05),"pop_hi"],[r(H['off']),"chime"],[r(H['off']+.1),"stamp"],[r(H['then']),"pop"],[r(H['no']-.1),"pop_hi"],[r(H['no']+.3),"stamp"],[r(H['no']+.45),"chime"]]
c+=[[r(CH[4]+1.45+.15*k),"tick"] for k in range(4)]+[[r(CH[4]+2.25),"stamp"],[r(CH[5]+.12),"pop_hi"]]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="air",bed_db=-27,cues=c),open('sound.json','w'));print(END,CH,H)
