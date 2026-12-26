# AI can't do this (yet) No. 1: 8 voiced lines. Reads words.json, writes timing.js, voice.json, sound.json.
import json
W=json.load(open('words.json'))
PAUSE=[.25,.2,.2,.2,.25,.2,.25,0];V=.08;TAIL=1.2
CH=[0];CAP=[]
for i,L in enumerate(W):
  for c in L['chunks']: CAP.append([i,[[round(CH[i]+V+t,2),w] for t,w in c]])
  CH.append(round(CH[i]+V+L['len']+PAUSE[i],2))
END=round(CH[-1]+TAIL,2);CH=CH[:8]
def at(i,words,n=0,fb=.5):
  ws=[x for c in W[i]['chunks'] for x in c];m=[CH[i]+V+t for t,w in ws if any(w.lower().replace(',','').strip('.:?!"').startswith(k) for k in words)]
  return round(m[n] if len(m)>n else CH[i]+V+W[i]['len']*fb,2)
H=dict(clock=at(0,['clock'],0,.6),perfect=at(1,['perfect'],0,.35),
 right0=at(2,['right'],0,.3),right1=at(2,['right'],1,.75),right2=at(2,['right'],2,.95),wk=at(2,['date'],0,.45),bw=at(2,['word'],0,.6),
 e108=at(4,['eight','108'],0,.4),again=at(4,['again'],0,.6),e140=at(4,['forty','140'],0,.9),
 both=at(5,['both'],0,.8),predicts=at(6,['predict'],0,.4))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[w(.02,.5),[.1,"tick"],[.4,"tick"],[.7,"tick"],[r(H['clock']+.2),"chime"]]
for i in range(1,8): c.append(w(CH[i]-.2))
c+=[[r(CH[1]+.05+k*.22),"pop"] for k in range(4)]+[[r(H['perfect']+.05),"stamp"]]
c+=[[r(H['right0']),"pop_hi"],[r(H['right1']),"pop_hi"],[r(H['right2']),"pop_hi"]]
c+=[[r(H['e108']),"stamp"],[r(H['e140']),"stamp"],[r(H['both']),"chime"],[r(CH[6]+.05),"pop"],[r(H['predicts']),"stamp"],w(END-.3)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="air",bed_db=-29,cues=c),open('sound.json','w'));print(END,CH,H)
