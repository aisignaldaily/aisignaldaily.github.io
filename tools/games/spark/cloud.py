# moonlit volume clouds as cut-outs: python3 cloud.py seed out w h samples
import bpy,sys,math,random,os
sd,out,w,h,smp=int(sys.argv[1]),sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);random.seed(sd)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;A=w/h;o.scale=(4*A,2.4,4)
m=bpy.data.materials.new('v');m.use_nodes=True;N,L=m.node_tree.nodes,m.node_tree.links;N.clear();O=N.new('ShaderNodeOutputMaterial');V=N.new('ShaderNodeVolumePrincipled');L.new(V.outputs[0],O.inputs['Volume']);V.inputs['Color'].default_value=(.92,.94,1,1);V.inputs['Anisotropy'].default_value=.55
tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.noise_dimensions='4D';n.inputs['W'].default_value=sd*3.7;n.inputs['Scale'].default_value=.95;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.62
mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(4*A,2.4,4);L.new(tc.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],n.inputs['Vector'])
def M(op,a,b=None,c=None):
    x=N.new('ShaderNodeMath');x.operation=op
    for i,v in enumerate((a,b,c)):
        if v is None:continue
        if isinstance(v,(int,float)):x.inputs[i].default_value=v
        else:L.new(v,x.inputs[i])
    return x.outputs[0]
sp=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sp.inputs[0]);X,Y,Z=sp.outputs
# flat-ish base, puffy top, soft ends (object space -.5..5)
r=M('ADD',M('ADD',M('POWER',M('ABSOLUTE',M('MULTIPLY',X,2.15)),2.6),M('POWER',M('ABSOLUTE',M('MULTIPLY',Y,2.1)),2)),M('POWER',M('ABSOLUTE',M('MULTIPLY',M('ADD',Z,.12),2.7)),2))
d=M('SUBTRACT',M('MULTIPLY',n.outputs[0],1.75),M('ADD',M('MULTIPLY',r,.62),.52));d=M('MULTIPLY',M('MAXIMUM',d,0),15);L.new(d,V.inputs['Density']);o.data.materials.append(m)
def sun(e,c,rx,ry):
    l=bpy.data.lights.new('l','SUN');l.energy=e;l.color=c;l.angle=.02;b=bpy.data.objects.new('l',l);S.collection.objects.link(b);b.rotation_euler=(rx,ry,0)
sun(9,(.72,.83,1),-.75,.45);sun(.6,(.4,.5,.9),1.2,0)
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.08,.13,.28,1);W.node_tree.nodes['Background'].inputs[1].default_value=.8
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;c.type='ORTHO';c.ortho_scale=4*max(A,1);co.location=(0,-12,0);co.rotation_euler=(math.pi/2,0,0)
R=S.render;R.engine='CYCLES';R.resolution_x=w;R.resolution_y=h;R.film_transparent=True;C=S.cycles;C.device='CPU';C.samples=smp;C.use_denoising=True;C.volume_bounces=4;C.max_bounces=6
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';R.image_settings.file_format='PNG';R.image_settings.color_mode='RGBA';R.filepath=os.path.abspath(out);bpy.ops.render.render(write_still=True)
