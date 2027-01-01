# Raggarnas bil: en egen påhittad öppen åttacylindrig från slutet av femtiotalet, turkos där den inte är något annat. Läses in av bygg.py (behöver ingen grundform ur spelet).
# Samma mått som bilarna i fordon.js: nosen åt -x, marken på 0, en människa är 135 hög. kaross är allt som sitter fast, hjul är ett hjul med navet i nollan och utsidan åt +z.
# Glas, skyltar, lampsken och de som åker läggs på i src/raggarbil.js. Var hjulen sitter: HJ här och RAGM där.
TURK=A([.20,.46,.45]); KRAM=A([.80,.74,.60]); ROD=A([.44,.19,.13]); SVART=A([.075,.08,.09]); KROM=A([.72,.75,.75]); GUMMI=A([.07,.07,.08]); ROST=A([.34,.19,.10]); SITS=A([.52,.11,.10]); HJ=[(-106,20,47),(98,20,46)]
ip=lambda x,T:np.interp(x,*zip(*T))
def ring_(x):
    """tvärsnittet vid x: halva, sedan speglat. Skuldran går upp i en fena bak och en liten valk över lyktorna fram"""
    W=ip(x,[(-168,50),(-150,53.5),(-100,55),(0,55.5),(100,54),(168,50)]); H=ip(x,[(-168,58),(-150,61),(-60,65),(90,65),(168,62)]); C=ip(x,[(-168,57),(-155,63),(-120,67.5),(-58,69),(90,67),(150,65),(168,58)]); f=23*max(0,(x-25)/143)**1.35; v=4.5*sm(-95,-160,A(x)); yb=ip(x,[(-168,27),(-140,20),(140,20),(168,29)])
    h=[(0,yb),(.5*W,yb),(.88*W,yb+1),(.965*W,yb+5),(.99*W,32),(W,39),(.992*W,46),(.975*W,52),(.965*W+f*.10,57+f*.35),(.955*W+f*.16,H-1.5+v+f*.86),(.925*W+f*.13,H+.6+v+f),(.86*W,H+v*.5+f*.28),(.78*W,H+.2),(.62*W,C-1.6),(.42*W,C-.5),(.2*W,C)]
    return [(x,y,z) for z,y in h]+[(x,C+.15,0)]+[(x,y,-z) for z,y in h[:0:-1]]
xs=np.unique(np.r_[np.linspace(-166,-140,7),np.linspace(-140,140,36),np.linspace(140,166,7)]); R=[ring_(x) for x in xs]
def lock(r,ut): r=A(r); m=r.mean(0); k=(r-m)*A([1,.93,.95])+m; k[:,0]+=ut; return k
R=[lock(R[0],-2.4)]+R+[lock(R[-1],2.2)]; n=len(R[0]); P,F=varv(R); k=len(R); from mathutils.geometry import tessellate_polygon
G0,G1=[A(tessellate_polygon([[Vector((q[2],q[1],0)) for q in A(R[e])]])) for e in(0,-1)]
vr=lambda g,o,t:g+o if np.cross(P[g[0][1]+o]-P[g[0][0]+o],P[g[0][2]+o]-P[g[0][0]+o])[0]*t>0 else g[:,::-1]+o
F0=F; P0,F0=vand(P,F0); F=np.vstack([F0,vr(G0,0,-1),vr(G1,(k-1)*n,1)]); P,F=vand(P,F)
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
# hjulhusen och kupén skärs ut
for x,y,z in HJ:
    for q in(-1,1): P,F=minus(P,F,*cyl((x,y+1,q*47),25.5 if x<0 else 24.5,34,2,30))
P,F=minus(P,F,*lada((24,66,0),(62,27,41.5),9))
P,F=dela(P,F,[((x,0,0),(1,0,0)) for x in(-38,32)]+[((0,50.2,0),(-.015,1,0)),((0,27,0),(0,1,0))]); c=P[F].mean(1); N=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
hus=np.zeros(len(F),bool)
for (x,y,z),r in zip(HJ,(25.5,24.5)): hus|=(np.hypot(c[:,0]-x,c[:,1]-y-1)<r+.1)&(np.abs(c[:,2])>29.5)&(np.abs(N[:,2])<.3)|(np.hypot(c[:,0]-x,c[:,1]-y-1)<r)&(np.abs(np.abs(c[:,2])-30)<.5)
kup=(np.abs(c[:,0]-24)<62.1)&(np.abs(c[:,2])<41.6)&(c[:,1]<66.5)&(c[:,1]>38.5)&~hus&((np.abs(np.abs(c[:,2])-41.5)<4)&(np.abs(N[:,1])<.9)|(c[:,1]<41)|(np.abs(np.abs(c[:,0]-24)-62)<5)&(np.abs(N[:,1])<.9)|(c[:,1]<60))
yt=~hus&~kup; dorr=yt&(c[:,0]>-38)&(c[:,0]<32)&(c[:,1]>27)&(c[:,1]<67)&(np.abs(N[:,2])>.45); y2=50.2+.015*c[:,0]
ned=yt&(c[:,1]<27); vit=yt&~ned&(c[:,0]>32)&(c[:,1]>y2)&(np.abs(N[:,2])>.5); ror_=yt&dorr&(c[:,2]>0); sv=yt&~ned&(c[:,0]<-38)&(c[:,2]<-30)&(np.abs(N[:,2])>.4)
br=lambda P:(np.sin(P[:,0]*.21+np.sin(P[:,2]*.3)*2)*np.sin(P[:,1]*.33+P[:,0]*.13)+np.sin(P[:,0]*.067+3))*.5
def lack(f,rost=1.):
    """lacken blir rostigare neråt, i fläckar"""
    return lambda P:mix(mix(f,f*.78,sm(40,26,P[:,1])),ROST,rost*sm(.25,.6,br(P)+sm(44,24,P[:,1])*.75-.25))
for m,f in((yt&~ned&~vit&~ror_&~sv,lack(TURK)),(vit,lack(KRAM,.8)),(ror_,lack(ROD,.35)),(sv,lack(SVART*1.5,.5)),(ned,lambda P:mix(SVART*1.4,ROST,sm(.0,.5,br(P)))),(hus,SVART*.6),(kup,lambda P:mix(SITS*.45,SITS*.75,sm(40,64,P[:,1])))):
    if m.any(): stycke('kaross',P,F[m],f,.3)
K=lambda *a,f=KROM,mt=3.3:stycke('kaross',*a,f,mt); Y=Yta(P,F[yt])
def kring(pk,r,f=KROM,n=24,s=7,platt=1.,lyft=.3,mt=3.3):
    """list som följer karossen"""
    C=kurva(A(pk,float),n); Q=[]
    for q in C: p,nn=Y.nara(q); Q.append((*(p+nn*lyft),r))
    K(*ror(Q,0,s,platt),f=f,mt=mt)
for q in(-1,1):
    kring([(-160,51,q*53),(-90,50,q*56),(0,50.4,q*56),(80,51.6,q*55),(163,52.8,q*51)],.95); kring([(40,58,q*55),(100,60,q*56),(160,67,q*53)],.7)           # långa kromlisten, och en till på fenan
    for x in(-38,32): kring([(x,65,q*53),(x,50,q*55.5),(x,28,q*55)],.34,SVART,12,5,1,.02,.3)                     # dörrspringorna
    K(*lada((22,55.6,q*55.6),(5,1.2,1.3),1)); kring([(-36,66.6,q*45),(20,66.4,q*44.5),(84,67,q*43)],.8,lyft=.2)        # handtag och kromkanten runt kupén
    K(*ror([(168,76.5,q*51.5,2.5),(166,76.5,q*51.5,4.3),(158,75.6,q*51.8,4.9),(148,74.4,q*52,4.2)],0,14)); K(*ell((170,76.5,q*51.5),(4.6,3.6,3.6),14,10),f=A([.62,.08,.05])); K(*ell((168.5,62,q*48),(3.6,4.6,4.2),14,10),f=A([.62,.08,.05])); K(*cyl((166.6,62,q*48),5.8,3,0))    # raketlyktorna i fenorna
    for z,r in((43.5,7.2),(28.6,6.6)): K(*cyl((-168.6,52,q*z),r+1.5,5,0,24,.12)); K(*ell((-170.6,52,q*z),(2.6,r,r),18,10),f=A([.86,.80,.62]))                 # dubbla strålkastare
    K(*ror([(-174,31,q*19,7.2),(-181,31.6,q*19,6.4),(-187,32.,q*19,3.6),(-190,32.2,q*19,.6)],6,14)); K(*ell((-172,31,q*54),(5,5.6,5),14,10))           # de två konerna i stötfångaren
for s,x in((-1,-174),(1,173.5)): K(*ror([(x-s*26,31,-57.5,4.6),(x-s*8,30.6,-56,5.4),(x,30.4,-40,5.8),(x+s*2.4,30.2,0,6),(x,30.4,40,5.8),(x-s*8,30.6,56,5.4),(x-s*26,31,57.5,4.6)],26,10,.72,(1,0,0)))
K(*lada((-168.4,46.8,0),(1.8,8.2,20),1.5),f=SVART*.7,mt=.3)                                                          # grillen: ett ribbstycke saknas
for i,y in enumerate((40.5,44.6,48.8,53)): K(*ror([(-170.8,y,-19.5,.8),(-171.6,y,0,.8),(-170.8,y,19.5 if i!=2 else 4,.8)],8,6))
for z in np.linspace(-16,16,7): K(*ror([(-170.3,39.6,z,.45),(-170.3,54,z,.45)],3,5),f=KROM*.7)
K(*ror([(-150,70.3,0,.7),(-130,72.2,0,1.3),(-112,71,0,.8)],8,8,1.4)); K(*ell((-152,71.6,0),(4.2,1.8,1.6),12,8))      # huvprydnaden
K(*lada((-96,69.5,0),(15,1.8,13),1.5),f=SVART,mt=.3); K(*cyl((-96,74.4,0),12.4,6.4,1,26,.05),f=SVART*1.3,mt=.3); K(*cyl((-96,78.4,0),12.9,1.8,1,26,.08)); K(*ell((-96,79.5,0),(1.6,1.4,1.6),8,6),f=ROD)                  # luftfiltret fick inte plats under huven
K(*ror([(-60,68.6,-30,.5),(-60,70.4,0,.5),(-60,68.6,30,.5)],8,5),f=SVART)
# rutan: ram i krom, glaset läggs på i spelet
for q in(-1,1): K(*ror([(-45,66,q*43,1.5),(-38,79,q*41,1.3),(-31,92,q*37.5,1.3)],6,7))
K(*ror([(-31,92,-37.5,1.3),(-30,93.2,0,1.3),(-31,92,37.5,1.3)],10,7)); K(*lada((-29.6,88.6,0),(1.,2.2,6.4),.8)); K(*ror([(-28.8,86.4,1.5,.16),(-28.8,80.6,1.5,.16)],2,4),f=KRAM)
for z,y,v in((0.1,78.6,.3),(3.7,76.8,-.4)):                                                                         # tärningarna
    p,f=lada((0,0,0),(2.2,2.2,2.2),.5); p=p@A([[math.cos(v),math.sin(v),0],[-math.sin(v),math.cos(v),0],[0,0,1]])+A([-28.8,y,z]); K(p,f,f=A([.84,.80,.70]),mt=.3)
    for a,b in((-.8,.8),(.8,-.8),(0,0)): K(*ell((-26.5,y+a,z+b),(.3,.5,.5),6,4),f=SVART)
# inredningen: två soffor i rött och vitt, instrumentbräda och ratt
K(*lada((-34,62,0),(6,5.4,39),3),f=TURK*.9,mt=.3); K(*lada((-27.8,62,20),(.6,3.2,8),.5),f=SVART); K(*lada((-27.8,62.4,-12),(.6,2.,7),.5))
for x,h in((16,84),(78,80)):
    K(*lada((x-13,46,0),(13,5,37),4),f=SITS,mt=.3); p,f=lada((0,(h-48)/2,0),(4.6,(h-48)/2,37),3.4); v=.16; p=np.c_[p[:,0]*math.cos(v)+p[:,1]*math.sin(v),p[:,1]*math.cos(v)-p[:,0]*math.sin(v),p[:,2]]+A([x-2,48,0]); K(p,f,f=SITS,mt=.3)
    for z in np.linspace(-29,29,7): K(*ror([(x-6.6,50,z,1.5),(x-4.4,64,z,2.),(x-1.6,h-3,z,1.8)],6,6,.5,(1,0,0)),f=KRAM,mt=.3)
K(*ror([(-12+math.cos(a)*-4.2,69+math.cos(a)*8.4,20+math.sin(a)*9.6,.75) for a in np.linspace(0,6.2832,25)],0,6,runda=(0,0)),f=KRAM); K(*ror([(-12,69,20,1.1),(-30,60,20,1.2)],3,6),f=SVART); K(*ror([(-13,69.4,11,.5),(-12.6,68.4,20,.8),(-13,69.4,29,.5)],4,5)); K(*ell((-11.4,69,20),(1.,2.4,2.4),10,6),f=ROD)
# den nedfällda suffletten: går inte att fälla upp
p,f=voxel([ror([(90,67,-38,3.4),(93,70,-20,4.8),(94,70.6,0,5),(93,70,20,4.8),(90,67,38,3.4)],14,12),ror([(97,67,-36,3),(100,69,0,4.4),(97,67,36,3)],12,12)],.9,4); p=p+normaler(p,f)*(.5*np.sin(p[:,2]*.5+np.sin(p[:,0]*.4)*2))[:,None]; K(*glesa(p,f,520),f=A([.15,.14,.13]),mt=.3)
# på bakluckan: en back folköl, fastspänd med ett rep
K(*lada((124,71.4,-8),(11,5.4,15),1.2),f=A([.56,.20,.12]),mt=.3)
for i in range(3):
    for j in range(4): K(*cyl((116.6+i*7.4,77.4+(.6 if (i*3+j)%4==0 else 0),-18.4+j*6.9),2.5,5,1,10,.15),f=KROM*.95 if (i+j)%5 else KRAM)
K(*ror([(124,66,-27,.5),(124,77.6,-23.4,.5),(124,80.6,-8,.5),(124,77.6,7.4,.5),(124,66,11,.5)],16,5),f=A([.72,.60,.36]),mt=.3)
# antennen med rävsvansen, och avgasrören: det ena hänger i en ståltråd
K(*ror([(112,68,44,.5),(117,96,45,.42),(124,122,46,.3)],8,5)); K(*ell((112,67,44),(2,1.4,2),10,6))
C=[(124,121,46,1.),(130,118,46.6,2.6),(137,110,47.4,3.9),(141,99,48,4.1),(142,90,48.2,3.2),(141.6,83,48.2,.3)]; p,f=voxel([ror(C,16,12)],.7,3); p=p+normaler(p,f)*(.6*np.sin(p[:,1]*1.7+p[:,2]*1.3)*np.sin(p[:,0]*1.9))[:,None]; K(*glesa(p,f,300),f=lambda P:mix(mix(A([.62,.33,.12]),A([.46,.22,.09]),.5+.5*np.sin(P[:,1]*.9)),A([.86,.80,.68]),sm(92,88,P[:,1])),mt=2.4)
K(*ror([(130,22,30,3),(160,21,30,3),(176,20.4,30,3)],5,10),f=KROM*.8); K(*ror([(130,20,-30,3),(158,15,-30,3),(174,10.5,-30,3)],5,10),f=ROST*1.3); K(*ror([(166,14,-30,.35),(165,28,-32,.35)],2,4))
# ================= hjulet =================
H=lambda *a,f=GUMMI,mt=.3:stycke('hjul',*a,f,mt); prof=[(9,-7),(17.6,-7.2),(19.6,-5.6),(20,-3),(20,3),(19.6,5.6),(18.2,7)]; m=34
p,f=varv([[(math.sin(a)*r,math.cos(a)*r,z) for a in np.arange(m)/m*6.2832] for r,z in prof]); p,f=vand(p,f); H(p,f)
for (r0,r1,z,fa,mt) in((18.2,13.2,7.1,KRAM,.3),(13.2,11.6,7.0,GUMMI,.3)): p,f=varv([[(math.sin(a)*r,math.cos(a)*r,z) for a in np.arange(m)/m*6.2832] for r in(r0,r1)]); H(p,f if normaler(p,f)[0][2]>0 else f[:,::-1],f=fa,mt=mt)
p,f=varv([[(math.sin(a)*r,math.cos(a)*r,z) for a in np.arange(26)/26*6.2832] for r,z in((11.7,6.4),(11.4,8),(9.6,8.2),(9.2,7),(6.4,7.2),(6,9),(3.6,10.6),(.1,11.2))]); p,f=vand(p,f); H(p,f,f=KROM,mt=3.3)
for i in range(6): a=i*1.0472; H(*ell((math.sin(a)*7.8,math.cos(a)*7.8,7.2),(1.1,1.1,.6),8,5),f=SVART if i else ROD)
p,f=varv([[(math.sin(a)*r,math.cos(a)*r,-7) for a in np.arange(20)/20*6.2832] for r in(9,.1)]); H(p,f if normaler(p,f)[0][2]<0 else f[:,::-1],f=SVART*.6)
def uppstall(satt):
    satt('kaross','Kaross',(0,0,0))
    for x,y,z in HJ:
        for q in(-1,1): satt('hjul','Hjul',(x,y,q*z),vr=(0,0 if q>0 else math.pi,0)) if q>0 else satt('hjul','Hjul',(x,y,q*z),(1,1,-1))
BILDER=dict(hel=((0,48,0),900,-.6,300,24),bak=((0,48,0),900,2.4,330,24),sida=((0,48,0),900,0,60,24),topp=((10,60,0),800,-.25,600,20))
