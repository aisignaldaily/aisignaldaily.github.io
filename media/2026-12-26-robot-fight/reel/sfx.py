# synthesised metal hits at the real collision times, tread rumble, falling floor, crowd-free. No music.
import json,sys,numpy as np,soundfile as sf
sys.path.insert(0,'../../../tools'); import sound as S
from scipy.signal import butter,sosfilt
D=json.load(open('voice.json'))['end'];SR=S.SR;N=int(D*SR);t=np.arange(N)/SR
x=S.build({'dur':D,'bed':'none','cues':[[2.1,'whoosh',{'len':.35}],[6.4,'whoosh',{'len':.4}],[7.45,'swell'],[9.75,'chime'],[11.1,'whoosh',{'len':.35}],[12.1,'pop_hi'],[13.4,'whoosh',{'len':.4}],[16.1,'whoosh',{'len':.35}],[18.25,'whoosh',{'len':.8}],[19.4,'whoosh',{'len':.3}],[21.45,'stamp'],[22.5,'pop_hi'],[26.1,'whoosh',{'len':.35}],[26.4,'pop_hi']]})
rng=np.random.default_rng(5);bp=lambda lo,hi,y:sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),y);out=np.zeros(N)
def hit(at,v):
    n=int(.6*SR);u=np.arange(n)/SR;g=min(1,.25+v/22);y=np.sin(2*np.pi*(70*u+25*(1-np.exp(-u*30))/3))*np.exp(-u*11)*1.1
    for f,a in((523,.3),(1187,.2),(1893,.14),(2760,.09)):y+=a*np.sin(2*np.pi*f*u)*np.exp(-u*(14+f/200))
    y+=bp(600,6000,rng.standard_normal(n))*np.exp(-u*45)*.8;i=int(at*SR);m=min(n,N-i);out[i:i+m]+=y[:m]*g*.55
import subprocess
H={s:json.loads(subprocess.check_output(['node','-e',f"const p='../';const {{fight}}=require(p+'engine.js');console.log(JSON.stringify(fight(require(p+'robot_a.js').brain,require(p+'robot_b.js').brain,{s},true).hits))"])) for s in(1,79,3)}
hit(.5,25)
for a,v in H[1]:
    if 2.45<a<6.7: hit(2.2+a-2.45,v)
for a,v in H[79]:
    if 5<a<10.1: hit(13.5+(a-5)/1.9,v*.7)
    if 10.3<a<13.5: hit(16.2+a-10.3,v)
for a,v in H[3]:
    if 8.45<a<11.4: hit(19.5+a-8.45,v*.5)
hit(19.1,14)
r=bp(45,260,rng.standard_normal(N))*(.7+.3*np.sign(np.sin(2*np.pi*17*t)));out+=r*np.interp(t,[0,.5,2.2,6.4,6.6,11.1,11.3,13.4,13.6,18.2,18.4,19.5,22.4,22.6,D],[.5,.3,.35,.35,.08,.08,.16,.2,.5,.6,.35,.4,.35,.08,.08])*.5
for k in range(26):   # floor blocks breaking away
    at=13.6+rng.random()*8.6
    if 18.6<at<19.5: continue
    n=int(.25*SR);u=np.arange(n)/SR;i=int(at*SR);out[i:i+n]+=bp(180,1400,rng.standard_normal(n))*np.exp(-u*22)*.35
air=bp(200,1800,rng.standard_normal(N));out+=air*.018
x[:N]+=out[:len(x),None]*.6;e=int(.5*SR);x[-e:]*=np.linspace(1,0,e)[:,None];S.write('foley.wav',x)
