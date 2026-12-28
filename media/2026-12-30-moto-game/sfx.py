# engines, wind, crash and finish chime, all synthesised. No music.
import json,sys,numpy as np
sys.path.insert(0,'../../tools'); import sound as S
from scipy.signal import butter,sosfilt
D=json.load(open('voice.json'))['end'];SR=S.SR;N=int(D*SR);t=np.arange(N)/SR
KO=[1.33,8.16,9.9,11.5,13.15];CR=[2.37,5.91]
CUES=[[5.3,'whoosh',{'len':.35}],[7.2,'whoosh',{'len':.3}],[9.3,'whoosh',{'len':.3}],[10.7,'whoosh',{'len':.3}],[12.35,'whoosh',{'len':.3}],[14.0,'whoosh',{'len':.35}],[15.7,'chime']]+[[k,'stamp'] for k in KO]
x=S.build({'dur':D,'bed':'none','cues':CUES})
rng=np.random.default_rng(3);nz=rng.standard_normal(N);bp=lambda lo,hi,y:sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),y);out=np.zeros(N)
for a,b,f0,f1,g in [(0,CR[0],150,185,.3),(CR[0],5.4,120,45,.12),(5.4,CR[1],170,215,.3),(CR[1],7.3,120,40,.12),(7.3,9.4,150,215,.32),(9.4,10.8,160,220,.32),(10.8,12.45,165,225,.33),(12.45,15.7,150,230,.34),(15.7,D,110,55,.10)]:
    i,j=int(a*SR),min(N,int(b*SR));n=j-i;u=np.linspace(0,1,n);f=f0+(f1-f0)*((u*2.3%1)**.7 if f1>160 else u);f=np.convolve(np.pad(f,(600,600),'edge'),np.ones(1201)/1201,'valid')[:n];ph=2*np.pi*np.cumsum(f)/SR
    y=sum(np.sin(ph*k+k*k*.7)/k**.85 for k in range(1,15));y=np.tanh(y*1.3)*(.75+.25*np.sin(ph/2))*(1+.12*nz[i:j]);fd=int(.04*SR);e=np.ones(n);e[:fd]=np.linspace(0,1,fd);e[-fd:]=np.linspace(1,0,fd);out[i:j]+=y*e*g*.5
out+=bp(300,2400,nz)*np.interp(t,[0,5,15.6,16,D],[.13,.13,.16,.04,.04])
for h in CR:
    n=int(1.5*SR);i=int(h*SR);u=np.arange(n)/SR;out[i:i+n]+=(bp(90,5000,rng.standard_normal(n))*np.exp(-u*4)*1.1+np.sin(2*np.pi*55*u)*np.exp(-u*8))*.7
for h in KO:
    n=int(.7*SR);i=int(h*SR);u=np.arange(n)/SR;out[i:i+n]+=(bp(120,3500,rng.standard_normal(n))*np.exp(-u*9)*.9+np.sin(2*np.pi*(70-30*u)*u)*np.exp(-u*12))*.6
out+=bp(2500,9000,rng.standard_normal(N))*np.interp(t,[0,9.3,9.5,15.6,16,D],[0,0,.05,.05,.03,.03])
x[:N]+=out[:len(x),None]*.55;e=int(.5*SR);x[-e:]*=np.linspace(1,0,e)[:,None];S.write('foley.wav',x)
