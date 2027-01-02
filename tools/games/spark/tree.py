# single firs as cut-outs: python3 tree.py
import re
s=open('forest.py').read()
i=s.index("# ground with gentle bumps");j=s.index("# fire light, moon");k=s.index("# camera: level")
head=s[:i].replace("out,pct,smp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])","K,smp=int(sys.argv[1]),int(sys.argv[2])")
body=head+"put(fir[K],0,0,0,1,.6)\n"+"""def lamp(t,e,c,loc,rot):
    l=bpy.data.lights.new('l',t);l.energy=e;l.color=c;l.angle=.02;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot
lamp('SUN',6,(.6,.74,1),(0,0,10),(-1.0,.5,0));lamp('SUN',.5,(.5,.65,1),(0,0,10),(1.2,-.5,0))
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.10,.16,.28,1);W.node_tree.nodes['Background'].inputs[1].default_value=.5
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;c.type='ORTHO';c.ortho_scale=9.2;co.location=(0,-20,4.5);co.rotation_euler=(math.pi/2,0,0)
R=S.render;R.engine='CYCLES';R.resolution_x=768;R.resolution_y=1280;R.film_transparent=True;C=S.cycles;C.device='CPU';C.samples=smp;C.use_denoising=True;C.transparent_max_bounces=24
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';R.image_settings.file_format='PNG';R.image_settings.color_mode='RGBA';R.filepath=os.path.abspath(f'tree{K}.png');bpy.ops.render.render(write_still=True)
"""
exec(compile(body,'tree','exec'))
