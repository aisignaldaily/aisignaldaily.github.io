# voice words: either estimated or from words.json (whisper, per line). Writes timing.js, voice.json, sound.json
import json,os
S=["Cheating AIs|voted out|every honest one.|In about|half an hour.",
"Google DeepMind|ran one hundred AIs.|Five were told|to cheat.",
"The group caught|every cheat.",
"With fifty,|a secret chat,|and orders to take over?|Every honest AI: gone.",
"The fix?|A jury from outside.|Honest AIs lost:|zero.",
"So don't let a chat|grade itself.|Open a fresh one.",
"Send this to someone|who's survived|office politics.",
"Monday:|people versus AI."]
PAUSE=[.5,.35,.5,1.0,.7,1.7,.6,1.3]
if os.path.exists('words.json'): W=json.load(open('words.json'))
else:
  W=[]
  for s in S:
    t=0;l=[]
    for c in s.split('|'):
      for w in c.split(): l.append([round(t,2),w]);t+=.18+.035*len(w)
      t+=.12
    W.append(dict(len=round(t+.1,2),w=l))
V=.12;CH=[0];CAP=[];T={}
for i,s in enumerate(S):
  k=0
  for c in s.split('|'):
    n=len(c.split());CAP.append([[round(CH[i]+V+W[i]['w'][k+j][0],2),w] for j,w in enumerate(c.split())]);k+=n
  CH.append(round(CH[i]+V+W[i]['len']+PAUSE[i],2))
END=round(CH[-1]+.3,2)
at=lambda i,word,n=0:[x[0] for x in [[CH[i]+V+a,w] for a,w in W[i]['w']] if x[1].lower().startswith(word)][n]
HIT=dict(half=at(0,'half'),five=at(1,'five'),math=at(1,'ran'),kick=at(2,'group'),every=at(2,'every'),fifty=at(3,'fifty'),secret=at(3,'secret'),orders=at(3,'orders'),bye=at(3,'every'),jury=at(4,'jury'),lost=at(4,'honest'),zero=at(4,'zero'),never=at(5,'grade'),open=at(5,'itself')+.3)
HIT={k:round(v,2) for k,v in HIT.items()}
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,HIT=HIT))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:8]],end=END),open('voice.json','w'))
H=HIT;w=lambda t,l=.4:[round(max(t,.02),2),"whoosh",{"len":l}];r=lambda t:round(t,2)
c=[w(.02,.5),[.35,"pop"],[.9,"pop"],[1.5,"pop"],[2.0,"pop"],[r(H['half']-.3),"stamp"],w(CH[1]-.2),[r(CH[1]+.2),"pop_hi"],[r(H['five']-.2),"stamp"],w(CH[2]-.1)]
c+=[[r(H['kick']-.1+k*.3),"pop"] for k in range(5)]+[[r(H['every']),"stamp"],w(CH[3]-.2),[r(H['fifty']-.2),"stamp"],[r(H['secret']-.2),"tick"],[r(H['secret']+.1),"tick"],[r(H['secret']+.4),"tick"],[r(H['orders']),"pop_hi"],w(H['bye']-.3,.7),[r(H['bye']+.2),"pop"],[r(H['bye']+.55),"pop"],[r(H['bye']+.9),"stamp"]]
c+=[w(CH[4]-.2),[r(H['jury']-.3),"stamp"],[r(H['zero']-.2),"chime"],w(CH[5]-.2),[r(H['never']),"tick"],[r(H['open']-.3),"pop_hi"],w(CH[6]-.2),[r(CH[6]+.15),"pop"],w(CH[7]-.1),[r(CH[7]+.15),"pop_hi"],w(CH[8]-.2)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="night",bed_db=-27,cues=c),open('sound.json','w'));print(CH,END,HIT)
