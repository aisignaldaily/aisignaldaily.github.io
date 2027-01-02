# link frames into /tmp/seq9: 9 stages, then a matched all-off / all-on wipe, then the city
import os,glob
from PIL import Image
O='/tmp/seq9/';os.makedirs(O,exist_ok=True)
for f in glob.glob(O+'*'):os.remove(f)
here=os.path.dirname(os.path.abspath(__file__));F,Z=here+'/f/a_%04d.jpg',here+'/r2/f/%s_%04d.jpg';n=0
def put(p):
    global n;os.symlink(p,O+'%04d.jpg'%n);n+=1
def split(a,b,x):                                     # left of x = a (finished), right = b (plain)
    global n
    A,B=Image.open(a),Image.open(b);B.paste(A.crop((0,0,x,1920)),(0,0));B.save(O+'%04d.jpg'%n,quality=93);n+=1
for i in range(387):
    t=i/30
    if t<.55:put(Z%('z9',i))
    elif t<1.3:split(Z%('z9',i),F%i,int(1050-1020*(t-.55)/.75))
    else:put(F%i)
for i in range(132):
    k=285+i;on=F%k if 333<=k<387 else Z%('z9',k);u=i/30
    if u<1.7:put(Z%('z0',k))
    elif u<2.9:split(on,Z%('z0',k),int(30+1020*(u-1.7)/1.2))
    else:put(on)
for i in range(126):put(Z%('city',i+2))
print(n)
