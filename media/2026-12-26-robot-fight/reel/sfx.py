# synthesised metal hits at the real collision times, tread rumble, falling floor, crowd-free. No music.
import json,sys,numpy as np,soundfile as sf
sys.path.insert(0,'../../../tools'); import sound as S
from scipy.signal import butter,sosfilt
D=json.load(open('voice.json'))['end'];SR=S.SR;N=int(D*SR);t=np.arange(N)/SR
x=S.build({'dur':D,'bed':'none','cues':[[2.5,'whoosh',{'len':.35}],[6.2,'whoosh',{'len':.35}],[6.85,'swell'],[8.9,'chime'],[9.7,'whoosh',{'len':.35}],[10.3,'pop_hi'],[11.6,'whoosh',{'len':.4}],[14.0,'whoosh',{'len':.35}],[15.4,'whoosh',{'len':.8}],[17.2,'whoosh',{'len':.3}],[18.45,'stamp'],[21.4,'whoosh',{'len':1.2}],[23.6,'whoosh',{'len':.35}],[24.5,'pop_hi']]})
rng=np.random.default_rng(5);bp=lambda lo,hi,y:sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),y);out=np.zeros(N)
def hit(at,v):
    n=int(.6*SR);u=np.arange(n)/SR;g=min(1,.25+v/22);y=np.sin(2*np.pi*(70*u+25*(1-np.exp(-u*30))/3))*np.exp(-u*11)*1.1
    for f,a in((523,.3),(1187,.2),(1893,.14),(2760,.09)):y+=a*np.sin(2*np.pi*f*u)*np.exp(-u*(14+f/200))
    y+=bp(600,6000,rng.standard_normal(n))*np.exp(-u*45)*.8;i=int(at*SR);m=min(n,N-i);out[i:i+m]+=y[:m]*g*.55
import subprocess
H={s:json.loads(subprocess.check_output(['node','-e',f"const p='../';const {{fight}}=require(p+'engine.js');console.log(JSON.stringify(fight(require(p+'robot_a.js').brain,require(p+'robot_b.js').brain,{s},true).hits))"])) for s in(1,79,3)}
hit(.5,25)
for a,v in H[79]:
    if 5.2<a<10.3: hit(11.7+(a-5.2)/1.9,v*.7)
    if 4.95<a<9.5: hit(2.6+(a-4.95)/1.25,v)
    if 11.0<a<14: hit(14.1+a-11.0,v)
for a,v in H[3]:
    if 8.0<a<11.5: hit(17.3+a-8.0,v*.5)
hit(16.2,14); hit(22.7,12)
r=bp(45,260,rng.standard_normal(N))*(.7+.3*np.sign(np.sin(2*np.pi*17*t)));out+=r*np.interp(t,[0,.5,2.6,6.2,6.4,9.7,9.9,11.6,11.8,15.3,15.5,17.3,20.7,20.9,23.5,23.8,D],[.5,.3,.35,.35,.08,.08,.16,.2,.5,.6,.35,.4,.35,.3,.3,.08,.08])*.5
for k in range(26):   # floor blocks breaking away
    at=(11.9 if k%4 else 3.2)+rng.random()*(5.3 if k%4 else 3)
    n=int(.25*SR);u=np.arange(n)/SR;i=int(at*SR);out[i:i+n]+=bp(180,1400,rng.standard_normal(n))*np.exp(-u*22)*.35
air=bp(200,1800,rng.standard_normal(N));out+=air*.018
x[:N]+=out[:len(x),None]*.6;e=int(.5*SR);x[-e:]*=np.linspace(1,0,e)[:,None];S.write('foley.wav',x)
