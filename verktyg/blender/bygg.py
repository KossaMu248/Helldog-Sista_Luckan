"""Steg 2 av 2: figurerna byggs i Blender. Körs med Blenders egen python (pip install bpy) eller blender -b -P.
   python verktyg/blender/bygg.py roffe|hund|land|raggarbil|kvast|flaskor|redskap <mapp med bas_*.json> [--bild]
   Skriver src/<figur>modell.js (det spelet använder) och <mapp>/<figur>.blend (att titta på). Formerna står i roffe.py och hund.py.
   Varje del har samma nollpunkt som i spelet (build() i gfx.js): huvudet, bålen, överarm, underarm, händer, lår, smalben, sko.
   Spelets mått: x höger, y upp, z framåt. Delarna är byggda av egna stycken (krage, muddar, tofsar, naglar), så att färggränser följer formen.
   Håll bålen nära grundformen: jackan, trycket och armarna räknas fortfarande mot den (D i sculpt.js), och i trycket får formen bara gå inåt."""
import bpy, json, sys, math, base64, os
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
HAR=os.path.dirname(os.path.abspath(__file__)); ROT=os.path.dirname(os.path.dirname(HAR))
args=[a for a in sys.argv[1:] if not a.startswith('-')] if '--' not in sys.argv else sys.argv[sys.argv.index('--')+1:]
FIG=args[0]; MAPP=args[1] if len(args)>1 else '.'; BILD='--bild' in sys.argv
A=np.array; rng=np.random.default_rng(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
hx=lambda h:A([int(h[i:i+2],16)/255 for i in(1,3,5)])
HUD=hx('#dfa68c'); TYG=hx('#17181d'); JEANS=hx('#2d3038'); HAR_=hx('#6f6259'); SK1=hx('#9c9085'); SK2=hx('#d8d2c6'); SOM=A([.50,.36,.20]); SKO=hx('#3b2f28'); TA=hx('#75604a'); SULA=hx('#5d4c3c'); SNORE=hx('#a58d68')
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
mix=lambda a,b,t:a+(b-a)*np.asarray(t)[...,None]
# ---------- nät ----------
def obj(P,F,namn='x'):
    m=bpy.data.meshes.new(namn); P=np.asarray(P,float); m.from_pydata(np.c_[P[:,0],-P[:,2],P[:,1]].tolist(),[],[list(map(int,f)) for f in F]); m.update()
    o=bpy.data.objects.new(namn,m); bpy.context.scene.collection.objects.link(o); return o
def nat(o,bort=True):
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); m=e.to_mesh(); m.calc_loop_triangles()
    V=np.empty(len(m.vertices)*3,np.float32); m.vertices.foreach_get('co',V); V=V.reshape(-1,3).astype(float); T=np.empty(len(m.loop_triangles)*3,np.int32); m.loop_triangles.foreach_get('vertices',T)
    e.to_mesh_clear()
    if bort: q=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(q)
    return np.c_[V[:,0],V[:,2],-V[:,1]],T.reshape(-1,3)
def ihop(L):
    P=[];F=[];n=0
    for p,f in L: P.append(p); F+= [[i+n for i in q] for q in f]; n+=len(p)
    return np.vstack(P),F
def voxel(L,cell,mjuk=4,fak=.5):
    """slår ihop formerna till ett enda skinn (Blenders voxelremesh) och mjukar det"""
    o=obj(*ihop(L)); m=o.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=cell; m.use_smooth_shade=True
    if mjuk: q=o.modifiers.new('s','SMOOTH'); q.iterations=mjuk; q.factor=fak
    return nat(o)
def glesa(P,F,antal,vikt=None):
    """färre punkter, där formen är plan. vikt 1 = behåll"""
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
def spegla(s): P,F,c,m=s; return P*A([-1,1,1]),np.asarray(F)[:,[0,2,1]],c,m
class Yta:
    def __init__(s,P,F): s.t=BVHTree.FromPolygons(P.tolist(),[list(map(int,f)) for f in F])
    def ra(s,o,d,l=90):
        h=s.t.ray_cast(Vector(o),Vector(d).normalized(),l); return None if h[0] is None else A(h[0])
    def nara(s,p): h=s.t.find_nearest(Vector(p)); return A(h[0]),A(h[1])
    def runt(s,c,v,y,r=60):
        """ytan i riktningen v (0 fram, pi/2 höger) på höjden y"""
        d=A([math.sin(v),0,math.cos(v)]); o=A([c[0],y,c[1]])+d*r; h=s.ra(o,-d,r); return h if h is not None else A([c[0],y,c[1]])
# ---------- former ----------
def kurva(K,n):
    """mjuk kurva genom punkterna (Catmull-Rom). Varje rad kan ha fler tal än tre (radier)"""
    K=A(K,float); K=np.vstack([2*K[0]-K[1],K,2*K[-1]-K[-2]]); m=len(K)-3; ut=[]
    for t in np.linspace(0,m-1e-6,n):
        i=int(t); u=t-i; a,b,c,d=K[i:i+4]; ut.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return A(ut)
def ror(K,n=10,s=8,platt=1.,upp=None,runda=(1,1),sluten=False):
    """rör längs en kurva. K: x,y,z,radie. platt: tjockleken mot upp-riktningen. runda: rundade ändar"""
    C=kurva(K,n) if n else A(K,float); p=C[:,:3]; r=np.maximum(C[:,3],.02); T=np.gradient(p,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)
    R=[];Q=[]
    u=A(upp,float) if upp is not None else (A([0,0,1.]) if abs(T[0][2])<.9 else A([0,1.,0]))
    for i in range(len(p)):
        uu=A(upp[i]) if upp is not None and np.ndim(upp)==2 else u
        w=uu-T[i]*uu.dot(T[i]); w/=np.linalg.norm(w)+1e-9; 
        if upp is None: u=w
        Q.append((p[i],r[i],np.cross(T[i],w),w,T[i]))
    L=[]
    if runda[0]:
        q=Q[0]; L+=[(q[0]-q[4]*q[1]*math.cos(a),q[1]*math.sin(a),q[2],q[3]) for a in(.5,1.05)]
    L+=[(q[0],q[1],q[2],q[3]) for q in Q]
    if runda[1]:
        q=Q[-1]; L+=[(q[0]+q[4]*q[1]*math.cos(a),q[1]*math.sin(a),q[2],q[3]) for a in(1.05,.5)]
    P=[];F=[]
    for c,rr,a,b in L: P+=[c+(a*math.cos(v)+b*math.sin(v)*platt)*rr for v in np.arange(s)/s*2*math.pi]
    k=len(L)
    for i in range(k-1):
        for j in range(s): a=i*s+j;b=i*s+(j+1)%s; F+=[[a,b,b+s],[a,b+s,a+s]]
    q=Q[0];P.append(q[0]-q[4]*(q[1] if runda[0] else 0));q=Q[-1];P.append(q[0]+q[4]*(q[1] if runda[1] else 0)); e=k*s
    for j in range(s): F+=[[e,(j+1)%s,j],[e+1,(k-1)*s+j,(k-1)*s+(j+1)%s]]
    return A(P),A(F)[:,::-1]  # ytorna vända utåt, annars ritar spelet rörets insida
def ell(c,r,n=16,m=10,rz=0):
    P=[[0,1,0]];F=[]
    for i in range(1,m):
        a=i/m*math.pi
        for j in range(n): b=j/n*2*math.pi; P.append([math.sin(a)*math.sin(b),math.cos(a),math.sin(a)*math.cos(b)])
    P.append([0,-1,0]); e=len(P)-1
    for j in range(n):
        F.append([0,1+j,1+(j+1)%n]); F.append([e,1+(m-2)*n+(j+1)%n,1+(m-2)*n+j])
        for i in range(m-2): a=1+i*n+j;b=1+i*n+(j+1)%n; F+=[[a,a+n,b+n],[a,b+n,b]]
    P=A(P)*A(r); C,S_=math.cos(rz),math.sin(rz); P=np.c_[P[:,0]*C-P[:,1]*S_,P[:,0]*S_+P[:,1]*C,P[:,2]]; return P+A(c),A(F)
def varv(R):
    """ytan mellan ringar av punkter: R[i][j], varje ring sluten"""
    R=A(R); k,n=R.shape[:2]; F=[]
    for i in range(k-1):
        for j in range(n): a=i*n+j;b=i*n+(j+1)%n; F+=[[a,b,b+n],[a,b+n,a+n]]
    return R.reshape(-1,3),A(F)
def vand(P,F):
    """normalerna utåt"""
    v=np.einsum('ij,ij->i',P[F[:,0]],np.cross(P[F[:,1]],P[F[:,2]])).sum(); return (P,F) if v>0 else (P,F[:,::-1])
def snitt(P,F,punkt,riktn):
    """skär rakt genom formen och behåller sidan som riktningen pekar mot"""
    import bmesh; o=obj(P,F); bm=bmesh.new(); bm.from_mesh(o.data); k=lambda v:Vector((v[0],-v[2],v[1]))
    bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=k(punkt),plane_no=k(riktn),clear_inner=True,dist=1e-4); bm.to_mesh(o.data); bm.free(); return nat(o)
# ---------- skulptera ----------
def avst(P,L):
    """avståndet från varje punkt till en bruten linje, och hur långt längs den (0-1)"""
    L=A(L,float); d=np.full(len(P),1e9); t=np.zeros(len(P)); n=len(L)-1
    for i in range(n):
        a,b=L[i],L[i+1]; ab=b-a; u=np.clip(((P-a)@ab)/max(ab@ab,1e-9),0,1); q=np.linalg.norm(P-a-u[:,None]*ab,axis=1); m=q<d; d[m]=q[m]; t[m]=(i+u[m])/n
    return d,t
def veck(P,L,b,djup,kant=.45):
    """ett veck: en fåra som smalnar av mot ändarna, med en valk på båda sidor. Ger förskjutningen längs normalen"""
    d,t=avst(P,kurva(L,24)); s=np.sin(np.clip(t,.02,.98)*math.pi)**.6; return djup*s*(-np.exp(-(d/b)**2)+kant*np.exp(-((d-1.9*b)/b)**2))
def bula(P,c,r,h): return h*np.exp(-(((P-A(c))/A(r))**2).sum(1))
DEL={}
def stycke(d,P,F,farg,mt):
    P=A(P,float);F=A(F); c=farg(P) if callable(farg) else np.broadcast_to(A(farg),(len(P),3)); DEL.setdefault(d,[]).append((P,F,A(c,float).copy(),np.full(len(P),float(mt)) if np.ndim(mt)==0 else A(mt,float)))
B=json.load(open(f'{MAPP}/bas_{"roffe" if FIG in("mask","pop") else FIG}.json')) if FIG not in('raggarbil','kvast','sar','flaskor','redskap','kupe','desoto','mossa','stuga','gard','beagle','syssla','tradg','spill','raggmat','monahand','ragghand','fjall','dj','bettan','rast') else {}; SPK=B.pop('sp',None); BAS={k:(A(v['p'],float).reshape(-1,3),A(v['i']).reshape(-1,3),A(v['c'],float).reshape(-1,3),A(v['m'],float)) for k,v in B.items()}
for k,v in (BAS.items() if FIG!='land' else ()): print(k,len(v[0]),v[0].min(0).round(1),v[0].max(0).round(1))
exec(compile(open(f'{HAR}/{FIG}.py',encoding='utf-8').read(),f'{HAR}/{FIG}.py','exec'))
exec(compile(open(HAR+'/ut.py',encoding='utf-8').read(),HAR+'/ut.py','exec'))
