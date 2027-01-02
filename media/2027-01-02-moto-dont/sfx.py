# the sound gets more real with the picture: a thin toy buzz grows into engine, wind, tyres. All synthesised, no music.
import sys,numpy as np
sys.path.insert(0,'../../tools'); import sound as S
from scipy.signal import butter,sosfilt
D=21.633;SR=S.SR;N=int(D*SR);t=np.arange(N)/SR;A,B,C,E0=4.7,7.9,10.7,15.3
rng=np.random.default_rng(5);nz=rng.standard_normal(N);bp=lambda lo,hi,y:sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),y)
CUES=[[.68,'chime'],[2.74,'stamp'],[A-.12,'whoosh',{'len':.3}],[A+.34,'chime'],[B-.12,'whoosh',{'len':.3}],[B+.5,'chime'],[C-.12,'whoosh',{'len':.3}],[C+1.7,'whoosh',{'len':.8}],[C+2.8,'whoosh',{'len':.45}],[C+3.5,'whoosh',{'len':.55}],[E0-.1,'whoosh',{'len':.35}],[E0+.05,'stamp'],[18.4,'stamp']]
x=S.build({'dur':D,'bed':'none','cues':CUES})
real=np.ones(N)
seg=[(0,A,165,195),(A,B,172,200),(B,B+1.0,170,182),(B+1.0,C,205,285),(C,E0,160,205),(E0,E0+.5,190,200),(E0+.5,E0+3.1,215,285),(E0+3.1,D,240,205)]
f=np.zeros(N)
for a,b,f0,f1 in seg:
    i,j=int(a*SR),min(N,int(b*SR));u=np.linspace(0,1,j-i);f[i:j]=f0+(f1-f0)*u
f=np.convolve(np.pad(f,(1500,1500),'edge'),np.ones(3001)/3001,'valid')[:N]*(1+.006*np.interp(t,np.arange(0,D+1,.05),rng.standard_normal(len(np.arange(0,D+1,.05)))))
ph=2*np.pi*np.cumsum(f)/SR
toy=np.sign(np.sin(ph*1.0))*.16
eng=sum(np.sin(ph*k/2+k*k*.7)/k**.8*(1+.3*np.sin(ph/4+k)) for k in range(1,26));eng=np.tanh(eng*.9)*(.72+.28*np.sin(ph/2))*(1+.20*bp(60,900,nz)*4)
low=np.sin(ph/4)*.35+np.sin(ph/2)*.3
out=toy*(1-real)**1.3*.5+(eng*.30+low*.28)*real**1.1
out+=bp(250,2600,nz)*np.interp(t,[0,A,C,D],[.16,.16,.16,.20])+bp(60,240,rng.standard_normal(N))*real*.22
def hit(h,l,lo,hi,a,thud=0):
    m=int(l*SR);i=int(h*SR);m=min(m,N-i);u=np.arange(m)/SR;out[i:i+m]+=bp(lo,hi,rng.standard_normal(m))*np.exp(-u*5/l)*a+np.sin(2*np.pi*(72-25*u)*u)*np.exp(-u*9)*thud
h=1.67
for k in range(26): hit(h+.02+k*.012+rng.uniform(0,.006),.05,2500,9500,.22*(k/26+.3))
for k in range(12): hit(.66+k*.03+rng.uniform(0,.01),.05,2500,9500,.12)
hit(1.92,.7,300,7500,1.9,1.7);hit(2.3,1.1,200,5000,.5,.3)
h=A+1.03;hit(h,.25,200,900,.5,.4);hit(h+.42,.2,90,500,.4,.5);hit(A+1.75,.9,150,5500,1.7,1.5);hit(A+2.35,.6,300,6000,.35)
for s0 in(B+1.0,E0+.47):
    i=int(s0*SR);m=min(int(2.4*SR),N-i);u=np.arange(m)/SR;out[i:i+m]+=bp(900,7500,rng.standard_normal(m))*np.minimum(u/.08,1)*np.exp(-u*1.1)*.34
out+=bp(2500,9000,rng.standard_normal(N))*np.interp(t,[0,B-.05,B+.1,C-.1,C,E0-.05,E0+.1,D],[0,0,.07,.07,0,0,.07,.07])      # rain
e=int(.35*SR);x[:N]+=out[:len(x),None]*.55;x[-e:]*=np.linspace(1,0,e)[:,None];S.write('foley.wav',x)
