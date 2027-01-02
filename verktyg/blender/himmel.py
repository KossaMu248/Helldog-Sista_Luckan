"""Ovädershimlen i slut A: svarta moln som en riktig volym i Blender (Cycles), sedda runt om från marken.
   blender -b -P verktyg/blender/himmel.py -- <mapp> [bredd] [prover]
   Varje ljus har sin egen kanal i bilden, så att spelet (himmel.js) kan låta dem pulsera var för sig:
     rött  = skenet bakom molnen, grupp 1, och himlen i gluggarna
     grönt = skenet bakom molnen, grupp 2
     blått = det svaga ljuset framifrån som ger molnen form
   Skriver <mapp>/himmel.png. Packas till src/himmelbild.js av himmelpack.py."""
import bpy, sys, math, random
a=sys.argv[sys.argv.index('--')+1:]; UT=a[0]; W=int(a[1]) if len(a)>1 else 1024; N=int(a[2]) if len(a)>2 else 48
LAT=(-1,62)
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; random.seed(66)
s.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices()
for d in p.devices: d.use=d.type=='OPTIX'
c=s.cycles; c.device='GPU'; c.samples=N; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.volume_bounces=3; c.max_bounces=5; c.use_adaptive_sampling=True; c.adaptive_threshold=.03
for k,v in(('volume_step_rate',1.),('volume_max_steps',512),('volume_biased',True)):
    try: setattr(c,k,v)
    except Exception as e: print('saknas',k)
s.view_settings.view_transform='Raw'; s.render.resolution_x=W; s.render.resolution_y=round(W*(LAT[1]-LAT[0])/360); s.render.image_settings.color_depth='16'
# ---------- molnen ----------
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,19)); o=bpy.context.object; o.scale=(330,330,24)
m=bpy.data.materials.new('moln'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); n=t.nodes.new; L=t.links.new
ut=n('ShaderNodeOutputMaterial'); v=n('ShaderNodeVolumePrincipled'); v.inputs['Color'].default_value=(.62,.62,.62,1); v.inputs['Anisotropy'].default_value=.35; L(v.outputs[0],ut.inputs['Volume'])
geo=n('ShaderNodeNewGeometry'); P=geo.outputs['Position']
def M(op,x,y=None,z=None,kl=False):
    q=n('ShaderNodeMath'); q.operation=op; q.use_clamp=kl
    for i,u in enumerate((x,y,z)):
        if u is None: continue
        if isinstance(u,(int,float)): q.inputs[i].default_value=u
        else: L(u,q.inputs[i])
    return q.outputs[0]
def brus(sk,de,ru=.55,dis=0,z=1.,flytt=0):
    k=n('ShaderNodeMapping'); k.inputs['Scale'].default_value=(1,1,z); k.inputs['Location'].default_value=(flytt,flytt*.7,0); L(P,k.inputs[0]); q=n('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=sk; q.inputs['Detail'].default_value=de; q.inputs['Roughness'].default_value=ru; q.inputs['Distortion'].default_value=dis; L(k.outputs[0],q.inputs['Vector']); return q.outputs[0]
def bubbel(sk,de):
    q=n('ShaderNodeTexVoronoi'); q.feature='SMOOTH_F1'; q.inputs['Scale'].default_value=sk; q.inputs['Detail'].default_value=de; q.inputs['Roughness'].default_value=.5; q.inputs['Smoothness'].default_value=.35; q.normalize=True; L(P,q.inputs['Vector']); return M('SUBTRACT',1.,q.outputs['Distance'])
sep=n('ShaderNodeSeparateXYZ'); L(P,sep.inputs[0]); Z=sep.outputs[2]
stor=brus(.045,3,.55,.6,.35,31); mitt=brus(.15,8,.6,.3,1.1,5); bub=bubbel(.19,4)
# undersidan buktar ner i säckar, ovansidan tornar upp sig där det är tätt
bas=M('ADD',8.2,M('MULTIPLY',M('SUBTRACT',1.,bub),10.)); topp=M('ADD',9.5,M('MULTIPLY',M('SUBTRACT',stor,.30),50.))
under=M('MULTIPLY',M('SUBTRACT',Z,bas),.42,kl=True); over=M('MULTIPLY',M('SUBTRACT',topp,Z),.16,kl=True)
form=M('ADD',M('MULTIPLY',mitt,.95),M('MULTIPLY',bub,.55)); tat=M('MULTIPLY',M('SUBTRACT',form,M('SUBTRACT',1.10,M('MULTIPLY',stor,.72))),13.,kl=True)
L(M('MULTIPLY',M('MULTIPLY',tat,M('MULTIPLY',under,over)),4.5),v.inputs['Density']); o.data.materials.append(m)
# ---------- ljusen ----------
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.42,.20,0,1)
# himlen syns i gluggarna men lyser inte upp molnen: annars blir allt grått dis
b_=w.node_tree.nodes['Background']; lp=w.node_tree.nodes.new('ShaderNodeLightPath'); w.node_tree.links.new(lp.outputs['Is Camera Ray'],b_.inputs[1])
def lampa(x,y,z,f,e,r):
    l=bpy.data.lights.new('l','POINT'); l.energy=e; l.color=f; l.shadow_soft_size=r; q=bpy.data.objects.new('l',l); q.location=(x,y,z); s.collection.objects.link(q); q.visible_camera=False
for i in range(34):
    g=i%2; b=i/34*2*math.pi+random.uniform(-.12,.12); d=random.choice((16,26,40,64,95))*random.uniform(.85,1.15); lampa(d*math.cos(b),d*math.sin(b),random.uniform(21,30),(0,1,0) if g else (1,0,0),(6+d*.34)*900,4)
sol=bpy.data.lights.new('sol','SUN'); sol.energy=5.; sol.color=(0,0,1); sol.angle=.25; q=bpy.data.objects.new('sol',sol); q.rotation_euler=(math.radians(118),0,math.radians(35)); s.collection.objects.link(q)
# ---------- kameran: hela varvet ----------
k=bpy.data.cameras.new('k'); k.type='PANO'; k.clip_end=2000
for x in(k,getattr(k,'cycles',None)):
    try: x.panorama_type='EQUIRECTANGULAR'; x.latitude_min=math.radians(LAT[0]); x.latitude_max=math.radians(LAT[1]); x.longitude_min=-math.pi; x.longitude_max=math.pi; break
    except Exception as e: print('kamera',e)
q=bpy.data.objects.new('k',k); q.rotation_euler=(math.pi/2,0,0); s.collection.objects.link(q); s.camera=q
s.render.filepath=UT+'/himmel.png'; import time; T0=time.time(); bpy.ops.render.render(write_still=True); print('KLART',round(time.time()-T0),'s')
