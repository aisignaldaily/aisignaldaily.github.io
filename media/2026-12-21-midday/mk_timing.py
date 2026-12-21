# Wild but true No. 5 (try 2): 6 voiced lines + a silent end card. Writes timing.js, voice.json, sound.json.
import json
W=json.load(open('words.json'))
PAUSE=[.15,.15,.12,.12,.12,.15];V=.08;TAIL=2.0
CH=[0];CAP=[]
for i,L in enumerate(W):
  for c in L['chunks']: CAP.append([i,[[round(CH[i]+V+t,2),w] for t,w in c]])
  CH.append(round(CH[i]+V+L['len']+PAUSE[i],2))
END=round(CH[-1]+TAIL,2)
CAP.append([6,[[CH[6],"Next:"],[CH[6]+.3,"Wednesday,"],[CH[6]+.6,"7:45"],[CH[6]+.8,"PM."]]])
def at(i,word,n=0):
  ws=[x for c in W[i]['chunks'] for x in c];return round([CH[i]+V+t for t,w in ws if w.lower().strip('.,:').startswith(word)][n],2)
H=dict(robot0=at(0,'robot'),two=at(1,'two'),robot=at(1,'robot'),three=at(1,'three'),pw=at(1,'password'),five=at(1,'five'),girl=at(1,'girl'),comet=at(1,'comet'),pnas=at(2,'pnas'),n1=at(2,'1,473'),n2=at(2,'8,590'),most=at(3,'most'),drift=at(3,'drifted'),ppl=at(3,'people'),kept=at(3,'kept'),less=at(3,'less'),both=at(4,'both'),take=at(4,'our'),keep=at(4,'you'),news=at(5,'newsletter'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:6]],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[w(.02,.5),[.06,"stamp"],[r(H['robot0']),"pop_hi"]]
for i in range(1,7): c.append(w(CH[i]-.2))
c+=[[r(H['two']),"tick"],[r(H['robot']),"stamp"],[r(H['three']),"tick"],[r(H['pw']),"pop"],[r(H['five']),"tick"],[r(H['comet']),"chime"],[r(H['pnas']),"pop"],[r(H['n1']),"pop"],[r(H['n2']),"pop"],[r(H['most']),"pop_hi"],[r(H['drift']+.1),"stamp"],[r(H['kept']),"pop_hi"],[r(H['less']+.1),"stamp"],[r(H['both']),"chime"],[r(H['keep']),"stamp"],[r(H['news']),"pop"],[r(CH[6]+.2),"pop_hi"],w(END-.3)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="night",bed_db=-27,cues=c),open('sound.json','w'));print(END,CH,H)
