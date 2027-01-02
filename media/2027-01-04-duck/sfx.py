# dull empty room, then a storm at sea, wind, slaps of water, and two squeaks. All made in code, no music.
import sys,numpy as np
sys.path.insert(0,'../../tools');import sound as S
from scipy.signal import butter,sosfilt
SR=S.SR;D=427/24;N=int(D*SR);t=np.arange(N)/SR;cut=40/24;rng=np.random.default_rng(3);L=np.zeros(N)
bp=lambda lo,hi,y:sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),y)
n=lambda k=N:rng.standard_normal(k)
on=np.interp(t,[0,cut-.02,cut+.05,3.66,3.70,9.0,9.08,10.86,10.90,12.67,13.4,D],[0,0,1,1,.04,.04,.9,.9,.05,.05,1,1]);room=1-on
L+=room*(bp(70,220,n())*.16+np.sin(2*np.pi*60*t)*.02)
sw=.55+.45*np.sin(2*np.pi*t/3.1+.6);L+=on*(bp(60,420,n())*(.75*sw+.25)+bp(400,3200,n())*(.20*sw**2+.05)+bp(300,900,n())*.09*(1+np.sin(t*2.1)))
def put(a,y):
    i=int(a*SR);k=min(len(y),N-i);L[i:i+k]+=y[:k]
def splash(a,g):
    u=np.arange(int(.9*SR))/SR;put(a,(bp(250,5200,n(len(u)))*np.exp(-u*5)+bp(50,200,n(len(u)))*np.exp(-u*9)*1.5)*g)
for a,g in((cut,.95),(9.04,.8),(13.4,.9),(14.5,.4),(15.9,.45),(16.9,.3)):splash(a,g)
def squeak(a,g):
    u=np.arange(int(.30*SR))/SR;f=np.interp(u,[0,.05,.16,.30],[900,1750,1450,820]);p=2*np.pi*np.cumsum(f)/SR;y=(np.sin(p)+.45*np.sin(2*p)+.25*np.sin(3*p))*np.interp(u,[0,.015,.2,.30],[0,1,.7,0]);put(a,y*g)
squeak(cut+.10,.34);squeak(cut+.42,.22);squeak(13.5,.30);squeak(17.0,.24)
for j in range(21):                                                   # soft key taps under the code
    u=np.arange(int(.03*SR))/SR;put(3.72+j*.098+rng.uniform(0,.03),bp(1500,6000,n(len(u)))*np.exp(-u*160)*.5)
for a in(5.875,6.958,8.042):
    u=np.arange(int(.12*SR))/SR;put(a,np.sin(2*np.pi*520*u)*np.exp(-u*38)*.22)
u=np.arange(int(.85*SR))/SR;put(12.67,bp(300,3000,n(len(u)))*np.sin(np.pi*u/.85)*.3)
u=np.arange(int(.5*SR))/SR;put(cut-.45,bp(300,3000,n(len(u)))*(u/.5)**3*.35)
L=np.tanh(L*1.1);R=np.roll(L,int(.011*SR))*.95;S.write('foley.wav',np.stack([L,R],1))
