import json,soundfile as sf
L=json.load(open('/home/claude/fightb/v2/lines.json')); d=[sf.info(f'/home/claude/fightb/v2/k{i}.wav').duration for i in range(7)]
s=[.05,3.35,6.55,8.75,11.1,15.75,18.4]; W=[]
for (txt,_),a,x in zip(L,s,d):
    txt=txt.replace('One twenty three point five','1:23.5'); ws=txt.split(); n=[len(w)+1.5+(4 if w[-1] in '.,?' else 0) for w in ws]; c=a; line=[]
    for w,k in zip(ws,n): line.append([w,round(c,3)]); c+=x*k/sum(n)
    W.append({"a":a,"b":round(a+x,3),"w":line})
end=22.0; json.dump({"voice":s,"end":end},open('voice.json','w')); open('timing.js','w').write('window.T='+json.dumps({"s":s,"d":d,"dur":end,"W":W})+';'); open('voice.txt','w').write('\n'.join(l[0] for l in L)); print([round(a+x,2) for a,x in zip(s,d)])
