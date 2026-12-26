# AI can't do this (yet) No. 1, TRY 2: 7 voiced lines. Reads words.json, writes timing.js, voice.json, sound.json.
import json
W=json.load(open('words.json'))
PAUSE=[.3,.55,.25,.3,.25,.25,0];V=.08;TAIL=1.3;N=7
CH=[0];CAP=[]
for i,L in enumerate(W):
  for c in L['chunks']: CAP.append([i,[[round(CH[i]+V+t,2),w] for t,w in c]])
  CH.append(round(CH[i]+V+L['len']+PAUSE[i],2))
END=round(CH[-1]+TAIL,2);CH=CH[:N]
def at(i,words,n=0,fb=.5):
  ws=[x for c in W[i]['chunks'] for x in c];m=[CH[i]+V+t for t,w in ws if any(w.lower().replace(',','').strip('.:?!"').startswith(k) for k in words)]
  return round(m[n] if len(m)>n else CH[i]+V+W[i]['len']*fb,2)
H=dict(w140=at(0,['140','hundred and forty','forty'],0,.85),w108=at(1,['108','eight'],0,.4),clock=at(2,['clock'],0,.3),rs=at(2,['r'],0,.5),wk=at(2,['weekday'],0,.9),
 ex100=at(3,['exactly'],0,.5),wl=at(5,['word'],0,.15),oq=at(5,['order'],0,.4),tot=at(5,['total'],0,.65))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[w(.02,.5)]+[[r(.1+k*.22),"tick"] for k in range(int(H['w140']/.22))]+[[r(H['w140']),"stamp"],[r(H['w108']),"stamp"]]
for i in range(2,N): c.append(w(CH[i]-.2))
c+=[[r(H['clock']+.1),"chime"],[r(H['rs']),"pop_hi"],[r(H['wk']),"pop_hi"],[r(H['ex100']),"chime"],[r(CH[4]+.05),"stamp"],[r(H['wl']),"pop"],[r(H['oq']),"pop"],[r(H['tot']),"pop"],[r(CH[6]+.35),"pop"],w(END-.3)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="air",bed_db=-29,cues=c),open('sound.json','w'));print(END,CH,H)
