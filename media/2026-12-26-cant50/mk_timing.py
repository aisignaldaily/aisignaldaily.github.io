# AI can't do this (yet) No. 1, BACKUP "exactly 50 words": 7 voiced lines. Reads words.json, writes timing.js, voice.json, sound.json.
import json,re
W=json.load(open('words.json'))
PAUSE=[1.6,.3,1.55,.4,.55,.9,0];V=.08;TAIL=1.3;N=7
CH=[0];CAP=[]
for i,L in enumerate(W):
  for c in L['chunks']: CAP.append([i,[[round(CH[i]+V+t,2),w] for t,w in c]])
  CH.append(round(CH[i]+V+L['len']+PAUSE[i],2))
END=round(CH[-1]+TAIL,2);CH=CH[:N]
def ws(i): return [(CH[i]+V+t,w.lower().strip('.,:?!"')) for c in W[i]['chunks'] for t,w in c]
def at(i,words,n=0,fb=.5):
  m=[t for t,w in ws(i) if any(w.startswith(k) for k in words)]
  return round(m[n] if len(m)>n else CH[i]+V+W[i]['len']*fb,2)
nums=[t for t,w in ws(1) if re.fullmatch(r'\d+',w)]
fb=[CH[1]+V+W[1]['len']*f for f in (.2,.3,.4,.55,.65,.75)]
H=dict(w76=at(0,['76','seventy'],0,.9),notone=at(2,['not'],0,.6),models=at(2,['models'],0,.4),numw=at(3,['number'],0,.45),fifty=at(3,['fifty','50'],0,.7),four=at(3,['four','4'],0,.85),dele=at(5,['delete'],0,.6))
H['del']=H.pop('dele')
for k in range(6): H['n%d'%k]=round(nums[k] if len(nums)==6 else fb[k],2)
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[w(.02,.5)]+[[r(.1+k*.2),"tick"] for k in range(int(H['w76']/.2))]+[[r(H['w76']),"stamp"]]
for i in range(1,N): c.append(w(CH[i]-.2))
c+=[[r(H['n%d'%k]),"pop"] for k in range(6)]+[[r(H['models']),"stamp"],[r(H['fifty']),"chime"],[r(H['four']),"stamp"],[r(CH[4]+.05),"pop_hi"],[r(CH[5]+.05),"pop_hi"],[r(H['del']),"whoosh",{"len":.3}],[r(CH[6]+.35),"pop"],w(END-.3)]
c+=[[r(H['numw']+.1+k*.12),"tick"] for k in range(int(max(0,H['fifty']-H['numw']-.1)/.12))]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="air",bed_db=-29,cues=c),open('sound.json','w'));print(END,CH,H)
