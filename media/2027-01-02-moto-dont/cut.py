# picks the frames in order and does the before/after wipe (same curve as over.html)
import os,glob
from PIL import Image
R='/home/claude/aisignaldaily.github.io/media/';F=R+'2027-01-02-moto-dont/f/';O='/tmp/seq2/';os.makedirs(O,exist_ok=True);n=0
def put(p):
    global n
    q=O+'%04d.jpg'%n
    if os.path.lexists(q):os.remove(q)
    os.symlink(p,q);n+=1
G=R+'2027-01-02-moto-dont/r2/f/'
for i in range(12,139):                       # the hit plays at half speed, each frame is held twice
    put(G+'gchain_%04d.jpg'%i)
    if 65<=i<79:
        q=O+'%04d.jpg'%n
        if os.path.lexists(q):os.remove(q)
        Image.open(G+'gchain_%04d.jpg'%i).save(q,quality=93);n+=1
for i in range(11,107):put(G+'gtire_%04d.jpg'%i)
for i in range(8,92):put(G+'gnitro_%04d.jpg'%i)
io=lambda v:(lambda v:v*v*(3-2*v))(max(0,min(1,v)))
for i in range(138):
    u=i/30;x=1080
    if u>1.7:x=1080-1050*io((u-1.7)/.8)
    if u>2.8:x=30+620*io((u-2.8)/.45)
    if u>3.5:x=650-700*io((u-3.5)/.6)
    x=int(max(0,min(1080,x)));a=Image.open(G+'bnew_%04d.jpg'%i)
    if x>0:a.paste(Image.open(F+'bold_%04d.jpg'%i).crop((0,0,x,1920)),(0,0))
    q=O+'%04d.jpg'%n
    if os.path.lexists(q):os.remove(q)
    a.save(q,quality=93);n+=1
for i in range(14,204):put(R+'2027-01-02-moto-real/f/city_%04d.jpg'%i)
print(n)
