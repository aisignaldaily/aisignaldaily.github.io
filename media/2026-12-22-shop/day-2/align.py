# words.json without whisper (HF blocked): speech segments by energy, phrases split at punctuation, chars-proportional inside a phrase.
import json,re,numpy as np,soundfile as sf
L=json.load(open('lines.json'))
out=[]
for i,t in enumerate(L):
    x,sr=sf.read(f"voice/v_{i}.wav");hop=int(sr*.01);e=np.array([np.sqrt(np.mean(x[j:j+hop]**2)) for j in range(0,len(x)-hop,hop)])
    on=e>max(e)*0.04
    # segments of speech, merging gaps < 0.12 s
    segs=[];s=None;gap=0
    for k,v in enumerate(on):
        if v:
            if s is None:s=k
            gap=0;last=k
        elif s is not None:
            gap+=1
            if gap>12:segs.append([s,last+1]);s=None
    if s is not None:segs.append([s,last+1])
    phrases=[p.strip() for p in re.split(r'(?<=[.:,])\s+',t) if p.strip()]
    # merge segments down/up to phrase count
    while len(segs)>len(phrases):
        g=[segs[k+1][0]-segs[k][1] for k in range(len(segs)-1)];k=int(np.argmin(g));segs[k]=[segs[k][0],segs[k+1][1]];del segs[k+1]
    if len(segs)<len(phrases):
        a,b=segs[0][0],segs[-1][1];tot=sum(len(p) for p in phrases);segs=[];c=a
        for p in phrases:d=(b-a)*len(p)/tot;segs.append([c,c+d]);c+=d
    W=[]
    for p,(a,b) in zip(phrases,segs):
        ws=p.split();cl=[len(w)+1 for w in ws];tot=sum(cl);c=a
        for w,l in zip(ws,cl):W.append([round(c/100,2),w]);c+=(b-a)*l/tot
    out.append({"len":round(len(x)/sr,2),"w":W});print(i,len(phrases),len(segs),W[:3])
json.dump(out,open('words.json','w'))
