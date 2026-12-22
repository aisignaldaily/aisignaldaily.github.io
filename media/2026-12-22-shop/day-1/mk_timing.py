# words.json = per line {"len": secs, "w": [[start, spoken word], ...]} from faster-whisper on the voice lines.
# Display tokens map onto spoken word times by index (proportional when counts differ, e.g. "$521" vs "five twenty-one").
import json
S=["A customer asks|my AI shopkeeper|for a discount.","Will it cave?","Yes.|$1 off.","Then someone wants|free shipping.","Flat no.|It quoted|our own rule back.","Lesson: give AI|your rules|in writing.","Tomorrow:|a haggler|wants half price."]
PAUSE=[.25,.2,.3,.25,1.3,.9,1.6]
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
H=dict(off=at(2,1),no=at(4,1),rule=at(4,5),half=at(6,4))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:N]],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[[.04,"pop"],[.3,"pop_hi"]]+[w(CH[i]-.2) for i in (2,3,5,6)]
c+=[[r(CH[1]+.05),"pop"],[r(CH[2]+.05),"pop_hi"],[r(H['off']),"chime"],[r(H['off']+.1),"stamp"],[r(H['off']+.7),"tick"],[r(CH[3]+.05),"pop"],[r(CH[4]+.05),"pop_hi"],[r(H['no']+.15),"stamp"],[r(H['no']+.3),"chime"],[r(H['no']+1),"tick"],[r(H['rule']),"pop"],[r(CH[5]+.05),"stamp"],[r(CH[6]+.12),"pop_hi"]]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="air",bed_db=-27,cues=c),open('sound.json','w'));print(END,CH,H)
