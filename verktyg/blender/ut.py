# Skuggning i vecken, färdiga nät, filen till spelet, .blend och provbilder. Läses in av bygg.py.
def ao(P,N,Y,n=40,l=5.):
    """hur öppet det är runt varje punkt (0 i djupa veck, 1 fritt)"""
    g=(1+5**.5)/2; i=np.arange(n); z=1-(i+.5)/n*.92; r=np.sqrt(1-z*z); D=np.c_[r*np.cos(2*math.pi*i/g),r*np.sin(2*math.pi*i/g),z]; ut=np.ones(len(P))
    for q in range(len(P)):
        w=N[q]; a=np.cross(w,[1.,0,0] if abs(w[0])<.8 else [0,1.,0]); a/=np.linalg.norm(a)+1e-9; b=np.cross(w,a); o=Vector(P[q]+w*.09); s=0.; W_=0.
        for x,y,zz in D:
            h=Y.t.ray_cast(o,Vector(a*x+b*y+w*zz),l); W_+=zz
            if h[0] is not None: s+=zz*(1-h[3]/l)
        ut[q]=1-s/W_
    return ut
FARDIG={}
for d,L in DEL.items():
    Pp=[];Ff=[];Cc=[];Mm=[];Nn=[];n=0
    for P,F,c,m in L:
        anv=np.unique(F); ny=np.full(len(P),-1); ny[anv]=np.arange(len(anv)); P,c,m,F=P[anv],c[anv],m[anv],ny[F]
        Pp.append(P);Ff.append(F+n);Cc.append(c);Mm.append(m);Nn.append(normaler(P,F)); n+=len(P)
    P,F,c,m,N=map(np.vstack,(Pp,Ff,Cc,[x[:,None] for x in Mm],Nn)); m=m[:,0]; a=ao(P,N,Yta(P,F)); c=np.clip(c*(1-.42*(1-a))[:,None],0,1)
    FARDIG[d]=(P,F,c,m,N); print(f'{d:6s} {len(P):6d} punkter {len(F):6d} ytor')
if FIG=='kupe':                        # lätt kopia av det man ser genom rutorna utifrån (desoto.js): en åttondel så många punkter, färgen från närmaste punkt. Hatthyllan är inte med: bakrutan lutar och den stack ut genom taket
    from mathutils.kdtree import KDTree
    UT=[]
    for d,k in(('fram',.11),('bak',.13),('brada',.14)):
        P,F,c,m,N=FARDIG[d]; F=F[(P[F][:,:,2]>-101).all(1)]; kd=KDTree(len(P)); [kd.insert(p,i) for i,p in enumerate(P)]; kd.balance(); q,f=glesa(P,F,int(len(P)*k)); i=A([kd.find(p)[1] for p in q]); UT.append((q,f,c[i],m[i],normaler(q,f)))
    n=np.cumsum([0]+[len(u[0]) for u in UT]); FARDIG['ute']=tuple(np.vstack([u[j]+(n[i] if j==1 else 0) for i,u in enumerate(UT)]) if j!=3 else np.concatenate([u[3] for u in UT]) for j in range(5)); print('ute',len(FARDIG['ute'][0]))
print('totalt',sum(len(v[0]) for v in FARDIG.values()))
import zlib
# ---------- filen: ordning efter användning, skillnader i varint, base64 ----------
SK=64
def vint(b,v):
    v=(v<<1)^(v>>31)
    while v>127: b.append(v&127|128); v>>=7
    b.append(v)
def packa(P,F,c,m):
    ny={};F2=[]
    for t in F:
        r=[]
        for i in t:
            i=int(i)
            if i not in ny: ny[i]=len(ny)
            r.append(ny[i])
        F2.append(r)
    o=A(list(ny)); P,c,m=np.round(P[o]*SK).astype(int),np.round(c[o]*255).astype(int),np.round(m[o]*10).astype(int); b=bytearray(); vint(b,len(P)); vint(b,len(F2)); h=0; L=0
    for t in F2:                       # index räknat från det högsta hittills
        for i in t: vint(b,h-i) ; h=max(h,i+1)
    for X in(P,c):
        for k in range(3):
            l=0
            for v in X[:,k]: vint(b,int(v)-l); l=int(v)
    i=0
    while i<len(m):
        j=i
        while j<len(m) and m[j]==m[i]: j+=1
        b.append(int(m[i])); vint(b,j-i); i=j
    return bytes(b)
# trianglarna sorteras i band så att grannar ligger nära varandra
def sortera(P,F):
    o=obj(P,F); import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); sedd=np.zeros(len(F),bool); ut=[]
    for s in range(len(F)):
        if sedd[s]: continue
        st=[bm.faces[s]]; sedd[s]=True
        while st:
            f=st.pop(); ut.append([v.index for v in f.verts])
            for e in f.edges:
                for g in e.link_faces:
                    if not sedd[g.index]: sedd[g.index]=True; st.append(g)
    bm.free(); q=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(q); return ut
ut={d:base64.b64encode(zlib.compress(packa(P,sortera(P,F),c,m),9)[2:-4]).decode() for d,(P,F,c,m,N) in FARDIG.items()}
NAMN={'roffe':'ROFDEL','hund':'HELDEL','land':'LANDEL','raggarbil':'RAGDEL','kvast':'KVDEL','mask':'MASKDEL','sar':'SARDEL','flaskor':'FLDEL','redskap':'REDDEL','pop':'POPDEL','kupe':'KUPDEL','desoto':'DESDEL','mossa':'MOSDEL','stuga':'STUDEL','gard':'GARDEL','beagle':'BEADEL','syssla':'SYSDEL','tradg':'TRADEL','spill':'SPIDEL','raggmat':'RAMDEL','monahand':'MONHDEL','ragghand':'RAHDEL','fjall':'FJADEL','dj':'DJDEL','bettan':'BETDEL','rast':'RASTDEL'}[FIG]; ut_=f'{ROT}/src/{FIG+('s' if FIG=='redskap' else '')}modell.js'
# BARA=del,del i miljön gör bara de delarna. Då kan flera köras samtidigt: var och en sparar sitt i mappen och den som blir klar skriver ihop allt som finns
if os.environ.get('BARA'):
    import glob
    for d,s in ut.items(): open(f'{MAPP}/del_{d}.txt','w').write(s)
    ut={os.path.basename(q)[4:-4]:open(q).read() for q in sorted(glob.glob(f'{MAPP}/del_*.txt'))}
open(ut_,'w',encoding='utf-8').write(f'/* Formen på {FIG}, gjord i Blender. Skrivs av verktyg/blender/bygg.py: ändra i verktyg/blender/{FIG}.py och gör om den, aldrig här. Packas upp av BLMOD i blmodell.js */\nconst {NAMN}={{\n'+',\n'.join(f' {d}:"{s}"' for d,s in ut.items())+'};\n')
print(os.path.basename(ut_),os.path.getsize(ut_)//1024,'kB')
# ---------- .blend: hela Roffe uppställd, en del per objekt, färgerna som "Farg" ----------
mat=bpy.data.materials.new(FIG); mat.use_nodes=True; nt=mat.node_tree; va=nt.nodes.new('ShaderNodeVertexColor'); va.layer_name='Farg'; bs=[x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'][0]; nt.links.new(va.outputs[0],bs.inputs['Base Color']); bs.inputs['Roughness'].default_value=.18 if FIG=='sar' else .42 if FIG in('kupe','desoto') else .7
def satt(d,namn,pos,sk=(1,1,1),vr=(0,0,0),par=None):
    P,F,c,m,N=FARDIG[d]; o=obj(P,F,namn); o.data.materials.append(mat); o.data.polygons.foreach_set('use_smooth',[True]*len(F)); C=o.data.color_attributes.new('Farg','FLOAT_COLOR','POINT'); C.data.foreach_set('color',np.c_[c**2.2,np.ones(len(c))].astype(np.float32).ravel()); mm=o.data.attributes.new('mt','FLOAT','POINT'); mm.data.foreach_set('value',m.astype(np.float32))
    o.location=(pos[0],-pos[2],pos[1]); o.scale=(sk[0],sk[2],sk[1]); o.rotation_euler=(vr[0],-vr[2] if 0 else vr[2],vr[1]); 
    if par: o.parent=par
    return o
uppstall(satt)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.use_denoising=False; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.4,.5,1); w.node_tree.nodes['Background'].inputs[1].default_value=.7
for nm,e,rt in(('Sol',3.2,(.85,.15,-.6)),('Kant',1.6,(-1.1,.2,2.6))): l=bpy.data.lights.new(nm,'SUN'); l.energy=e; l.angle=.1; o=bpy.data.objects.new(nm,l); o.rotation_euler=rt; sc.collection.objects.link(o)
cam=bpy.data.cameras.new('Kamera'); co=bpy.data.objects.new('Kamera',cam); sc.collection.objects.link(co); sc.camera=co; cam.clip_end=5000
def sikta(m,d,v,hojd=0,fov=20):
    m=Vector((m[0],-m[2],m[1])); co.location=m+Vector((math.sin(v)*d,-math.cos(v)*d,hojd)); co.rotation_euler=(m-co.location).to_track_quat('-Z','Y').to_euler(); cam.angle=math.radians(fov)
sikta(*BILDER['hel']); sc.render.film_transparent=False; sc.view_settings.view_transform='Standard'
if not os.environ.get('BARA'): bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'{MAPP}/{FIG}.blend'),compress=True)
if BILD:
    sc.render.resolution_x,sc.render.resolution_y=(960,560) if FIG in('kupe','desoto','stuga','gard','syssla','tradg','spill','dj','rast') else (900,700) if FIG=='beagle' else (560,640); sc.render.resolution_percentage=100
    for n,a in BILDER.items():
        if os.environ.get('VY') and n not in os.environ['VY']: continue
        sikta(*a); sc.render.filepath=os.path.abspath(f'{MAPP}/{FIG}_{n}.png'); bpy.ops.render.render(write_still=True)
