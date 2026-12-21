# AI news backup Dec 21: 6 voiced lines + silent end card.
import json
W=json.load(open('words.json'))
PAUSE=[.15,.15,.12,.12,.12,.15];V=.08;TAIL=2.0
CH=[0];CAP=[]
for i,L in enumerate(W):
  for c in L['chunks']: CAP.append([i,[[round(CH[i]+V+t,2),w] for t,w in c]])
  CH.append(round(CH[i]+V+L['len']+PAUSE[i],2))
END=round(CH[-1]+TAIL,2)
CAP.append([6,[[CH[6],'Next'],[CH[6]+.25,'AI'],[CH[6]+.45,'news:'],[CH[6]+.7,'tomorrow,'],[CH[6]+1.0,'12:30'],[CH[6]+1.2,'PM.']]])
def at(i,word,n=0):
  ws=[x for c in W[i]['chunks'] for x in c];return round([CH[i]+V+t for t,w in ws if w.lower().strip('.,:').startswith(word)][n],2)
H=dict(on=at(0,'on'),off=at(0,'off'),fl=at(1,'family'),ov=at(1,'overviews'),mode=at(1,'mode'),lens=at(1,'lens'),ftc=at(2,'ftc'),gem=at(2,'gemini'),sw=at(2,'switched'),ask=at(2,'asking'),bil=at(3,'$1'),rec=at(3,'record'),catch=at(4,'catch'),live=at(4,'live'),months=at(4,'coming'),kid=at(5,'kid'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:6]],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[w(.02,.5),[.05,'tick'],[r(H['on']),'pop_hi'],[r(H['off']),'stamp']]
for i in range(1,7): c.append(w(CH[i]-.2))
c+=[[r(H['fl']),'pop'],[r(H['ov']),'stamp'],[r(H['mode']),'stamp'],[r(H['lens']),'stamp'],[r(H['ftc']),'pop'],[r(H['sw']),'pop_hi'],[r(H['bil']),'stamp'],[r(H['rec']),'chime'],[r(H['live']),'stamp'],[r(H['months']),'pop'],[r(H['kid']),'pop'],[r(CH[6]+.2),'pop_hi'],w(END-.3)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="air",bed_db=-27,cues=c),open('sound.json','w'));print(END,CH,H)
