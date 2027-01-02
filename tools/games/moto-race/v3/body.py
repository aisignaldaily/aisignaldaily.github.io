# human body (MakeHuman CC0 assets) -> a racing suit mesh with 17 simple bones
import json,numpy as np,cv2,struct
M='/tmp/mh/';O='/home/claude/aisignaldaily.github.io/builds/moto-race/tex/'
V=[];T=[];F=[];FT=[];g=''
for l in open(M+'base.obj'):
    p=l.split()
    if not p: continue
    if p[0]=='v':V.append([float(x) for x in p[1:4]])
    elif p[0]=='vt':T.append([float(x) for x in p[1:3]])
    elif p[0]=='g':g=p[1]
    elif p[0]=='f' and g=='body':
        q=[x.split('/') for x in p[1:]];F.append([int(x[0])-1 for x in q]);FT.append([int(x[1])-1 for x in q])
V=np.array(V);T=np.array(T);F=np.array(F);FT=np.array(FT)
def tgt(n,w):
    for l in open(M+n+'.target'):
        p=l.split()
        if len(p)==4 and p[0][0]!='#':V[int(p[0])]+=w*np.array([float(x) for x in p[1:]])
for n in('caucasian','african','asian'):tgt(n+'-male-young',1/3)
tgt('universal-male-young-averagemuscle-averageweight',.7);tgt('universal-male-young-maxmuscle-averageweight',.3)
S=json.load(open(M+'default.mhskel'));W=json.load(open(M+'default_weights.mhw'))['weights']
J={k:V[v].mean(0) for k,v in S['joints'].items()}
head=lambda b:J[S['bones'][b]['head']];tail=lambda b:J[S['bones'][b]['tail']]
N=13380
w={b:np.zeros(N) for b in S['bones']}
for b,l in W.items():
    for i,x in l:
        if i<N:w[b][int(i)]=x
V=V[:N].copy()
H0=V[:,1].max()-V[:,1].min()
def rot(ax,a):
    ax=ax/np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
# close the hands around a grip
GC={}
for s in 'LR':
    wr=head('wrist.'+s);i1=head('finger2-1.'+s);p1=head('finger5-1.'+s);m1=head('finger3-1.'+s)
    n=np.cross(i1-wr,p1-wr);n/=np.linalg.norm(n)
    th=head('finger1-3.'+s)
    if np.dot(th-wr,n)<0:n=-n          # thumb sits on the palm side
    Tm={}
    for f in range(1,6):
        P=np.eye(4)
        for k in(1,2,3):
            b=f'finger{f}-{k}.{s}';h=head(b);d=tail(b)-h
            ang=({1:[18,28,30]}.get(f) or ([42,55,35] if f==2 else [62,72,45]))[k-1]*np.pi/180
            ax=np.cross(d,n)
            if f==1:ax=np.cross(d,(m1-wr))*.0+np.cross(d,n)
            R=np.eye(4);R[:3,:3]=rot(ax,ang);R[:3,3]=h-R[:3,:3]@h;P=P@R;Tm[b]=P.copy()
    out=V.copy();acc=np.zeros((N,3));tot=np.zeros(N)
    for b,P in Tm.items():
        acc+=w[b][:,None]*(V@P[:3,:3].T+P[:3,3]);tot+=w[b]
    V=V*(1-tot)[:,None]+acc
    a=(Tm[f'finger3-2.{s}']@np.append(head(f'finger3-2.{s}'),1))[:3];c=(Tm[f'finger3-3.{s}']@np.append(tail(f'finger3-3.{s}'),1))[:3];k=(m1+wr*.35)/(1.35)
    GC[s]=(a+c+k)/3
    J['palm'+s]=n
G={'pelvis':['root','spine05','spine04','pelvis.L','pelvis.R'],'spine':['spine03','spine02','breast.L','breast.R'],'chest':['spine01','clavicle.L','clavicle.R'],'neck':['neck01','neck02','neck03']}
bones=['pelvis','spine','chest','neck'];side={}
for s in 'LR':
    G['ua'+s]=['upperarm01.'+s,'upperarm02.'+s];G['la'+s]=['lowerarm01.'+s,'lowerarm02.'+s];G['ha'+s]=['wrist.'+s]+[b for b in S['bones'] if b.endswith('.'+s) and(b.startswith('finger')or b.startswith('metac'))]
    G['th'+s]=['upperleg01.'+s,'upperleg02.'+s];G['sh'+s]=['lowerleg01.'+s,'lowerleg02.'+s];G['fo'+s]=['foot.'+s]+[b for b in S['bones'] if b.endswith('.'+s) and b.startswith('toe')]
    bones+=['ua'+s,'la'+s,'ha'+s,'th'+s,'sh'+s,'fo'+s]
    G['chest'].append('shoulder01.'+s)
C=np.stack([sum(w[b] for b in G[k]) for k in bones],1)
hd=1-C.sum(1)                                   # everything else is the head
for s in 'LR':                                  # the shoulder cap follows the arm a little
    q=w['shoulder01.'+s]*.45;C[:,bones.index('chest')]-=q;C[:,bones.index('ua'+s)]+=q
keep=(hd<.35);hands=C[:,bones.index('haL')]+C[:,bones.index('haR')];feet=C[:,bones.index('foL')]+C[:,bones.index('foR')]
top=head('neck03')[1]
fk=keep[F].all(1)&(V[F][:,:,1].max(1)<top);F=F[fk];FT=FT[fk]
E=np.unique(np.sort(np.concatenate([F[:,[i,(i+1)%4]] for i in range(4)]),1),axis=0)
deg=np.bincount(E.ravel(),minlength=N).astype(float)
def lap(X):
    A=np.zeros_like(X);np.add.at(A,E[:,0],X[E[:,1]]);np.add.at(A,E[:,1],X[E[:,0]]);return A/np.maximum(deg,1)[:,None]
def nor(X):
    n=np.zeros_like(X);a,b,c,d=(X[F[:,i]] for i in range(4));m=np.cross(c-a,d-b)
    for i in range(4):np.add.at(n,F[:,i],m)
    return n/np.maximum(np.linalg.norm(n,axis=1),1e-9)[:,None]
soft=np.clip(1-hands*1.6,0,1)
for it in range(9):V+=(lap(V)-V)*(soft*.55)[:,None]
for it in range(40):V+=(lap(V)-V)*(np.clip(feet*1.3-.1,0,1)*.6)[:,None]
n=nor(V)
tor=C[:,:3].sum(1);off=(.12+.13*tor)*soft+.045*(1-soft)+.24*np.clip(feet*1.3,0,1)         # decimetres: leather, glove, boot
# aero hump on the back, armour on shoulders, knees and elbows
nk=head('neck01');sp=head('spine02')
c=np.array([0,nk[1]-.55,nk[2]-.9]);d=(V-c)/np.array([.62,1.25,1.1]);back=np.clip(-n[:,2],0,1)
off+=.62*np.exp(-(d**2).sum(1)*1.6)*back*(1-C[:,4:].max(1))
for s in 'LR':
    for b,r,a in(('upperarm01.',.75,.12),('lowerarm01.',.62,.09),('lowerleg01.',.85,.14)):
        p=head(b+s);off+=a*np.exp(-((V-p)**2).sum(1)/(r*r))
V=V+n*off[:,None]
for it in range(2):V+=(lap(V)-V)*(soft*.35)[:,None]
n=nor(V)
# ---- suit picture painted in the unwrapped layout, from body coordinates ----
R=1024;uv=T.copy()
used=np.unique(FT);lo=uv[used].min(0);hi=uv[used].max(0);print('uv',lo,hi)
uv=(uv-lo)/(hi-lo).max()*.985+.007
pos=np.full((R,R,3),np.nan,'float32');nrm=np.zeros((R,R,3),'float32');wt=np.zeros((R,R,len(bones)),'float32')
def tri(a,b,c,ta,tb,tc):
    P=uv[[ta,tb,tc]]*R;P[:,1]=R-P[:,1];x0,y0=np.floor(P.min(0)-1).astype(int);x1,y1=np.ceil(P.max(0)+1).astype(int);x0=max(x0,0);y0=max(y0,0)
    X,Y=np.meshgrid(np.arange(x0,min(x1,R-1)+1)+.5,np.arange(y0,min(y1,R-1)+1)+.5);d=(P[1,1]-P[2,1])*(P[0,0]-P[2,0])+(P[2,0]-P[1,0])*(P[0,1]-P[2,1])
    if abs(d)<1e-9:return
    l0=((P[1,1]-P[2,1])*(X-P[2,0])+(P[2,0]-P[1,0])*(Y-P[2,1]))/d;l1=((P[2,1]-P[0,1])*(X-P[2,0])+(P[0,0]-P[2,0])*(Y-P[2,1]))/d;l2=1-l0-l1;m=(l0>-.18)&(l1>-.18)&(l2>-.18)
    yy,xx=np.nonzero(m);L=np.stack([l0[m],l1[m],l2[m]],1).astype('float32');I=[a,b,c];yy+=y0;xx+=x0
    inside=(L.min(1)>-.001)|np.isnan(pos[yy,xx,0]);yy,xx,L=yy[inside],xx[inside],L[inside]
    pos[yy,xx]=L@V[I];nrm[yy,xx]=L@n[I];wt[yy,xx]=L@C[I]
for f,t in zip(F,FT):
    tri(f[0],f[1],f[2],t[0],t[1],t[2]);tri(f[0],f[2],f[3],t[0],t[2],t[3])
mask=~np.isnan(pos[...,0]);P=np.nan_to_num(pos)
B={b:wt[...,i] for i,b in enumerate(bones)}
X,Y,Z=P[...,0],P[...,1],P[...,2]
part=np.argmax(wt,2)
def seg(a,b):                                    # how far along a bone, 0..1
    d=b-a;return ((P-a)@d)/(d@d)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
col=np.zeros((R,R),'float32');lig=np.zeros((R,R),'float32');hgt=np.zeros((R,R),'float32');rough=np.zeros((R,R),'float32')
groove=np.zeros((R,R),'float32')
def line(f,w=.05):                               # f=0 is a sewn seam
    global groove
    groove=np.maximum(groove,np.exp(-(f/w)**2))
torso=(B['pelvis']+B['spine']+B['chest']+B['neck'])>.5
hip=head('spine05')[1];ny=head('neck01')[1];ty=(Y-hip)/(ny-hip)
# yoke and side panels
yoke=ty-.60-.10*np.abs(X)/1.6; 
p=torso&(yoke>0)&(ty<1.02);col[p]=1
q=torso&(yoke<=0)&(yoke>-.085);lig[q]=1
sd=np.abs(X)-1.02-.25*(ty-.3)
p=torso&(yoke<=-.085)&(sd>0);col[p]=1;lig[p&(sd<.11)]=1;col[p&(sd<.11)]=0
line(np.where(torso,(yoke)*5,9));line(np.where(torso,(yoke+.085)*5,9));line(np.where(torso&(yoke<-.085),sd,9));line(np.where(torso&(yoke<-.085),sd-.11,9))
line(np.where(torso&(ty<.58),X,9),.035)
ribs=np.zeros((R,R),'float32')                   # stretch panels
ribs+=np.where(torso&(nrm[...,2]<0)&(np.abs(X)<.95),ss(.02,.08,ty)*(1-ss(.26,.32,ty)),0)*np.sin(Y*2*np.pi/.145)
for s in 'LR':
    sh,el,wr=head('upperarm01.'+s),head('lowerarm01.'+s),head('wrist.'+s);u=seg(sh,el);v=seg(el,wr)
    A=B['ua'+s]>.5;L_=B['la'+s]>.5
    col[A&(u<.42)]=1;lig[A&(u>=.42)&(u<.50)]=1;line(np.where(A,(u-.42)*3,9));line(np.where(A,(u-.5)*3,9))
    lig[L_&(v>.30)&(v<.40)]=1;col[L_&(v>=.40)&(v<.80)]=1;line(np.where(L_,(v-.3)*2.6,9));line(np.where(L_,(v-.4)*2.6,9));line(np.where(L_,(v-.8)*2.6,9))
    ribs+=np.where(A,ss(.70,.78,u),0)*np.sin(u*2*np.pi*19)*.8
    gl=B['ha'+s];kn=np.minimum.reduce([np.linalg.norm(P-head(f'finger{f}-1.{s}'),axis=2) for f in(2,3,4,5)]);d=ss(.24,.13,kn)*(gl>.5);hgt+=d*.5;lig[(gl>.5)&(d>.4)]=1
    col[(gl>.5)&(seg(wr,head('finger3-1.'+s))<.25)]=1
    hp,kn_,an=head('upperleg01.'+s),head('lowerleg01.'+s),head('foot.'+s);u=seg(hp,kn_);v=seg(kn_,an);TH=B['th'+s]>.5;SH=B['sh'+s]>.5;sg=1 if s=='L' else -1
    out=nrm[...,0]*np.sign(hp[0])
    st=TH&(out>.55);col[st]=1;edge=TH&(out>.45)&(out<=.55);lig[edge]=1;line(np.where(TH,(out-.45)*1.2,9));line(np.where(TH,(out-.55)*1.2,9))
    ribs+=np.where(TH,ss(.66,.72,u)*(1-ss(.84,.90,u)),0)*(nrm[...,2]>0)*np.sin(u*2*np.pi*24)*.8
    ribs+=np.where(SH,ss(.04,.1,v)*(1-ss(.28,.34,v)),0)*(nrm[...,2]<0)*np.sin(v*2*np.pi*22)*.7
    k=np.linalg.norm((P-kn_)*[1,.75,1],axis=2);sl=(k<.95)&(nrm[...,2]*.6+out*.6>.35);lig[sl]=1;col[sl]=0;line(np.where(TH|SH,k-.95,9))
    col[SH&(v>.38)&(v<.48)]=1;line(np.where(SH,(v-.48)*3,9))
    bt=SH&(v>.48)|(B['fo'+s]>.5);rough[bt]=-.1;lig[SH&(v>.62)&(v<.74)&(out>.1)]=1;col[bt]=0
    lig[(B['fo'+s]>.5)]=0
# stitching either side of every seam, perforated panels, grain, folds
rng=np.random.RandomState(3)
def nz(s):return cv2.GaussianBlur(rng.randn(R,R).astype('float32'),(0,0),s)*s*2
stitch=np.exp(-((groove-.45)/.13)**2)*(np.sin((X+Y*1.3+Z*.7)*2*np.pi/.055)>0)
perf=((np.mod(X+1000*.09,.09)-.045)**2+(np.mod(Y+500*.09,.09)-.045)**2<.016**2)&torso&(nrm[...,2]>.3)
grain=nz(.9)*.05+nz(2)*.04
def folds(f,amp):                                # creases across limbs, strongest near joints
    return amp*np.sin(f+nz(26)*1.6)**3
cr=np.zeros((R,R),'float32')
for s in 'LR':
    el,sh,wr=head('lowerarm01.'+s),head('upperarm01.'+s),head('wrist.'+s);kn_=head('lowerleg01.'+s);hp=head('upperleg01.'+s)
    for p0,r in((el,1.3),(kn_,1.5),(hp,1.7),(sh,1.1)):
        dd=np.linalg.norm(P-p0,axis=2);cr+=np.exp(-(dd/r)**2)*folds(Y*9+X*3,.8)
cr+=torso*np.exp(-((ty-.33)/.16)**2)*folds(Y*8+X*2,.55)
hgt+=-groove*.55+stitch*.18-perf*.35+grain*(hands.max()*0+1)+cr*.6+ribs*.26
hgt=cv2.GaussianBlur(hgt,(0,0),.6)
# spread past the island edges, so seams do not show
bad=(~mask).astype('uint8')
def spread(a):
    a=a.copy();m=mask.astype('float32');acc=a*m;ww=m.copy()
    for s_ in(1,2,4,8):acc+=cv2.GaussianBlur(a*m,(0,0),s_)*.01;ww+=cv2.GaussianBlur(m,(0,0),s_)*.01
    return np.where(mask,a,acc/np.maximum(ww,1e-6))
hgt=spread(hgt);col,lig=spread(cv2.GaussianBlur(col,(0,0),.6)),spread(cv2.GaussianBlur(lig,(0,0),.6))
ao=np.clip(.93-groove*.5+stitch*.25+np.clip(cr,-1,1)*.16+ribs*.07+nz(40)*.05-perf*.5+nz(1.2)*.03,0,1);ao=spread(ao)
cv2.imwrite(O+'suit.jpg',(np.dstack([ao,lig,col]).clip(0,1)*255).astype('uint8'),[1,88,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111])
gx=cv2.Sobel(hgt,cv2.CV_32F,1,0,ksize=3)*.9;gy=cv2.Sobel(hgt,cv2.CV_32F,0,1,ksize=3)*.9;nn=np.dstack([-gx,gy,np.ones_like(gx)]);nn/=np.linalg.norm(nn,axis=2)[...,None]
cv2.imwrite(O+'suit_n.jpg',((nn[:,:,::-1]*.5+.5)*255).astype('uint8'),[1,88,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111])
# ---- write: metres, facing -Z ----
K=1.80/H0
fl=np.array([-K,K,-K]);base=np.array([0,0,0]);conv=lambda p:(p*fl).round(5).tolist()
key={};vi=[];idx=[]
for f,t in zip(F,FT):
    q=[]
    for a,b in zip(f,t):
        if (a,b) not in key:key[(a,b)]=len(vi);vi.append((a,b))
        q.append(key[(a,b)])
    idx+=[q[0],q[1],q[2],q[0],q[2],q[3]]
vi=np.array(vi);pv=(V[vi[:,0]]*fl).astype('float32');nv=(n[vi[:,0]]*[-1,1,-1]*127).round().astype('int8');uvv=uv[vi[:,1]].astype('float32')
c=C[vi[:,0]];o=np.argsort(-c,1)[:,:4];cw=np.take_along_axis(c,o,1);cw/=cw.sum(1,keepdims=True)
jn={'bones':bones,'verts':len(vi),'tris':len(idx)//3,'joints':{}}
for k,b in dict(hip='spine05',lum='spine03',mid='spine01',neck='neck01',headj='head').items():jn['joints'][k]=conv(head(b))
for s in 'LR':
    for k,b in dict(sh='upperarm01',el='lowerarm01',wr='wrist',kn='finger3-1',hp='upperleg01',knee='lowerleg01',an='foot').items():jn['joints'][k+s]=conv(head(b+'.'+s))
    jn['joints']['toe'+s]=conv(head('toe2-1.'+s));jn['joints']['palm'+s]=(J['palm'+s]*[-1,1,-1]).round(4).tolist();jn['joints']['grip'+s]=conv(GC[s]);jn['joints']['ix'+s]=conv(head('finger2-1.'+s));jn['joints']['pk'+s]=conv(head('finger5-1.'+s))
j=json.dumps(jn,separators=(',',':')).encode();j+=b' '*(-len(j)%4)
CW=(cw*255).round().astype(int);CW[:,0]+=255-CW.sum(1);CW=CW.astype('uint8')
def pad(b):return b+b'\0'*(-len(b)%4)
open(O+'rider.bin','wb').write(struct.pack('<I',len(j))+j+pv.tobytes()+uvv.tobytes()+pad(np.array(idx,'uint16').tobytes())+np.hstack([nv,np.zeros((len(nv),1),'int8')]).tobytes()+o.astype('uint8').tobytes()+CW.tobytes())
print(jn)
