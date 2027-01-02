"""Elden och röken i finalen: en riktig gassimulering i Blender, fotograferad bildruta för bildruta.
   blender -P verktyg/blender/eld.py -- <mapp> eld|rok      (i ett synligt fönster: man ser lågan växa)
   Skriver <mapp>/<eld|rok>_NNN.png. verktyg/blender/eldbok.py lägger ihop dem till src/eldbok.js.
   Färgerna sätts i spelet (eldbok.js ger bara hetta, täthet och ljus), så att lågorna får samma tecknade kanter som allt annat."""
import bpy, sys, os, math, time
UT, VAD = sys.argv[sys.argv.index('--')+1:][:2]
ELD = VAD=='eld'; os.makedirs(UT, exist_ok=True)
FRAN, TILL = (46,110) if ELD else (70,134)          # det som fotograferas; början är när lågan tar sig
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
sc=bpy.context.scene; sc.frame_start=1; sc.frame_end=TILL; sc.render.fps=24
B,DJ,H = (2.0,1.3,4.0) if ELD else (3.0,2.2,3.0)
# rummet där gasen räknas
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,H/2)); dom=bpy.context.object; dom.name='rum'; dom.scale=(B,DJ,H); bpy.ops.object.transform_apply(location=False,scale=True)
m=dom.modifiers.new('f','FLUID'); m.fluid_type='DOMAIN'; d=m.domain_settings; d.domain_type='GAS'; d.resolution_max=139 if ELD else 104
d.cache_type='REPLAY'; d.cache_directory=os.path.join(UT,'cache_'+VAD); d.cache_frame_start=1; d.cache_frame_end=TILL
for s in('front','back','left','right','top'): setattr(d,'use_collision_border_'+s,False)
d.use_collision_border_bottom=True; d.vorticity=.12; d.alpha=.6 if ELD else .25; d.beta=4.2 if ELD else 1.1; d.time_scale=1.0
if ELD: d.burning_rate=.42; d.flame_smoke=.2; d.flame_vorticity=.3; d.flame_ignition=1.5; d.flame_max_temp=3.2
d.use_dissolve_smoke=True; d.dissolve_speed=30 if ELD else 75
# där det brinner: flera små källor som vandrar, så att tungorna delar sig
import random; random.seed(4); kallor=[]
for i in range(5):
    x=(i/4-.5)*(.95 if ELD else 1.3); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.17 if ELD else .3,location=(x,(random.random()-.5)*.3,.12)); k=bpy.context.object; kallor.append((k,x,random.random()*6.28)); k.scale=(1,1,.5)
    q=k.modifiers.new('f','FLUID'); q.fluid_type='FLOW'; f=q.flow_settings; f.flow_type='FIRE' if ELD else 'SMOKE'; f.flow_behavior='INFLOW'; f.fuel_amount=1.15; f.density=1.0; f.temperature=1.4; f.use_initial_velocity=True; f.velocity_coord[2]=1.5 if ELD else .6; f.surface_distance=.6
    for n in range(1,TILL+1,6):
        t=n/24; k.location.x=x+.09*math.sin(t*5+kallor[-1][2]); k.location.y=.14*math.sin(t*4.1+i*2); k.keyframe_insert('location',frame=n); f.fuel_amount=.75+.55*abs(math.sin(t*3.3+i*1.7)); f.keyframe_insert('fuel_amount',frame=n)
    k.hide_render=True; k.display_type='WIRE'
# materialet: hetta i rött för elden; rök som riktig rök i vitt ljus
mt=bpy.data.materials.new('gas'); mt.use_nodes=True; N=mt.node_tree.nodes; L=mt.node_tree.links; N.clear(); ut=N.new('ShaderNodeOutputMaterial')
if ELD:
    a=N.new('ShaderNodeAttribute'); a.attribute_name='flame'; r=N.new('ShaderNodeMath'); r.operation='MULTIPLY'; r.inputs[1].default_value=1.5; e=N.new('ShaderNodeEmission'); L.new(a.outputs['Fac'],r.inputs[0]); L.new(r.outputs[0],e.inputs['Strength']); L.new(e.outputs[0],ut.inputs['Volume'])
else:
    a=N.new('ShaderNodeAttribute'); a.attribute_name='density'; r=N.new('ShaderNodeMath'); r.operation='MULTIPLY'; r.inputs[1].default_value=16; p=N.new('ShaderNodeVolumePrincipled'); p.inputs['Color'].default_value=(.82,.82,.82,1); p.inputs['Density Attribute'].default_value=''; L.new(a.outputs['Fac'],r.inputs[0]); L.new(r.outputs[0],p.inputs['Density']); L.new(p.outputs[0],ut.inputs['Volume'])
    for loc,en in(((-4,-3,7),900),((4,-5,1),60)):
        bpy.ops.object.light_add(type='AREA',location=loc); l=bpy.context.object; l.data.energy=en; l.data.size=2; l.rotation_euler=(__import__('mathutils').Vector((0,0,1.4))-l.location).to_track_quat('-Z','Y').to_euler()
dom.data.materials.append(mt)
bpy.ops.object.camera_add(location=(0,-9,H/2),rotation=(math.pi/2,0,0)); cam=bpy.context.object; cam.data.type='ORTHO'; cam.data.ortho_scale=max(B,H); sc.camera=cam
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=0 if ELD else .12
sc.render.engine='CYCLES'; c=sc.cycles; c.samples=32; c.use_denoising=True; c.volume_max_steps=256
try:
    P=bpy.context.preferences.addons['cycles'].preferences; P.compute_device_type='OPTIX'; P.get_devices(); [setattr(x,'use',True) for x in P.devices]; c.device='GPU'
except Exception as e_: print('GPU',e_)
sc.render.film_transparent=True; sc.view_settings.view_transform='Standard'; sc.render.resolution_x=256 if ELD else 320; sc.render.resolution_y=512 if ELD else 320; sc.render.image_settings.color_mode='RGBA'; sc.render.image_settings.file_format='PNG'
st={'n':0,'t0':time.time()}
def vy():
    for w_ in bpy.context.window_manager.windows:
        for ar in w_.screen.areas:
            if ar.type=='VIEW_3D':
                v=ar.spaces.active; v.shading.type='SOLID'; v.overlay.show_floor=False; r3=v.region_3d; r3.view_perspective='PERSP'; r3.view_location=(0,0,H/2); r3.view_distance=6.5; r3.view_rotation=__import__('mathutils').Euler((math.radians(82),0,.35)).to_quaternion(); ar.tag_redraw()
def tick():
    vy(); st['n']+=1; n=st['n']
    if n>TILL: open(f'{UT}/{VAD}_klar.txt','w').write('%.0f s'%(time.time()-st['t0'])); bpy.app.timers.register(lambda:bpy.ops.wm.quit_blender() and None,first_interval=.5); return None
    sc.frame_set(n)
    if n>=FRAN and n<TILL: sc.render.filepath=f'{UT}/{VAD}_{n-FRAN:03d}.png'; bpy.ops.render.render(write_still=True)
    open(f'{UT}/{VAD}_nu.txt','w').write('%d/%d %.0f s'%(n,TILL,time.time()-st['t0']))
    return .01
bpy.app.timers.register(tick,first_interval=1.5)
