# Normal -> AI No. 1 (Dec 6, 2026): door-gap mask for Raheel's POV clip (sandbox frames in nv/0001.png..., 720x1280, 30 fps).
# KS = frame numbers, XF = left door-frame x, LT/LB = right door-leaf edge guesses (top/bottom x). Hand-keyed for THIS clip;
# re-key them for any new clip (method: STYLE.md GROWTH ROADMAP "NORMAL -> AI METHOD"). Used by build10.py.
import numpy as np, cv2, sys
from PIL import Image
G=lambda a,s: cv2.GaussianBlur(a,(0,0),s)
KS=[126, 131, 136, 139, 141, 143, 145, 147, 151, 155, 159, 163, 166]
XF=[135.0, 135.0, 96.0, 92.4, 90.0, 80.4, 70.8, 61.8, 45.0, 28.0, 14.0, 4.0, -6.0]
LT=[135, 204, 450, 687, 889, 896, 960, 1060, 1100, 1100, 1100, 1100, 1100]
LB=[135, 186, 255, 420, 540, 640, 720, 820, 1100, 1100, 1100, 1100, 1100]
LEFT={}
ip=lambda k,arr: float(np.interp(k,KS,arr))
def masks(k):
    im=np.array(Image.open(f'nv/{k:04d}.png').convert('RGB')); R,Gc,B=[im[...,j].astype(np.float32) for j in range(3)]
    w=G(R-B,2.0); xt,xb=ip(k,LT),ip(k,LB); pts=[]
    for y in range(0,1280,8):
        x0=xt+(xb-xt)*y/1280.0
        if x0>705 or x0<10: continue
        best=None
        for x in range(int(max(8,x0-40)),int(min(711,x0+40))):
            d=w[y,x-7:x].mean()-w[y,x:x+7].mean()
            if best is None or d>best[0]: best=(d,x)
        if best and best[0]>10 and k<=143: pts.append((y,best[1]))
    a,b=(xb-xt)/1280.0,xt
    if len(pts)>12:
        P=np.array(pts,float); a,b=np.polyfit(P[:,0],P[:,1],1)
        for _ in range(2):
            r=np.abs(P[:,1]-(a*P[:,0]+b)); P2=P[r<=max(6,np.median(r)*2)]
            if len(P2)>8: a,b=np.polyfit(P2[:,0],P2[:,1],1)
    yy,xx=np.mgrid[0:1280,0:720]
    left=(LEFT[k][0]*yy+LEFT[k][1]+2) if k in LEFT else ip(k,XF)
    inter=(xx>left)&(xx<a*yy+b-2)
    lum=(R+Gc+B)/3; mx=np.maximum(np.maximum(R,Gc),B); mn=np.minimum(np.minimum(R,Gc),B)
    knob=(k<=139)&(yy>1100)&(xx>a*yy+b-120)&(mx-mn<30)&(lum>50)&(lum<215)
    knob=cv2.dilate(cv2.morphologyEx(knob.astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))>0
    return im,inter&~knob,left,(xx>=a*yy+b-2),(float(a),float(b)),knob
