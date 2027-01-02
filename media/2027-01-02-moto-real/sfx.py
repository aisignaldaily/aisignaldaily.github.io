# the sound gets more real with the picture: a thin toy buzz grows into engine, wind, tyres. All synthesised, no music.
import sys,numpy as np
sys.path.insert(0,'../../tools'); import sound as S
from scipy.signal import butter,sosfilt
D=23.1;SR=S.SR;N=int(D*SR);t=np.arange(N)/SR;T0,ST,A,B,C=1.5,1.2,12.9,15.5,17.9
rng=np.random.default_rng(5);nz=rng.standard_normal(N);bp=lambda lo,hi,y:sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),y)
CUES=[[T0+i*ST,'stamp' if i in(5,8) else 'tick'] for i in range(9)]+[[A-.12,'whoosh',{'len':.3}],[B-.12,'whoosh',{'len':.3}],[C-.12,'whoosh',{'len':.35}],[C+.15,'chime']]
x=S.build({'dur':D,'bed':'none','cues':CUES})
n=np.clip((t-T0)/ST+1,0,9);real=np.where(t<A,np.floor(n)/9,1.0);real=np.convolve(np.pad(real,(2000,2000),'edge'),np.ones(4001)/4001,'valid')[:N]
seg=[(0,A,118,176),(A,B,178,205),(B,C,170,200),(C,C+.5,190,200),(C+.5,C+3.1,215,285),(C+3.1,D,240,205)]
f=np.zeros(N)
for a,b,f0,f1 in seg:
    i,j=int(a*SR),min(N,int(b*SR));u=np.linspace(0,1,j-i);f[i:j]=f0+(f1-f0)*u+ (8*np.sin(u*2*np.pi*3) if a==0 else 0)
f=np.convolve(np.pad(f,(1500,1500),'edge'),np.ones(3001)/3001,'valid')[:N]*(1+.006*np.interp(t,np.arange(0,D+1,.05),rng.standard_normal(len(np.arange(0,D+1,.05)))))
ph=2*np.pi*np.cumsum(f)/SR
toy=np.sign(np.sin(ph*1.0))*.16
eng=sum(np.sin(ph*k/2+k*k*.7)/k**.8*(1+.3*np.sin(ph/4+k)) for k in range(1,26));eng=np.tanh(eng*.9)*(.72+.28*np.sin(ph/2))*(1+.20*bp(60,900,nz)*4)
low=np.sin(ph/4)*.35+np.sin(ph/2)*.3
out=toy*(1-real)**1.3*.5+(eng*.30+low*.28)*real**1.1
out+=bp(250,2600,nz)*np.interp(t,[0,T0,A,C,D],[.0,.01,.16,.18,.20])+bp(60,240,rng.standard_normal(N))*real*.22
def hit(h,l,lo,hi,a,thud=0):
    m=int(l*SR);i=int(h*SR);m=min(m,N-i);u=np.arange(m)/SR;out[i:i+m]+=bp(lo,hi,rng.standard_normal(m))*np.exp(-u*5/l)*a+np.sin(2*np.pi*(72-25*u)*u)*np.exp(-u*9)*thud
# chain: rattle while it swings, crack when it lands
h=A+20/30
for k in range(26): hit(h+.02+k*.017+rng.uniform(0,.008),.05,2500,9500,.20*(k/26+.3))
hit(h+.24,.7,300,7500,1.0,.9);hit(h+.5,1.1,200,5000,.45,.3)
h=B+14/30;hit(h,.25,200,900,.5,.4);hit(h+.5,.2,90,500,.5,.5);hit(h+.95,.9,150,5500,.9,.8);hit(h+1.3,.8,300,6000,.4)
i=int((C+.47)*SR);m=int(2.6*SR);u=np.arange(m)/SR;out[i:i+m]+=bp(900,7500,rng.standard_normal(m))*np.minimum(u/.08,1)*np.exp(-u*.9)*.34     # nitro
out+=bp(2500,9000,rng.standard_normal(N))*np.interp(t,[0,C-.05,C+.1,D],[0,0,.07,.07])      # rain
e=int(.35*SR);x[:N]+=out[:len(x),None]*.55;x[-e:]*=np.linspace(1,0,e)[:,None];S.write('foley.wav',x)
