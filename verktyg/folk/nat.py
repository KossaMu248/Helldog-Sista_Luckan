# Verktygen: nät, rör, ringar, plattor, veck och färg. Samma grund som verktyg/blender/bygg.py, men färgen är palett i stället för fasta tal,
# så att samma form kan få varje figurs egna kläder, hud och hår. Spelets mått: x höger, y upp, z framåt.
import bpy, bmesh, math
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import delaunay_2d_cdt
A=np.array; rng=np.random.default_rng(7); pi=math.pi
bpy.ops.wm.read_factory_settings(use_empty=True)
hx=lambda h:A([int(h[i:i+2],16)/255 for i in(1,3,5)])
def sm(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1); return t*t*(3-2*t)
mix=lambda a,b,t:a+(b-a)*np.asarray(t)[...,None]
# ---------- nät ----------
def obj(P,F,namn='x'):
    m=bpy.data.meshes.new(namn); P=np.asarray(P,float); m.from_pydata(np.c_[P[:,0],-P[:,2],P[:,1]].tolist(),[],[list(map(int,f)) for f in F]); m.update()
    o=bpy.data.objects.new(namn,m); bpy.context.scene.collection.objects.link(o); return o
def nat(o):
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); m=e.to_mesh(); m.calc_loop_triangles()
    V=np.empty(len(m.vertices)*3,np.float32); m.vertices.foreach_get('co',V); V=V.reshape(-1,3).astype(float); T=np.empty(len(m.loop_triangles)*3,np.int32); m.loop_triangles.foreach_get('vertices',T)
    e.to_mesh_clear(); q=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(q)
    return np.c_[V[:,0],V[:,2],-V[:,1]],T.reshape(-1,3)
def ihop(L):
    P=[];F=[];n=0
    for p,f in L: P.append(p); F.append(np.asarray(f)+n); n+=len(p)
    return np.vstack(P),np.vstack(F)
def voxel(L,cell,mjuk=4,fak=.5):
    o=obj(*ihop(L)); m=o.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=cell; m.use_smooth_shade=True
    if mjuk: q=o.modifiers.new('s','SMOOTH'); q.iterations=mjuk; q.factor=fak
    return nat(o)
def glesa(P,F,antal,vikt=None):
    """färre punkter där formen är plan. vikt 1 = behåll"""
    if len(P)<=antal: return P,F
    o=obj(P,F); m=o.modifiers.new('d','DECIMATE'); m.ratio=antal/len(P); m.use_collapse_triangulate=True
    if vikt is not None:
        g=o.vertex_groups.new(name='v')
        for i,w in enumerate(vikt): g.add([i],float(w),'REPLACE')
        m.vertex_group='v'; m.invert_vertex_group=True; m.vertex_group_factor=2.
    return nat(o)
def normaler(P,F):
    F=np.asarray(F); a,b,c=P[F[:,0]],P[F[:,1]],P[F[:,2]]; n=np.cross(b-a,c-a); N=np.zeros_like(P)
    for i in range(3): np.add.at(N,F[:,i],n)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
def mjuka(P,F,n,vikt=1.):
    F=np.asarray(F); E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); E=np.vstack([E,E[:,::-1]]); k=np.bincount(E[:,0],minlength=len(P))[:,None].clip(1)
    for _ in range(n):
        S=np.zeros_like(P); np.add.at(S,E[:,0],P[E[:,1]]); P=P+(S/k-P)*.5*(np.asarray(vikt)[:,None] if np.ndim(vikt) else vikt)
    return P
def snitt(P,F,punkt,riktn):
    """skär rakt genom formen och behåller sidan som riktningen pekar mot"""
    o=obj(P,F); bm=bmesh.new(); bm.from_mesh(o.data); k=lambda v:Vector((v[0],-v[2],v[1]))
    bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=k(punkt),plane_no=k(riktn),clear_inner=True,dist=1e-4); bm.to_mesh(o.data); bm.free(); return nat(o)
class Yta:
    def __init__(s,P,F): s.t=BVHTree.FromPolygons(np.asarray(P).tolist(),[list(map(int,f)) for f in F])
    def ra(s,o,d,l=90):
        h=s.t.ray_cast(Vector(o),Vector(d).normalized(),l); return None if h[0] is None else A(h[0])
    def nara(s,p): h=s.t.find_nearest(Vector(p)); return A(h[0]),A(h[1])
    def runt(s,c,v,y,r=60):
        """ytan i riktningen v (0 fram, pi/2 höger) på höjden y"""
        d=A([math.sin(v),0,math.cos(v)]); o=A([c[0],y,c[1]])+d*r; h=s.ra(o,-d,r); return h if h is not None else A([c[0],y,c[1]])
    def fram(s,x,y,z=60): h=s.ra((x,y,z),(0,0,-1),z+2); return None if h is None else h[2]
# ---------- former ----------
def kurva(K,n):
    """mjuk kurva genom punkterna (Catmull-Rom). Varje rad kan ha fler tal än tre (radier)"""
    K=A(K,float); K=np.vstack([2*K[0]-K[1],K,2*K[-1]-K[-2]]); m=len(K)-3; ut=[]
    for t in np.linspace(0,m-1e-6,n):
        i=int(t); u=t-i; a,b,c,d=K[i:i+4]; ut.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return A(ut)
def ror(K,n=10,s=8,platt=1.,upp=None,runda=(1,1)):
    """rör längs en kurva. K: x,y,z,radie. platt: tjockleken mot upp-riktningen (en, eller en per punkt). runda: rundade ändar"""
    C=kurva(K,n) if n else A(K,float); p=C[:,:3]; r=np.maximum(C[:,3],.02); T=np.gradient(p,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9
    Q=[]; u=A(upp,float) if upp is not None else (A([0,0,1.]) if abs(T[0][2])<.9 else A([0,1.,0]))
    for i in range(len(p)):
        uu=A(upp[i]) if upp is not None and np.ndim(upp)==2 else u
        w=uu-T[i]*uu.dot(T[i]); w/=np.linalg.norm(w)+1e-9
        if upp is None: u=w
        Q.append((p[i],r[i],np.cross(T[i],w),w,T[i]))
    L=[]
    if runda[0]: q=Q[0]; L+=[(q[0]-q[4]*q[1]*math.cos(a),q[1]*math.sin(a),q[2],q[3]) for a in(.5,1.05)]
    L+=[(q[0],q[1],q[2],q[3]) for q in Q]
    if runda[1]: q=Q[-1]; L+=[(q[0]+q[4]*q[1]*math.cos(a),q[1]*math.sin(a),q[2],q[3]) for a in(1.05,.5)]
    P=[];F=[]
    for c,rr,a,b in L: P+=[c+(a*math.cos(v)+b*math.sin(v)*platt)*rr for v in np.arange(s)/s*2*pi]
    k=len(L)
    for i in range(k-1):
        for j in range(s): a=i*s+j;b=i*s+(j+1)%s; F+=[[a,b,b+s],[a,b+s,a+s]]
    q=Q[0];P.append(q[0]-q[4]*(q[1] if runda[0] else 0));q=Q[-1];P.append(q[0]+q[4]*(q[1] if runda[1] else 0)); e=k*s
    for j in range(s): F+=[[e,(j+1)%s,j],[e+1,(k-1)*s+j,(k-1)*s+(j+1)%s]]
    return A(P),A(F)
def ell(c,r,n=16,m=10,rz=0):
    P=[[0,1,0]];F=[]
    for i in range(1,m):
        a=i/m*pi
        for j in range(n): b=j/n*2*pi; P.append([math.sin(a)*math.sin(b),math.cos(a),math.sin(a)*math.cos(b)])
    P.append([0,-1,0]); e=len(P)-1
    for j in range(n):
        F.append([0,1+j,1+(j+1)%n]); F.append([e,1+(m-2)*n+(j+1)%n,1+(m-2)*n+j])
        for i in range(m-2): a=1+i*n+j;b=1+i*n+(j+1)%n; F+=[[a,a+n,b+n],[a,b+n,b]]
    P=A(P)*A(r); C,S_=math.cos(rz),math.sin(rz); P=np.c_[P[:,0]*C-P[:,1]*S_,P[:,0]*S_+P[:,1]*C,P[:,2]]; return P+A(c),A(F)
def varv(R,sluten=True):
    """ytan mellan rader av punkter: R[i][j]. sluten: varje rad är en ring"""
    R=A(R,float); k,n=R.shape[:2]; F=[]
    for i in range(k-1):
        for j in range(n if sluten else n-1): a=i*n+j;b=i*n+(j+1)%n; F+=[[a,b,b+n],[a,b+n,a+n]]
    return R.reshape(-1,3),A(F)
def vand(P,F,c=None):
    """normalerna utåt (från c, eller räknat på volymen)"""
    P=A(P,float);F=A(F)
    if c is None: v=np.einsum('ij,ij->i',P[F[:,0]]-P.mean(0),np.cross(P[F[:,1]]-P.mean(0),P[F[:,2]]-P.mean(0))).sum()
    else: n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); v=np.einsum('ij,ij->i',n,P[F].mean(1)-A(c)).sum()
    return (P,F) if v>0 else (P,F[:,::-1])
def lada(c,r,f=.25):
    """låda med fasade kanter"""
    x,y,z=r; P=[];
    for s,k in((-1,1-f),(-1+f,1),(1-f,1),(1,1-f)): P.append([(k*x*a,k*y*b,s*z) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))])
    p,F=varv(P); F=F.tolist()+[[0,2,1],[0,3,2],[12,13,14],[12,14,15]]; p,F=vand(p,A(F)); return p+A(c),F
def platta(kontur,yta,tj=.55,ut=.15,steg=2.2,kant=True):
    """en platta som ligger på framsidan av kroppen: kontur i x,y. yta(x,y) ger z"""
    K=A(kontur,float); R=[]
    for i in range(len(K)):
        a,b=K[i],K[(i+1)%len(K)]; n=max(1,int(np.linalg.norm(b-a)/steg+.5)); R+=[a+(b-a)*j/n for j in range(n)]
    nr=len(R); mi,ma=K.min(0),K.max(0); inne=[]
    def i_(p):
        c=False
        for i in range(len(K)):
            a,b=K[i],K[i-1]
            if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]: c=not c
        return c
    Ra=A(R)
    for x in np.arange(mi[0]+steg/2,ma[0],steg):
        for y in np.arange(mi[1]+steg/2,ma[1],steg):
            if i_((x,y)) and np.linalg.norm(Ra-A([x,y]),axis=1).min()>steg*.45: inne.append((x,y))
    V,_,T,*_=delaunay_2d_cdt([Vector(p) for p in R+[A(p) for p in inne]],[(i,(i+1)%nr) for i in range(nr)],[],1,1e-5)
    V=A([(v.x,v.y) for v in V]); Z=A([(lambda z:z if z is not None else 3.)(yta(*v)) for v in V]); P=np.c_[V,Z+ut+tj]; F=A([list(t) for t in T])
    n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])[:,2]; F=np.where((n<0)[:,None],F[:,::-1],F)
    if kant:
        from collections import Counter
        C=Counter(tuple(sorted(e)) for t in F for e in((t[0],t[1]),(t[1],t[2]),(t[2],t[0]))); E=[e for t in F for e in((t[0],t[1]),(t[1],t[2]),(t[2],t[0])) if C[tuple(sorted(e))]==1]
        k=sorted({i for e in E for i in e}); m={v:len(P)+i for i,v in enumerate(k)}; P=np.vstack([P,P[k]-A([0,0,tj+.5])]); F=np.vstack([F,[[b,a,m[a]] for a,b in E],[[b,m[a],m[b]] for a,b in E]])
    return P,F
spx=lambda s:(s[0]*A([-1,1,1]),np.asarray(s[1])[:,[0,2,1]])
# ---------- skulptera ----------
def avst(P,L):
    """avståndet från varje punkt till en bruten linje, och hur långt längs den (0-1)"""
    L=A(L,float); d=np.full(len(P),1e9); t=np.zeros(len(P)); n=len(L)-1
    for i in range(n):
        a,b=L[i],L[i+1]; ab=b-a; u=np.clip(((P-a)@ab)/max(ab@ab,1e-9),0,1); q=np.linalg.norm(P-a-u[:,None]*ab,axis=1); m=q<d; d[m]=q[m]; t[m]=(i+u[m])/n
    return d,t
def veck(P,L,b,djup,kant=.45):
    """ett veck: en fåra som smalnar av mot ändarna, med en valk på båda sidor"""
    d,t=avst(P,kurva(L,24)); s=np.sin(np.clip(t,.02,.98)*pi)**.6; return djup*s*(-np.exp(-(d/b)**2)+kant*np.exp(-((d-1.9*b)/b)**2))
def bula(P,c,r,h): return h*np.exp(-(((P-A(c))/A(r))**2).sum(1))
# ---------- delar och färg ----------
DEL={}; FARG={}   # FARG: namnen i paletten, med förebildens färger. sätts innan delen byggs
def farg_(n):
    """"coat*.9", "skin*.97,.72,.66" eller "#aabbcc" (kan också gångras)"""
    b,_,k=n.partition('*'); c=hx(b) if b[0]=='#' else FARG[b]; return c*A([float(x) for x in k.split(',')]) if k else c
def stycke(d,P,F,a,mt=0,b=None,t=0.,s=1.,tagg=0):
    """ett stycke av delen d. a, b: färger i paletten, t: blandningen mot b, s: ljusstyrka (tal eller en per punkt)
    tagg: när det syns (se modell.mall.js): 0 alltid, 1 dubbelknäppt, 2 enkelknäppt, 3 lappar på armbågen, 4 helt blixtlås"""
    P=A(P,float);F=A(F); n=len(P); DEL.setdefault(d,[]).append(dict(P=P,F=F,a=a,b=b or a,mt=mt,t=np.broadcast_to(np.asarray(t,float),(n,)).copy(),s=np.broadcast_to(np.asarray(s,float),(n,)).copy(),tagg=tagg))
