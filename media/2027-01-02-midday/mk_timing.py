import json
S=json.load(open('lines.json'));D=json.load(open('dur.json'))
PAUSE=[1.75,.3,1.75,.3]
V=.1;CH=[0];CAP=[];WT=[]
for i,s in enumerate(S):
  words=s.replace('|',' | ').split();ws=[w for w in words if w!='|']
  L=lambda w:.2+.045*len(w)+(.5 if any(c.isdigit() for c in w) else 0)
  est=sum(L(w) for w in ws)+.12*s.count('|')
  d=D[i];k=(d-.15)/est;t=0;l=[]
  for w in words:
    if w=='|': t+=.12*k;continue
    l.append([round(CH[i]+V+t,2),w]);t+=L(w)*k
  WT.append(l);j=0
  for c in s.split('|'):
    n=len(c.split());CAP.append(l[j:j+n]);j+=n
  if i<len(S)-1: CH.append(round(CH[i]+V+d+PAUSE[i],2))
END=round(CH[-1]+V+D[-1]+1.4,2)
def at(i,word,n=0):return [a for a,w in WT[i] if w.lower().strip(',.:?%').startswith(word)][n]
H=dict(marks=at(0,'no',1),ans=at(1,'10'),p13=at(1,'13'),today=at(2,'today'),f1=at(2,'40',0),f2=at(2,'40',1),now=at(2,'now'),a2=at(3,'1:15'),too=at(3,'claude'),send=at(4,'send'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH],end=END),open('voice.json','w'))
w=lambda t,l=.4:[round(max(t,.02),2),"whoosh",{"len":l}];r=lambda t:round(max(t,.02),2)
c=[w(.02,.5),[.1,"pop_hi"],[r(H['marks']),"pop"]]
for i in range(1,len(CH)): c.append(w(CH[i]-.2))
c+=[[r(CH[0]+.1+D[0]+.1+j*.55),"tick"] for j in range(3)]+[[r(CH[2]+.1+D[2]+.1+j*.55),"tick"] for j in range(3)]
c+=[[r(H['ans']),"stamp"],[r(H['p13']),"stamp"],[r(H['today']),"pop_hi"],[r(H['f2']),"stamp"],[r(H['f2']+.15),"chime"],[r(H['now']),"pop"],[r(H['a2']),"stamp"],[r(H['too']),"chime"],[r(H['send']+.3),"pop_hi"]]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="air",bed_db=-27,cues=c),open('sound.json','w'));print(CH,END);print(H)
