import json,soundfile as sf
L=json.load(open('/home/claude/fightb/v/lines.json')); d=[sf.info(f'/home/claude/fightb/v/k{i}.wav').duration for i in range(8)]
s=[.05,2.3,6.6,11.35,13.6,19.65,22.65,26.4]; W=[]
for (txt,_),a,x in zip(L,s,d):
    txt=txt.replace('Buttercup','BUTTERCUP').replace('Doorstop','DOORSTOP').replace('sixty three','63').replace('sixty two','62').replace('A hundred','100'); ws=txt.split(); n=[len(w)+1.5+(6 if w[:2] in('63','62','10') else 0)+(3 if w[-1] in '.,?' else 0) for w in ws]; c=a; line=[]
    for w,k in zip(ws,n): line.append([w,round(c,3)]); c+=x*k/sum(n)
    W.append({"a":a,"b":round(a+x,3),"w":line})
end=29.0; json.dump({"voice":s,"end":end},open('voice.json','w')); r=json.load(open('../results.json')); r.sort(key=lambda q:q['seed'])
open('timing.js','w').write('window.T='+json.dumps({"s":s,"d":d,"dur":end,"W":W})+';window.RES="'+''.join(q['win'][0] for q in r)+'";'); open('voice.txt','w').write('\n'.join(l[0] for l in L)); print([round(a+x,2) for a,x in zip(s,d)])
