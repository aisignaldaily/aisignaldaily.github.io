# all sound made with code: one landing sound per world, whooshes, a soft wind bed. No music.
import sys,numpy as np; sys.path.insert(0,'../../tools'); import sound as S
from scipy.signal import butter,sosfilt
SR=S.SR;D=23.1;N=int(D*SR);T=[.3+1.5*k for k in range(12)];PB=T[11]+1.15;LA=PB+1.25
rng=np.random.default_rng(5);L=np.zeros(N)
bp=lambda lo,hi,y:sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),y)
def put(a,y,g=1):
    i=int(a*SR);k=min(len(y),N-i)
    if k>0:L[i:i+k]+=y[:k]*g
def u(d):return np.arange(int(d*SR))/SR
def tone(f,d,dec,h=(1,.35,.12)):
    t=u(d);return sum(a*np.sin(2*np.pi*f*(i+1)*t) for i,a in enumerate(h))*np.exp(-t*dec)*np.minimum(1,t/.003)
def nz(d,lo,hi,dec):
    t=u(d);return bp(lo,hi,rng.standard_normal(len(t)))*np.exp(-t*dec)
n=rng.standard_normal(N);t=np.arange(N)/SR;L+=bp(140,800,n)*(.05+.015*np.sin(t*.8))
SC=[0,2,4,7,9,12,14,16,19,21,24,28]                       # each bounce a step higher: the pull to the end
for k,a in enumerate(T):
    x=u(.3);put(a,np.sin(2*np.pi*(62*x+28*(1-np.exp(-x*26))/26*4))*np.exp(-x*13),.62)     # thud
    put(a,tone(329.6*2**(SC[k]/12),.9,5.5),.20);put(a+.06,tone(659.3*2**(SC[k]/12),.7,7),.07)   # glassy ping
    for j in range(9):put(a+.08+j*.032,tone(700+90*j+40*k,.09,42,(1,.2)),.045)            # world popping up
    if k<11:
        x=u(.5);w=bp(300,2200,rng.standard_normal(len(x)))*np.sin(np.pi*x/.5)**2;put(a+.92,w,.16)
    if k==0:continue
t2=lambda k:T[k]+.2
for j in range(3):put(t2(1)+j*.17,tone(2600+300*(j%2),.09,30),.035)                       # birds
put(t2(2),nz(.9,500,2500,3),.10);put(t2(3),nz(1.0,300,1400,2.4)*np.sin(np.pi*np.minimum(1,u(1.0)/.9)),.30)   # sand, wave
put(t2(4),nz(.8,2500,7000,4),.07)
for j in range(5):put(t2(5)+j*.15,tone(2093,.25,14,(1,.5,.3)),.03)                        # sleigh bells
x=u(1.0);put(t2(6),bp(40,180,rng.standard_normal(len(x)))*np.exp(-x*2),1.0);put(t2(6),nz(.9,1500,5000,4),.06)
for j,f in enumerate([880,1175,1319,1760]):put(t2(7)+j*.11,tone(f,.5,8),.045)
for j in range(7):x=u(.1);put(t2(8)+j*.12,np.sin(2*np.pi*(380+70*j+900*x)*x)*np.exp(-x*25),.11)   # bubbles
x=u(.9);put(t2(9),np.tanh(3*np.sin(2*np.pi*(90+60*x)*x))*np.exp(-x*2.6),.07)              # traffic hum
for j,f in enumerate([1319,1568,1976,2637]):put(t2(10)+j*.13,tone(f,.6,6),.04)
for j in range(3):put(t2(11)+j*.16,tone([880,1108,1480][j],.12,18,(1,.6)),.07)            # Bit says hi
x=u(2.0);put(PB,bp(120,1500,rng.standard_normal(len(x)))*np.sin(np.pi*x/2)**2,.34)        # pull back
x=u(1.5);put(LA,bp(600,4000,rng.standard_normal(len(x)))*np.sin(np.pi*x/1.5)**2,.20)
for j,f in enumerate([329.6,415.3,493.9,659.3,830.6]):put(PB+1.95+j*.07,tone(f,1.9,2.2),.075)
e=int(.25*SR);L[-e:]*=np.linspace(1,.0,e)
R=np.roll(L,int(.007*SR))*.96;y=np.stack([L,R],1);y=np.tanh(y*1.4)/1.4;k=int(.9*SR);o=np.zeros(k);a0=int(.25*SR)                            # .9 s opening: one landing, a city bursts up, then the run starts
q=u(.3);o[a0:a0+len(q)]+=np.sin(2*np.pi*(62*q+28*(1-np.exp(-q*26))/26*4))*np.exp(-q*13)*.7
for g,f in enumerate([659.3,830.6,987.8]):y0=tone(f,.6,5);e0=a0+int(g*.05*SR);y0=y0[:k-e0];o[e0:e0+len(y0)]+=y0*.1
for j in range(9):y0=tone(900+110*j,.09,40,(1,.2));e0=a0+int((.06+j*.03)*SR);y0=y0[:k-e0];o[e0:e0+len(y0)]+=y0*.05
o+=bp(300,2600,rng.standard_normal(k))*np.interp(np.arange(k)/SR,[0,.2,.3,.6,.85,.9],[.05,.16,.03,.03,.2,.05])
y=y[int(.2*SR):];o=np.tanh(o*1.4)/1.4;y=np.concatenate([np.stack([o,o],1),y]);S.write('foley.wav',y)
