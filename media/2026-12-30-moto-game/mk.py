import json,soundfile as sf
L=json.load(open('/home/claude/fightb/v3/lines.json')); d=[sf.info(f'/home/claude/fightb/v3/k{i}.wav').duration for i in range(7)]
s=[.05,3.4,5.75,7.35,12.7,15.95,16.95]; W=[]
for (txt,_),a,x in zip(L,s,d):
    txt=txt.replace('One twenty six point six','1:26.6'); ws=txt.split(); n=[len(w)+1.5+(4 if w[-1] in '.,?' else 0) for w in ws]; c=a; line=[]
    for w,k in zip(ws,n): line.append([w,round(c,3)]); c+=x*k/sum(n)
    W.append({"a":a,"b":round(a+x,3),"w":line})
end=20.8; json.dump({"voice":s,"end":end},open('voice.json','w')); open('timing.js','w').write('window.T='+json.dumps({"s":s,"d":d,"dur":end,"W":W})+';'); open('voice.txt','w').write('\n'.join(l[0] for l in L)); print([round(a+x,2) for a,x in zip(s,d)])
