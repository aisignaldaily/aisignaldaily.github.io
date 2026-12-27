import json,soundfile as sf
L=json.load(open('/home/claude/qtts/moto/lines.json')); d=[sf.info(f'/home/claude/ovs/mk/k{i}.wav').duration for i in range(9)]
s=[.05,4.05,6.95,10.05,13.05,16.2,20.25,22.95,25.6]; W=[]
for (txt,_),a,x in zip(L,s,d):
    txt=txt.replace('comment prompt','comment PROMPT'); ws=txt.split(); n=[len(w)+1.5+(3 if w[-1] in '.,' else 0) for w in ws]; c=a; line=[]
    for w,k in zip(ws,n): line.append([w,round(c,3)]); c+=x*k/sum(n)
    W.append({"a":a,"b":round(a+x,3),"w":line})
end=29.0; json.dump({"voice":s,"end":end},open('voice.json','w')); open('timing.js','w').write('window.T='+json.dumps({"s":s,"d":d,"dur":end,"W":W})+';'); open('voice.txt','w').write('\n'.join(l[0] for l in L))
h={}
import os
for k in ['v4','v5','v6a','v6b','v6c','v6d']:
    p=f'mf/{k}_hud.json'; h[k]=json.load(open(p)) if os.path.exists(p) else []
open('hud.js','w').write('window.HUD='+json.dumps(h)+';')
print([round(a+x,2) for a,x in zip(s,d)])
