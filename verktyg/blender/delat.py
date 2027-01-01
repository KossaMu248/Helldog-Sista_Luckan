# Verktyg som satsen (sats.py) och kunderna (kund.py) delar. Läses in av dem.
enh=lambda v:A(v,float)/max(np.linalg.norm(v),1e-9)
slump=lambda a,b:float(rng.uniform(a,b))
CY=lambda Y,v,y:Y.runt((0,0),v,y)
def skuren(P,F,y,behall=1):
    """skär rakt av på höjden y och behåller det ovanför (1) eller under (-1)"""
    return snitt(P,F,(0,y,0),(0,behall,0))
def vikta(P,F): return .3+.6*sm(.1,.7,np.linalg.norm(P-mjuka(P,F,6),axis=1)*3)
def remsa(d,Y,pk,r,farg,mt,n=14,slut=False,lyft=.12):
    """platt remsa som följer ytan: söm, kant eller band. Rör får tuschkant på båda sidor och blir streckade"""
    if slut: pk=list(pk)+[pk[0]]; n=max(n,40)
    C=kurva(pk,n); T=np.gradient(C,axis=0); R=[]
    if slut: T[0]=T[-1]=C[1]-C[-2]
    for c,t in zip(C,T):
        q,nn=Y.nara(c); b=enh(np.cross(t,nn))
        for x in(-1,1): p_,m=Y.nara(q+b*x*r); R.append(p_+m*lyft)
    F=[]
    for i in range(n-1): a=i*2; F+=[[a,a+1,a+3],[a,a+3,a+2]]
    P=A(R);F=A(F)
    if normaler(P,F)[n//2*2]@Y.nara(P[n//2*2])[1]<0: F=F[:,::-1]
    stycke(d,P,F,farg,mt)
def ring(d,Y,c,ys,farg,n,mt,ribb_=0,djup=.22,mork=.66):
    """band runt en kropp eller arm: ys = [(höjd, utanför ytan, höjd att mäta vid, hur mycket ribban märks)]. ribb_: antal ribbor"""
    n=ribb_*3 if ribb_ else n; R=[]; C=[]
    for q_ in ys:
        y,ut,ym=q_[:3]; am=q_[3] if len(q_)>3 else 0; R.append([])
        for i in range(n):
            a=i/n*2*math.pi; v=A([math.sin(a),0,math.cos(a)]); q=max((Y.runt(c,a,h) for h in np.atleast_1d(ym)),key=lambda q:(q-A([c[0],q[1],c[1]]))@v); k=(1,1,-1)[i%3]*djup*am if ribb_ else 0; q=q+v*(ut+k); q[1]=y; R[-1].append(q); C.append(mork if ribb_ and i%3==2 and am>.4 else 1.)
    p,f=vand(*varv(R)); C=A(C)[:,None]; stycke(d,p,f,lambda P:farg*C,mt)
def lapp(d,Y,poly,lyft,farg,mt,cell=1.7,bak=False,djup=.25):
    """en platt bit tyg på framsidan (eller ryggen): slag, ficklock, fickor. poly i x,y. Kanten viks ner mot ytan"""
    import bmesh; poly=A(poly,float); bm=bmesh.new(); bm.faces.new([bm.verts.new((x,y,0)) for x,y in poly]); lo,hi=poly.min(0),poly.max(0)
    for ax in(0,1):
        for c in np.arange(lo[ax]+cell,hi[ax]-.3,cell): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(c,0,0) if ax==0 else (0,c,0),plane_no=(1,0,0) if ax==0 else (0,1,0),dist=1e-4)
    bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.verts.index_update(); s=-1 if bak else 1; P=[];ok=True
    for v in bm.verts: h=Y.ra((v.co.x,v.co.y,s*60),(0,0,-s)); P.append(h if h is not None else [v.co.x,v.co.y,np.nan])
    P=A(P); F=[[v.index for v in f.verts] for f in bm.faces]; rand=[(e.verts[0].index,e.verts[1].index) for e in bm.edges if e.is_boundary]; bm.free(); g=~np.isnan(P[:,2]); 
    F=A([f for f in F if all(g[i] for i in f)]); N=A([Y.nara(p)[1] if g[i] else [0,0,s] for i,p in enumerate(P)]); P=np.nan_to_num(P); topp=P+N*lyft; ned=P-N*djup; n=len(P)
    if normaler(topp,F).mean(0)[2]*s<0: F=F[:,::-1]
    K=[]
    for a,b in rand:
        if not(g[a] and g[b]): continue
        t=[[a,b,b+n],[a,b+n,a+n]]; m=(topp[a]+topp[b])/2-topp[g].mean(0); nn=np.cross(topp[b]-topp[a],ned[b]-topp[a]); K+=t if nn@m>0 else [q[::-1] for q in t]
    stycke(d,np.vstack([topp,ned]),np.vstack([F,A(K)]) if K else F,farg,mt)
def knapp(d,p,nn,r,farg,mt=3.3):
    nn=enh(nn); a=enh(np.cross(nn,[0,1,.01])); b=np.cross(nn,a); R=[[A(p)+nn*h+(a*math.cos(t)+b*math.sin(t))*r*k for t in np.arange(9)/9*6.2832] for h,k in((-.1,1),(.28,1),(.38,.7))]; q,f=vand(*varv(R)); c=len(q); q=np.vstack([q,[A(p)+nn*.34]]); f=np.vstack([f,[[18+j,18+(j+1)%9,c] for j in range(9)]]); f2=f[-9:]
    if normaler(q,f2)[c]@nn<0: f[-9:]=f2[:,::-1]
    stycke(d,q,f,farg,mt)
ORA={}   # egna öron per person: (storlek, lutning, längd, hur de står ut, snibb)
def oron(d,W,hud,Yh,mt=1.2,antal=430,n_=1.):
    """ett par öron med kant, inre vindling, lapp och snibb. hud: hudfärgen"""
    n_,lut,lang,ut,snibb=ORA.get(d[:-5],(n_,.2,1.,0.,1.))
    for q in(-1,1):
        def L(u,v,n):
            C,S_=math.cos(lut),math.sin(lut); v=v*lang; u,v=(u*C+v*S_)*n_,(-u*S_+v*C)*n_; return A([q*(9.05*W+n+(.3+ut)*max(u+.8,0)),v-.35,-.9-u])
        K=lambda X:[(*L(u,v,n),r) for u,v,n,r in X]
        hel=[(-.5,.1,.15,.36),(-1.25,1.1,.35,.46),(-1.25,2.5,.5,.54),(-.1,3.5,.6,.58),(1.4,3.2,.65,.58),(2.2,1.9,.6,.56),(2.1,.2,.5,.5),(1.5,-1.3,.4,.48),(.6,-2.5,.35,.66),(-.6,-2.8,.25,.66),(-1.1,-1.9,.1,.45)]; an=[(.9,-1.8,.3,.46),(1.25,-.5,.5,.44),(1.1,.9,.6,.42),(.55,2.0,.55,.36)]
        P,F=voxel([vand(*ror(K(hel),34,8)),vand(*ror(K(an),14,8)),ell(L(-1.25,-.55,.35),(.6,.75,.55)),ell(L(-.5,-2.6*(.8+.2*snibb),.2),A([.75,1.05,.85])*snibb),ell(L(.5,.45,-.35),(.8,3.4*n_*lang,2.3*n_),18,12),ell(L(.3,.2,-1.4),(1.5,2.5,1.5),14,10),ell(L(1.3,1.5,.1),(.5,2.,1.),14,10)],.22,3); P,F=glesa(P,F,antal); HEL=kurva(K(hel),60)[:,:3]; ANK=kurva(K(an),30)[:,:3]
        def fa(P):
            u=np.linalg.norm((P-L(-.1,-.35,-.1))/A([1.1,1.5,1.25]),axis=1); h,_=avst(P,HEL); a,_=avst(P,ANK); m=np.linalg.norm((P-L(.5,.45,0))/A([9,3.5,2.5]),axis=1); ut_=(P[:,0]*q-L(.5,.45,-.35)[0]*q)
            f=sm(.5,.95,h)*sm(.4,.8,a)*sm(1.05,.85,m)*sm(-.1,.35,ut_); return mix(mix(hud*A([1,.94,.91]),hud*A([.52,.36,.31]),f*.85),hud*A([.36,.22,.19]),.9*sm(1.1,.6,u)*sm(-.3,.3,ut_))
        stycke(d,P,F,fa,mt)
def tofs_(d,Y,p,flode,l,b,farg,lyft=.25,platt=.34,n=5,s=4,mt=2.4,fast=.35):
    """hårtofs som följer huvudet: varje punkt läggs på ytan, spetsen får stå ut lite"""
    q,nn=Y.nara(p); K=[]; c=q; f=A(flode,float)
    for i in range(4):
        h,nn=Y.nara(c); t=i/3; K.append((*(h+nn*(lyft*(.35+.9*t)+b*.12)),b*(1.,1.,.7,.04)[i])); g=f-nn*(f@nn); c=h+enh(g)*l/3*(1 if i<2 else 1.05)+nn*lyft*fast
    U=[Y.nara(k[:3])[1] for k in K]; C=kurva(K,n); un=kurva(U,n); stycke(d,*ror(C,0,s,platt,un,(0,0)),farg,mt)
