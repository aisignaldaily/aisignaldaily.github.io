# finds broken frames (black tiles / jumps against both neighbours)
import sys,json,numpy as np
V=json.load(open('voice.json'));NF=round(V['end']*30);e0,e1=[round(x*30) for x in (V['K']['eclipse'],V['K']['aliens'])]
from PIL import Image
L=[np.asarray(Image.open(f'f/{i:04d}.jpg').convert('RGB').resize((54,96),0)).astype(int) for i in range(NF)];b=[]
for i,a in enumerate(L):
    blk=(a.sum(2)<6).mean(); d=lambda j:np.abs(a-L[j]).mean() if 0<=j<NF else 0
    e=np.abs(L[i-1]-L[i+1]).mean() if 0<i<NF-1 else 99
    if (0<i<NF-1 and min(d(i-1),d(i+1))>18 and min(d(i-1),d(i+1))>1.6*e) or (blk>.12 and not e0-12<i<e1+12): b.append(i)
print(b)
if len(sys.argv)>1:
    import os
    [os.remove(f'f/{i:04d}.jpg') for i in b]
