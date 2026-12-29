# synthesised sound only, no music: wind above the clouds, whooshes, stamps on numbers, one sound per island
import json,sys,numpy as np
sys.path.insert(0,'../../tools'); import sound as S
from scipy.signal import butter,sosfilt
D=json.load(open('voice.json'))['end'];SR=S.SR;N=int(D*SR);t=np.arange(N)/SR
V=json.load(open('voice.json'));T=V['T'];K=V['K'];T0=T[1:8];NUM=V['num'];hk,ec,al,fa=K['hack'],K['eclipse'],K['aliens'],K['family']
C=[[a-.33,'whoosh',{'len':.55}] for a in T0]+[[a,'stamp'] for a in NUM]+[[.05,'stamp'],[ec+.35,'swell']]+[x for a in V['flip'] for x in ([a,'whoosh',{'len':.5}],[a+.38,'chime'])]
C+=[[K['heat']+.5+.33*i,'pop'] for i in range(3)]+[[K['robot']+.55+.87*i,'pop_hi'] for i in range(3)]+[[fa+.45,'ring'],[fa+1.5,'ring']]
x=S.build({'dur':D,'bed':'none','cues':sorted(C,key=lambda c:c[0])})
rng=np.random.default_rng(3);nz=rng.standard_normal(N);bp=lambda lo,hi,y:sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),y);out=np.zeros(N)
out+=bp(150,900,nz)*(.10+.03*np.sin(t*.9))                                   # wind
def put(a,y):
    i=int(a*SR);k=min(len(y),N-i);out[i:i+k]+=y[:k]
u=np.arange(int(1.6*SR))/SR;b=((u*7)%1<.5);put(hk+.55,np.sin(2*np.pi*np.where(b,880,660)*u)*np.exp(-u*1.6)*.12)   # alarm
u=np.arange(int(2.4*SR))/SR;put(ec+.1,(np.sin(2*np.pi*55*u)+.6*np.sin(2*np.pi*82.5*u))*np.sin(np.pi*u/2.4)*.22)   # eclipse drone
u=np.arange(int(2.1*SR))/SR;f=420+160*np.sin(2*np.pi*5.5*u);put(al+.1,np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*u/2.1)*.10)   # ufo
x[:N]+=out[:len(x),None]*.55;e=int(.5*SR);x[-e:]*=np.linspace(1,0,e)[:,None];S.write('foley.wav',x)
