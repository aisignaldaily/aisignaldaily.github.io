import json,soundfile as sf
L=json.load(open('/home/claude/qtts/lines.json')); d=[sf.info(f'/home/claude/ovs/v2/k{i}.wav').duration for i in range(11)]
# start of each line: gap after the previous line
gap=[.05,1.12,1.0,.4,.3,.35,1.1,.35,1.1,.4,1.0]; t=0; s=[]
for g,x in zip(gap,d): t+=g; s.append(round(t,3)); t+=x
dur=round(t+1.2,2); W=[]
for (txt,_),a,x in zip(L,s,d):
    ws=txt.replace('...','…').split(); n=[len(w)+1.5+(3 if w[-1] in '.…,:' else 0) for w in ws]; tot=sum(n); c=a
    line=[]
    for w,k in zip(ws,n): line.append([w,round(c,3)]); c+=x*k/tot
    W.append({"a":a,"b":round(a+x,3),"w":line})
json.dump({"voice":s,"end":dur},open('voice.json','w')); open('timing.js','w').write('window.T='+json.dumps({"s":s,"d":d,"dur":dur,"W":W})); print(s,dur)
