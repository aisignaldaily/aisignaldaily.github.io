# picks the frames in order and does the before/after wipe (same curve as over.html)
import os,glob
from PIL import Image
R='/home/claude/aisignaldaily.github.io/media/';F=R+'2027-01-02-moto-dont/f/';O='/tmp/seq2/';os.makedirs(O,exist_ok=True);n=0
def put(p):
    global n
    q=O+'%04d.jpg'%n
    if os.path.lexists(q):os.remove(q)
    os.symlink(p,q);n+=1
for i in range(6,132):put(F+'gchain_%04d.jpg'%i)
for i in range(96):put(F+'gtire_%04d.jpg'%i)
for i in range(84):put(F+'gnitro_%04d.jpg'%i)
io=lambda v:(lambda v:v*v*(3-2*v))(max(0,min(1,v)))
for i in range(138):
    u=i/30;x=1080
    if u>1.35:x=1080-1050*io((u-1.35)/.8)
    if u>2.45:x=30+620*io((u-2.45)/.5)
    if u>3.2:x=650-700*io((u-3.2)/.6)
    x=int(max(0,min(1080,x)));a=Image.open(F+'bnew_%04d.jpg'%i)
    if x>0:a.paste(Image.open(F+'bold_%04d.jpg'%i).crop((0,0,x,1920)),(0,0))
    q=O+'%04d.jpg'%n
    if os.path.lexists(q):os.remove(q)
    a.save(q,quality=93);n+=1
for i in range(204):put(R+'2027-01-02-moto-real/f/city_%04d.jpg'%i)
print(n)
