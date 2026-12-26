# foley for the reel: sound.py cues + our own bubbles, drop and light-switch ticks (synthesised, 0 credits)
import json,sys,numpy as np,soundfile as sf
sys.path.insert(0,'../../../tools'); import sound as S
v=json.load(open('voice.json')); s=v['voice']; SR=S.SR
c=[[.02,'whoosh',{'len':.4}],[2.0,'whoosh',{'len':.35}],[2.5,'stamp'],[s[1]-.12,'whoosh',{'len':.45}],[s[2]-.12,'whoosh',{'len':.35}],[s[2]+.35,'pop'],[s[3]-.15,'whoosh',{'len':.35}],[s[4]-.15,'whoosh',{'len':.3}],[s[5]-.12,'whoosh',{'len':.4}],[s[5]+.5,'pop_hi'],[s[6]-.15,'whoosh',{'len':.35}],[s[6]+.95,'whoosh',{'len':.3}],[s[7]-.15,'whoosh',{'len':.4}],[s[8]-.15,'whoosh',{'len':.35}],[s[8]+.9,'tick'],[s[9]-.12,'whoosh',{'len':.4}],[s[9]+.1,'pop_hi'],[s[9]+.9,'chime']]
x=S.build({'dur':v['end'],'bed':'night','bed_db':-30,'cues':c})
def add(t,y,g):
    i=int(t*SR); n=min(len(y),len(x)-i); x[i:i+n]+=g*y[:n,None]
def chirp(f0,f1,d,k=9): t=np.arange(int(d*SR))/SR; f=f0*(f1/f0)**(t/d); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-k*t/d)*np.minimum(1,t/.004)
for dt,f in ((0,190),(.13,250),(.24,170),(.62,210),(.72,280),(.86,180),(1.0,300)): add(s[4]-.05+dt,chirp(f,f*2.3,.12,4),.32)
for i in range(22): add(s[1]+.35+1.25*(i/21)**.8,chirp(1500+i*90,1500+i*90,.05,7),.05+.004*i)
for f in (523,659,784,1047): add(s[1]+1.55,chirp(f,f,1.6,6),.07)
drop=s[7]+.12
add(drop,chirp(620,1500,.09,5),.5); add(drop+.14,chirp(820,2000,.07,5),.28); add(drop+.3,chirp(500,1100,.08,5),.16)
S.write('foley.wav',x)
