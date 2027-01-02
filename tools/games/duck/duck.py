# python3 duck.py mode out from to step [res%] [samples]   mode: real | clay
import bpy,sys,math,os
from mathutils import Vector
mode,out,a,b,st=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);pct=int(sys.argv[6]) if len(sys.argv)>6 else 50;smp=int(sys.argv[7]) if len(sys.argv)>7 else 24
SHOT=os.environ.get('SHOT','A');HD=os.environ.get('HD','kloppenheim_06_puresky');ROT=float(os.environ.get('ROT','0'));clay=mode in('clay','wire');wire=mode=='wire';color=mode=='color'
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;FPS=24;S.render.fps=FPS
bpy.ops.import_scene.gltf(filepath='a/duck/duck.gltf');duck=[o for o in bpy.data.objects if o.type=='MESH'][0]
bb=[Vector(c) for c in duck.bound_box];size=max((max(v[i] for v in bb)-min(v[i] for v in bb)) for i in range(3))
piv=bpy.data.objects.new('piv',None);S.collection.objects.link(piv);duck.parent=piv;duck.matrix_parent_inverse.identity();k=1.0/size;duck.scale=(k,)*3;cx=[(max(v[i] for v in bb)+min(v[i] for v in bb))/2*k for i in range(3)];duck.location=(-cx[0],cx[2] if 0 else -cx[1],-min(v[2] for v in bb)*k)
if os.environ.get('INFO'):print('BB',[tuple(v) for v in bb],duck.rotation_mode,duck.rotation_euler,duck.rotation_quaternion)
import bmesh
bm=bmesh.new();bm.from_mesh(duck.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bm.to_mesh(duck.data);bm.free()
if 'custom_normal' in duck.data.attributes:duck.data.attributes.remove(duck.data.attributes['custom_normal'])
for p in duck.data.polygons:p.use_smooth=True
sb=duck.modifiers.new('s','SUBSURF');sb.levels=sb.render_levels=2
# sea
bpy.ops.mesh.primitive_plane_add(size=1);sea=bpy.context.object;om=sea.modifiers.new('o','OCEAN');om.geometry_mode='GENERATE';om.repeat_x=om.repeat_y=3;om.resolution=om.viewport_resolution=int(os.environ.get('OR','15'));om.spatial_size=26;om.size=1;om.depth=200;om.wave_scale=float(os.environ.get('WS','1.5'));om.choppiness=.95;om.wind_velocity=9;om.wave_scale_min=.01;om.wave_alignment=.35;om.wave_direction=.6;om.random_seed=4;om.use_normals=False;om.use_foam=True;om.foam_coverage=.02;om.foam_layer_name='foam'
sea.location=(0,0,0)
def mat(n):m=bpy.data.materials.new(n);m.use_nodes=True;return m,m.node_tree.nodes,m.node_tree.links
if clay:
    m,N,L=mat('clay');B=N['Principled BSDF'];B.inputs['Base Color'].default_value=(.09,.09,.095,1);B.inputs['Roughness'].default_value=.75
    m2,N2,L2=mat('clay2');B2=N2['Principled BSDF'];B2.inputs['Base Color'].default_value=(.28,.28,.29,1);B2.inputs['Roughness'].default_value=.6
    if wire:
        for M_,px,col in((m,1.1,(.09,.42,.36,1)),(m2,1.3,(.24,.96,.78,1))):
            n_,l_=M_.node_tree.nodes,M_.node_tree.links;b_=n_['Principled BSDF'];b_.inputs['Base Color'].default_value=(.004,.006,.008,1);w_=n_.new('ShaderNodeWireframe');w_.use_pixel_size=True;w_.inputs[0].default_value=px;e_=n_.new('ShaderNodeEmission');e_.inputs[0].default_value=col;e_.inputs[1].default_value=1.5;x_=n_.new('ShaderNodeMixShader');l_.new(w_.outputs[0],x_.inputs[0]);l_.new(b_.outputs[0],x_.inputs[1]);l_.new(e_.outputs[0],x_.inputs[2]);l_.new(x_.outputs[0],n_['Material Output'].inputs[0])
        sb.levels=sb.render_levels=0
    sea.data.materials.append(m);duck.data.materials.clear();duck.data.materials.append(m2)
else:
    m,N,L=mat('sea');B=N['Principled BSDF'];B.inputs['Base Color'].default_value=(.004,.022,.03,1);B.inputs['Roughness'].default_value=.045;B.inputs['IOR'].default_value=1.333
    nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=9;nz.inputs['Detail'].default_value=7;nz.noise_dimensions='4D';nz.inputs['W'].default_value=0
    nz.inputs['W'].keyframe_insert('default_value',frame=0);nz.inputs['W'].default_value=6;nz.inputs['W'].keyframe_insert('default_value',frame=240)
    bu=N.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.22;bu.inputs['Distance'].default_value=.05;co=N.new('ShaderNodeTexCoord');L.new(co.outputs['Object'],nz.inputs['Vector']);L.new(nz.outputs[0],bu.inputs['Height']);L.new(bu.outputs[0],B.inputs['Normal'])
    at=N.new('ShaderNodeAttribute');at.attribute_name='foam';fn=N.new('ShaderNodeTexNoise');fn.inputs['Scale'].default_value=5;fn.inputs['Detail'].default_value=10;L.new(co.outputs['Object'],fn.inputs['Vector'])
    mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';L.new(at.outputs['Fac'],mu.inputs[0]);cr=N.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.52;cr.color_ramp.elements[1].position=.7;L.new(fn.outputs[0],cr.inputs[0]);L.new(cr.outputs[0],mu.inputs[1])
    fb=N.new('ShaderNodeBsdfPrincipled');fb.inputs['Base Color'].default_value=(.8,.85,.88,1);fb.inputs['Roughness'].default_value=.8;mx=N.new('ShaderNodeMixShader');L.new(mu.outputs[0],mx.inputs[0]);L.new(B.outputs[0],mx.inputs[1]);L.new(fb.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],N['Material Output'].inputs[0])
    sea.data.materials.append(m)
    d=duck.data.materials[0];DN,DL=d.node_tree.nodes,d.node_tree.links;P=[n for n in DN if n.type=='BSDF_PRINCIPLED'][0];hs=DN.new('ShaderNodeHueSaturation');hs.inputs['Hue'].default_value=float(os.environ.get('DH','.53'));hs.inputs['Saturation'].default_value=1.45;hs.inputs['Value'].default_value=float(os.environ.get('DV','.7'));lk=P.inputs['Base Color'].links[0].from_socket;DL.new(lk,hs.inputs['Color']);DL.new(hs.outputs[0],P.inputs['Base Color']);P.inputs['Coat Weight'].default_value=.9;P.inputs['Coat Roughness'].default_value=.05;P.inputs['Subsurface Weight'].default_value=.05;P.inputs['Subsurface Radius'].default_value=(.1,.05,.01)
    vo=DN.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=float(os.environ.get('DS','120'));tc=DN.new('ShaderNodeTexCoord');DL.new(tc.outputs['Object'],vo.inputs['Vector']);r=DN.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=0;r.color_ramp.elements[0].color=(1,1,1,1);r.color_ramp.elements[1].position=.33;r.color_ramp.elements[1].color=(0,0,0,1);DL.new(vo.outputs['Distance'],r.inputs[0]);b2=DN.new('ShaderNodeBump');b2.inputs['Strength'].default_value=.55;b2.inputs['Distance'].default_value=.003;DL.new(r.outputs[0],b2.inputs['Height']);DL.new(b2.outputs[0],P.inputs['Coat Normal'])
if color:                                                     # flat paint, flat daylight: no shine, no ripples, no foam
    m3,N3,L3=mat('flatsea');N3['Principled BSDF'].inputs['Base Color'].default_value=(.03,.13,.20,1);N3['Principled BSDF'].inputs['Roughness'].default_value=.9;sea.data.materials.clear();sea.data.materials.append(m3)
    P.inputs['Coat Weight'].default_value=0;P.inputs['Subsurface Weight'].default_value=0
    for l_ in list(P.inputs['Roughness'].links):DL.remove(l_)
    P.inputs['Roughness'].default_value=.85;hs.inputs['Value'].default_value=1.0
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;wn,wl=W.node_tree.nodes,W.node_tree.links;bg=wn['Background']
if color:
    bg.inputs[0].default_value=(.62,.70,.78,1);bg.inputs[1].default_value=.75;l=bpy.data.lights.new('s','SUN');l.energy=1.8;l.angle=.2;lo=bpy.data.objects.new('s',l);lo.rotation_euler=(.9,.2,.6);S.collection.objects.link(lo)
elif clay:
    bg.inputs[0].default_value=(.05,.05,.05,1);bg.inputs[1].default_value=.9;l=bpy.data.lights.new('s','SUN');l.energy=1.6;l.angle=.3;lo=bpy.data.objects.new('s',l);lo.rotation_euler=(.9,.2,.6);S.collection.objects.link(lo)
else:
    e=wn.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(os.path.abspath(f'a/{HD}.hdr'));mp=wn.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value[2]=math.radians(ROT);c=wn.new('ShaderNodeTexCoord');wl.new(c.outputs['Generated'],mp.inputs[0]);wl.new(mp.outputs[0],e.inputs[0]);wl.new(e.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=float(os.environ.get('EX','1'))
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);S.collection.objects.link(cam);S.camera=cam;cd.sensor_fit='VERTICAL';cd.dof.use_dof=not(clay or color);cd.dof.aperture_fstop=.45 if SHOT=='C' else .7
R=S.render;R.engine='CYCLES';R.resolution_x=1080;R.resolution_y=1920;R.resolution_percentage=pct;C=S.cycles;C.device='CPU';C.samples=smp;C.use_adaptive_sampling=True;C.adaptive_threshold=.04;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.max_bounces=int(os.environ.get('MB','6'));C.caustics_reflective=C.caustics_refractive=False;R.use_persistent_data=True;R.use_motion_blur=False;R.motion_blur_shutter=.35
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast' if not clay else 'None';R.image_settings.file_format='JPEG';R.image_settings.quality=95
def height(x,y,t,dg):
    ev=sea.evaluated_get(dg);ok,loc,n,i=ev.ray_cast(Vector((x,y,30))-sea.location,Vector((0,0,-1)));return loc.z if ok else 0
H={};T0=float(os.environ.get('T0','2'));SP=1.1
def campos(f):
    u=f/FPS/4
    if SHOT=='A':return (.35*math.sin(u*1.2),-4.1+1.3*sm(u))
    if SHOT=='B':return (3.3*math.cos(-1.1+u*.7),3.3*math.sin(-1.1+u*.7))
    if SHOT=='D':return (.9*sm(u/1.0),-3.0-6.5*sm(u/1.0))
    return (-1.0+.35*u,-1.75)
def sm(v):v=max(0,min(1,v));return v*v*(3-2*v)
def pose(f):
    t=f/FPS;om.time=t*SP+T0;S.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
    r=.34;h=[height(x,y,t,dg) for x,y in((0,0),(r,0),(-r,0),(0,r),(0,-r))];z=sum(h)/5;cx_,cy_=campos(f)[:2];hc=max(height(cx_+a_,cy_+b_,t,dg) for a_ in(-.25,0,.25) for b_ in(-.25,0,.25));return z,(h[1]-h[2])/(2*r),(h[3]-h[4])/(2*r),hc
import json
if mode=='scan':
    N_={'A':120,'B':64,'C':54,'D':78}[SHOT];res=[]
    for k in range(0,90):
        T0=k*.6;mn=9;hs_=[]
        for f in range(0,N_,max(1,N_//7)):
            om.time=f/FPS*SP+T0;S.frame_set(f);dg=bpy.context.evaluated_depsgraph_get();z=height(0,0,0,dg);hs_.append(z);X,Y=campos(f);u=f/FPS/4
            cz=max(z*.55+.72 if SHOT=='A' else z*.5+.55 if SHOT=='B' else z*.5+.6+2.2*sm(u) if SHOT=='D' else z*.9+.6,height(X,Y,0,dg)+(.9 if SHOT=='D' else .22))
            for q in(.12,.25,.4,.55,.7,.82):mn=min(mn,cz+(z+.12-cz)*q-height(X*(1-q),Y*(1-q),0,dg))
        res.append((round(mn,2),round(max(hs_)-min(hs_),2),round(T0,1)))
    print('SCAN',SHOT,sorted(res,reverse=True)[:7]);sys.exit()
fs=list(range(a,b,st))
PF=f'p3_{os.environ.get("WS","1.5")}_{SHOT}_{T0}.json'
LO,HI=0,120
if os.path.exists(PF):PS=json.load(open(PF))
else:
    PS=[pose(f) for f in range(LO,HI)];n=6;PS=[list(p[:3])+[max(PS[max(0,min(HI-1,i+j))][3] for j in range(-8,9))] for i,p in enumerate(PS)];PS=[[sum(PS[max(0,min(HI-1,i+j))][q] for j in range(-n,n+1))/(2*n+1) for q in range(4)] for i in range(HI)];json.dump(PS,open(PF,'w'))
for f in fs+[x+1 for x in fs if st==1]:
    z,sx,sy,hc=PS[min(f,HI-1)];t=f/FPS
    piv.location=(0,0,z-.20);piv.rotation_euler=(sy*.75+.05*math.sin(t*2.3),-sx*.75+.04*math.sin(t*1.7+1),math.radians(float(os.environ.get('YAW','0')))+.12*math.sin(t*.9))
    for q in('location','rotation_euler'):piv.keyframe_insert(q,frame=f)
    u=t/4
    X,Y=campos(f);p=(X,Y,max(z*.55+.72 if SHOT=='A' else z*.5+.55 if SHOT=='B' else z*.5+.6+2.2*sm(u/1.0) if SHOT=='D' else z*.9+.6,hc+(.9 if SHOT=='D' else .22)));tg,ln={'A':((0,0,z*.8+.33),46),'B':((0,0,z*.9+.3),42),'C':((0,-.1,z+.48),70),'D':((0,0,z*.7+.35),34)}[SHOT]
    cam.location=p;d=Vector(tg)-Vector(p);cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cd.lens=ln;cd.dof.focus_distance=d.length-.22
    for q in('location','rotation_euler'):cam.keyframe_insert(q,frame=f)
    cd.dof.keyframe_insert('focus_distance',frame=f)
om.time=LO/FPS*SP+T0;om.keyframe_insert('time',frame=LO);om.time=HI/FPS*SP+T0;om.keyframe_insert('time',frame=HI)
act=sea.animation_data.action
try:
    for fc in act.fcurves:
        for kp in fc.keyframe_points:kp.interpolation='LINEAR'
except AttributeError:
    for ly in act.layers:
        for s_ in ly.strips:
            for cb in s_.channelbags:
                for fc in cb.fcurves:
                    for kp in fc.keyframe_points:kp.interpolation='LINEAR'
import time
os.makedirs(out,exist_ok=True)
STEP=float(os.environ.get('STEP','0'));jobs=[(f,f) for f in fs] if not STEP else [(k,a+k*STEP) for k in range(int(os.environ.get('K0','0')),int(os.environ['K1']))]
for k_,f in jobs:
    p=f'{out}/{k_:04d}.jpg'
    if os.path.exists(p) and st==1:continue
    T=time.time();S.frame_set(int(f),subframe=f-int(f));R.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True);print('T',k_,round(time.time()-T,1),flush=True)
