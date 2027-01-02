import numpy as np,cv2,random
from PIL import Image
P='/tmp/ph/';O='/home/claude/aisignaldaily.github.io/builds/moto-race/tex/'
def im(n): return Image.open(P+f'imp_{n}.png').convert('RGBA')
def fit(m,w=512,h=512):
    bb=m.getbbox(); m=m.crop(bb); s=min((w-10)/m.width,(h-4)/m.height); m=m.resize((int(m.width*s),int(m.height*s)),Image.LANCZOS); c=Image.new('RGBA',(w,h)); c.paste(m,((w-m.width)//2,h-m.height)); print(m.width/m.height); return c
random.seed(4)
def clump(w=1024,h=512,n=46):
    c=Image.new('RGBA',(w,h)); G=[im(k) for k in('ga','gb','gc','gd')]; G=[g.crop(g.getbbox()) for g in G]
    for i in range(n):
        g=random.choice(G[:2] if random.random()<.6 else G); hh=int(random.uniform(.45,.98)*h*(1 if g in G[:2] else .5)); ww=int(g.width*hh/g.height*random.uniform(.9,1.3)); q=g.resize((max(ww,8),hh),Image.LANCZOS).rotate(random.uniform(-9,9),expand=False,resample=Image.BICUBIC)
        if random.random()<.5:q=q.transpose(Image.FLIP_LEFT_RIGHT)
        f=random.uniform(.75,1.25);q=Image.merge('RGBA',[x.point(lambda v,f=f:min(255,int(v*f))) for x in q.split()[:3]]+[q.split()[3]])
        x=int(random.gauss(.5,.2)*w-ww/2); x=max(4,min(w-ww-4,x)); c.alpha_composite(q,(x,h-hh))
    return c
A=Image.new('RGBA',(2048,1024))
for i,k in enumerate(['b1','b2','b3','t1']): A.paste(fit(im(k)),(i*512,0))
A.paste(fit(im('t3')),(0,512)); A.paste(clump(),(512,512)); A.paste(fit(im('t2')),(1536,512))
a=np.array(A).astype('float32'); rgb=a[...,:3]; al=a[...,3]
rgb=np.clip((rgb/255)**.78*255*1.08,0,255)
m=(al>90); 
# bleed colour outwards so edges have no dark halo
w=m.astype('float32')[...,None]; acc=rgb*w; ww=w.copy()
for s in (1,2,4,8,16,32): acc+=cv2.GaussianBlur(rgb*w,(0,0),s)*.02; ww+=cv2.GaussianBlur(w[...,0],(0,0),s)[...,None]*.02
out=np.where(m[...,None],rgb,acc/np.maximum(ww,1e-6))
al2=np.clip((al-40)*1.5,0,255)
Image.fromarray(np.dstack([np.clip(out,0,255),al2]).astype('uint8')).save(O+'plants.webp',quality=82,alpha_quality=80,method=6)
bg=Image.new('RGB',A.size,(150,170,190)); q=Image.open(O+'plants.webp'); bg.paste(q,mask=q.split()[3]); bg.save('/tmp/ph/atlas.jpg')
# sky: top half, log encoded so a small jpg keeps the brightness range
h=cv2.imread(P+'tm4k.hdr',-1)[:,:,::-1]; H=h.shape[0]; top=h[:H//2+40]
L=top.mean(2); y,x=np.unravel_index(cv2.GaussianBlur(L,(0,0),3).argmax(),L.shape); print('sun u',x/4096,'alt',90-y*180/2048,'med',np.median(L),'horizon',[h[1000,i].round(2).tolist() for i in range(0,4096,512)],'zen',h[60].mean(0))
e=np.log2(1+top/np.median(L)*8)/8   # 0..1 up to 32x median
e=np.clip(e,0,1); cv2.imwrite(O+'sky.jpg',(cv2.resize(e,(4096,1044))[:,:,::-1]*255+.5).astype('uint8'),[1,90,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111])
def sv(s,d,sz=1024,q=82,kind=None):
    m=cv2.imread(P+'a/'+s); m=cv2.resize(m,(sz,sz),interpolation=cv2.INTER_AREA); cv2.imwrite(O+d,m,[1,q])
sv('asphalt_02_Diffuse.jpg','road.jpg',q=86);sv('asphalt_02_nor_gl.jpg','road_n.jpg',q=86)
sv('cliff_side_Diffuse.jpg','cliff.jpg');sv('cliff_side_nor_gl.jpg','cliff_n.jpg');sv('rock_face_03_Diffuse.jpg','rock.jpg',512);sv('coast_sand_rocks_02_Diffuse.jpg','ground.jpg');sv('coast_sand_rocks_02_nor_gl.jpg','ground_n.jpg',512)
