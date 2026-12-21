# Wild but true No. 5: writes timing.js, voice.json, sound.json from words.json (Whisper times of the tightened Grady lines, display words aligned by hand).
import json
W=json.load(open('words.json'))  # [{len, chunks:[[ [t,word],... ], ...]}]
PAUSE=[.15,.12,.1,.1,.1,.1,.1,.25]
V=.08;CH=[0];CAP=[]
for i,L in enumerate(W):
  for c in L['chunks']: CAP.append([i,[[round(CH[i]+V+t,2),w] for t,w in c]])
  CH.append(round(CH[i]+V+L['len']+PAUSE[i],2))
END=CH[-1]
def at(i,word,n=0):
  ws=[x for c in W[i]['chunks'] for x in c];return round([CH[i]+V+t for t,w in ws if w.lower().strip('.,:').startswith(word)][n],2)
H=dict(robot=at(0,'robot'),became=at(0,'became'),boy=at(1,'boy'),girl=at(1,'girl'),comet=at(1,'comet'),our=at(1,'our'),pnas=at(2,'pnas'),n1=at(2,'1,473'),n2=at(2,'8,590'),most=at(3,'most'),drift=at(3,'drifted'),less=at(3,'less'),kept=at(4,'kept'),rated=at(4,'rated'),both=at(5,'both'),take=at(5,'our'),keep=at(5,'you'),who=at(6,'who'),wed=at(7,'wednesday'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:8]],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[w(.02,.5),[.05,"tick"],[.35,"tick"],[.65,"tick"],[.95,"tick"],[1.25,"tick"],[r(H['became']),"whoosh",{"len":.5}],[r(H['robot']),"stamp"]]
for i in range(1,8): c.append(w(CH[i]-.2))
c+=[[r(H['boy']),"pop"],[r(H['girl']),"pop_hi"],[r(H['comet']),"chime"],[r(H['our']+.1),"stamp"],[r(H['pnas']),"pop"],[r(H['n1']),"pop"],[r(H['n2']),"pop"],[r(H['most']),"pop_hi"],[r(H['drift']+.2),"stamp"],[r(H['kept']),"pop_hi"],[r(H['rated']+.2),"stamp"],[r(H['both']),"chime"],[r(H['keep']),"stamp"],[r(H['who']),"pop"],[r(H['wed']),"pop_hi"],w(END-.3)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="night",bed_db=-27,cues=c),open('sound.json','w'));print(END,CH,H)
