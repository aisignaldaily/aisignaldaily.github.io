import json
S=json.load(open('lines.json'))
PAUSE=[.12,.25,.15,.35,.15]
D=json.load(open('dur.json'))
V=.1;CH=[0];CAP=[];WT=[]
for i,s in enumerate(S):
  words=s.replace('|',' | ').split();ws=[w for w in words if w!='|']
  est=sum(.2+.045*len(w) for w in ws)+.12*s.count('|')
  d=D[i]; k=(d-.15)/est;t=0;l=[]
  for w in words:
    if w=='|': t+=.12*k;continue
    l.append([round(CH[i]+V+t,2),w]);t+=(.2+.045*len(w))*k
  WT.append(l);j=0
  for c in s.split('|'):
    n=len(c.split());CAP.append(l[j:j+n]);j+=n
  CH.append(round(CH[i]+V+d+PAUSE[i],2))
END=round(CH[-1]+0.8,2)
def at(i,word,n=0):return [a for a,w in WT[i] if w.lower().strip(',.:?').startswith(word)][n]
HIT=dict(copied=at(0,'copied'),right=at(0,'right'),monitor=at(1,'monitor'),two=at(1,'two'),away=at(1,'away'),humans=at(1,'humans'),asked=at(2,'asked'),nosrc=at(2,'source'),ignored=at(2,'ignored'),chatbot=at(3,'chatbot'),tell=at(3,'tell'),series=at(4,'series'),built=at(4,'built'),follow=at(4,'follow'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,HIT=HIT))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:5]],end=END),open('voice.json','w'))
H=HIT;w=lambda t,l=.4:[round(max(t,.02),2),"whoosh",{"len":l}];r=lambda t:round(max(t,.02),2)
c=[w(.02,.5),[.3,"stamp"],[r(H['copied']),"tick"],[r(H['right']),"stamp"],w(CH[1]-.2),[r(H['monitor']),"pop_hi"],[r(H['two']),"chime"],[r(H['humans']),"stamp"],w(CH[2]-.2),[r(H['nosrc']),"tick"],[r(H['ignored']),"stamp"],w(CH[3]-.2),[r(H['tell']),"chime"],w(CH[4]-.15),[r(H['built']),"pop_hi"]]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="air",bed_db=-27,cues=c),open('sound.json','w'));print(CH,END);print(HIT)
