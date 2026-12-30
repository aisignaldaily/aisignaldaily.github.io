# foley: night bed + whooshes on beat changes + stamps + distant synthesised firework booms/crackles (0 credits, no samples)
import json,sys,os,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../tools')); import sound as S
v=json.load(open('voice.json')); s=v['voice']; SR=S.SR; rng=np.random.default_rng(30)
c=[[.02,'whoosh',{'len':.35}],[.45,'stamp'],[s[1]-.12,'whoosh',{'len':.4}],[s[2]-.12,'whoosh',{'len':.35}],[s[3]-.12,'whoosh',{'len':.35}],
   [s[4]-.12,'whoosh',{'len':.35}],[s[4]+.35,'stamp'],[s[5]-.15,'whoosh',{'len':.45}],[s[6]-.1,'chime'],[v['end']-1.6,'swell',{'len':1.4}]]
x=S.build({'dur':v['end'],'bed':'night','bed_db':-30,'cues':c})
def add(t,y,g):
    i=int(t*SR); n=min(len(y),len(x)-i)
    if n>0: x[i:i+n]+=g*y[:n,None]
def boom():
    t=np.arange(int(.9*SR))/SR; low=np.sin(2*np.pi*(55+30*np.exp(-t*8))*t)*np.exp(-t*5)
    cr=np.zeros_like(t)
    for k in rng.integers(int(.08*SR),int(.85*SR),40): cr[k:k+60]+=rng.normal(0,1,60)*np.exp(-np.arange(60)/12)
    return low*0.9+cr*0.25*np.exp(-t*2)
ts=np.arange(0.3,v['end']-1,1.35); ts=ts+rng.uniform(-.3,.3,len(ts))
for t in ts: add(float(t),boom(),.10)
S.write('foley.wav',x)
