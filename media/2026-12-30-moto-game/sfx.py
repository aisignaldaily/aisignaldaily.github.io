# engines, wind, crash and finish chime, all synthesised. No music.
import json,sys,numpy as np
sys.path.insert(0,'../../tools'); import sound as S
from scipy.signal import butter,sosfilt
D=json.load(open('voice.json'))['end'];SR=S.SR;N=int(D*SR);t=np.arange(N)/SR
x=S.build({'dur':D,'bed':'none','cues':[[3.2,'whoosh',{'len':.35}],[3.9,'pop_hi'],[6.4,'whoosh',{'len':.35}],[7.15,'whoosh',{'len':.3}],[7.85,'whoosh',{'len':.3}],[8.6,'whoosh',{'len':.3}],[10.9,'whoosh',{'len':.35}],[13.8,'swell'],[15.45,'stamp'],[15.6,'chime'],[18.2,'whoosh',{'len':.35}],[18.5,'pop_hi']]})
rng=np.random.default_rng(3);nz=rng.standard_normal(N);bp=lambda lo,hi,y:sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),y);out=np.zeros(N)
for a,b,f0,f1,g in [(0,3.3,150,215,.3),(3.3,4.2,60,66,.14),(4.2,6.5,75,170,.28),(6.5,8.7,140,215,.3),(8.7,9.1,190,210,.3),(9.1,10.9,120,40,.12),(11,15.5,150,220,.34),(15.5,18.3,110,55,.12),(18.3,D,140,205,.22)]:
    i,j=int(a*SR),min(N,int(b*SR));n=j-i;u=np.linspace(0,1,n);f=f0+(f1-f0)*((u*2.3%1)**.7 if f1>160 else u);f=np.convolve(np.pad(f,(600,600),'edge'),np.ones(1201)/1201,'valid')[:n];ph=2*np.pi*np.cumsum(f)/SR
    y=sum(np.sin(ph*k+k*k*.7)/k**.85 for k in range(1,15));y=np.tanh(y*1.3)*(.75+.25*np.sin(ph/2))*(1+.12*nz[i:j]);fd=int(.04*SR);e=np.ones(n);e[:fd]=np.linspace(0,1,fd);e[-fd:]=np.linspace(1,0,fd);out[i:j]+=y*e*g*.5
out+=bp(300,2400,nz)*np.interp(t,[0,3.2,3.4,4.5,6.5,9,10,11,15.4,15.7,18.3,D],[.15,.15,.02,.05,.14,.15,.03,.15,.17,.04,.1,.1])
n=int(1.5*SR);i=int(9.15*SR);u=np.arange(n)/SR;out[i:i+n]+=(bp(90,5000,rng.standard_normal(n))*np.exp(-u*4)*1.1+np.sin(2*np.pi*55*u)*np.exp(-u*8))*.7
out+=bp(2500,9000,rng.standard_normal(N))*np.interp(t,[0,.1,3.2,3.3,7.9,8,D],[.04,.05,.05,0,0,.05,.05])
x[:N]+=out[:len(x),None]*.55;e=int(.5*SR);x[-e:]*=np.linspace(1,0,e)[:,None];S.write('foley.wav',x)
