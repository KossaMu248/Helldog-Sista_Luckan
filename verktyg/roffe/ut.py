# Skuggning i vecken, färdiga nät, filen till spelet, .blend och provbilder. Läses in av roffe.py.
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
print('totalt',sum(len(v[0]) for v in FARDIG.values()))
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
ut={d:base64.b64encode(packa(P,sortera(P,F),c,m)).decode() for d,(P,F,c,m,N) in FARDIG.items()}
mall=open(HAR+'/modell.mall.js',encoding='utf-8').read(); open(ROT+'/src/roffemodell.js','w',encoding='utf-8').write(mall.replace('/*DATA*/',',\n'.join(f' {d}:"{s}"' for d,s in ut.items())))
print('src/roffemodell.js',os.path.getsize(ROT+'/src/roffemodell.js')//1024,'kB')
# ---------- .blend: hela Roffe uppställd, en del per objekt, färgerna som "Farg" ----------
mat=bpy.data.materials.new('Roffe'); mat.use_nodes=True; nt=mat.node_tree; va=nt.nodes.new('ShaderNodeVertexColor'); va.layer_name='Farg'; bs=[x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'][0]; nt.links.new(va.outputs[0],bs.inputs['Base Color']); bs.inputs['Roughness'].default_value=.7
def satt(d,namn,pos,sk=(1,1,1),vr=(0,0,0),par=None):
    P,F,c,m,N=FARDIG[d]; o=obj(P,F,namn); o.data.materials.append(mat); o.data.polygons.foreach_set('use_smooth',[True]*len(F)); C=o.data.color_attributes.new('Farg','FLOAT_COLOR','POINT'); C.data.foreach_set('color',np.c_[c**2.2,np.ones(len(c))].astype(np.float32).ravel()); mm=o.data.attributes.new('mt','FLOAT','POINT'); mm.data.foreach_set('value',m.astype(np.float32))
    o.location=(pos[0],-pos[2],pos[1]); o.scale=(sk[0],sk[2],sk[1]); o.rotation_euler=(vr[0],-vr[2] if 0 else vr[2],vr[1]); 
    if par: o.parent=par
    return o
H=17+14.5+6.9; SW=17.5*1.2*.94+8*.4
satt('torso','Bål',(0,H,0)); satt('head','Huvud',(0,H+59.5,2))
for s,n in((1,'V'),(-1,'H')):
    u=satt('up','Överarm '+n,(s*SW,H+39.5,-1),(s,1,1),(0,0,0)); u.rotation_euler=(0,-.16*s,0); f=satt('fo','Underarm '+n,(0,-22,0),par=u); f.rotation_euler=(-.25,.0,0); h=satt('ha','Hand '+n,(0,-18,0),(1.4,1.4,1.4),par=f)
    l=satt('th','Lår '+n,(s*10,H,0),(s,1,1)); k=satt('sh','Smalben '+n,(0,-17,0),par=l); satt('bo','Känga '+n,(0,-14.5,0),par=k)
for i,d in enumerate(('kn','pe','fi')): satt(d,{'kn':'Knytnäve','pe':'Pekande hand','fi':'Långfinger'}[d],(60+i*22,H+30,0),(1.4,1.4,1.4))
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.use_denoising=False; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.4,.5,1); w.node_tree.nodes['Background'].inputs[1].default_value=.7
for nm,e,rt in(('Sol',3.2,(.85,.15,-.6)),('Kant',1.6,(-1.1,.2,2.6))): l=bpy.data.lights.new(nm,'SUN'); l.energy=e; l.angle=.1; o=bpy.data.objects.new(nm,l); o.rotation_euler=rt; sc.collection.objects.link(o)
cam=bpy.data.cameras.new('Kamera'); co=bpy.data.objects.new('Kamera',cam); sc.collection.objects.link(co); sc.camera=co; cam.clip_end=5000
def sikta(m,d,v,hojd=0,fov=20):
    m=Vector((m[0],-m[2],m[1])); co.location=m+Vector((math.sin(v)*d,-math.cos(v)*d,hojd)); co.rotation_euler=(m-co.location).to_track_quat('-Z','Y').to_euler(); cam.angle=math.radians(fov)
sikta((0,62,0),430,.5,30); sc.render.film_transparent=False; sc.view_settings.view_transform='Standard'
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(MAPP+'/roffe.blend'),compress=True)
if BILD:
    sc.render.resolution_x=560; sc.render.resolution_y=640; sc.render.resolution_percentage=100
    for n,a in dict(hel=((0,66,0),430,.5,30,19),bak=((0,66,0),430,2.7,30,19),huvud=((0,96,0),170,.55,10,13),sida=((0,96,0),170,1.5,5,13),nacke=((0,94,0),170,2.6,20,13),hand=((27,26,8),120,.9,15,14),nave=((82,62,0),200,.5,20,20),naveb=((82,62,0),200,2.9,20,20),sko=((8,8,5),150,.7,60,14)).items(): sikta(*a); sc.render.filepath=os.path.abspath(f'{MAPP}/b_{n}.png'); bpy.ops.render.render(write_still=True)
