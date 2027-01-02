# python3 forest.py out.png pct samples   camp clearing plate (fire-lit), transparent sky
import bpy,sys,math,random,os
from mathutils import Vector
out,pct,smp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def imp(a):
    b=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'a/{a}/{a}.gltf');return [o for o in bpy.data.objects if o not in b and o.type=='MESH']
def put(src,x,y,z=0,s=1,rz=0,rx=0,ry=0):
    o=bpy.data.objects.new('i',src.data);S.collection.objects.link(o);o.location=(x,y,z);o.scale=(s,)*3;o.rotation_mode='XYZ';o.rotation_euler=(rx+(math.pi/2 if 0 else 0),ry,rz);return o
fir=imp('fir_sapling_medium');pit=imp('stone_fire_pit');stump=imp('tree_stump_01');log=imp('dead_tree_trunk_02');br=imp('dry_branches_medium_01');fern=imp('fern_02');rock=imp('rock_moss_set_01')
for o in fir+stump+log+br+fern+rock+pit:o.hide_render=True
# ground with gentle bumps
bpy.ops.mesh.primitive_grid_add(size=60,x_subdivisions=240,y_subdivisions=240);g=bpy.context.object
for v in g.data.vertices:
    x,y=v.co.x,v.co.y;r=math.hypot(x,y);k=min(1,max(0,(r-1)/3));v.co.z=k*(.09*math.sin(x*1.3+y*.7)+.06*math.sin(x*2.9-y*2.1)+.03*math.sin(x*6+y*5))+max(0,r-9)*.05

for p in g.data.polygons:p.use_smooth=True
m=bpy.data.materials.new('g');m.use_nodes=True;N,L=m.node_tree.nodes,m.node_tree.links;B=N['Principled BSDF'];tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(22,22,22);L.new(tc.outputs['UV'],mp.inputs[0])
def im(f,nc):
    t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath('a/'+f));t.image.colorspace_settings.name='Non-Color' if nc else 'sRGB';L.new(mp.outputs[0],t.inputs[0]);return t
L.new(im('forrest_ground_01_diff.jpg',0).outputs[0],B.inputs['Base Color']);L.new(im('forrest_ground_01_rough.jpg',1).outputs[0],B.inputs['Roughness']);nm=N.new('ShaderNodeNormalMap');L.new(im('forrest_ground_01_nor_gl.jpg',1).outputs[0],nm.inputs['Color']);nm.inputs['Strength'].default_value=1.2;L.new(nm.outputs[0],B.inputs['Normal']);g.data.materials.append(m)
put(pit[0],0,0,0,1.35,.4)
for i in range(7):
    a=i/7*6.28+.3;put(br[i%3],.24*math.cos(a),.24*math.sin(a),.22,.9,a+1.57,-.62)
put(log[0],-2.5,1.3,.05,.62,.5);put(stump[0],2.35,.7,0,.62,1.2);put(rock[4],3.7,2.6,-.3,.6,.5);put(rock[1],-4.2,3.2,-.35,.7,2)
for x,y,s in((-1.6,2.3,1.1),(1.5,2.5,1),(3.1,1.6,1.2),(-3.4,.4,1.2),(2.9,-.9,1.1),(-2.2,-1.2,1.1),(-4.3,2.2,1.4),(4.2,.3,1.3),(.4,3.6,1.2)):put(fern[random.randrange(4)],x,y,0,s*1.25,random.random()*6)
T=[(-3.5,3.4,1.3,0),(3.7,3.9,1.4,1),(-5.3,6.2,1.6,1),(5.4,6.6,1.6,0),(.6,8.2,1.7,0),(-1.9,9.5,1.85,1),(2.6,10.5,1.8,2),(-7.4,9.5,1.9,0),(7.6,10,1.9,1),(-4.4,12.5,2,0),(4.9,13.5,2,1),(0,15,2.1,1),(-8,15,2.2,1),(8.8,15.5,2.2,0),(-5.2,2.4,1.1,2),(5.6,2.9,1.15,2)]
for x,y,s,k in T:put(fir[k],x,y,-.05,s,random.random()*6)
# fire light, moon, faint sky
def lamp(t,e,c,loc,sz=.1,rot=None):
    l=bpy.data.lights.new('l',t);l.energy=e;l.color=c;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=loc
    if t=='SUN':l.angle=.01
    else:l.shadow_soft_size=sz
    if rot:o.rotation_euler=rot
    return o
lamp('POINT',1700,(1,.42,.12),(0,-.1,1.0),.3);lamp('POINT',60,(1,.35,.08),(0,-.05,.3),.12)
lamp('SUN',3.2,(.55,.7,1),(0,0,10),rot=(-1.05,.25,.4))
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.10,.16,.28,1);W.node_tree.nodes['Background'].inputs[1].default_value=.45
# camera: level, tall picture, lens shift keeps the trees straight
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;D=7.5;co.location=(0,-D,1.55);co.rotation_euler=(math.pi/2,0,0)
Wm,Hm,BOT=7.2,12.8,-1.9;c.type='PERSP';c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*D/Wm;c.shift_y=((BOT+Hm/2)-1.55+0)/Wm
R=S.render;R.engine='CYCLES';R.resolution_x=1152;R.resolution_y=2048;R.resolution_percentage=pct;R.film_transparent=True;C=S.cycles;C.device='CPU';C.samples=smp;C.use_denoising=True;C.adaptive_threshold=.03;C.max_bounces=5;C.transparent_max_bounces=24
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.3;R.image_settings.file_format='PNG';R.image_settings.color_mode='RGBA';R.filepath=os.path.abspath(out);bpy.ops.render.render(write_still=True)
