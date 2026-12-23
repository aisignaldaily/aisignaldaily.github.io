import json
S=["My AI shopkeeper|said yes.|Then no.","Yes: a first-time buyer|got a dollar off.","No: free shipping|on one pack.","Why?","It quoted the rule|in our shop file.","So give AI your rules|in writing.","Day 1 of 7.|Tomorrow:|a haggler wants half price."]
PAUSE=[.6,.6,.35,.15,.6,1.1,1.9]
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
H=dict(yes=at(0,4),no=at(0,6),off=at(1,7),file=at(4,3),half=at(6,8))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:N]],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[[.04,"pop"],[r(H['yes']-.1),"chime"],[r(H['yes']),"stamp"],[r(H['no']-.1),"stamp"]]+[w(CH[i]-.2) for i in (1,2,3,6)]
c+=[[r(CH[1]+.05),"pop"],[r(CH[1]+.6),"pop_hi"],[r(H['off']),"chime"],[r(CH[2]+.05),"pop"],[r(CH[2]+.45),"pop_hi"],[r(CH[2]+.8),"stamp"],[r(CH[3]+.05),"pop"],[r(H['file']),"tick"],[r(H['file']+.15),"tick"],[r(CH[5]+.05),"chime"],[r(CH[6]+.12),"pop_hi"],[r(CH[6]+.3),"tick"]]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="air",bed_db=-27,cues=c),open('sound.json','w'));print(END,CH,H)
