# word times without Whisper (HF model host blocked in the cloud shell): energy gaps (>=60 ms) matched to punctuation
# by nearest syllable-proportional position; words inside each piece spread by syllable count. Writes words.json.
import json,re,soundfile as sf,numpy as np
def syl(w):
    w=re.sub(r'[^a-z]','',w.lower()); n=len(re.findall(r'[aeiouy]+',w)); n-= w.endswith('e') and n>1; return max(1,n)
out=[]
for i,l in enumerate(open('voice_script.txt').read().strip().split('\n')):
    a,sr=sf.read(f'voice/{i}.wav'); hop=int(sr*.01); env=np.array([np.sqrt(np.mean(a[j:j+hop]**2)) for j in range(0,len(a)-hop,hop)])
    on=env>max(env)*.06; idx=np.where(on)[0]; st,en=idx[0]/100,idx[-1]/100
    gaps=[];s=None
    for j,x in enumerate(on):
        if not x and s is None:s=j
        if x and s is not None:
            if j-s>=6 and s/100>st: gaps.append((s/100,j/100))
            s=None
    words=l.split(' ',1)[1].split(); S=[syl(w) for w in words]; tot=sum(S)
    cuts=[k for k,w in enumerate(words[:-1]) if re.search(r'[.,:;]$',w)]
    bounds=[]  # (word index after cut, gap start, gap end)
    for k in cuts:
        exp=st+(en-st)*sum(S[:k+1])/tot
        g=min(gaps,key=lambda g:abs((g[0]+g[1])/2-exp)-(g[1]-g[0])) ; gaps.remove(g); bounds.append((k+1,g[0],g[1]))
    bounds.sort(); pieces=[];prev=(0,st)
    for k,g0,g1 in bounds: pieces.append((prev[0],k,prev[1],g0)); prev=(k,g1)
    pieces.append((prev[0],len(words),prev[1],en))
    t=[]
    for a0,b0,s0,e0 in pieces:
        ss=S[a0:b0];tt=sum(ss);acc=0
        for k in ss: t.append(round(s0+(e0-s0)*acc/tt,2)); acc+=k
    out.append(dict(t=t,d=round(len(a)/sr,2))); print(i,list(zip(words,t)))
json.dump(out,open('words.json','w'))
