import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
W,H=1400,640
lab=Image.new('RGB',(W,H),(250,247,240)); d=ImageDraw.Draw(lab)
mint=(122,229,191); ink=(24,28,33)
d.rectangle([0,0,W,90],fill=mint); d.rectangle([0,H-90,W,H],fill=mint)
f1=ImageFont.truetype(B,150); f2=ImageFont.truetype(R,52); f3=ImageFont.truetype(B,40)
def c(t,f,y,col=ink):
  w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=col)
c('BIT & BREW',f1,165); c('small-batch mornings',f2,355); c('EST. 2026  ·  12 OZ',f3,450,(90,96,104))
# tiny robot face mark
cx=W//2; d.rounded_rectangle([cx-38,520,cx+38,560],10,outline=ink,width=5); d.ellipse([cx-20,532,cx-8,544],fill=ink); d.ellipse([cx+8,532,cx+20,544],fill=ink)
lab.save('label_flat.png'); L=np.array(lab).astype(np.float32)/255
img=cv2.imread('/mnt/user-data/uploads/ec83a0a4-image.jpg').astype(np.float32)/255
img=img[:,:,::-1].copy()
# mug body edges (full res, measured): top row y0 x 524..1286, bottom row y1 x 600..1230
y0,y1=1330,1760
xl0,xr0,xl1,xr1=540,1262,575,1238
out=img.copy()
for y in range(y0,y1):
  t=(y-y0)/(y1-y0); xl=xl0+(xl1-xl0)*t; xr=xr0+(xr1-xr0)*t
  cxm=(xl+xr)/2; r=(xr-xl)/2
  ly=int(t*(H-1))
  xs=np.arange(int(xl)+2,int(xr)-2)
  u=np.clip((xs-cxm)/r,-0.999,0.999)
  theta=np.arcsin(u)            # -pi/2..pi/2 visible half
  span=1.15                     # label covers +-span radians
  lx=(theta/span+1)/2*(W-1)
  ok=(np.abs(theta)<span)
  xs=xs[ok]; lx=lx[ok].astype(int)
  shade=np.clip(img[y,xs]/np.array([0.93,0.93,0.93]),0,1.15)   # mug shading ratio
  col=L[ly,lx]*np.minimum(shade,1.0)
  spec=np.clip((img[y,xs].mean(1)-0.93)*6,0,1)[:,None]          # keep glossy highlights
  edge=np.clip((1-np.abs(u[ok]))*6,0,1)[:,None]                 # soften at the sides
  newc=col*(1-spec)+img[y,xs]*spec
  out[y,xs]=out[y,xs]*(1-edge)+newc*edge
cv2.imwrite('mug_label_real.jpg',(out[:,:,::-1]*255).clip(0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,92])
side=np.concatenate([img,out],1)
cv2.imwrite('before_after.jpg',cv2.resize((side[:,:,::-1]*255).clip(0,255).astype(np.uint8),(1400,933)),[cv2.IMWRITE_JPEG_QUALITY,88])
