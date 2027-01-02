# Roffes rasthörna vid vagnen (DAGSG i dagstart.js, RASTDEL): fällstolen, lastpallen med handduken, stormlyktan, ölbacken som är bord och det som står på den. Och menytavlans ram (menyram i vagnprylar.js).
# Läses in av bygg.py (behöver ingen grundform). Nollan: mitt under stolen, marken på y 0, framsidan åt +z. Sitsen ligger på 26,7 där han sitter: höj den aldrig, då går han genom tyget. lykta, glas och laga har nollan i lyktans botten, tavla mitt i tavlan, fot i stolpens fot.
_s=open(f'{HAR}/stuga.py',encoding='utf-8').read(); exec(compile(_s[:_s.index('# ---------- spisen')],f'{HAR}/stuga.py','exec'))
rng=np.random.default_rng(52); STAL=A([.50,.52,.53]); STALR=A([.33,.24,.18]); ROD=A([.50,.105,.075]); KRAM=A([.76,.71,.58]); SVA=A([.10,.10,.105]); EMA=A([.70,.70,.66]); GLAS=A([.16,.27,.17]); EK=A([.36,.24,.15])
brus1=lambda P,f,s=0.:br(P,f,s)
def rorf(P): return mix(np.broadcast_to(STAL,(len(P),3))*(1+.08*rng.normal(0,1,(len(P),1))),STALR,.85*sm(.25,.6,brus(P,.33)))      # förkromat rör med rost
def roret(d,K,r=1.05,n=18,farg=rorf,mt=3.3): p,f=ror([(*k,r) for k in K],n,9); stycke(d,p,f,farg,mt)
def nit(d,c,r=.8,farg=STAL,rot=(0,0,math.pi/2)): svarv(d,c,[(0,-.5),(r,-.5),(r,.1),(r*.6,.5),(0,.6)],farg,10,rot=rot)
# ---------- stolen: två böjda rörramar som möts i en nit, armstöd av trä, randig väv som har hängt med länge ----------
W=17
roret('stol',[(-W,0,17),(-W,16,8.2),(-W,31,0),(-W,47,-8.8),(-W,60,-15.6),(-W+1.6,63.4,-17.4),(-W+5,64.2,-17.9),(0,64.5,-18),(W-5,64.2,-17.9),(W-1.6,63.4,-17.4),(W,60,-15.6),(W,47,-8.8),(W,31,0),(W,16,8.2),(W,0,17)],1.1,60)
roret('stol',[(-W+2.3,0,-15),(-W+2.3,13,0),(-W+2.3,24.5,13),(-W+2.9,26.8,15.6),(-W+5.5,27.3,16.2),(0,27.4,16.3),(W-5.5,27.3,16.2),(W-2.9,26.8,15.6),(W-2.3,24.5,13),(W-2.3,13,0),(W-2.3,0,-15)],1.1,50)
roret('stol',[(-W+1,3.4,15.2),(0,3.1,15.3),(W-1,3.4,15.2)],.75,8); roret('stol',[(-W+3,3.2,-11.4),(0,3.5,-11.3),(W-3,3.2,-11.4)],.75,8); roret('stol',[(-W+1,27.3,-10.5),(0,27.1,-10.6),(W-1,27.3,-10.5)],.85,8)
for k in(-1,1):
    for y,z in((0,17),(0,-15)): svarv('stol',(k*(W if z>0 else W-2.3),.9,z),[(0,-1),(1.7,-1),(1.8,0),(1.45,1.5),(0,1.5)],SVA,12)          # gummifötter
    nit('stol',(k*(W+.9),14.6,9),.95); nit('stol',(k*(W-1),14.2,1.2),.95)
    brada('stol',(k*(W+.5),41.2,3),(4.4,1.7,26),EK*(1.05 if k>0 else .92),rot=(-.03,0,0),slit=.7,mal=A([.20,.13,.09]),tal=1.)
    for z in(-7,10): nit('stol',(k*(W+.5),42.2,z),.7,rot=None)
    roret('stol',[(k*W,26,12.6),(k*W,34,12),(k*W,40.4,11)],.8,8)
def vav(K,bredd,antal_,lapp_=None,nr=5):
    """väv spänd mellan två rör: K är linjen i sidled, hänger i mitten, tjock fåll längs kanterna"""
    nu,nv=38,26; K=A(K,float); t=np.linspace(0,1,nv+1); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(K,axis=0),axis=1))]; L/=L[-1]; c=np.stack([np.interp(t,L,K[:,i]) for i in range(3)],1)
    for _ in range(3): c[1:-1]=(c[:-2]+2*c[1:-1]+c[2:])/4
    tg=np.gradient(c,axis=0); nn=np.stack([0*t,-tg[:,2],tg[:,1]],1); nn/=np.linalg.norm(nn,axis=1)[:,None]
    if nn[:,1].mean()<0: nn=-nn
    u=np.linspace(-1,1,nu+1); G=np.zeros((nv+1,nu+1,3)); U,V_=np.meshgrid(u,t)
    G[...,0]=U*bredd*(1-.035*np.sin(V_*math.pi)); hang=-1.5*np.sin(V_*math.pi)*(1-U**2*.55)+.22*np.sin(U*9+V_*5)*np.sin(V_*math.pi)+.3*np.exp(-((1-np.abs(U))/.05)**2); G[...,1:]=(c[:,None,:]+nn[:,None,:]*hang[...,None])[...,1:]
    P=G.reshape(-1,3); I=lambda i,j:i*(nu+1)+j; F=[]
    for i in range(nv):
        for j in range(nu): F+=[[I(i,j),I(i,j+1),I(i+1,j+1)],[I(i,j),I(i+1,j+1),I(i+1,j)]]
    F=A(F); N=normaler(P,F); m=nn.mean(0)
    if (N@m).mean()<0: F=F[:,::-1]; N=-N
    o=len(P); uu,vv=U.ravel(),V_.ravel(); ring=[I(0,j) for j in range(nu+1)]+[I(i,nu) for i in range(1,nv+1)]+[I(nv,j) for j in range(nu-1,-1,-1)]+[I(i,0) for i in range(nv-1,0,-1)]
    Q=P-N*.55; S_=[]; n_=len(ring); PP=np.r_[P,Q]
    for a in range(n_):
        x,y=ring[a],ring[(a+1)%n_]; f=[[x,o+x,o+y],[x,o+y,y]]; v=np.cross(PP[f[0][1]]-PP[f[0][0]],PP[f[0][2]]-PP[f[0][0]]); S_+=f if v@(PP[x]-P.mean(0))>0 else [q[::-1] for q in f]
    def fa(q):
        u_=np.r_[uu,uu]; v_=np.r_[vv,vv]; rand=(np.floor((u_*.5+.5)*nr*.999).astype(int)%2==0); c=np.where(rand[:,None],ROD,KRAM)*(1+.05*rng.normal(0,1,(len(q),1)))
        c=mix(c,c*.72+.06,.55*sm(.2,.9,brus(q,.16,2))); c=mix(c,c*A([.62,.55,.47]),.8*sm(.80,.97,np.abs(u_)))                          # urblekt, smutsig längs fållen
        c=mix(c,A([.30,.21,.14]),.7*np.exp(-(np.abs(np.hypot((u_-.28)/.26,(v_-.55)/.16)-1)/.18)**2))                                    # ring efter en kaffekopp
        return np.clip(mix(c,c*.6,(np.arange(len(q))>=o)*.8),0,1)
    stycke('stol',np.r_[P,Q],np.r_[F,F[:,::-1]+o,A(S_)],fa,.3)
    return P,N,uu,vv
# sitsen: rund fåll runt det främre röret och det bakre
vav([(0,26.0,17.6),(0,27.6,18),(0,28.7,16.4),(0,27.9,13),(0,27.8,5),(0,28.2,-5),(0,28.5,-10.5),(0,27.6,-12)],W-3.6,0)
P,N,uu,vv=vav([(0,28.8,-4.8),(0,31,-4.6),(0,40,-8.4),(0,50,-13.2),(0,59,-16.6),(0,64.3,-16.6),(0,65.9,-18),(0,65,-19.5),(0,62.5,-19.6)],W-1.6,0)
# en lapp på ryggen, sydd med grova stygn
m=(np.abs(uu+.42)<.17)&(np.abs(vv-.42)<.115); K_=P[m]; c0=K_.mean(0); n0=N[m].mean(0); n0/=np.linalg.norm(n0); ex=A([1.,0,0]); ey=np.cross(n0,ex); ey/=np.linalg.norm(ey); R_=vr(0,0,.12)
hx_=[(-3.1,-2.7),(3.0,-2.9),(3.2,2.6),(-2.9,2.9)]; q_=[]
for a,b in zip(hx_,hx_[1:]+hx_[:1]): q_+=[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t) for t in np.linspace(0,1,6)[:-1]]
def paY(x,y,l): X=c0+ex*x+ey*y; i=np.argsort(np.linalg.norm(P-X,axis=1))[:4]; h=((P[i]-X)@n0).mean(); return X+n0*(h+l)
pp=A([paY(x,y,.32) for x,y in q_]+[paY(0,0,.5)]); F=A([[i,(i+1)%20,20] for i in range(20)]); F=F if np.cross(pp[1]-pp[0],pp[20]-pp[0])@n0>0 else F[:,::-1]; stycke('stol',pp,F,lambda q:np.broadcast_to(A([.20,.25,.33]),(len(q),3))*(1+.1*rng.normal(0,1,(len(q),1))),.3)
for i in range(20):
    a=q_[i]; p,f=ror([(*paY(a[0]*.86,a[1]*.86,.6),.19),(*paY(a[0]*1.13,a[1]*1.13,.45),.19)],2,4); stycke('stol',p,f,KRAM,3.1)
# ---------- pallen på högkant, med klossar, spikar och en trasig planka ----------
PM=vr(-.08); M=lambda P:P@PM.T+A([2,0,-25.])
GRO=[A([.49,.40,.29]),A([.43,.35,.25]),A([.52,.44,.33]),A([.46,.37,.26])]
for i in range(6):
    y=7+i*12.4; b=66 if i!=3 else 41
    brada('pall',(0 if i!=3 else -12.5,y,2.4),(b+slump(-1,1),9.4,1.9),GRO[i%4]*slump(.9,1.1),rot=(0,0,slump(-.012,.012)),slit=.6,M=M,tal=2)
    for x in(-29,0,29):
        for dy in(-2.3,2.3):
            if not(i==3 and x>20): svarv('pall',(x+slump(-.6,.6),y+dy,3.45),[(.75,-.2),(.7,.12),(0,.2)],STALR,7,rot=(math.pi/2,0,0),M=M)
for j,(y,z) in enumerate(((39.4,9.6),)):                                                # flisorna där plankan gick av
    for k in range(6): p,f=ror([(7.6,44.2-3.4+k*1.35,2.4,.75),(9.5+slump(0,2.4),44.2-3.4+k*1.35,2.4,.5),(11.5+slump(0,3),44.2-3.2+k*1.3,2.5,.08)],4,5); stycke('pall',M(p),f,A([.60,.47,.31]),.3)
for x in(-29,0,29):
    brada('pall',(x,37.2,-5.9),(8.6,75,1.9),GRO[1]*.82,slit=.5,M=M,tal=2)
    for y in(6.5,37.5,68.5): brada('pall',(x,y,-1.8),(8.4,12,6.6),GRO[2]*.78,slit=.5,M=M,tal=2.5)
# handduken över överkanten: två fall, veck och fransar
def duk(x0,w,ner,ner2,farg,rand,d='pall'):
    nu,nv=22,30; P=[]; u=np.linspace(-1,1,nu+1); L=ner+ner2+5.
    for i in range(nv+1):
        s=i/nv*L
        for a in u:
            v=.55*math.sin(a*6.1+s*.05)+.35*math.sin(a*11+1.3)
            if s<ner: y=74.2-(ner-s); z=4.3+v*min(1,(ner-s)/8)+.3
            elif s<ner+5: q=(s-ner)/5*math.pi; y=74.4+math.sin(q)*1.5; z=1.0+math.cos(q)*3.4
            else: y=74.2-(s-ner-5); z=-7.6-.3*v
            P.append((x0+a*w*(1+.03*math.sin(s*.2))+.5*math.sin(s*.11),y+.5*math.sin(a*3)*(1 if s<ner else 0),z))
    P=A(P); I=lambda i,j:i*(nu+1)+j; F=A([t for i in range(nv) for j in range(nu) for t in([I(i,j),I(i+1,j+1),I(i,j+1)],[I(i,j),I(i+1,j),I(i+1,j+1)])]); N=normaler(P,F)
    if N[:nu*4,2].mean()<0: F=F[:,::-1]; N=-N
    o=len(P); sv=np.repeat(np.arange(nv+1)/nv*L,nu+1)
    def fa(q):
        s=np.r_[sv,sv]; c=np.where(((s>3)&(s<5))|((s>6.2)&(s<7.2)),0,1)[:,None]; c=c*farg+(1-c)*rand; return np.clip(c*(1+.10*brus(q,.45)[:,None]+.05*rng.normal(0,1,(len(q),1))),0,1)
    stycke(d,M(np.r_[P,P-N*.4]),np.r_[F,F[:,::-1]+o],fa,.3)
    for j in range(nu): p,f=ror([(*P[j],.24),(*(P[j]+A([slump(-.3,.3),-1.7,0])),.14)],2,4); stycke(d,M(p),f,farg*.95,3.1)
duk(19,8.2,27,9,A([.50,.53,.45]),ROD*1.05)
p,f=ror([(-.2,79.5,3,.45),(-.2,79.6,6,.45),(-.2,79.2,8.6,.45),(-.2,77.9,9.9,.45),(-.2,77.2,9.2,.4)],12,7); stycke('pall',M(p),f,STALR,3.3); brada('pall',(-.2,76.4,3.2),(5,8,1.6),GRO[0]*.9,slit=.5,M=M,tal=2)
# ---------- stormlyktan. Nollan i botten ----------
PLAT=lambda P:mix(np.broadcast_to(A([.15,.20,.17]),(len(P),3))*(1+.06*rng.normal(0,1,(len(P),1))),STALR,.8*sm(.35,.7,brus(P,.7)))
svarv('lykta',(0,0,0),[(0,0),(4.5,0),(4.7,.4),(4.7,2.9),(4.3,3.6),(2.6,4.1),(2.3,4.9),(2.7,5.3),(2.7,5.8),(0,5.8)],PLAT,24); svarv('lykta',(0,13.4,0),[(2.1,-.4),(2.9,-.2),(2.9,.5),(2.3,1),(2.5,2.4),(3.1,2.6),(3.1,3.1),(1.6,3.9),(1.2,4.7),(0,4.8)],PLAT,22)
svarv('lykta',(3.2,3.9,1.6),[(0,0),(.9,0),(.9,.7),(0,.8)],A([.55,.43,.20]),10)
for k in(-1,1): roret('lykta',[(k*4.1,2.6,0),(k*5.2,4.2,0),(k*5.3,9,0),(k*4.9,13.6,0),(k*2.6,15,0)],.5,14,PLAT)
for a in np.arange(4)/4*2*math.pi+.78: p,f=ror([(2.5*math.cos(a),5.6,2.5*math.sin(a),.16),(3.9*math.cos(a),8.2,3.9*math.sin(a),.16),(3.9*math.cos(a),10.4,3.9*math.sin(a),.16),(2.6*math.cos(a),13.2,2.6*math.sin(a),.16)],10,5); stycke('lykta',p,f,STAL*.7,3.3)
p,f=ror([(3.85*math.cos(a),9.3,3.85*math.sin(a),.16) for a in np.linspace(0,2*math.pi,25)],0,5); stycke('lykta',p,f,STAL*.7,3.3)
roret('lykta',[(-5,12.6,0),(-4.9,17.2,0),(-2.6,20.4,0),(0,21.2,0),(2.6,20.4,0),(4.9,17.2,0),(5,12.6,0)],.3,20)
svarv('glas',(0,0,0),[(2.3,5.7),(3.3,7.4),(3.5,9.2),(3.1,11),(2.3,12.6),(2.2,13.2)],A([.95,.86,.66]),22)
svarv('laga',(0,0,0),[(0,5.9),(.7,6.3),(1.15,7.3),(.95,8.5),(.5,9.7),(.14,10.9),(0,11.3)],A([1,1,1]),12)
# ---------- ölbacken på högkant: bräder med glipor, järnband, två fack med flaskor och en tidning. Nollan mitt under ----------
HB,DB,HH=11.5,9.2,22.5; LK=[A([.40,.245,.15]),A([.44,.28,.17]),A([.36,.215,.13])]
for s in(-1,1):
    for j in range(3): brada('back',(s*(HB-.5),HH/2+.3,-6+j*6),(1.1,HH,5.4),LK[j]*slump(.9,1.1),slit=.5,tal=1.6)
for j in range(3): brada('back',(0,3.9+j*7.4,-DB+.4),(2*HB-2,6.6,1),LK[j]*.8,slit=.4,tal=2)
for y in(1.1,11.8,HH-.4): brada('back',(0,y,0),(2*HB-1.4,1.2,2*DB-1.4),LK[1]*(.95 if y<20 else 1.05),slit=.4,tal=2.5)
for y in(1.3,11.9,HH-.1): brada('back',(0,y,DB-.1),(2*HB+.3,2.1,1),LK[2]*1.12,slit=.6,tal=1.5)
for s in(-1,1):
    for z in(-7.2,7.2): brada('back',(s*(HB+.25),HH/2+.3,z),(.5,HH+.2,1.7),A([.20,.19,.185]),slit=.2,tal=1.2); [nit('back',(s*(HB+.6),y,z),.42,STALR) for y in(2,11.4,21)]
for j in range(4): brada('back',(-8.9+j*5.95,HH+1.2,0),(5.7,1.4,20.6),A([.53,.38,.24])*slump(.88,1.08),slit=.6,tal=1.5)     # skivan
def flaska(x,y,z,h=9.,lut=0.): svarv('back',(x,y,z),[(0,0),(1.75,0),(1.85,.3),(1.85,h*.52),(1.6,h*.62),(.75,h*.78),(.68,h*.94),(.85,h*.95),(.85,h),(0,h)],lambda P:np.where(((P[:,1]>h*.12)&(P[:,1]<h*.44))[:,None],A([.66,.60,.44]),np.where((P[:,1]>h*.94)[:,None],ROD,GLAS)),14,rot=(0,0,lut))
for x in(-7.6,-3.2,1.3): flaska(x,12.5,slump(1.5,4.5),8.6)
for i,(r,c) in enumerate(((1.5,A([.68,.65,.56])),(1.35,A([.62,.59,.50])),(1.5,A([.66,.60,.47])))):                         # hoprullade tidningar i nedre facket
    svarv('back',(0,3.3+(i==2)*2.5,2.6+(i-.5)*3*(i<2)),[(0,-8.6),(r,-8.6),(r,8.6),(r*.8,8.6),(r*.75,8.1),(r*.5,8.1),(r*.45,8.6),(0,8.6)],c,14,rot=(0,slump(-.1,.1),math.pi/2),mt=.3)
# ---------- det som står på backen: y 24,4 är skivan ----------
Y0=HH+1.9
EM=lambda P:np.where((np.abs(P[:,1]-2.0)<.22)[:,None],A([.12,.17,.30]),mix(np.broadcast_to(EMA,(len(P),3)),SVA*1.2,sm(.75,.85,brus(P,1.1))))
svarv('back',(-5.2,Y0,2.8),[(0,0),(3.3,0),(4.3,1.0),(4.7,1.9),(4.5,2.15),(4.0,1.5),(3.0,.7),(0,.6)],EM,26)                  # askfatet i emalj
svarv('back',(-5.2,Y0,2.8),[(0,.62),(2.9,.72),(2.2,1.15),(.8,1.4),(0,1.3)],lambda P:A([.33,.32,.31])*(1+.25*rng.normal(0,1,(len(P),1))),16,skev=.1)
def fimp(c,rot,l=3.2): svarv('back',c,[(0,0),(.42,0),(.42,l*.38)],A([.66,.42,.20]),8,rot=rot); svarv('back',c,[(.42,l*.38),(.42,l*.9),(.3,l),(0,l)],lambda P:A([.72,.70,.64])*np.where(P[:,1]>l*.88,.25,1)[:,None],8,rot=rot)
for i,(x,z,ry) in enumerate(((-7.2,4.1,.4),(-4.0,1.2,2.5),(-5.9,1.6,4.0),(-3.7,4.2,5.6),(-6.1,3.5,1.3))): fimp((x,Y0+1.5+.2*i,z),(0,ry,1.25),2.6)
svarv('back',(5.4,Y0,-4.3),[(0,0),(3.1,0),(3.3,.4),(3.3,11.2),(3.05,12),(2.7,12.5),(2.7,13),(3.0,13.1),(3.0,16.4),(2.7,17),(0,17.1)],lambda P:np.where(((P[:,1]<1.2)|((P[:,1]>11.4)&(P[:,1]<13.1)))[:,None],STAL*1.1,np.where((P[:,1]>=13.1)[:,None],A([.17,.16,.16]),mix(np.broadcast_to(A([.46,.12,.10]),(len(P),3)),STAL*.9,sm(.72,.82,brus(P,.8))))),26)   # termosen, avskavd
roret('back',[(8.1,Y0+15.6,-4.3),(9.6,Y0+15.4,-4.3),(9.7,Y0+13.9,-4.3),(8.2,Y0+13.6,-4.3)],.42,10,A([.17,.16,.16]))
for y in(3.4,9.9): svarv('back',(5.4,Y0+y,-4.3),[(3.3,-.25),(3.42,0),(3.3,.25)],A([.70,.62,.42]),26)
svarv('back',(5.4,Y0,5.0),[(0,0),(2.35,0),(2.55,.3),(2.75,4.9),(2.95,5.2),(2.7,5.25),(2.5,4.4),(0,4.4)],lambda P:np.where(((P[:,1]>4.3)&(np.hypot(P[:,0],P[:,2])<2.45))[:,None],A([.13,.075,.045]),np.where((P[:,1]>4.95)[:,None],A([.12,.17,.30]),mix(np.broadcast_to(EMA,(len(P),3)),SVA*1.3,sm(.8,.88,brus(P,1.3))))),22)   # emaljmuggen
roret('back',[(7.9,Y0+4.2,5.6),(9.4,Y0+4.0,6),(9.5,Y0+2,6),(7.8,Y0+1.3,5.6)],.36,10,EMA)
p,f=lada((0,0,0),(3.4,1.4,5)); p=p@vr(0,.5,0).T+A([-.2,Y0+.7,6.2]); stycke('back',p,f,A([.62,.58,.50]),3.3); p,f=lada((0,0,0),(3.5,1.5,1.9)); p=p@vr(0,.5,0).T+A([.55,Y0+.72,7.6]); stycke('back',p,f,ROD,3.3)   # cigarettpaketet, utan märke
# ---------- menytavlan: gerade lister, krithylla med krita och svamp, kedjeöglor. Ytan 68 x 92 (måtten i gfx.js) ----------
LI=A([.34,.215,.13])
for s in(-1,1): brada('tavla',(0,s*46,0),(73,5.2,6),LI*(1.05 if s>0 else .92),slit=.7,mal=A([.23,.145,.09]),tal=1.4); brada('tavla',(s*34.6,0,.1),(4.8,87.4,5.8),LI*slump(.92,1.05),slit=.7,mal=A([.23,.145,.09]),tal=1.4)
for x in(-34.6,34.6):
    for y in(-46,46):
        p,f=lada((0,0,0),(6.4,6.4,.5)); stycke('tavla',p+A([x,y,3.2]),f,lambda P:mix(np.broadcast_to(A([.21,.21,.21]),(len(P),3)),STALR,.4),3.3)   # hörnbeslag
        for a,b in((-1.8,1.8),(1.8,-1.8)): svarv('tavla',(x+a,y+b,3.5),[(.7,-.1),(.6,.3),(0,.4)],STAL,8,rot=(math.pi/2,0,0))
brada('tavla',(0,-40.6,5.2),(44,1.4,5.4),LI*1.1,slit=.6,tal=1.5); brada('tavla',(0,-39.4,7.7),(44,1.8,.9),LI*.9,slit=.5,tal=1.2)
for x,l,c in((-13,5.5,A([.80,.78,.70])),(-5.2,3.6,A([.78,.60,.34]))): svarv('tavla',(x,-39.2,5),[(0,-l/2),(.62,-l/2),(.66,l/2),(0,l/2)],c,9,rot=(0,slump(-.3,.3),math.pi/2),mt=.3)
p,f=ell((0,0,0),(4,1.9,2.1),14,9); p=p+.25*brus(p,2.6)[:,None]*normaler(p,f); stycke('tavla',p+A([12,-38.2,5]),f,lambda P:A([.62,.50,.24])*(1+.2*brus(P,2.)[:,None]),.3)
for x in(-20.4,20.4): p,f=ror([(x+1.5*math.cos(a),50.6+1.7*math.sin(a),0,.42) for a in np.linspace(-.5*math.pi,1.5*math.pi,15)],0,6); stycke('tavla',p,f,STAL*.8,3.3)
for y in(22,-26): brada('tavla',(0,y,-3.1),(66,5,1.6),LI*.8,slit=.4,tal=2)
# foten: gjutjärn med fyra tassar, och ett grusat betonglock som håller emot vinden
svarv('fot',(0,0,0),[(0,0),(11.5,0),(12,.6),(12,2.2),(11.2,2.9),(4,3.5),(3.4,4.6),(3,8.4),(2.5,9),(0,9)],lambda P:mix(np.broadcast_to(A([.155,.165,.17]),(len(P),3))*(1+.06*rng.normal(0,1,(len(P),1))),STALR,.8*sm(.3,.7,brus(P,.35))),30)
for a in np.arange(6)/6*2*math.pi: svarv('fot',(8.6*math.cos(a),2.9,8.6*math.sin(a)),[(.9,0),(.9,.55),(.5,.8),(0,.8)],STAL*.7,6)
for y in(70,122): svarv('fot',(0,y,0),[(2,-1.6),(3,-1.6),(3,1.6),(2,1.6)],STAL*.6,16); nit('fot',(0,y,3),.8,STAL,rot=(math.pi/2,0,0))
def uppstall(satt):
    for d,p in(('stol',(0,0,0)),('pall',(0,0,0)),('back',(27,0,6)),('lykta',(1.8,56.5,-20)),('tavla',(95,142,0)),('fot',(95,0,-4))): satt(d,d,p)
BILDER={'hel':((20,45,0),230,.5,16,34),'bak':((20,45,0),230,2.8,16,34),'back':((27,20,6),90,.5,22,30)}
