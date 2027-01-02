# Att baka: en figur byggs mycket fint (tyg som fallit på riktigt, sömmar, hårstrån), och detaljerna bakas till två bilder som spelet lägger på en lätt form. Läses in av raggare.py.
# hel  = den fina formen: lista av (punkter, ytor, färg per punkt, mt)
# ATL  = {person: {del: [hel, antal punkter i den lätta formen]}}
import os, tempfile
ATL={}
def fin(P,F,n,*med):
    """delar varje yta i fyra n gånger, mjukt. med: fler uppsättningar punkter med samma ytor (t.ex. hur tyget låg innan det föll)"""
    ut=[]
    for Q in(P,*med):
        o=obj(Q,F); m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=n; m.subdivision_type='CATMULL_CLARK'; ut.append(nat(o))
    return (ut[0][0],ut[0][1],*[u[0] for u in ut[1:]])
def kant(F):
    """ytans fria kant: kanterna i den riktning ytorna går"""
    F=A(F); e=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); s=np.sort(e,1); _,i,c=np.unique(s,axis=0,return_index=True,return_counts=True); return e[i[c==1]]
TUNN={}                                         # tyg med två sidor: hur många av ytorna som är utsidan
def tjock(P,F,d,C=None):
    """ger tyget tjocklek d: en insida, och en kant runt om"""
    N=normaler(P,F); n=len(P); e=kant(F); TUNN[2*n,2*len(F)+2*len(e)]=len(F); return np.vstack([P,P-N*d]),np.vstack([F,F[:,::-1]+n,np.c_[e[:,1],e[:,0],e[:,0]+n],np.c_[e[:,1],e[:,0]+n,e[:,1]+n]])
SK_=1/75.                                       # en människa är 135 i spelet och 1,8 m i simuleringen
def duk(P,F,kropp,nal,vaxt=.05,bilder=50,styv=1.,mass=.35,luft=.45,tyngd=1.,boj=8.,kval=7,sjalv=True,stel=.6):
    """tyget faller på kroppen. nal: 0-1 per punkt, hur hårt det sitter fast. vaxt: hur mycket större tyget är än kroppen"""
    sc=bpy.context.scene; k=obj(A(kropp[0])*SK_,kropp[1]); m=k.modifiers.new('c','COLLISION'); k.collision.thickness_outer=luft*SK_*.6; k.collision.cloth_friction=12; k.collision.damping=.6
    o=obj(P*SK_,F); g=o.vertex_groups.new(name='nal')
    for i,w in enumerate(nal):
        if w>.001: g.add([i],float(w),'REPLACE')
    c=o.modifiers.new('t','CLOTH'); s=c.settings; s.quality=kval; s.mass=mass; s.tension_stiffness=s.compression_stiffness=35*styv; s.shear_stiffness=12*styv; s.bending_stiffness=boj; s.tension_damping=s.compression_damping=12; s.air_damping=2.; s.vertex_group_mass='nal'; s.pin_stiffness=stel; s.shrink_min=-vaxt; s.effector_weights.gravity=tyngd
    q=c.collision_settings; q.use_collision=True; q.collision_quality=4; q.distance_min=luft*SK_*.6; q.use_self_collision=sjalv; q.self_distance_min=.25*SK_; c.point_cache.frame_end=bilder+2; sc.frame_start=1; sc.frame_end=bilder+2
    for b in range(1,bilder+1): sc.frame_set(b)
    p,_=nat(o,False); sc.frame_set(1)
    for x in(o,k): d=x.data; bpy.data.objects.remove(x); bpy.data.meshes.remove(d)
    return p/SK_
def skal_(P,F,val,ut):
    """den del av kroppens yta där val(P) > 0, lyft ut. Kanten jämnas ut"""
    N=normaler(P,F); l=val(P); f=F[(l>0)[F].all(1)]; u=np.unique(f); ix=np.full(len(P),-1); ix[u]=np.arange(len(u)); Q=P[u]+N[u]*ut; f=ix[f]
    e=kant(f)
    for _ in range(10):
        S=np.zeros_like(Q); c=np.zeros(len(Q)); np.add.at(S,e[:,0],Q[e[:,1]]); np.add.at(S,e[:,1],Q[e[:,0]]); np.add.at(c,e.ravel(),1); k=np.unique(e); Q[k]=Q[k]*.5+.5*S[k]/c[k][:,None]
    fri=np.ones(len(Q)); fri[np.unique(e)]=0; nara=1-fri; M=mjuka(nara[:,None],f,5)[:,0]; Q=mjuka(Q,f,14,fri*sm(.004,.05,M))      # raden innanför kanten flyttar med, annars viker sig tyget
    return Q,f
def bage(Q,n=24):
    """hur långt från mitten (fram eller bak) längs kroppens rundning, så att ett märke inte dras ut åt sidorna"""
    y0,y1=Q[:,1].min(),Q[:,1].max(); yy=np.linspace(y0,y1,n); A_=[];B_=[]; th=np.linspace(0,math.pi/2,40)
    for y in yy: m=np.abs(Q[:,1]-y)<(y1-y0)/n*1.5; A_.append(np.percentile(np.abs(Q[m,0]),98)); B_.append((np.percentile(Q[m,2],97)-np.percentile(Q[m,2],3))/2)
    A_=np.convolve(np.pad(A_,2,'edge'),np.ones(5)/5,'valid'); B_=np.convolve(np.pad(B_,2,'edge'),np.ones(5)/5,'valid'); a=np.interp(Q[:,1],yy,A_); b_=np.interp(Q[:,1],yy,B_); t=np.arctan2(np.abs(Q[:,0])/a,np.maximum(np.abs(Q[:,2]),0)/b_); r=np.clip(b_/a,.3,1.5); rr=np.linspace(.3,1.5,25); S=A([np.r_[0,np.cumsum(np.hypot(np.cos((th[1:]+th[:-1])/2),k*np.sin((th[1:]+th[:-1])/2))*(th[1]-th[0]))] for k in rr]); i=np.clip((r-.3)/1.2*24,0,23.999); j=np.clip(t/(math.pi/2)*39,0,38.999); i0,j0=i.astype(int),j.astype(int); fi,fj=i-i0,j-j0
    return np.sign(Q[:,0])*a*(S[i0,j0]*(1-fi)*(1-fj)+S[i0+1,j0]*fi*(1-fj)+S[i0,j0+1]*(1-fi)*fj+S[i0+1,j0+1]*fi*fj)
def brus(P,s,fro=0):
    """mjukt brus, ungefär -1 till 1"""
    from mathutils import noise; o=Vector((fro*7.3,fro*3.1,fro*5.7)); return A([noise.noise(Vector(p)*s+o) for p in P])
class Duk:
    """en målad bild i kroppens mått (raggarduk.py): färg, hur mycket det täcker, och hur mycket det sticker ut"""
    def __init__(s,namn): z=np.load(f'{MAPP}/duk_{namn}.npz'); s.C=z['C'].astype(float)/255; s.H=z['H'].astype(float); s.b=z['b']; s.px=s.C.shape[1]/(s.b[1]-s.b[0])
    def prov(s,x,y):
        f=s.C; h=s.H; hh,w=h.shape; u=np.clip((x-s.b[0])*s.px-.5,0,w-1.001); v=np.clip((s.b[3]-y)*s.px-.5,0,hh-1.001); i,j=u.astype(int),v.astype(int); a,b=u-i,v-j
        T=lambda M:(M[j,i].T*(1-a)*(1-b)+M[j,np.minimum(i+1,w-1)].T*a*(1-b)+M[np.minimum(j+1,hh-1),i].T*(1-a)*b+M[np.minimum(j+1,hh-1),np.minimum(i+1,w-1)].T*a*b).T
        return T(f),T(h)
def hel(namn,d,P,F,C,mt,antal):
    C=np.broadcast_to(A(C,float),(len(P),3)); ATL.setdefault(namn,{}).setdefault(d,[]).append((A(P,float),A(F),C,np.full(len(P),float(mt)),antal))
def monster(p,f,P,F,d):
    """delar en form i få och stora bitar, som ett mönster: fram, bak, och tygets avigsida för sig. Ger bitens nummer per yta (jämna 10-tal är avigan)"""
    c=p[f].mean(1); N=normaler(p,f); M=mjuka(N,f,3 if d in('kaross','hjul') else 14); m=M[f].mean(1); fn=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]); fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-9
    nu=TUNN.get((len(P),len(F)))
    if nu: t=BVHTree.FromPolygons(P.tolist(),A(F).tolist()); i=A([t.find_nearest(Vector(a+b*.05))[2] for a,b in zip(c,fn)]); inn=((i>=nu)&(i<2*nu)); m=np.where(inn[:,None],-m,m); l=(m[:,2]<0)*1+inn*10
    elif d=='kaross' and len(f)>9000: l=np.argmax(np.c_[m*A([1,1.1,1.15]),-m*A([1,1.1,1.15])],1); l=l+10*((l==4)&(c[:,1]<36))           # bilens undersida syns aldrig
    elif d in('sko','har','kaross','hjul') or len(f)<700: l=np.argmax(np.c_[m*A([1,1.1,1.15]),-m*A([1,1.1,1.15])],1)
    else: l=(m[:,2]<0)*1
    e=np.sort(np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1); q,iv=np.unique(e,axis=0,return_inverse=True); iv=iv.ravel(); G=[[] for _ in q]; k=len(f); [G[x].append(i%k) for i,x in enumerate(iv)]; nb=[[] for _ in range(k)]
    for g in G:
        for x in g: nb[x]+=[y for y in g if y!=x]
    for _ in range(8):
        ny=l.copy()
        for i in range(k):
            r=[l[j] for j in nb[i]]+[l[i]]; a,cn=np.unique(r,return_counts=True); ny[i]=a[cn.argmax()] if cn.max()>=3 else l[i]
        l=ny
    for _ in range(3):                                                                       # små öar hör till grannen
        sedd=np.full(k,-1); S=[]
        for s0 in range(k):
            if sedd[s0]>=0: continue
            st=[s0]; sedd[s0]=len(S); I=[]
            while st:
                i=st.pop(); I.append(i)
                for j in nb[i]:
                    if sedd[j]<0 and l[j]==l[i]: sedd[j]=sedd[s0]; st.append(j)
            S.append(I)
        for I in sorted(S,key=len):
            if len(I)<max(24,k*.02):
                r=[l[j] for i in I for j in nb[i] if sedd[j]!=sedd[I[0]]]
                if r: a,cn=np.unique(r,return_counts=True); l[I]=a[cn.argmax()]
    return l,[(a,b_) for (a,b_),g in zip(q,G) if len(g)!=2 or l[g[0]]!=l[g[1]]]
def _nat(P,F,C=None,namn='x'):
    o=obj(P,F,namn); o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool))
    if C is not None: a=o.data.color_attributes.new('c','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[np.clip(C,0,1),np.ones(len(C))].astype(np.float32).ravel())
    return o
def baka(namn,storlek,ut,slapp=.5):
    """lägger ut ytorna på en bild, bakar färg, skugga och normaler. Ger de lätta formerna med bildkoordinater"""
    sc=bpy.context.scene; sc.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences
    try: pr.compute_device_type='OPTIX'; pr.get_devices(); [setattr(x,'use',True) for x in pr.devices]; sc.cycles.device='GPU'
    except Exception as e: print('ingen grafik',e)
    H=[];L=[];delar=[];LAB=[]; import time; t0=time.time()
    for d,st in ATL[namn].items():
        for i,(P,F,C,mt,antal) in enumerate(st):
            t1=time.time(); p,f=antal if isinstance(antal,tuple) else glesa(P,F,antal); t2=time.time(); h=_nat(P,F,C,f'h_{d}_{i}'); l=_nat(p,f,None,f'l_{d}_{i}'); lab,som=monster(p,A(f),P,F,d); LAB.append(lab); ss={tuple(sorted(map(int,x))) for x in som}; [setattr(e,'use_seam',tuple(sorted(e.vertices)) in ss) for e in l.data.edges]; print('bit',d,i,len(P),len(p),'glesa',round(t2-t1,1),'mönster',round(time.time()-t2,1),flush=True) if time.time()-t1>2 else 0; H.append(h); L.append(l); delar.append((d,mt[0]))
    bpy.ops.object.select_all(action='DESELECT')
    for l in L: l.select_set(True)
    bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); print('före utvikning',round(time.time()-t0),flush=True); bpy.ops.uv.unwrap(method='ANGLE_BASED',margin=0.); bpy.ops.uv.select_all(action='SELECT'); print('utvikt',round(time.time()-t0),flush=True); bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT')
    for l,lab,(d,_) in zip(L,LAB,delar):                                                      # avigan och kängorna får mindre plats
        u=np.empty(len(l.data.loops)*2,np.float32); l.data.uv_layers.active.data.foreach_get('uv',u); u=u.reshape(-1,2); s=np.repeat(np.where(lab>=10,.3,1.)*{'sko':.5,'lar':.75,'smal':.7}.get(d,1.),3)[:,None]; l.data.uv_layers.active.data.foreach_set('uv',(u*s).astype(np.float32).ravel())
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.select_all(action='SELECT'); print('mönster',round(time.time()-t0)); bpy.ops.uv.pack_islands(rotate=True,rotate_method='AXIS_ALIGNED',shape_method='AABB',margin_method='FRACTION',margin=3./storlek); print('packat',round(time.time()-t0),flush=True); bpy.ops.object.mode_set(mode='OBJECT')
    # allt bakas på en gång: delarna ställs isär i ett rutnät, så att ingen råkar läsa av grannen. Skuggan räknas först, med kläderna på kroppen
    alla=[st_ for d in ATL[namn] for st_ in ATL[namn][d]]; nr=np.cumsum([0]+[len(x[0]) for x in alla]); FH=np.vstack([A(x[1])+k for x,k in zip(alla,nr)]); CH=np.vstack([x[2] for x in alla]); grp=list(dict.fromkeys('kropp' if d in('bal','pa') else d for d,_ in delar))
    st__=20+max(float(np.ptp(x[0],axis=0).max()) for x in alla); st__=max(160.,st__); rad=int(len(alla)**.5)+1; plats=lambda i:A([(i%rad)*st__,(i//rad)*st__,0]); PG=np.vstack([x[0]+plats(grp.index('kropp' if d in('bal','pa') else d)) for x,(d,_) in zip(alla,delar)]); PI=np.vstack([x[0]+plats(i) for i,x in enumerate(alla)])
    for h in H: q=h.data; bpy.data.objects.remove(h); bpy.data.meshes.remove(q)
    H=[]; dolda=[o for o in bpy.data.objects if o.type=='MESH' and not o.hide_render]
    for o in dolda: o.hide_render=True                                                     # förhandsbildens figurer får inte skugga
    b=sc.render.bake; sc.world=sc.world or bpy.data.worlds.new('w'); sc.world.light_settings.distance=5.
    G=_nat(PG,FH,np.ones((len(PG),3)),'skuggas'); G.data.color_attributes.active_color_index=0; G.data.materials.append(bpy.data.materials.new('g')); bpy.ops.object.select_all(action='DESELECT'); G.select_set(True); bpy.context.view_layer.objects.active=G
    b.use_selected_to_active=False; b.target='VERTEX_COLORS'; sc.cycles.samples=48; bpy.ops.object.bake(type='AO',target='VERTEX_COLORS'); sk_=np.empty(len(PG)*4,np.float32); G.data.color_attributes['c'].data.foreach_get('color',sk_); sk_=np.repeat(sk_.reshape(-1,4)[:,:1],3,1); q=G.data; bpy.data.objects.remove(G); bpy.data.meshes.remove(q); print('skuggat',round(time.time()-t0),len(PG),round(float(sk_.mean()),2),flush=True)
    h=_nat(PI,FH,CH,'tät'); at2=h.data.color_attributes.new('s','FLOAT_COLOR','POINT'); at2.data.foreach_set('color',np.c_[sk_,np.ones(len(sk_))].astype(np.float32).ravel()); H=[h]
    mv=bpy.data.materials.new('v'); mv.use_nodes=True; n=mv.node_tree; n.nodes.clear(); at=n.nodes.new('ShaderNodeVertexColor'); at.layer_name='c'; em=n.nodes.new('ShaderNodeEmission'); om=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(at.outputs[0],em.inputs[0]); n.links.new(em.outputs[0],om.inputs[0]); h.data.materials.append(mv)
    bpy.ops.object.select_all(action='DESELECT'); D=[]
    for i,l in enumerate(L): k=l.copy(); k.data=l.data.copy(); x,y,z_=plats(i); k.data.transform(__import__('mathutils').Matrix.Translation((x,-z_,y))); bpy.context.collection.objects.link(k); k.select_set(True); l.hide_render=True; D.append(k)
    bpy.context.view_layer.objects.active=D[0]; bpy.ops.object.join(); J=bpy.context.view_layer.objects.active; J.hide_render=False
    bilder={}; b.use_selected_to_active=True; b.target='IMAGE_TEXTURES'; b.cage_extrusion=slapp; b.max_ray_distance=slapp*2.4; b.margin=3; b.use_clear=False; sc.cycles.samples=4; h.select_set(True); J.select_set(True); bpy.context.view_layer.objects.active=J
    for typ in('farg','skugga','norm'):
        I=bpy.data.images.new(typ,storlek,storlek,float_buffer=True,is_data=True); bilder[typ]=I; ml=bpy.data.materials.new('l'+typ); ml.use_nodes=True; q=ml.node_tree.nodes.new('ShaderNodeTexImage'); q.image=I; ml.node_tree.nodes.active=q; J.data.materials.clear(); J.data.materials.append(ml)
        if typ=='skugga': at.layer_name='s'
        bpy.ops.object.bake(type='NORMAL' if typ=='norm' else 'EMIT',**({'normal_space':'OBJECT','normal_r':'POS_X','normal_g':'POS_Z','normal_b':'NEG_Y'} if typ=='norm' else {})); print(typ,round(time.time()-t0),flush=True)
    q=J.data; bpy.data.objects.remove(J); bpy.data.meshes.remove(q)
    for o in dolda: o.hide_render=False
    print('bakat',round(time.time()-t0))
    g=lambda t:np.asarray(bilder[t].pixels[:],np.float32).reshape(storlek,storlek,4)[::-1,:,:3]
    fa,sk,no=g('farg'),g('skugga')[:,:,:1],g('norm'); np.savez_compressed(f'{ut}/atl_{namn}.npz',f=fa.astype(np.float16),s=sk.astype(np.float16),n=no.astype(np.float16))
    R={}
    for (d,mt),l in zip(delar,L):
        m=l.data; m.calc_loop_triangles(); V=np.empty(len(m.vertices)*3,np.float32); m.vertices.foreach_get('co',V); V=V.reshape(-1,3); V=np.c_[V[:,0],V[:,2],-V[:,1]]; u=np.empty(len(m.loops)*2,np.float32); m.uv_layers.active.data.foreach_get('uv',u); u=u.reshape(-1,2); li=A([m.loops[i].vertex_index for i in range(len(m.loops))]); T=A([list(t.loops) for t in m.loop_triangles]); K=np.c_[li,np.round(u*4096).astype(int)]; ny,inv=np.unique(K,axis=0,return_inverse=True); inv=inv.ravel(); R.setdefault(d,[]).append((V[ny[:,0]],inv[T],ny[:,1:],mt))
    for x in H+L: q=x.data; bpy.data.objects.remove(x); bpy.data.meshes.remove(q)
    return R
