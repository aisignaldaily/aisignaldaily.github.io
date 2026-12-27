# engine that grows up with the picture: toy putt-putt -> sport bike; wind, tunnel echo, rain. All synthesised, no music.
import json,sys,numpy as np,soundfile as sf
sys.path.insert(0,'../../../tools'); import sound as S
from scipy.signal import butter,sosfilt
v=json.load(open('voice.json')); s=v['voice']; D=v['end']; SR=S.SR; N=int(D*SR); t=np.arange(N)/SR
x=S.build({'dur':D,'bed':'none','cues':[[3.25,'whoosh',{'len':.4}],[3.92,'whoosh',{'len':.35}],[6.82,'whoosh',{'len':.4}],[9.92,'whoosh',{'len':.35}],[12.92,'whoosh',{'len':.4}],[16.02,'whoosh',{'len':.4}],[19.0,'whoosh',{'len':.8}],[19.35,'stamp'],[22.88,'whoosh',{'len':.35}],[25.45,'whoosh',{'len':.35}],[s[8]+.1,'pop_hi'],[s[8]+1.2,'chime']]})
rng=np.random.default_rng(3); noise=rng.standard_normal(N)
bp=lambda lo,hi,y:sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),y)
seg=[(0,3.95,55,75,.22,2),(3.95,6.85,70,105,.24,8),(6.85,9.95,85,120,.24,10),(9.95,12.95,90,150,.26,12),(12.95,16.05,110,205,.3,16),(16.05,19.8,130,215,.32,16),(19.8,22.9,120,150,.14,12),(22.9,25.5,150,215,.32,16),(25.5,D,130,190,.24,14)]
out=np.zeros(N)
for a,b,f0,f1,g,nh in seg:
    i,j=int(a*SR),min(N,int(b*SR)); n=j-i; u=np.linspace(0,1,n)
    f=f0+(f1-f0)*(u*2.2%1)**.7 if f1>140 else f0+(f1-f0)*u   # gear shifts on the fast ones
    f=np.convolve(np.pad(f,(600,600),'edge'),np.ones(1201)/1201,'valid')[:n]; ph=2*np.pi*np.cumsum(f)/SR
    y=sum(np.sin(ph*k+k*k*.7)/k**.85 for k in range(1,nh+1)); y=np.tanh(y*1.3)*(.75+.25*np.sin(ph/2)); y=y*(1+.12*noise[i:j])
    if nh==2: y=np.sign(np.sin(ph))*.6*(np.sin(ph/8)>-.2)       # toy version
    fd=int(.04*SR); e=np.ones(n); e[:fd]=np.linspace(0,1,fd); e[-fd:]=np.linspace(1,0,fd); out[i:j]+=y*e*g*.5
wind=bp(300,2400,noise); w=np.interp(t,[0,3.9,4,6.8,7,12.9,13.2,19.8,D],[0,0,.03,.03,.06,.07,.16,.17,.13]); out+=wind*w
rain=bp(2500,9000,rng.standard_normal(N)); out+=rain*np.interp(t,[0,19.4,19.9,D],[0,0,.07,.06])
i,j=int(17.0*SR),int(19.7*SR); d=int(.09*SR); wet=out.copy(); 
for k in range(1,5): wet[d*k:]+=out[:-d*k]*.45**k
out[i:j]=wet[i:j]
x[:N]+=out[:len(x),None]*.55; e=int(.5*SR); x[-e:]*=np.linspace(1,0,e)[:,None]; S.write('foley.wav',x)
