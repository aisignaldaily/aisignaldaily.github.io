# Normal -> AI No. 1 (Dec 6, 2026): final Reel builder, run in the Higgsfield sandbox (/home/user/pov).
# Inputs (sandbox, not in the repo): nv/ = Raheel's POV phone clip frames (30 fps, 720x1280);
# /home/user/door/pd/ = Seedance plate (door -> valley walk, 3f9da248); tn60/ = Seedance turn clip valley -> throne
# (490b2ace, start+end frames, interpolated to 60 fps with ffmpeg minterpolate mci); bw60/ = Seedance bowl clip
# (ddc4f060, start frame = throne plate last frame, 60 fps). Sound: tools/sound.py sound.json.
# Output: fin10/*.png -> ffmpeg 30 fps + sound -> the posted mp4. Method notes: STYLE.md GROWTH ROADMAP "NORMAL -> AI METHOD".
import numpy as np, cv2, glob, os
from PIL import Image, ImageDraw, ImageFont
import door6 as door3
from door6 import masks, ip, XF
F='/home/user/repo/tools/fonts/'; _fc={}
def B(s):
    if s not in _fc: _fc[s]=ImageFont.truetype(F+'Inter-Bold.otf',s)
    return _fc[s]
INK=(16,19,24); MINT=(61,245,200); ACC=(0,122,99); W,H=1080,1920
G=lambda a,s: cv2.GaussianBlur(a,(0,0),s)
def rd(p): return np.array(Image.open(p).convert('RGB')).astype(np.float32)
def plate(pf): a=rd(f'/home/user/door/pd/{pf:04d}.png'); return a+G(np.clip(a-175,0,255),18)*0.5
def pill(im,x,y,txt,fill=INK,fg=(255,255,255),size=30,outline=None):
    d=ImageDraw.Draw(im); w=d.textlength(txt,font=B(size)); h=size+28
    d.rounded_rectangle((x,y,x+w+48,y+h),h//2,fill=fill,outline=outline,width=3); d.text((x+24,y+12),txt,font=B(size),fill=fg)
def hook(im,lines,y=340):
    d=ImageDraw.Draw(im,'RGBA')
    for i,(t,hl) in enumerate(lines):
        f=B(64); w=d.textlength(t,font=f); yy=y+i*86
        d.rounded_rectangle((60,yy-8,60+w+36,yy+78),14,fill=(MINT+(255,)) if hl else (16,19,24,225)); d.text((78,yy),t,font=f,fill=INK if hl else (255,255,255))
os.makedirs('fin10',exist_ok=True); os.makedirs('raw10',exist_ok=True)
# left door-frame edge: detected per frame, median + smoothed so it never jumps
det={}
for k in range(126,166):
    g=cv2.GaussianBlur(cv2.cvtColor(cv2.imread(f'nv/{k:04d}.png'),cv2.COLOR_BGR2GRAY).astype(np.float32),(0,0),1.5)
    sx=np.abs(cv2.Sobel(g,cv2.CV_32F,1,0,ksize=3)); x0=ip(k,XF); pts=[]
    for y in range(0,1280,8):
        lo,hi=int(max(2,x0-30)),int(max(8,min(717,x0+30))); x=lo+int(np.argmax(sx[y,lo:hi]))
        if sx[y,x]>6 and x>3: pts.append((y,x))
    if len(pts)<12: det[k]=(det[k-1][0],det[k-1][1]+(ip(k,XF)-ip(k-1,XF))); continue
    P=np.array(pts,float); a_,b_=np.polyfit(P[:,0],P[:,1],1)
    for _ in range(3):
        r=np.abs(P[:,1]-(a_*P[:,0]+b_)); P2=P[r<=max(3,np.median(r)*2)]
        if len(P2)>10: a_,b_=np.polyfit(P2[:,0],P2[:,1],1)
    det[k]=(a_,a_*640+b_)
ks=list(range(126,166)); A=np.array([det[k][0] for k in ks]); C=np.array([det[k][1] for k in ks])
for i,k in enumerate(ks):
    if k<131: A[i]=det[131][0]; C[i]=C[i] if abs(C[i]-ip(k,XF))<25 else ip(k,XF)
med=lambda v: np.array([np.median(v[max(0,i-1):i+2]) for i in range(len(v))])
sm=lambda v: np.convolve(np.pad(med(v),1,mode='edge'),[0.25,0.5,0.25],'valid')
A=sm(A); C=sm(C)
for i,k in enumerate(ks): door3.LEFT[k]=(float(A[i]),float(C[i]-A[i]*640))
def grade(a,k):  # bathroom-yellow real footage eased toward the world's light as the door opens
    g=float(np.clip((k-116)/12.0,0,1)); return a*(1-g)+a*np.array([0.90,0.875,0.99],np.float32)*g
n=0
def emit(a,deco):
    global n; n+=1; a8=np.clip(a,0,255).astype(np.uint8); Image.fromarray(a8).save(f'raw10/{n:04d}.jpg',quality=95)
    im=Image.fromarray(a8).resize((W,H),Image.LANCZOS); pill(im,60,264,"NORMAL → AI · No. 1"); deco(im); im.save(f'fin10/{n:04d}.png')
T_none=lambda im: None
T_hook=lambda im: hook(im,[("POV: bathroom break.",True)])
T_not=lambda im: hook(im,[("…this is not",False),("my bathroom.",True)])
T_looked=lambda im: hook(im,[("I looked.",True)],y=352)
T_thr=lambda im: hook(im,[("Found the toilet.",True)],y=352)
T_look=lambda im: hook(im,[("Don't look in.",True)],y=352)
def bl(a): return a+G(np.clip(a-175,0,255),18)*0.5
for k in range(100,126): emit(grade(rd(f'nv/{k:04d}.png'),k),T_hook)
# door swing: AI world only in the gap; edges motion-blurred by sub-frame sampling (N=9) so the fast door glides
M={}
for k in range(126,166): M[k]=masks(k)
yy,xx=np.mgrid[0:1280,0:720].astype(np.float32)
def LL(k):
    k=min(165,max(126,k)); a,b=door3.LEFT[k]; return np.array([a,b])
def RL(k):
    k=min(165,max(126,k)); return np.array(M[k][4])
def lerp(f,t):
    k0=int(np.floor(t)); u=t-k0; return f(k0)*(1-u)+f(k0+1)*u
for k in range(126,166):
    im,inter,left,rm,ab,knob=M[k]; acc=np.zeros((1280,720),np.float32); accR=np.zeros((1280,720),np.float32); N=9
    for s_ in np.linspace(-0.5,0.5,N):
        l=lerp(LL,k+s_); r=lerp(RL,k+s_)
        acc+=((xx>l[0]*yy+l[1]+2)&(xx<r[0]*yy+r[1]-2)).astype(np.float32); accR+=(xx>=r[0]*yy+r[1]-2).astype(np.float32)
    I=G(acc/N,1.2)*(1-knob.astype(np.float32)); f_=min(1.0,(166-k)/5.0); I=(1-(1-I)*f_)[...,None]
    P=plate(40+(k-126)); lx=LL(k); leftx=lx[0]*yy+lx[1]
    P=P*(1-0.32*np.exp(-np.clip((xx-leftx)/22.0,0,4)))[...,None]   # soft contact shadow where the world meets the frame
    rl=grade(im.astype(np.float32),k); rmf=G(accR/N,2.0)[...,None]*float(np.clip((k-128)/6.0,0,1))*0.55
    rl=rl*(1-rmf)+rl*np.array([1.10,1.0,0.86],np.float32)*rmf      # door leaf picks up sunset light
    emit(rl*(1-I)+P*I,T_hook if n<75 else T_not)
for pf in range(80,121): emit(plate(pf),T_hook if n<75 else T_not)
b3=n+1
def ramp(N,sp):  # even frame steps with eased speed changes (fixes the choppy uneven frame-skipping)
    pos=1.0; out_=[]; i=0
    while pos<=N: out_.append(int(round(pos))); pos+=sp(i,pos); i+=1
    return out_
NT=len(glob.glob('tn60/*.png')); Tidx=ramp(NT,lambda i,p: 2+min(1.0,i/20.0))
def plT(k): return bl(rd(f'tn60/{min(NT,k):04d}.png'))
for j,k in enumerate(Tidx): emit(plT(k),T_not if j<40 else (T_thr if j>=len(Tidx)-60 else T_none))
b4=b3+int(len(Tidx)*0.6); b5=n+1
NW=len(glob.glob('bw60/*.png')); Widx=ramp(NW,lambda i,p: 3-min(1.0,max(0.0,(p-(NW-70))/70.0)))
def plW(k): return bl(rd(f'bw60/{min(NW,k):04d}.png'))
for j,k in enumerate(Widx): emit(plW(k),T_look if j<56 else (T_looked if j>=62 else T_none))
for j in range(12): emit(plW(NW),T_looked)
NM=n; print('main frames',NM)
# before/after side by side, beats matched: real frames (reB ranges) vs the AI timeline (aiB)
BG=(246,244,239); PW,PH=474,842
aiB=[1,27,67,b3,b4,b5,NM]; reB=[(100,126),(126,147),(147,210),(309,351),(351,400),(400,476)]
R=110; tot=aiB[-1]-aiB[0]
for i in range(R):
    pos=aiB[0]+tot*i/(R-1); s=max(j for j in range(6) if aiB[j]<=pos); s=min(s,5); u=(pos-aiB[s])/max(1,aiB[s+1]-aiB[s])
    rk=int(round(reB[s][0]+(reB[s][1]-reB[s][0])*u)); ak=int(round(pos))
    im=Image.new('RGB',(W,H),BG); dd=ImageDraw.Draw(im); pill(im,60,264,"NORMAL → AI · No. 1")
    dd.text((60,350),"What I filmed",font=B(68),fill=INK)
    t_="vs. what AI made"; w_=dd.textlength(t_,font=B(68)); dd.rounded_rectangle((52,436,60+w_+16,436+88),12,fill=MINT); dd.text((60,442),t_,font=B(68),fill=INK)
    L=Image.open(f'nv/{rk:04d}.png').convert('RGB').resize((PW,PH),Image.LANCZOS); Rr=Image.open(f'raw10/{min(NM,ak):04d}.jpg').resize((PW,PH),Image.LANCZOS)
    for x,p,lab,col in [(52,L,"BEFORE · phone video",INK),(554,Rr,"AFTER · AI world",ACC)]:
        dd.rounded_rectangle((x-6,594,x+PW+6,600+PH+6),22,fill=(255,255,255),outline=col,width=5)
        m=Image.new('L',(PW,PH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,PW,PH),16,fill=255); im.paste(p,(x,600),m); pill(im,x+14,614,lab,fill=col,size=24)
    dd.text((60,1462),"Next: No. 2 · Wed Dec 16",font=B(34),fill=ACC)
    n+=1; im.save(f'fin10/{n:04d}.png')
last=Image.open(f'fin10/{n:04d}.png')
for j in range(20): n+=1; last.save(f'fin10/{n:04d}.png')
print('frames',n)
