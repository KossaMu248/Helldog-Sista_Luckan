# Kunderna: eget huvud och egen bål. Händer, ärmar, ben och skor kommer från satsen (sats.py). Läses in av bygg.py.
# Ansiktet målas av malaAnsikte() och plaggen av malaPlagg() i figur.js, rakt framifrån: näsa, ögon, mun, dragkedja och fickor måste sitta där målningen sitter.
# Färgerna är personens egna (SP och TY i data.js), så att folk.js kan byta ut dem på gatan.
exec(compile(open(f'{HAR}/delat.py',encoding='utf-8').read(),'delat','exec'))
TAT={}   # det täta skinnet, innan punkterna glesas ut: håret formas på det
def huvud(n,sp,alder=0,rynk=.6):
    """skinnet: öronhålen fylls, mjukare näsa, kindben och haka. alder 0-1 ger fåror"""
    d=n+'_head'; W=1.08 if sp.get('w',1)>1.08 else .94 if sp.get('w',1)<.9 else 1; hud=hx(sp['skin']); P,F,_,_=BAS[d]
    P,F=voxel([(P,F),*[ell((k*8.72*W,-.3,-1),(1.65,3.9,3.1),20,12) for k in(-1,1)],*[ell((k*3.3*W,.9,7.5),(1.7,1.4,1.7)) for k in(-1,1)],*[ell((k*1.35,-2.45,9.7),(.95,.85,1.15)) for k in(-1,1)]],.36,4)
    k=np.abs(P[:,0]); s_=(k>6.6*W)&(P[:,2]<4.2)&(P[:,2]>-6.5)&(np.abs(P[:,1])<6); P=mjuka(P,F,24,s_*1.); N=normaler(P,F); dd=np.zeros(len(P))
    for q in(-1,1):
        dd+=bula(P,(q*3.5*W,3.5,8.3),(2.8,.9,2.4),.35)+bula(P,(q*5.6*W,-1.5,6.3),(1.8,1.4,2.4),.3)+bula(P,(q*1.5,-3.1,10),(.5,.45,.8),-.4)
        dd+=rynk*veck(P,[(q*2.3,-2.4,9.6),(q*3.7,-3.9,8.8),(q*4.7,-6.3,7.6)],.4,.5)+rynk*veck(P,[(q*1.9,-.7,9.2),(q*3.4,-1.3,8.9),(q*5.1,-.7,7.9)],.28,.25)
        dd+=veck(P,[(q*6.8*W,-4.5,1.5),(q*6.6*W,-8,2.5),(q*5,-10.8,4)],.55,.35)
    dd+=bula(P,(0,2.6,9.4),(.8,1,1.5),-.25)
    if alder:
        for y,dj in((5.6,.24),(7,.28)): dd+=alder*veck(P,[(-4,y-.3,9),(-1.4,y+.2,9.4),(1.6,y,9.4),(4,y-.4,9)],.3,dj)
    P=mjuka(P+N*dd[:,None],F,1); TAT[d]=(P,F); an=sm(2,6,P[:,2])*sm(-13,-9,P[:,1]); P,F=glesa(P,F,1500,np.clip(.1+an*.8,0,1)); Y=Yta(P,F); stycke(d,P,F,hud,1); return d,W,hud,Y,P,F
def harform(d,farg,linje,tjock,faror,antal=620,djup=.42,br=.42,ljus=()):
    """håret som en enda slät form på skallen: tunt vid hårfästet, tjockare uppåt. faror: kammade linjer, ljus: dagrar. Lösa tofsar hör bara hemma i kanterna"""
    P,F=TAT[d]; l=linje(P); m=l>-.1; f=F[m[F].all(1)]; u=np.unique(f); ix=np.full(len(P),-1); ix[u]=np.arange(len(u)); N=normaler(P,F)[u]; P=P[u]; l=l[u]; f=ix[f]; Y=Yta(P,f); t=sm(0,2.6,l); ut=.12+t*(tjock(P) if callable(tjock) else tjock); dd=np.zeros(len(P)); mork=np.zeros(len(P))
    for L in faror:
        K=[Y.nara(c)[0] for c in kurva(L,18)]; a,tt=avst(P,K); g=np.exp(-(a/br)**2)*np.sin(np.clip(tt,.03,.97)*math.pi)**.4; dd-=djup*g*t; mork=np.maximum(mork,g)
    Q=P+N*(ut+dd)[:,None]; Q=mjuka(Q,f,1); lj=np.zeros(len(P))
    for L in ljus: a,tt=avst(P,[Y.nara(c)[0] for c in kurva(L,18)]); lj=np.maximum(lj,np.exp(-(a/.75)**4)*np.sin(np.clip(tt,.03,.97)*math.pi)**.5)
    rand=np.zeros(len(P)); e=np.sort(np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),axis=1); q,c=np.unique(e,axis=0,return_counts=True); k=np.unique(q[c==1]); Q[k]-=N[k]*.5                       # kanten ner i skinnet
    p2,f2=glesa(Q,f,antal,.3+.7*np.maximum(mork,lj)); YQ=Yta(Q,f); near=lambda V,X:np.array([X[np.argmin(((Q-v)**2).sum(1))] for v in V]); mk_,lj_=near(p2,mork),near(p2,lj); stycke(d,p2,f2,lambda _:mix(mix(farg,farg*.55,mk_*.85),farg*1.5,lj_*.8*(1-mk_)),2.4); return YQ
def ror_nacke(P): return 0
# korthårig: y över hårfästet. fram: pannans höjd, sida: ovanför öronen, bak: nacken
def kortlinje(W,fram=7.3,sida=3.0,bak=-5.5,tinn=0):
    def f(P):
        x,y,z=P.T; k=np.abs(x)/W; l=np.interp(z,[-8,-4.6,-3.4,2.0,3.6,6],[bak,bak+1.2,sida+1.,sida+1.2,fram-1.2,fram]); return y-l-tinn*sm(3,6.5,k)*sm(2,5,z)
    return f
# ================= huvudena =================
def meny(sp):
    d,W,hud,Y,P,F=huvud('meny',sp,.2); oron(d,W,hud,Y); h=hx(sp['hair']); L=kortlinje(W,7.3,2.6,-5,.8)                     # sidbena, luggen sveper åt sidan
    bena=[(-4.6,8.6,7),(-4.6,12,3),(-4.2,13,-3),(-3.5,10.5,-9)]
    YH=harform(d,h,L,lambda P:1.1+.9*sm(4,10,P[:,1])*sm(-6,2,P[:,2]),[bena,*[[(-4.2,11.6-i*.1,5.5-i*2.6),(0,13.5,5.6-i*2.7),(5,11.6,4.4-i*2.8),(8.4,7,2.6-i*2.6)] for i in range(4)],*[[(q*9,7,-3.4-i*2.6),(q*9,2,-4-i*2.4),(q*7.5,-4,-5-i*2)] for q in(-1,1) for i in range(3)]],ljus=[[(-2.5,12.4,5),(2,13,5.2),(5.6,10.6,4.6)]])
    for i,x in enumerate((-4.4,-2.9,-1.3,.5,2.4,4.3)): tofs_(d,YH,(x*W,9.0-abs(x-1)*.1,7.6),(1,-.12,.55),5.4,1.55,h*slump(.9,1.15),.35,fast=.25)
    tofs_(d,YH,(1,13,-6),(.3,.6,-1),3.4,1.1,h,1.1,fast=.9); nacke(d,YH,W,h); kind(d,Y,W,h)
def nacke(d,Y,W,h,y=-3.6,n=6,l=3.4):
    for i in range(n): a=math.pi+(i/(n-1)*2-1)*.82; p,_=Y.nara((math.sin(a)*9*W,y,math.cos(a)*11)); tofs_(d,Y,p,(0,-1,.1),l*slump(.8,1.2),1.35,h*slump(.85,1.05),.2)
def kind(d,Y,W,h,l=4.4,y=3.0):
    for q in(-1,1): tofs_(d,Y,(q*8.1*W,y,2.2),(0,-1,.12),l,1.25,h*.88,.25); tofs_(d,Y,(q*8.4*W,y+1,1.2),(0,-1,.05),l*.85,1.1,h*.95,.3)
def viktor(sp):
    d,W,hud,Y,P,F=huvud('viktor',sp,.1,.75); oron(d,W,hud,Y,n_=1.08); h=hx(sp['hair'])*1.2; L=kortlinje(W,7.8,2.8,-4.5,1.6)          # stressat: spretar framåt och uppåt
    YH=harform(d,h,L,lambda P:1.2+1.5*sm(4,10,P[:,1]),[[(x*.5,13,-6),(x*.8,13.3,-1),(x,11.6,5)] for x in(-5.4,-3.2,-1,1.2,3.4,5.6)]+[[(q*9,7,-2-i*3),(q*9,2,-4-i*2.6),(q*7.4,-3.6,-5-i*2)] for q in(-1,1) for i in range(3)],ljus=[[(-3,13,-1),(-3.4,12.2,3.4),(-3.6,10.4,6)]])
    for i,x in enumerate((-5,-3.6,-2.2,-.7,.8,2.3,3.8,5)): tofs_(d,YH,(x*W,10-abs(x)*.14,6.3),(slump(-.5,.5),.75,1),4.8*slump(.85,1.15),1.5,h*slump(.88,1.2),1.5,fast=.9)
    for x,z in((-4.6,2),(-1.6,3),(1.6,2.6),(4.6,1.8),(-3,-2),(.2,-1.5),(3.2,-2.4),(-1.2,-6),(2,-6.6)): tofs_(d,YH,(x,14,z),(slump(-.5,.5)+x*.08,.35,1),4.2,1.9,h*slump(.9,1.15),.75,fast=.55)
    nacke(d,YH,W,h); kind(d,Y,W,h,3.6)
def sture(sp):
    d,W,hud,Y,P,F=huvud('sture',sp,0,.45); oron(d,W,hud,Y); h=hx(sp['hair']); L=kortlinje(W,7.8,2.6,-6.5,1.5)                       # bakåtkammat och blankt
    YH=harform(d,h,L,lambda P:1.1+1.5*sm(6,11,P[:,1])*sm(-9,4,P[:,2]),[[(x*.95,9.2-abs(x)*.16,7.4-abs(x)*.25),(x*1.02,13-abs(x)*.22,2),(x*.98,12.4-abs(x)*.25,-5),(x*.8,5,-12),(x*.62,-2,-11.5)] for x in(-6.4,-4.6,-2.8,-1,.9,2.7,4.5,6.3)]+[[(q*8.6,7.4-i*1.9,3.4-i*.4),(q*9.4,6-i*2,-2.5),(q*7.8,2.6-i*2.1,-8),(q*4.8,-2-i*1.2,-11)] for q in(-1,1) for i in range(3)],820,.5,.4,ljus=[[(1.8,9.6,7.2),(1.9,13.6,2),(1.8,12.8,-4)],[(-3.7,9.2,6.8),(-3.9,13,1.6),(-3.6,12.2,-4)]])
    nacke(d,YH,W,h,-4.6,6,3.8); kind(d,Y,W,h,3.6)
    for x in(-1.6,-.2): tofs_(d,YH,(x,9.3,8.2),(.5,-.9,.5),3.8,.7,h*1.1,.5,fast=.5)                                           # en slinga har lossnat
def under_mossa(d,W,Y,P,F,h,topp,bak,l=3.4,sid=-2.):
    """håret som syns under en mössa: sidorna och nacken"""
    def L(P): x,y,z=P.T; return np.where((z<2.8)&(y<topp+1),y-np.interp(z,[-8,-4.6,-3.4,2.6],[bak,bak+1.2,3.2,3.6]),-1)
    YH=harform(d,h,L,.85,[[(math.sin(a)*9.4*W,6,math.cos(a)*11-1.5),(math.sin(a)*9.2*W,1,math.cos(a)*10.5-1.5),(math.sin(a)*8*W,bak,math.cos(a)*9-1.5)] for a in np.linspace(1.9,4.38,9)],420); nacke(d,YH,W,h,bak+1.4,7,l); kind(d,Y,W,h,l,3.4)
def simon(sp):
    d,W,hud,Y,P,F=huvud('simon',sp,0,.45); oron(d,W,hud,Y); h=hx(sp['hair'])*1.3; hc=hx(sp['hc']); under_mossa(d,W,Y,P,F,h,6.5,-4.2,2.6)
    c=A([0,5.3,-1.3]); r=A([10.0*W,9.2,10.7]); P_,F_=ell(c,r,30,18); u=(P_-c)/r; P_=c+u*r*(1+.03*np.cos(np.arctan2(u[:,0],u[:,2])*6)*sm(.95,.4,u[:,1]))[:,None]; p,f=snitt(P_,F_,(0,4.9,0),(0,1,-.06)); MY=Yta(p,f); p,f=glesa(p,f,520); stycke(d,p,f,hc,0)
    for a in np.arange(6)/6*6.283+.52: remsa(d,MY,[c+A([math.sin(a)*math.sin(t),math.cos(t),math.cos(a)*math.sin(t)])*r*1.02 for t in np.linspace(.12,1.5,8)],.13,hc*.55,0,12,lyft=.05)   # sömmar mellan våderna
    stycke(d,*ell(c+A([0,9.3,0]),(.95,.55,.95),8,6),hc*.85,0)
    R=[]
    for y,ut in((4.6,-.5),(4.7,.28),(6.1,.3),(6.2,-.2)): R.append([c+A([math.sin(a)*(r[0]+ut),y-5.3-.06*0,math.cos(a)*(r[2]+ut)]) for a in np.arange(36)/36*6.2832])
    p,f=vand(*varv(R)); stycke(d,p,f,hc*.9,0)
    skarm(d,W,hc,5.3,(8.4,8.4),9.2,.03,.015)
    lapp(d,MY,[(-2.6,7.2),(2.6,7.2),(2.9,9.6),(0,10.9),(-2.9,9.6)],.25,A([.17,.18,.2]),0,1.3); lapp(d,MY,[(-1.5,8),(1.5,8),(0,10)],.5,A([.72,.27,.18]),0,1.3)
def skarm(d,W,farg,y0,z0,bredd,bx,bz,l=8.6,tj=.5,mt=0):
    """mösskärm: böjd skiva med tjocklek"""
    G=[];n,m=12,6
    for j in range(m):
        t=j/(m-1)
        for i in range(n): a=(i/(n-1)*2-1); x=a*bredd*W*(1-.0*t)*math.sqrt(1-(t*.86)**2*.55); zb=z0[0]*math.sqrt(max(1-(x/(10.2*W))**2,0)); z=zb+t*l*math.sqrt(max(1-(a*.96)**2,0))**.8; G.append((x,y0-bx*x*x-bz*(z-z0[0])**2,z))
    G=A(G); F=[]
    for j in range(m-1):
        for i in range(n-1): a=j*n+i; F+=[[a,a+n,a+n+1],[a,a+n+1,a+1]]
    F=A(F); N=normaler(G,F); 
    if N.mean(0)[1]<0: F=F[:,::-1]
    o=obj(G,F); q=o.modifiers.new('t','SOLIDIFY'); q.thickness=tj; q.offset=0; b=o.modifiers.new('b','BEVEL'); b.width=.14; b.segments=1; p,f=nat(o); stycke(d,p,f,lambda P:np.broadcast_to(farg,(len(P),3)),mt)
def bengt(sp):
    d,W,hud,Y,P,F=huvud('bengt',sp,1,1.1); oron(d,W,hud,Y,n_=1.12); h=hx(sp['hair']); hc=hx(sp['hc']); under_mossa(d,W,Y,P,F,h,6,-4.5,3.6)
    p,f=voxel([ell((0,8.4,-1.4),(10.9*W,4.3,11.5),26,16),ell((0,7.8,4.6),(9.8*W,3.5,8.0),26,14),ell((0,6.4,-1.2),(10.1*W,2.2,10.8),26,12)],.5,6); KY=Yta(p,f); n_=normaler(p,f); dd=veck(p,[(-9,8.2,7),(0,7.3,13),(9,8.2,7)],.7,.7)+bula(p,(-5,12.4,-4),(4,2,4),.5)+veck(p,[(-7,11.5,-3),(-2,12.8,1),(3,12.2,-2)],.8,.45); p=p+n_*dd[:,None]; p,f=snitt(p,f,(0,5.2,0),(0,1,-.05)); p,f=glesa(p,f,760); KY=Yta(p,f); stycke(d,p,f,hc,0)
    for a in np.arange(8)/8*6.283+.39: remsa(d,KY,[(math.sin(a)*t*11*W,20-t*9,math.cos(a)*t*11.5-1) for t in np.linspace(.08,.98,7)],.13,hc*.55,0,12,lyft=.06)
    stycke(d,*ell((0,12.9,-1),(1.1,.55,1.1),8,6),hc*.8,0); skarm(d,W,hc*.86,6.1,(9.2,9.2),8.2,.03,.02,5.6,.7)
    m=hx(sp['must'])                                                                            # valrossmustasch
    for q in(-1,1):
        for lag,(n_,ut,w_) in enumerate(((7,.45,1.0),(6,1.0,.9))):
            for i in range(n_):
                t=i/(n_-1); x0=.3+t*2.3; K=[]
                for x,y,r_,u_ in((x0*.8,-3.7-t*.25,.6,ut),(x0+.8+t*.5,-4.5-t*.3,.95,ut+.5),(x0+1.2+t*1.3,-5.7-t*.4,.8,ut+.5),(x0+1.2+t*1.9,-7.0-t*1.3+(1-t)*.8,.1,ut+.2)):
                    g=Y.ra((q*x*W,y,30),(0,0,-1)); K.append((q*x*W,y,(g[2] if g is not None else 7)+u_,r_*w_))
                stycke(d,*ror(K,6,5,.6),m*slump(.75,1.35),2.4)
# ================= bålarna =================
def larY(n,sp,P,F):
    """bålen och låren ihop: fållen måste gå utanför båda, annars sticker byxan igenom"""
    w=sp.get('w',1); lw=min(1.2,w)+sp.get('b',0)*.03; h=6.6*w; L=[(P,F)]
    for q in(-1,1): L.append(ell((q*h,-1,0),(8.5*lw,8.4,8.9*lw),22,14)); L.append(ror([(q*h,-2,0,8.4*lw),(q*h,-14,0,7.7*lw)],4,18))
    return Yta(*ihop(L))
def bal(n,sp,VE,antal,tryck=None,vikt=1.,skar=None):
    """plagget: kundens egen form med veck. VE: veck i (vinkel, höjd)"""
    d=n+'_torso'; P,F,C_,_=BAS[d]; Y=Yta(P,F); N=normaler(P,F); dd=np.zeros(len(P)); T=lambda v,y:Y.runt((0,1),v,y)
    for q in(-1,1):
        for L,b,dj in VE: dd+=vikt*veck(P,[T(q*v,y) for v,y in L],b,dj)
    P=P+N*dd[:,None]; c=hx(sp['coat']); 
    if skar is not None: P,F=skuren(P,F,skar)
    p,f=glesa(P,F,antal,vikta(P,F)); return d,Y,p,f,c,T
VJ=[([(1.2,40),(.95,35),(.62,31.5)],.9,.8),([(1.35,34),(1.15,28),(.9,24.5)],.9,.75),([(1.5,27),(1.3,20),(1.05,15)],.9,.7),([(1.95,40),(2.25,34),(2.6,31)],1.,.85),([(1.85,31),(2.2,25),(2.6,23)],1.,.8),([(1.8,21),(2.15,15),(2.6,14)],.9,.75),([(.9,8),(1.25,10),(1.6,9)],.8,.75),([(1.7,8),(2.2,7),(2.8,9)],.8,.8),([(1.1,4.6),(1.5,6),(1.9,5)],.7,.7)]
KOLLA=[([(1.3,4.5),(1.6,3.4),(2,4.8)],.7,.6)]
def jacka(n,sp,huva=0):
    d,Y,p,f,c,T=bal(n,sp,VJ,1600,skar=-2.6); N_=normaler(p,f); stycke(d,p,f,c,0); PY=Yta(p,f)
    # underst: byxlinningen, annars syns det rakt upp i jackan. Mudden är ribbad och står ut lite
    UY=larY(n,sp,*BAS[d][:2]); ring(d,UY,(0,1),[(4.6,-.5,4.4),(4.3,.35,4.3),(3.3,.65,(4,1),.4),(2.1,.6,(3,-1),1),(-1.4,.55,(2,-3),1),(-2.5,.3,(1,-3),.5),(-2.6,-1.2,(0,-3))],c*.95,0,0,30,.24)
    L=hx(sp['leg']); ring(d,Y,(0,1),[(-.5,-1.4,-1),(-2.2,-1.5,-2),(-6,-1.2,-4),(-9,-3.5,-6),(-9.2,-9,-6)],L,20,4)
    if huva:                                                                                    # luvan ligger i en säck på ryggen, med rullad kant runt halsen
        q,g=voxel([ell((0,46,-9.5),(9.2,6.4,5.2),20,14),ell((0,41.5,-11.4),(6.6,6.4,3.6),18,12),ell((0,49,-6.5),(8.6,3.4,4.2),18,10)],.6,5); nn=normaler(q,g); dd=veck(q,[(-7,47,-13),(0,43,-16),(7,47,-13)],1.,1.)+veck(q,[(-4,42,-15),(0,38,-15.5),(4,42,-15)],.9,.7)+veck(q,[(0,50,-11),(0,44,-15),(0,37,-14)],.45,.4); q=q+nn*dd[:,None]; q,g=glesa(q,g,520); stycke(d,q,g,c*.97,0)
        for o_,r_ in((0,1.75),): stycke(d,*ror([(.7,44.2,9.2,1.1),(4.6,46.8,8.4,1.6),(8.3,49.4,4.2,1.9),(9.2,50.6,-1.5,2.0),(7,50.9,-7,2.1),(0,50.6,-10.4,2.2),(-7,50.9,-7,2.1),(-9.2,50.6,-1.5,2.0),(-8.3,49.4,4.2,1.9),(-4.6,46.8,8.4,1.6),(-.7,44.2,9.2,1.1)],34,8,.8),c*.9,0)
        for s_ in(-1,1):
            K=[]
            for y in(45.5,42,38,34.5): h=PY.ra((s_*(2.7+(45-y)*.03),y,40),(0,0,-1)); K.append((h[0],y,h[2]+.45,.36))
            stycke(d,*ror(K,8,5),A([.86,.83,.76]),.3); stycke(d,*ell((K[-1][0],33.9,K[-1][2]),(.5,1.,.5),6,5),A([.55,.52,.47]),3.3)
        w_=sp.get('w',1); lapp(d,PY,[(-1.9,5),(-1.9,19),(-7,19),(-11.6*w_,9),(-11.6*w_,5)],.5,c*.93,0,2.2); lapp(d,PY,[(1.9,5),(1.9,19),(7,19),(11.6*w_,9),(11.6*w_,5)],.5,c*.93,0,2.2)
    else:
        w_=sp.get('w',1)
        for s_ in(-1,1): lapp(d,PY,[(s_*(6.0),19.4),(s_*(7.3),19.8),(s_*(10.9*w_),10.3),(s_*(9.5*w_),9.5)],.35,c*.9,0,2.)                 # benen till fickorna
def rock(n,sp):
    V=[*VJ[:6],([(.5,10),(.62,-4),(.7,-22)],1.3,1.1),([(1.1,11),(1.2,-4),(1.15,-23)],1.5,1.2),([(1.75,11),(1.8,-5),(1.85,-23)],1.4,1.2),([(2.4,11),(2.45,-5),(2.5,-23)],1.4,1.2),([(1.0,21),(1.3,19.5),(1.7,20.5)],.8,.8),([(.6,20.4),(.9,19.4),(1.3,19.8)],.7,.6)]
    d,Y,p,f,c,T=bal(n,sp,V,2100,skar=-24.6); stycke(d,p,f,c,0); PY=Yta(p,f); w=sp.get('w',1)
    ring(d,PY,(0,0),[(-24.2,-.4,-24),(-24.3,.2,-24),(-25.9,.35,-24),(-26.1,-.2,-24),(-24.5,-1.6,-24)],c*.95,40,0)                                                                  # fållen
    ring(d,PY,(0,1),[(17.8,-.2,17.5),(17.7,.65,(17.5,14)),(13.5,.65,(17,13.5)),(13.3,-.2,13.5)],c*.62,36,0)                                                                      # skärpet
    z=PY.ra((0,15.5,50),(0,0,-1))[2]+1.0; G=A([.62,.50,.28])
    for a,b in(((-2.7,13.1),(2.7,13.1)),((-2.7,17.9),(2.7,17.9)),((-2.7,13.1),(-2.7,17.9)),((2.7,13.1),(2.7,17.9)),((0,13.1),(0,17.9))): stycke(d,*ror([(*a,z,.42),(*b,z,.42)],3,6),G,3.3)
    dub=(sp.get('v',0)%20)<10; br=10.4*w
    for s_ in(-1,1):
        if dub: lapp(d,PY,[(s_*7.0,49.0),(s_*(br+.3),42.4),(s_*(br-2.6),41.4),(s_*(br-.2),39.4),(s_*.4,30.6)],.5,c*1.06,0,2.)
        else: lapp(d,PY,[(s_*.5,47),(s_*8.2,50),(s_*8.0,42.6),(s_*3.8,41.8)],.6,c*1.06,0,2.)
        lapp(d,PY,[(s_*7.8*w-3.4,5.1),(s_*7.8*w+3.4,5.1),(s_*7.8*w+3.4,2.1),(s_*7.8*w-3.4,2.1)],.55,c*1.04,0,2.)
    for x,y in([(s_*3.7-.4,y) for y in(27,20.5) for s_ in(-1,1)] if dub else [(-.3,42-i*6.6) for i in range(5)]): h=PY.ra((x,y,50),(0,0,-1)); knapp(d,h+A([0,0,.1]),Yta(p,f).nara(h)[1],1.0,mix(c,A([.16,.1,.08]),.75))
    remsa(d,PY,[(0,y,-40) for y in np.linspace(11,-24,9)],.22,c*.45,0,14)                                                                                                       # sprundet bak
    lapp(d,PY,[(-8.6,17.6),(8.6,17.6),(8.6,13.6),(-8.6,13.6)],.95,c*.8,0,2.2,True)
    # grunden hos kragen är kvar från formen: den står upp bakom halsduken
def kavaj(n,sp):
    V=[*[(a,b,c_*.75) for a,b,c_ in VJ[:6]],([(.25,13),(.6,14.5),(1.1,13)],.9,.6),([(.2,10),(.55,8),(1.,6)],.9,.5)]
    d,Y,p,f,c,T=bal(n,sp,V,1600,skar=-2.3); stycke(d,p,f,lambda P:np.where(((P[:,1]>45)&(np.hypot(P[:,0],P[:,2]+.6)<7.4))[:,None],A([.87,.84,.77]),c),0); PY=Yta(p,f); w=sp.get('w',1); L=hx(sp['leg'])
    UY=larY(n,sp,*BAS[d][:2]); ring(d,UY,(0,1),[(5.5,-.35,5.4),(4,.1,(4.5,3)),(1.5,.3,(3,0)),(-1,.5,(1,-3)),(-2.7,.6,(0,-4)),(-2.8,0,(0,-4)),(-1.6,-1.8,-1)],c,44,0); ring(d,Y,(0,1),[(-1,-1.9,-2),(-2.8,-1.6,-3),(-6,-1.3,-4),(-9,-3.5,-6),(-9.2,-9,-6)],L,20,4)
    br=9.6*w
    for s_ in(-1,1):
        lapp(d,PY,[(s_*7.2,50.4),(s_*(br+.3),42.5),(s_*(br-2.6),41.4),(s_*(br-.1),39.4),(s_*.35,20.6)],.55,c*1.12,0,2.); lapp(d,PY,[(s_*7.6*w-3.2,10),(s_*7.6*w+3.2,10),(s_*7.6*w+3.2,7.5),(s_*7.6*w-3.2,7.5)],.5,c*1.05,0,2.)
    for y in(17.6,11.2): h=PY.ra((-1,y,50),(0,0,-1)); knapp(d,h+A([0,0,.1]),PY.nara(h)[1],.85,c*.42)
    remsa(d,PY,[(0,y,-40) for y in np.linspace(9,-2.2,6)],.2,c*.4,0,10)
for n,sp in SPK.items():
    rng=np.random.default_rng(sp.get('v',9)); globals()[n](sp); t=sp.get('kind'); ty='huva' if n=='simon' else t
    if t=='zip': jacka(n,sp,ty=='huva')
    elif t=='long': rock(n,sp)
    elif t=='suit': kavaj(n,sp)
def uppstall(satt):
    for i,n in enumerate(SPK): satt(n+'_torso',n+' bål',(i*62,64,0)); satt(n+'_head',n+' huvud',(i*62,128,1))
BILDER=dict(hel=((124,110,0),760,.45,60,24),bak=((124,110,0),760,2.7,60,24),**{f'{n}':((i*62,128,0),230,.6,14,13) for i,n in enumerate(SPK)},**{f'{n}s':((i*62,128,0),230,2.0,14,13) for i,n in enumerate(SPK)})
