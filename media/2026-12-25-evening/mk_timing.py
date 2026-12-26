# What happens if No. 3: 8 voiced lines. Writes timing.js, voice.json, sound.json.
import json
W=json.load(open('words.json'))
PAUSE=[.2,.15,.12,.15,.15,.15,.2,0];V=.08;TAIL=0.95
CH=[0];CAP=[]
for i,L in enumerate(W):
  for c in L['chunks']: CAP.append([i,[[round(CH[i]+V+t,2),w] for t,w in c]])
  CH.append(round(CH[i]+V+L['len']+PAUSE[i],2))
END=round(CH[-1]+TAIL,2);CH=CH[:8]
def at(i,word,n=0,fb=.5):
  ws=[x for c in W[i]['chunks'] for x in c];m=[CH[i]+V+t for t,w in ws if w.lower().replace(',','').strip('.:?!"').startswith(word)]
  return round(m[n] if len(m)>n else CH[i]+V+W[i]['len']*fb,2)
H=dict(five0=at(0,'five'),yours=at(0,'yours',0,.85),robot=at(1,'robot'),comet=at(1,'comet',0,.9),pnas=at(2,'pnas',0,.15),n1=at(2,'879',0,.5),n2=at(2,'8590',0,.75),most=at(3,'most',0,.25),drift=at(3,'drift',0,.4),kept=at(3,'kept',0,.62),bal=at(3,'balanc',0,.88),none=at(4,'no',0,.3),one=at(4,'one',0,.5),with_=at(4,'with',0,.72),three3=at(4,'three',1,.9),honey=at(5,'honey',0,.3),save=at(5,'save',0,.45),check=at(5,'check',0,.8),blurbs=at(6,'blurb',0,.6),bad=at(7,'bad',0,.5))
H['with']=H.pop('with_')
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[w(.02,.5),[.06,"stamp"],[r(H['yours']),"stamp"]]
for i in range(1,8): c.append(w(CH[i]-.2))
c+=[[r(H['robot']),"pop"],[r(H['comet']),"chime"],[r(H['pnas']),"pop"],[r(H['n1']),"pop"],[r(H['n2']),"pop"],[r(H['most']),"pop_hi"],[r(H['drift']+.1),"stamp"],[r(H['kept']),"pop_hi"],[r(H['bal']),"chime"],[r(H['none']+.2),"stamp"],[r(H['one']),"tick"],[r(H['with']+.3),"pop_hi"],[r(H['three3']),"chime"],[r(H['honey']),"stamp"],[r(H['save']),"pop_hi"],[r(H['blurbs']),"pop"],[r(H['bad']),"pop_hi"],w(END-.3)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="night",bed_db=-27,cues=c),open('sound.json','w'));print(END,CH,H)
