"""Mynningsflamman ur Bettan: en kort stråle brinnande krut ur pipan, simulerad som gas. Körs utan fönster:
   blender -b -P mynning.py -- <mapp>      ger <mapp>/my_NNN.png (hettan i rött, rökens täthet i grönt), strålen går uppåt i bilden. mynningsbok.py lägger ihop dem till src/mynningsbok.js"""
import bpy,sys,math,os,random
UT=sys.argv[sys.argv.index('--')+1]; os.makedirs(UT,exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; random.seed(7); B,H,TILL=1.2,2.1,20
sc.frame_start=1; sc.frame_end=TILL
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,H/2)); dom=bpy.context.object; dom.scale=(B,B,H); bpy.ops.object.transform_apply(scale=True)
m=dom.modifiers.new('f','FLUID'); m.fluid_type='DOMAIN'; d=m.domain_settings; d.domain_type='GAS'; d.resolution_max=118; d.cache_type='REPLAY'; d.cache_directory=UT+'/cache_my'; d.cache_frame_end=TILL
d.use_adaptive_timesteps=True; d.timesteps_max=5; d.timesteps_min=2; d.time_scale=.4; d.alpha=0; d.beta=.5; d.vorticity=.35; d.burning_rate=1.1; d.flame_smoke=1.2; d.flame_vorticity=.8; d.use_dissolve_smoke=False
for s in('bottom','top','left','right','front','back'): setattr(d,'use_collision_border_'+s,False)
# en rak kärna och några snedare strålar runt om: hagel, krut och förladdning
for i in range(6):
    a=i*1.2566; r=0 if i==5 else .045
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.075 if i==5 else .05,location=(math.cos(a)*r,math.sin(a)*r,.12)); k=bpy.context.object; q=k.modifiers.new('f','FLUID'); q.fluid_type='FLOW'; f=q.flow_settings; f.flow_type='BOTH'; f.flow_behavior='INFLOW'; f.density=.9; f.temperature=1; f.use_initial_velocity=True
    v=(0,0,34) if i==5 else (math.cos(a)*(5+random.random()*4),math.sin(a)*(5+random.random()*4),17+random.random()*9); f.velocity_coord=v
    f.fuel_amount=1.8; f.use_inflow=True; f.keyframe_insert('use_inflow',frame=1); f.use_inflow=False; f.keyframe_insert('use_inflow',frame=6 if i==5 else 4)
    k.hide_render=True
mt=bpy.data.materials.new('g'); mt.use_nodes=True; N=mt.node_tree.nodes; L=mt.node_tree.links; N.clear(); ut=N.new('ShaderNodeOutputMaterial'); c=N.new('ShaderNodeCombineColor')
for namn,styrka,kanal in(('flame',2.6,0),('density',1.5,1)):
    a=N.new('ShaderNodeAttribute'); a.attribute_name=namn; r=N.new('ShaderNodeMath'); r.operation='MULTIPLY'; r.inputs[1].default_value=styrka; L.new(a.outputs['Fac'],r.inputs[0]); L.new(r.outputs[0],c.inputs[kanal])
e=N.new('ShaderNodeEmission'); L.new(c.outputs[0],e.inputs['Color']); L.new(e.outputs[0],ut.inputs['Volume']); dom.data.materials.append(mt)
bpy.ops.object.camera_add(location=(0,-9,H/2),rotation=(math.pi/2,0,0)); cam=bpy.context.object; cam.data.type='ORTHO'; cam.data.ortho_scale=H; sc.camera=cam
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=0
sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=24; cy.use_denoising=True
try:
    P=bpy.context.preferences.addons['cycles'].preferences; P.compute_device_type='OPTIX'; P.get_devices(); [setattr(x,'use',True) for x in P.devices]; cy.device='GPU'
except Exception as e_: print('GPU',e_)
sc.view_settings.view_transform='Standard'; sc.render.resolution_x=256; sc.render.resolution_y=384; sc.render.image_settings.file_format='PNG'
for n in range(1,TILL+1):
    sc.frame_set(n); sc.render.filepath=f'{UT}/my_{n:03d}.png'; bpy.ops.render.render(write_still=True)
print('KLAR')
