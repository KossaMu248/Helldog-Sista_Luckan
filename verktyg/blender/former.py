# Former som bilarna delar: lådor med runda kanter, cylindrar, och att skära ut hål. Läses in av kupe.py och desoto.py.
enh=lambda v:A(v,float)/max(np.linalg.norm(v),1e-9)
slump=lambda a,b:float(rng.uniform(a,b))
def minus(P,F,Q,G):
    a,b=obj(P,F),obj(Q,G); m=a.modifiers.new('b','BOOLEAN'); m.operation='DIFFERENCE'; m.object=b; m.solver='EXACT'; r=nat(a)
    q=b.data; bpy.data.objects.remove(b); bpy.data.meshes.remove(q); return r
def dela(P,F,plan):
    """delar ytorna längs plan, så att färggränserna blir raka"""
    import bmesh; o=obj(P,F); bm=bmesh.new(); bm.from_mesh(o.data); k=lambda v:Vector((v[0],-v[2],v[1]))
    for p,v in plan: bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=k(p),plane_no=k(v),dist=1e-4)
    bm.to_mesh(o.data); bm.free(); return nat(o)
def lada(c,h,r=2.,cell=None):
    """låda med runda kanter: c mitten, h halva måtten"""
    c,h=A(c,float),A(h,float); r=min(r,*(h*.95)); L=[]
    for y,q in((-1,.0),(-1,.6),(-.0,1),(0.,1),(1,.6),(1,.0)): pass
    for s,ins in((-1,1.),(-1,.3),(-1,0.),(1,0.),(1,.3),(1,1.)):
        y=s*(h[1]-(0 if ins==1. else r*.35 if ins==.3 else r)); i=r*(1. if ins==1. else ins); X,Z=h[0]-i,h[2]-i; q=r*.8
        L.append([c+A([a,y,b]) for a,b in((-X+q,-Z),(X-q,-Z),(X,-Z+q),(X,Z-q),(X-q,Z),(-X+q,Z),(-X,Z-q),(-X,-Z+q))])
    p,f=varv(L); m=len(L); p=np.vstack([p,[A(L[0]).mean(0)],[A(L[-1]).mean(0)]]); f=np.vstack([f,[[(j+1)%8,j,m*8] for j in range(8)],[[(m-1)*8+j,(m-1)*8+(j+1)%8,m*8+1] for j in range(8)]]); return vand(p,f)
def cyl(c,r,d,axel=2,n=22,fas=.0):
    L=[]
    for s,k in((-1,1-fas),(-1+2*fas*r/max(d,.1)*.5,1),(1-2*fas*r/max(d,.1)*.5,1),(1,1-fas)) if fas else((-1,1),(1,1)):
        ri=[]
        for a in np.arange(n)/n*6.2832:
            v=[0,0,0]; v[axel]=s*d/2; v[(axel+1)%3]=math.cos(a)*r*k; v[(axel+2)%3]=math.sin(a)*r*k; ri.append(A(c)+A(v))
        L.append(ri)
    p,f=varv(L); m=len(L); p=np.vstack([p,[A(L[0]).mean(0)],[A(L[-1]).mean(0)]]); f=np.vstack([f,[[(j+1)%n,j,m*n] for j in range(n)],[[(m-1)*n+j,(m-1)*n+(j+1)%n,m*n+1] for j in range(n)]]); return vand(p,f)
