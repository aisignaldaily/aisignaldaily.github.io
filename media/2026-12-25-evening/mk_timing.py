# What happens if No. 3, try 2 (candle spine): 8 voiced lines. Writes timing.js, voice.json, sound.json.
import json
W=json.load(open('words.json'))
PAUSE=[.2,.15,.15,.15,.15,.15,.2,0];V=.08;TAIL=1.0
CH=[0];CAP=[]
for i,L in enumerate(W):
  for c in L['chunks']: CAP.append([i,[[round(CH[i]+V+t,2),w] for t,w in c]])
  CH.append(round(CH[i]+V+L['len']+PAUSE[i],2))
END=round(CH[-1]+TAIL,2);CH=CH[:8]
def at(i,word,n=0,fb=.5):
  ws=[x for c in W[i]['chunks'] for x in c];m=[CH[i]+V+t for t,w in ws if w.lower().replace(',','').strip('.:?!"').startswith(word)]
  return round(m[n] if len(m)>n else CH[i]+V+W[i]['len']*fb,2)
H=dict(died=at(0,'died',0,.9),blood=at(1,'blood',0,.3),evenings=at(1,'evening',0,.9),rule=at(2,'rule',0,.4),surv=at(2,'surviv',0,.85),honey=at(3,'honey',0,.3),light=at(3,'lighthouse',0,.65),drift=at(4,'drift',0,.7),save=at(5,'save',0,.1),etsy=at(6,'etsy',0,.8),bad=at(7,'bad',0,.5))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[w(.02,.5),[.06,"stamp"],[1.0,"pop_hi"],[r(H['died']),"stamp"]]
for i in range(1,8): c.append(w(CH[i]-.2))
c+=[[r(H['blood']),"pop"],[r(H['evenings']),"pop"],[r(H['rule']+.25),"tick"],[r(H['rule']+.43),"tick"],[r(H['rule']+.61),"tick"],[r(H['surv']),"chime"],[r(H['honey']),"stamp"],[r(H['light']),"stamp"],[r(CH[4]+.1),"pop"],[r(H['drift']),"stamp"],[r(CH[5]+.1),"pop_hi"],[r(H['etsy']),"pop"],[r(H['bad']),"pop_hi"],w(END-.3)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="night",bed_db=-27,cues=c),open('sound.json','w'));print(END,CH,H)
