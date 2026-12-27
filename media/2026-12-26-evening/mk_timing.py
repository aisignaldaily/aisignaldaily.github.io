# Sat Dec 26 evening: "This caller is an AI." 6 voiced lines. Reads words.json, writes timing.js, voice.json, sound.json.
import json
W=json.load(open('words.json'))
PAUSE=[.55,.45,.6,.55,.5,0];V=.08;TAIL=2.6;N=6
CH=[0];CAP=[]
for i,L in enumerate(W):
  for c in L['chunks']: CAP.append([i,[[round(CH[i]+V+t,2),w] for t,w in c]])
  CH.append(round(CH[i]+V+L['len']+PAUSE[i],2))
END=round(CH[-1]+TAIL,2);CH=CH[:N]
def ws(i): return [(CH[i]+V+t,w.lower().strip('.,:?!"')) for c in W[i]['chunks'] for t,w in c]
def at(i,words,n=0,fb=.5):
  m=[t for t,w in ws(i) if any(w.startswith(k) for k in words)]
  return round(m[n] if len(m)>n else CH[i]+V+W[i]['len']*fb,2)
H=dict(ai=at(0,['ai'],0,.8),twenty=at(2,['twenty','20'],0,.6),rec=at(3,['recorded'],0,.5),pay=at(3,['payments'],0,.85),
 bp=at(4,['business'],0,.25),adv=at(4,['advanced'],0,.55),off=at(4,['off'],0,.9),form=at(5,['form'],0,.4),below=at(5,['below'],0,.85),w5=W[5]['len'])
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[w(.02,.5)]+[[r(.15+k*.45),"tick"] for k in range(int(CH[1]/.45))]+[[r(H['ai']),"stamp"]]
for i in range(1,N): c.append(w(CH[i]-.2))
k0=CH[2]+.3;c+=[[r(k0+k*(H['twenty']-k0)/20),"tick"] for k in range(20)]+[[r(H['twenty']),"chime"]]
c+=[[r(H['rec']),"pop"],[r(H['pay']),"stamp"],[r(H['bp']),"pop"],[r(H['adv']),"pop"],[r(H['off']),"chime"],[r(H['form']),"pop_hi"],[r(CH[5]+W[5]['len']+.4),"whoosh",{"len":.4}],[r(END-1.6),"pop"]]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="air",bed_db=-29,cues=c),open('sound.json','w'));print(END,CH,H)
