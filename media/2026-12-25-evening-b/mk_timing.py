import json
W=json.load(open('words.json'))
PAUSE=[.2,.12,.12,.15,.15,.15,.2,.15,0];V=.08;TAIL=1.0
CH=[0];CAP=[]
for i,L in enumerate(W):
  for c in L['chunks']: CAP.append([i,[[round(CH[i]+V+t,2),w] for t,w in c]])
  CH.append(round(CH[i]+V+L['len']+PAUSE[i],2))
END=round(CH[-1]+TAIL,2);CH=CH[:9]
def at(i,words,n=0,fb=.5):
  ws=[x for c in W[i]['chunks'] for x in c];m=[CH[i]+V+t for t,w in ws if any(w.lower().replace(',','').strip('.:?!"\'').startswith(x) for x in words)]
  return round(m[n] if len(m)>n else CH[i]+V+W[i]['len']*fb,2)
H=dict(fourteen=at(0,['14','fourteen'],0,.6),twentyfour=at(0,['24','twenty'],0,.85),hour=at(1,['hour'],0,.85),loophole=at(2,['loophole'],0,.7),min=at(3,['minute'],0,.9),sham=at(4,['sham','this'],0,.7),nobody=at(5,['nobody'],0,.4),dash=at(7,['dashboard'],0,.85),check=at(6,['check'],0,.55),deal=at(8,['deal'],0,.9))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[w(.02,.5),[.06,"stamp"],[r(H['fourteen']),"stamp"],[r(H['twentyfour']),"pop_hi"]]
for i in range(1,9): c.append(w(CH[i]-.2))
c+=[[r(H['hour']),"chime"],[r(H['loophole']),"stamp"],[r(CH[3]+.3),"tick"],[r(CH[3]+.9),"tick"],[r(CH[3]+1.5),"tick"],[r(H['min']),"stamp"],[r(CH[4]+.1),"pop"],[r(H['sham']),"pop_hi"],[r(H['nobody']),"stamp"],[r(CH[6]+.1),"pop_hi"],[r(H['dash']),"pop"],[r(H['deal']),"pop_hi"],w(END-.3)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="night",bed_db=-27,cues=c),open('sound.json','w'));print(END,CH,H)
