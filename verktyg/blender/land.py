# Lantfolket och raggarna: eget huvud, och det de har på sig ovanpå folkets kläder. Läses in av bygg.py. Vilka de är står i src/lantform.js.
# Varje person är två delar: <namn>_head och <namn>_pa (väst, hängselbyxor, förkläde). Kropp, ärmar, ben och händer är folkets (verktyg/folk).
# Ansiktet målas av malaAnsikte() i figur.js: näsa, ögon och mun måste sitta kvar.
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
# korthårig: y över hårfästet. fram: pannans höjd, sida: ovanför öronen, bak: nacken
def kortlinje(W,fram=7.3,sida=3.0,bak=-5.5,tinn=0):
    def f(P):
        x,y,z=P.T; k=np.abs(x)/W; l=np.interp(z,[-8,-4.6,-3.4,2.0,3.6,6],[bak,bak+1.2,sida+1.,sida+1.2,fram-1.2,fram]); return y-l-tinn*sm(3,6.5,k)*sm(2,5,z)
    return f
def nacke(d,Y,W,h,y=-3.6,n=6,l=3.4):
    for i in range(n): a=math.pi+(i/(n-1)*2-1)*.82; p,_=Y.nara((math.sin(a)*9*W,y,math.cos(a)*11)); tofs_(d,Y,p,(0,-1,.1),l*slump(.8,1.2),1.35,h*slump(.85,1.05),.2)
def kind(d,Y,W,h,l=4.4,y=3.0):
    for q in(-1,1): tofs_(d,Y,(q*8.1*W,y,2.2),(0,-1,.12),l,1.25,h*.88,.25); tofs_(d,Y,(q*8.4*W,y+1,1.2),(0,-1,.05),l*.85,1.1,h*.95,.3)
def under_mossa(d,W,Y,P,F,h,topp,bak,l=3.4,sid=-2.):
    """håret som syns under en mössa: sidorna och nacken"""
    def L(P): x,y,z=P.T; return np.where((z<2.8)&(y<topp+1),y-np.interp(z,[-8,-4.6,-3.4,2.6],[bak,bak+1.2,3.2,3.6]),-1)
    YH=harform(d,h,L,.85,[[(math.sin(a)*9.4*W,6,math.cos(a)*11-1.5),(math.sin(a)*9.2*W,1,math.cos(a)*10.5-1.5),(math.sin(a)*8*W,bak,math.cos(a)*9-1.5)] for a in np.linspace(1.9,4.38,9)],420); nacke(d,YH,W,h,bak+1.4,7,l); kind(d,Y,W,h,l,3.4)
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
def larY(n,sp,P,F):
    """bålen och låren ihop: fållen måste gå utanför båda, annars sticker byxan igenom"""
    w=sp.get('w',1); lw=min(1.2,w)+sp.get('b',0)*.03; h=6.6*w; L=[(P,F)]
    for q in(-1,1): L.append(ell((q*h,-1,0),(8.5*lw,8.4,8.9*lw),22,14)); L.append(ror([(q*h,-2,0,8.4*lw),(q*h,-14,0,7.7*lw)],4,18))
    return Yta(*ihop(L))
def meny_(n,sp,alder=.6):
    d,W,hud,Y,P,F=huvud(n,sp,alder); oron(d,W,hud,Y); h=hx(sp['hair']); L=kortlinje(W,7.3,2.6,-5,.8)                     # sidbena, luggen sveper åt sidan
    bena=[(-4.6,8.6,7),(-4.6,12,3),(-4.2,13,-3),(-3.5,10.5,-9)]
    YH=harform(d,h,L,lambda P:1.1+.9*sm(4,10,P[:,1])*sm(-6,2,P[:,2]),[bena,*[[(-4.2,11.6-i*.1,5.5-i*2.6),(0,13.5,5.6-i*2.7),(5,11.6,4.4-i*2.8),(8.4,7,2.6-i*2.6)] for i in range(4)],*[[(q*9,7,-3.4-i*2.6),(q*9,2,-4-i*2.4),(q*7.5,-4,-5-i*2)] for q in(-1,1) for i in range(3)]],ljus=[[(-2.5,12.4,5),(2,13,5.2),(5.6,10.6,4.6)]])
    for i,x in enumerate((-4.4,-2.9,-1.3,.5,2.4,4.3)): tofs_(d,YH,(x*W,9.0-abs(x-1)*.1,7.6),(1,-.12,.55),5.4,1.55,h*slump(.9,1.15),.35,fast=.25)
    tofs_(d,YH,(1,13,-6),(.3,.6,-1),3.4,1.1,h,1.1,fast=.9); nacke(d,YH,W,h); kind(d,Y,W,h)
def viktor_(n,sp,alder=.6):
    d,W,hud,Y,P,F=huvud(n,sp,alder,.75); oron(d,W,hud,Y,n_=1.08); h=hx(sp['hair'])*1.2; L=kortlinje(W,7.8,2.8,-4.5,1.6)          # stressat: spretar framåt och uppåt
    YH=harform(d,h,L,lambda P:1.2+1.5*sm(4,10,P[:,1]),[[(x*.5,13,-6),(x*.8,13.3,-1),(x,11.6,5)] for x in(-5.4,-3.2,-1,1.2,3.4,5.6)]+[[(q*9,7,-2-i*3),(q*9,2,-4-i*2.6),(q*7.4,-3.6,-5-i*2)] for q in(-1,1) for i in range(3)],ljus=[[(-3,13,-1),(-3.4,12.2,3.4),(-3.6,10.4,6)]])
    for i,x in enumerate((-5,-3.6,-2.2,-.7,.8,2.3,3.8,5)): tofs_(d,YH,(x*W,10-abs(x)*.14,6.3),(slump(-.5,.5),.75,1),4.8*slump(.85,1.15),1.5,h*slump(.88,1.2),1.5,fast=.9)
    for x,z in((-4.6,2),(-1.6,3),(1.6,2.6),(4.6,1.8),(-3,-2),(.2,-1.5),(3.2,-2.4),(-1.2,-6),(2,-6.6)): tofs_(d,YH,(x,14,z),(slump(-.5,.5)+x*.08,.35,1),4.2,1.9,h*slump(.9,1.15),.75,fast=.55)
    nacke(d,YH,W,h); kind(d,Y,W,h,3.6)
def sture_(n,sp,alder=.6):
    d,W,hud,Y,P,F=huvud(n,sp,alder,.45); oron(d,W,hud,Y); h=hx(sp['hair']); L=kortlinje(W,7.8,2.6,-6.5,1.5)                       # bakåtkammat och blankt
    YH=harform(d,h,L,lambda P:1.1+1.5*sm(6,11,P[:,1])*sm(-9,4,P[:,2]),[[(x*.95,9.2-abs(x)*.16,7.4-abs(x)*.25),(x*1.02,13-abs(x)*.22,2),(x*.98,12.4-abs(x)*.25,-5),(x*.8,5,-12),(x*.62,-2,-11.5)] for x in(-6.4,-4.6,-2.8,-1,.9,2.7,4.5,6.3)]+[[(q*8.6,7.4-i*1.9,3.4-i*.4),(q*9.4,6-i*2,-2.5),(q*7.8,2.6-i*2.1,-8),(q*4.8,-2-i*1.2,-11)] for q in(-1,1) for i in range(3)],820,.5,.4,ljus=[[(1.8,9.6,7.2),(1.9,13.6,2),(1.8,12.8,-4)],[(-3.7,9.2,6.8),(-3.9,13,1.6),(-3.6,12.2,-4)]])
    nacke(d,YH,W,h,-4.6,6,3.8); kind(d,Y,W,h,3.6)
    for x in(-1.6,-.2): tofs_(d,YH,(x,9.3,8.2),(.5,-.9,.5),3.8,.7,h*1.1,.5,fast=.5)                                           # en slinga har lossnat
def simon_(n,sp,alder=.6):
    d,W,hud,Y,P,F=huvud(n,sp,alder,.45); oron(d,W,hud,Y); h=hx(sp['hair'])*1.3; hc=hx(sp['hc']); under_mossa(d,W,Y,P,F,h,6.5,-4.2,2.6)
    c=A([0,5.3,-1.3]); r=A([10.0*W,9.2,10.7]); P_,F_=ell(c,r,30,18); u=(P_-c)/r; P_=c+u*r*(1+.03*np.cos(np.arctan2(u[:,0],u[:,2])*6)*sm(.95,.4,u[:,1]))[:,None]; p,f=snitt(P_,F_,(0,4.9,0),(0,1,-.06)); MY=Yta(p,f); p,f=glesa(p,f,520); stycke(d,p,f,hc,0)
    for a in np.arange(6)/6*6.283+.52: remsa(d,MY,[c+A([math.sin(a)*math.sin(t),math.cos(t),math.cos(a)*math.sin(t)])*r*1.02 for t in np.linspace(.12,1.5,8)],.13,hc*.55,0,12,lyft=.05)   # sömmar mellan våderna
    stycke(d,*ell(c+A([0,9.3,0]),(.95,.55,.95),8,6),hc*.85,0)
    R=[]
    for y,ut in((4.6,-.5),(4.7,.28),(6.1,.3),(6.2,-.2)): R.append([c+A([math.sin(a)*(r[0]+ut),y-5.3-.06*0,math.cos(a)*(r[2]+ut)]) for a in np.arange(36)/36*6.2832])
    p,f=vand(*varv(R)); stycke(d,p,f,hc*.9,0)
    skarm(d,W,hc,5.3,(8.4,8.4),9.2,.03,.015)
    lapp(d,MY,[(-2.6,7.2),(2.6,7.2),(2.9,9.6),(0,10.9),(-2.9,9.6)],.25,A([.17,.18,.2]),0,1.3); lapp(d,MY,[(-1.5,8),(1.5,8),(0,10)],.5,A([.72,.27,.18]),0,1.3)
def bengt_(n,sp,alder=.6):
    d,W,hud,Y,P,F=huvud(n,sp,alder,1.1); oron(d,W,hud,Y,n_=1.12); h=hx(sp['hair']); hc=hx(sp['hc']); under_mossa(d,W,Y,P,F,h,6,-4.5,3.6)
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
# ================= fler frisyrer och huvudbonader =================
def skal(d,P,F,farg,mt,antal,hal,kant=.6,djup=()):
    """ett skal (hår eller tyg) med öppning för ansiktet. hal(P) > 0 är öppningen. Kanten viks in mot huvudet"""
    for L,b,dj in djup: N=normaler(P,F); P=P+N*veck(P,L,b,dj)[:,None]
    m=hal(P)<=0; f=F[m[F].all(1)]; u=np.unique(f); ix=np.full(len(P),-1); ix[u]=np.arange(len(u)); N=normaler(P,F)[u]; P=P[u]; f=ix[f]
    e=np.sort(np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),axis=1); q,c=np.unique(e,axis=0,return_counts=True); k=np.unique(q[c==1]); P[k]-=N[k]*kant; p,f=glesa(P,f,antal,.4+np.isin(np.arange(len(P)),k)*.5); stycke(d,p,f,farg,mt); return Yta(p,f)
def lockar(d,W,Y,h,n,kring,r,antal,oppning,seed,fl=1.):
    """permanent: ett moln av lockar som växer ihop, med små fåror. kring(i) ger platsen för locken"""
    L=[ell((0,3.2,-2),(9.6*W,10.2,10.6),20,14)]; g=np.random.default_rng(seed)
    for i in range(n): c=kring(i,g); L.append(ell(c,A([1,1,1])*r*g.uniform(.8,1.2),10,7))
    P,F=voxel(L,.75,3); N=normaler(P,F); P=P+N*(.32*np.sin(P[:,0]*1.5+np.sin(P[:,1]*1.2)*2)*np.sin(P[:,1]*1.5+np.sin(P[:,2]*1.1)*2)*fl)[:,None]
    fa=lambda P:mix(h*.72,h*1.22,.5+.5*np.sin(P[:,0]*1.5+np.sin(P[:,1]*1.2)*2)*np.sin(P[:,1]*1.5+np.sin(P[:,2]*1.1)*2))
    return skal(d,P,F,fa,2.4,antal,oppning,.7)
ansikte=lambda W,a=7.2,b=9.,y=-1.5,z=-1.:lambda P:np.where(P[:,2]>z,1-np.hypot(P[:,0]/(a*W),(P[:,1]-y)/b),-1)
ORA.update(conny=(1.02,.05,1.12,.08,.7),tompa=(.96,.3,.86,.02,1.35),mona=(.86,.25,.94,0,.9),gote=(1.2,.12,1.05,.1,1.3),ingvar=(1.04,.38,1.1,.08,.8),bror=(1.16,.02,1.16,.1,1.45),evald=(1.12,.34,.92,.08,1.5),oskar=(.94,.1,1.02,.09,.75),holger=(1.06,.22,1.22,0,1.1),verner=(1.1,.42,.9,.06,1.),hedvig=(.92,.16,1.08,.04,1.25),signe=(.9,.3,.96,.1,1.4))
def conny(n,sp):
    """hockeyfrilla: kort fram och på sidorna, långt i nacken, skärmmössa och tunn mustasch"""
    d,W,hud,Y,P,F=huvud(n,sp,.5,.9); oron(d,W,hud,Y,n_=1.05); h=hx(sp['hair']); L=kortlinje(W,7.2,2.8,-5.5,.6)
    YH=harform(d,h,L,lambda P:1.2+1.2*sm(5,11,P[:,1]),[[(x*.5,13,-6),(x*.8,13.4,-1),(x,11,5.4)] for x in(-5.4,-3.2,-1,1.2,3.4,5.6)],ljus=[[(-2,13,-2),(-2.4,13,3),(-2.6,10.6,6.4)]])
    for i,x in enumerate((-5,-3.4,-1.8,-.1,1.6,3.3,4.9)): tofs_(d,YH,(x*W,9.8-abs(x)*.14,6.6),(slump(-.3,.3)+.25,.5,1),4.4*slump(.85,1.15),1.6,h*slump(.9,1.2),1.1,fast=.7)                     # luggen står rakt ut
    for lag,(r_,y1,m) in enumerate(((8.6,-21,11),(7.6,-23,9))):                                 # nacken: långt och rakt ner på ryggen
        for i in range(m):
            a=math.pi+(i/(m-1)*2-1)*(1.28-.25*lag); x,z=math.sin(a),math.cos(a); e=y1+abs(i/(m-1)*2-1)*6+slump(-1.5,1.5); K=[(x*9.6*W,2.5,z*10.6-1.6,1.3),(x*10.4*W,-3,z*11-1.8,1.9),(x*(r_+2)*W,-10,z*9.6-2.6,1.9),(x*(r_+1.6)*W+slump(-.5,.5),(e-10)/2-2,z*9.4-3.4,1.5),(x*(r_+2.2)*W+slump(-1,1),e,z*9.8-3.6,.1)]
            stycke(d,*ror(K,9,5,.5,(x,0,z)),h*slump(.72,1.18),2.4)
    kind(d,Y,W,h,4.2); m=hx(sp['must'])
    for q in(-1,1):
        for i in range(5): t=i/4; K=[(q*x*W,y,Y.ra((q*x*W,y,30),(0,0,-1))[2]+u,r_) for x,y,r_,u in((.2+t*1.4,-3.9-t*.25,.5,.3),(1.2+t*1.6,-4.4-t*.35,.62,.6),(2.3+t*1.9,-5.0-t*1.1,.1,.35))]; stycke(d,*ror(K,5,5,.6),m*slump(.8,1.25),2.4)
def tompa(n,sp):
    """brylkräm: hög båge fram, kammat bakåt, stora polisonger och mörka glasögon"""
    d,W,hud,Y,P,F=huvud(n,sp,.5,1.); oron(d,W,hud,Y,n_=1.05); h=hx(sp['hair'])*1.35; L=kortlinje(W,7.9,2.6,-5.5,1.2)
    harform(d,h,L,lambda P:1.1+1.3*sm(6,11,P[:,1]),[[(x*.95,9.4,7),(x*1.02,13.2-abs(x)*.2,2),(x*.9,11.5,-6),(x*.5,3,-12)] for x in(-6,-4,-2,0,2,4,6)]+[[(q*9,6-i*1.8,2.5),(q*9.2,5-i*2,-3),(q*4,1-i*2,-11)] for q in(-1,1) for i in range(3)],720,.5,.4,ljus=[[(3,13,2),(2.6,12.6,-4),(1.6,7,-11)]])
    B_=[]                                                                                        # bågen: en rulle som faller framåt
    for i,x in enumerate(np.linspace(-5.6,5.6,8)): k=1-(x/7)**2; B_.append(ror([(x*.9*W,10.5,2.5,1.6),(x*1.0*W,13.6+k*1.6,5.2,2.1),(x*1.02*W,14.2+k*2.4,8.6,2.1),(x*.9*W+.4,11.6+k*1.8,10.9+k*.9,1.6),(x*.74*W+.7,9.3+k*.8,9.4,.5)],9,7,.8))
    p,f=voxel(B_,.5,2); p,f=glesa(p,f,560); N=normaler(p,f); stycke(d,p,f,lambda P:mix(h*.7,h*1.7,sm(.55,.9,N[:,1])*sm(13,16,P[:,1])),2.4)
    for q in(-1,1):
        for i in range(4): tofs_(d,Y,(q*8.2*W,3.-i*1.5,2.6+i*.5),(q*.0,-1,.28+.1*i),4.4,1.6,h*slump(.8,1.05),.35)
    for q in(-1,1):                                                                              # solglasögon, mitt i natten
        g=[[A([q*(3.55+math.sin(a)*s_*2.75)*W,1.1+math.cos(a)*s_*1.95*(1.1 if math.cos(a)<0 else .9),10.35+e-abs(math.sin(a)*s_*q+.5)*.25]) for a in np.arange(14)/14*6.2832] for s_,e in((1.,-.5),(1.,.1),(.85,.2))]; p,f=vand(*varv(g)); c=len(p); p=np.vstack([p,[g[2][0]*0+np.mean(g[2],axis=0)+A([0,0,.06])]]); f2=A([[28+j,28+(j+1)%14,c] for j in range(14)]); 
        if normaler(p,f2)[c][2]<0: f2=f2[:,::-1]
        stycke(d,p,np.vstack([f,f2]),A([.05,.05,.06]),3.3); stycke(d,*ror([(q*6.2*W,1.7,9.9,.38),(q*8.6*W,1.7,6,.36),(q*9.6*W,1.5,-.5,.36)],6,5),A([.09,.08,.08]),3.3)
    stycke(d,*ror([(-1.2,1.9,10.7,.4),(0,2.3,10.9,.4),(1.2,1.9,10.7,.4)],4,5),A([.09,.08,.08]),3.3)
def mona(n,sp):
    """tuperat och blont, stora ringar i öronen"""
    d,W,hud,Y,P,F=huvud(n,sp,0,.25); oron(d,W,hud,Y,n_=.95); h=hx(sp['hair'])
    def kring(i,g):
        if i<26: a=i*2.4; e=.15+i/26*1.25; return A([math.sin(a)*math.cos(e)*12.2*W,3.5+math.sin(e)*12.4,-2.5+math.cos(a)*math.cos(e)*11])+g.uniform(-.8,.8,3)
        if i<44: a=math.pi+(g.uniform(-1,1))*1.75; y=g.uniform(-13,2); return A([math.sin(a)*(12.4-.1*abs(y))*W,y,math.cos(a)*10.5-2.5])
        return A([g.uniform(-6,6)*W,g.uniform(9,12.4),g.uniform(6.2,8.6)])
    lockar(d,W,Y,h,54,kring,3.5,1250,ansikte(W,7.1,9.4,-3.,1.5),5)
    for q in(-1,1): stycke(d,*ror([(q*11.0*W+math.sin(a)*.5*q,-6.0+math.cos(a)*2.3,1.2+math.sin(a)*2.3,.3) for a in np.linspace(0,6.2832,19)],0,6,runda=(0,0)),A([.80,.62,.26]),3.3)
def gote(n,sp):
    """kal med krans, grön foderkeps högt på huvudet, stora öron"""
    d,W,hud,Y,P,F=huvud(n,sp,1,1.1); oron(d,W,hud,Y,n_=1.2); h=hx(sp['hair']); hc=hx(sp['hc']); under_mossa(d,W,Y,P,F,h,5,-3.5,2.4)
    p,f=voxel([ell((0,8.2,-1.2),(9.9*W,7.6,10.5),26,18),ell((0,11.4,2.8),(8.4*W,5.4,6.4),22,14)],.5,5); KY=Yta(p,f); n_=normaler(p,f); p=p+n_*(veck(p,[(-7,13.5,0),(-2,16,-1),(4,15.4,-2)],.9,.6)+veck(p,[(6,13,3),(3,15.8,1.5)],.8,.5))[:,None]; p,f=snitt(p,f,(0,5.9,0),(0,1,-.05)); p,f=glesa(p,f,620); KY=Yta(p,f); stycke(d,p,f,hc,0)
    lapp(d,KY,[(-4.6,8),(4.6,8),(4.9,14),(3,15.6),(-3,15.6),(-4.9,14)],.25,A([.86,.82,.70]),0,1.6); lapp(d,KY,[(-2.9,9.6),(0,13.9),(2.9,9.6),(0,10.9)],.5,A([.72,.52,.16]),0,1.4)      # märket: ett ax, ingen riktig firma
    skarm(d,W,hc*.9,6.4,(9.2,9.2),8.0,.045,.014,8.2,.6); remsa(d,KY,[(math.sin(a)*12,6.6,math.cos(a)*13) for a in np.arange(28)/28*6.2832],.5,hc*.7,0,40,True,.15)
def ingvar(n,sp):
    """stickad mössa och helskägg"""
    d,W,hud,Y,P,F=huvud(n,sp,.8,.9); oron(d,W,hud,Y); h=hx(sp['hair']); hc=hx(sp['hc']); under_mossa(d,W,Y,P,F,h,5,-5,3.4)
    p,f=voxel([ell((0,6.8,-1.6),(10.0*W,9.4,10.8),26,18),ell((.6,13.2,-3.4),(5.6,4.4,5.6),18,12)],.5,5); a=np.arctan2(p[:,0],p[:,2]); n_=normaler(p,f); p=p+n_*(.2*np.cos(a*30)*sm(16,11,p[:,1]))[:,None]; p,f=snitt(p,f,(0,6.2,0),(0,1,-.06)); p,f=glesa(p,f,760); stycke(d,p,f,hc,0); KY=Yta(p,f)
    ribb_=[(4.0,9.6,0),(4.1,10.5,1),(6.0,10.8,1),(8.2,10.7,1),(8.4,10.1,0)]; R=[];C=[]
    for y,r_,am in ribb_:
        R.append([])
        for i in range(90): a=i/90*6.2832; k=(1,1,-1)[i%3]*.22*am; R[-1].append(A([math.sin(a)*(r_*W+k),y+.05*math.cos(a)*r_,-1.3+math.cos(a)*(r_*1.07+k)])); C.append(.66 if i%3==2 and am else 1)
    p,f=vand(*varv(R)); C=A(C)[:,None]; stycke(d,p,f,lambda P:hc*.94*C,0)
    for lag,(y0,y1,ut,m) in enumerate(((-4.5,-15,.4,13),(-5.5,-17.5,1.1,11),(-7.6,-16.5,1.7,7))):    # skägget: stora tofsar, kortare mot kinderna
        for i in range(m):
            t=i/(m-1)*2-1; x=t*(8.2,6.6,3.4)[lag]*W; ys=y0+abs(t)**2*(4.4 if lag<2 else 0)-(3 if lag==1 else 0)*(1-abs(t)); e=y1+abs(t)**1.6*6+slump(-1,1); K=[]
            for u_,r_,o_ in((0,(.9,.12,.12)[lag],ut*.4),(.33,1.5,ut),(.68,1.25,ut+.5),(1,.1,ut+.3)): y=ys+(e-ys)*u_; yy=max(y,-10.5); g=Y.ra((x*(1-.25*u_),yy,30),(0,0,-1)); K.append((x*(1-.3*u_),y,(g[2] if g is not None else 2)+o_,r_))
            stycke(d,*ror(K,7,5,.55),h*slump(.75,1.3),2.4)
    for q in(-1,1):
        for i in range(6): t=i/5; K=[(q*x*W,y,Y.ra((q*x*W,y,30),(0,0,-1))[2]+u,r_) for x,y,r_,u in((.3+t*1.4,-3.8-t*.3,.6,.5),(1.4+t*1.5,-4.6-t*.4,.85,.95),(2.6+t*1.9,-5.9-t*1.6,.1,.6))]; stycke(d,*ror(K,5,5,.6),h*slump(.85,1.35),2.4)
def huckle(d,W,farg,knut=1,seed=1):
    """huckle: tyget ligger slätt över håret, knyts under hakan och har en flik i nacken"""
    P,F=voxel([ell((0,3.3,-2),(10.3*W,11.0,11.4),26,20),ell((0,-3.5,-4.4),(9.9*W,9.2,8.6),22,14),ror([(-8.6*W,-4,2.4,2.2),(-5.4*W,-9.6,4.6,2.0),(0,-12.6,5.8,1.9),(5.4*W,-9.6,4.6,2.0),(8.6*W,-4,2.4,2.2)],13,10),ell((0,-9,-8.4),(6.6,7.2,3.4),16,10)],.6,5)
    Y_=skal(d,P,F,farg,0,900,ansikte(W,7.3,9.9,-1.6,1.2),.8,[([(q*9.5,8,2),(q*10,0,-2),(q*7,-9,-4)],.9,.6) for q in(-1,1)]+[([(q*4,13,2),(q*5,11,-8),(q*3,-2,-13)],.8,.5) for q in(-1,1)])
    K=[(math.sin(a)*7.5*W,-1.6+math.cos(a)*10.,20) for a in np.arange(26)/26*6.2832]
    for q in(-1,1): stycke(d,*ror([(q*.3,-12.4,8.2,1.0),(q*2.4,-13.6,8.8,1.4),(q*4.6,-16.2,8.2,1.5),(q*5.2,-18.6,7.6,.3)],8,7,.45,(0,0,1)),farg*.94,0)
    stycke(d,*ell((0,-12.6,8.4),(1.5,1.3,1.2),10,7),farg*.85,0)
    g=np.random.default_rng(seed)                                                                # små ljusa prickar
    for i in range(46):
        a,e=g.uniform(-3.1,3.1),g.uniform(-.5,1.35); c=A([math.sin(a)*math.cos(e),math.sin(e),math.cos(a)*math.cos(e)]); h=Y_.ra(A([0,2,-2])+c*30,-c,40)
        if h is None: continue
        q,nn=Y_.nara(h); u=enh(np.cross(nn,[.3,1,.2])); v=np.cross(nn,u); R=[q+nn*.1+(u*math.cos(t)+v*math.sin(t))*.62 for t in np.arange(7)/7*6.2832]; p=np.vstack([R,[q+nn*.14]]); f=A([[j,(j+1)%7,7] for j in range(7)])
        if normaler(p,f)[7]@nn<0: f=f[:,::-1]
        stycke(d,p,f,A([.86,.82,.72]),.3)
def britta(n,sp):
    d,W,hud,Y,P,F=huvud(n,sp,.5,.6); h=hx(sp['hair']); YH=harform(d,h,lambda P:np.where(P[:,2]>0,P[:,1]-6.6-np.maximum(0,2-np.abs(P[:,0]))*.6,-1),1.2,[[(x*.3,11,5),(x,7.6,8)] for x in(-5,-3,-1,1,3,5)],260); huckle(d,W,hx(sp['hc']))
def hedvig(n,sp):
    """bena i mitten och knut i nacken"""
    d,W,hud,Y,P,F=huvud(n,sp,.8,.7); oron(d,W,hud,Y,n_=1.); h=hx(sp['hair']); L=kortlinje(W,7.4,1.6,-7,-.3)
    YH=harform(d,h,L,1.3,[[(0,8.5,8),(0,13,2),(0,12.4,-6),(0,5,-12)]]+[[(q*.6,11.5-i*.9,6.6-i*2.2),(q*(5.5+i*.5),9.6-i*1.6,3.6-i*2),(q*8.8,3.5-i*1.4,-1-i*1.4),(q*4,-1-i*.8,-11)] for q in(-1,1) for i in range(5)],760,.5,.4)
    p,f=voxel([ell((0,1.5,-14),(4.8,4.6,3.8),18,12)],.45,3); th=np.arctan2(p[:,1]-1.5,p[:,0]); r_=np.hypot(p[:,1]-1.5,p[:,0]); n_=normaler(p,f); s_=np.sin(th*2+r_*1.7); p=p+n_*(.45*s_)[:,None]; stycke(d,*glesa(p,f,330),lambda P:mix(h*.68,h*1.15,.5+.5*np.sin(np.arctan2(P[:,1]-1.5,P[:,0])*2+np.hypot(P[:,1]-1.5,P[:,0])*1.7)),2.4)
    for q in(-1,1): tofs_(d,Y,(q*7.8*W,3.4,3.4),(q*.1,-1,.1),5.6,.7,h*1.05,.5,fast=.5)
def signe(n,sp):
    """kortpermanent, vitt som florsocker"""
    d,W,hud,Y,P,F=huvud(n,sp,.5,.5); oron(d,W,hud,Y,n_=.95); h=hx(sp['hair'])
    def kring(i,g): a=i*2.4; e=-.12+i/40*1.5; return A([math.sin(a)*math.cos(e)*10.6*W,3.2+math.sin(e)*10.9,-2.4+math.cos(a)*math.cos(e)*10.4])
    lockar(d,W,Y,h,40,kring,2.7,1150,lambda P:np.maximum(ansikte(W,7.4,8.6,-1.2,1.)(P),np.where((np.abs(P[:,0])>7.4*W)&(P[:,1]<3.2)&(P[:,2]>-3.6),.5,-1)),9)
    for q in(-1,1): stycke(d,*ell((q*9.9*W,-4.4,-.4),(.75,.75,.75),8,6),A([.90,.87,.80]),3.3)
def elsa(n,sp):
    """page med lugg"""
    d,W,hud,Y,P,F=huvud(n,sp,.6,.6); h=hx(sp['hair']); P,F=voxel([ell((0,3.6,-2),(10.1*W,10.8,11.1),26,20),ell((0,-3.4,-4.2),(10.5*W,8.6,8.4),24,16),*[ell((q*8.7*W,-3.6,.6),(2.7,6.8,4.4),14,10) for q in(-1,1)]],.55,5); P,F=snitt(P,F,(0,-9.4,0),(0,1,.05))
    fo=[([(x*.3,13.5,-4),(x*.9,12.6,3),(x*1.1,6.6,9)],.5,.5) for x in(-5.4,-3.2,-1,1.2,3.4,5.6)]+[([(math.sin(a)*6,11,math.cos(a)*6-2),(math.sin(a)*11,3,math.cos(a)*11-3),(math.sin(a)*11,-8,math.cos(a)*10-4)],.5,.5) for a in np.linspace(1.5,4.78,13)]
    skal(d,P,F,lambda P:mix(h,h*1.35,sm(.8,1,np.cos(np.arctan2(P[:,0],P[:,2])*3+.4))*sm(7,10,P[:,1])*sm(13,11,P[:,1])),2.4,1000,ansikte(W,7.5,10.2,-5.4,1.4),.7,fo); YE=Yta(P,F)
    for lag,(y0,z0,l_) in enumerate(((12.6,4.5,6.2),(9.6,7.6,4.6))):                                # luggen: breda slingor från hjässan, rakt klippta
        for i in range(8): x=(i/7*2-1)*(6.9+lag*.4)+(.45 if lag else 0); tofs_(d,YE,(x*W,y0-abs(x)*.16,z0-abs(x)*.22),(x*.02,-1,.55-.35*lag),l_*slump(.92,1.08),2.3,h*slump(.8,1.2),.25,fast=.8)
    for q in(-1,1):                                                                              # sidorna: slingor ner mot axeln, spetsen vänder inåt
        for i,a in enumerate((1.0,1.35,1.75,2.15,2.55,2.95)):
            for y0,l_ in((9,8.5),(1.5,9.5)): tofs_(d,YE,(q*math.sin(a)*10*W,y0+slump(-.8,.8),math.cos(a)*10-2),(0,-1,0),l_*slump(.9,1.05),2.6,h*slump(.78,1.18),.22,fast=.8)
    for q in(-1,1): stycke(d,*ell((q*9.4*W,-9.8,1.8),(.6,.95,.6),8,6),A([.42,.56,.50]),3.3)
def evald(n,sp): bengt_(n,sp,.9)
def bror(n,sp): meny_(n,sp,1)
def oskar(n,sp): simon_(n,sp,.8)
def holger(n,sp): sture_(n,sp,.9)
def verner(n,sp): viktor_(n,sp,1)
# ================= det de har på sig ovanpå =================
LUFT=.85   # folkets kläder ligger nästan på den skulpterade formen: så mycket luft behövs för att inget ska sticka igenom
DENIM=rgb_=A([.27,.36,.47]); MASS=A([.66,.52,.26])
def laga(Q,f,u,storst=34):
    """grundformen har ett litet hål i ryggen: små hål täcks, de stora öppningarna (ärmar, hals, fram) lämnas"""
    r={}; E=np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]); har=set(map(tuple,E))
    for a_,b_ in E:
        if (b_,a_) not in har: r[b_]=a_                                                          # kanten baklänges: så ska locket lindas
    kvar=set(r); Q=list(Q); f=list(f); u=list(u)
    while kvar:
        s_=kvar.pop(); K=[s_]; n_=r[s_]
        while n_ in kvar: kvar.discard(n_); K.append(n_); n_=r[n_]
        P=A([Q[i] for i in K])
        if n_!=s_ or len(K)<3 or np.linalg.norm(P-np.roll(P,1,0),axis=1).sum()>storst: continue
        c=len(Q); Q.append(P.mean(0)); u.append(u[K[0]]); f+=[[K[i],K[(i+1)%len(K)],c] for i in range(len(K))]
    return A(Q),np.array(f,int),np.array(u,int)
def skaldel(d,n,val,farg,mt,antal,ut=LUFT,kant=.9,VE=(),nedtill=0.):
    """ett stycke av bålens yta, lyft en bit: västar, hängselbyxor. val(P) > 0 är det som är med"""
    P,F,_,_=BAS[n+'_torso']; N=normaler(P,F); l=val(P); m=l>0; f=F[m[F].all(1)]; u=np.unique(f); ix=np.full(len(P),-1); ix[u]=np.arange(len(u)); Q=P[u]+N[u]*(ut+nedtill*sm(3,-6,P[u,1]))[:,None]; f=ix[f]
    for L,b,dj in VE: Q=Q+N[u]*veck(Q,L,b,dj)[:,None]
    Q,f,u=laga(Q,f,u)
    f0=f.copy(); e=np.sort(np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),axis=1); q,c=np.unique(e,axis=0,return_counts=True); k=np.unique(q[c==1]); vi=np.zeros(len(Q)); vi[k]=1
    for _ in range(6):                                                                           # jämna ut kanten
        S_=np.zeros_like(Q); c_=np.zeros(len(Q)); r_=q[c==1]; np.add.at(S_,r_[:,0],Q[r_[:,1]]); np.add.at(S_,r_[:,1],Q[r_[:,0]]); np.add.at(c_,r_.ravel(),1); Q[k]=Q[k]*.5+.5*S_[k]/c_[k][:,None]
    Q[k]-=N[u][k]*kant; p,f=glesa(Q,f,antal,.3+.6*vi); stycke(d,p,f,farg,mt); return Yta(Q,f0)
def bagge(Y,w,dy=0): return lambda P:0
def remma(d,Y,pk,r,farg,ut=.35,n=22,mt=.3):
    """en rem med tjocklek"""
    C=kurva(pk,n); T=np.gradient(C,axis=0); R=[]
    for c,t in zip(C,T):
        q,nn=Y.nara(c); b=enh(np.cross(t,nn)); q=q+nn*LUFT; R.append([q-b*r-nn*.5,q-b*r+nn*ut,q+b*r+nn*ut,q+b*r-nn*.5])
    p,f=vand(*varv(R)); stycke(d,p,f,farg,mt)
def hangslen(n,sp,farg,topp=17):
    d=n+'_pa'; P,F,_,_=BAS[n+'_torso']; Y=Yta(P,F); w=sp.get('w',1)
    for q in(-1,1):
        x=7.2*w; remma(d,Y,[(x*q,topp,30),(x*q*1.02,30,26),(q*8.2*w,41,16),(q*8.6*w,49,2),(q*7*w,43,-16),(q*3.2*w,32,-24),(q*.4,23,-26)],.95,farg)
    remma(d,Y,[(0,24,-26),(0,14,-26),(0,topp-9,-26)],1.1,farg,n=10); return d,Y,P,F,w
def brosthall(w,r=8.8,y=38.5,x=16.8): return lambda P:np.hypot(np.abs(P[:,0])-x*w,(P[:,1]-y)*.85)-r
def vast(n,sp,farg,mt,bredd,ner,antal=1700,krage=True,topp=47.6,hal=None,luft=.6):
    """ärmlös väst, öppen fram. bredd(y): halva öppningen"""
    d=n+'_pa'; w=sp.get('w',1); b=sp.get('b',0); P,F,_,_=BAS[n+'_torso']; Y=Yta(P,F); hal=hal or brosthall(w)
    def val(P): x,y,z=P.T; k=np.abs(x); return np.minimum.reduce([y-ner,topp-y+np.where(z<0,2.2,0),hal(P),np.where(z>0,k-bredd(y),9),np.hypot(x,z+.6)-8.4+np.where(y<44,9,0)])
    YV=skaldel(d,n,val,farg,mt,antal,LUFT+luft,1.5,[([(q*9*w,20,10),(q*13*w,17,2),(q*12*w,15,-8)],1.,.6) for q in(-1,1)])
    for q in(-1,1):
        K=[(q*(bredd(y)+.9),y,40) for y in np.linspace(44,ner+1.5,10)]; H=[YV.ra(k,(0,0,-1)) for k in K]; H=[h for h in H if h is not None]
        if len(H)>3: remsa(d,YV,H,.62,farg*.78,mt,16,False,.16)
        if krage: lapp(d,YV,[(q*(bredd(44)+.6),45.5),(q*8.6*w,46.8),(q*10.6*w,41),(q*7*w,38.4),(q*(bredd(38)+.5),37.5)],.55,farg*1.12,mt,1.9)
        lapp(d,YV,[(q*(bredd(30)+2.2),33.5),(q*(bredd(30)+8.2)*min(1,w+.05),33.5),(q*(bredd(30)+8.2)*min(1,w+.05),27.5),(q*(bredd(30)+5.2),26.2),(q*(bredd(30)+2.2),27.5)],.35,farg*.94,mt,1.9)
    return d,YV,w
def skiva(d,Y,c,r,farg,bak=False,lyft=.35,mt=.3,n=16,knapp_=False):
    """ett runt tygmärke"""
    s=-1 if bak else 1; lapp(d,Y,[(c[0]+math.sin(a)*r,c[1]+math.cos(a)*r) for a in np.arange(n)/n*6.2832],lyft,farg,mt,2.4,bak)
def pa_conny(n,sp):
    c=DENIM; d,Y,w=vast(n,sp,c,.3,lambda y:3.4+np.maximum(0,20-y)*.06+np.maximum(0,y-34)*.05,6.5)
    # ryggmärket: ett hjul med vingar. Eget påhitt, ingen riktig klubb
    skiva(d,Y,(0,27),9.4,A([.12,.12,.13]),True,.35); skiva(d,Y,(0,27),8.4,A([.78,.70,.52]),True,.55); skiva(d,Y,(0,26.4),4.7,A([.13,.12,.12]),True,.78); skiva(d,Y,(0,26.4),2.5,A([.70,.22,.16]),True,1.0)
    for q in(-1,1):
        for i in range(3): lapp(d,Y,[(q*4.2,29-i*1.9),(q*(13.2-i*1.3),32.2-i*2.3),(q*(12-i*1.3),29.8-i*2.2),(q*4.2,27.4-i*1.8)],.95,A([.78,.70,.52])*(1-.12*i),.3,2.2,True)
    lapp(d,Y,[(-9,40.5),(9,40.5),(9.6,37.2),(-9.6,37.2)],.5,A([.70,.22,.16]),.3,2.2,True)
    skiva(d,Y,(-7.6,38.2),1.7,A([.75,.55,.18]),False,.5); skiva(d,Y,(7.9,23.5),2.0,A([.70,.22,.16]),False,.5); skiva(d,Y,(7.9,23.5),1.1,A([.86,.82,.72]),False,.75); lapp(d,Y,[(-10.4,22.5),(-5.8,22.5),(-5.8,20),(-10.4,20)],.5,A([.16,.30,.24]),.3,1.6)
    balte(n,sp,d,A([.20,.13,.09]))
def balte(n,sp,d,farg,y=1.5):
    P,F,_,_=BAS[n+'_torso']; Y=Yta(P,F); UY=larY(n,sp,P,F)
def bar_tompa(n,sp):
    """bar överkropp: mage över bältet, lite hår på bröstet. Västen provas mot den här i stället för mot tröjan"""
    d=n+'_bal'; w=sp['w']; b=sp['b']; hud=hx(sp['skin']); mork=hud*A([.74,.60,.54]); S_=17.5*w+b*.4-4
    P,F=voxel([ell((0,33,-.4),(18.6,14,12.6),26,18),ell((0,17.5,4.4),(23.6,17.5,20.6),30,22),ell((0,10,-2),(21.5,13,15),24,16),ell((0,47,-1),(8.2,5.5,7.2),16,10)]+[ell((q*8.2,33.6,8.4),(9.2,6.6,6.4),18,12) for q in(-1,1)]+[ror([(q*5,45.5,-1.4,5.6),(q*12,43,-1.4,6.6),(q*S_,38.5,-1,7.2)],10,14) for q in(-1,1)],.9,7)
    Y=Yta(P,F); N=normaler(P,F)
    for L,br,dj in [([(q*2.6,29.6,16),(q*8.5,27.6,16),(q*15,30.5,12)],.9,.8) for q in(-1,1)]+[([(0,40,12),(0,34,14),(0,29,16)],.9,.5)]+[([(q*15,9.5,16),(q*20,13,6),(q*19,14,-6)],1.1,.7) for q in(-1,1)]+[([(0,42,-12),(0,30,-13),(0,14,-15)],1.,.7)]: P=P+N*veck(P,[tuple(Y.nara(p)[0]) for p in L],br,dj)[:,None]
    Pt,Ft=P,F; P,F=glesa(P,F,1900); stycke(d,P,F,lambda P:mix(hud,hud*A([1.02,.90,.86]),.7*sm(8,2,np.abs(P[:,1]-34))*sm(4,10,P[:,2])),1); Y=Yta(P,F)
    for q in(-1,1): lapp(d,Y,[(q*9.6+math.sin(a)*1.5,32.2+math.cos(a)*1.25) for a in np.arange(10)/10*6.2832],.12,mork,1.2,3,False,.1)
    lapp(d,Y,[(math.sin(a)*1.1,15.5+math.cos(a)*1.5) for a in np.arange(10)/10*6.2832],.1,mork*.45,1.2,3,False,.1)
    h=mix(hud*.45,hx(sp['hair']),.35); g=np.random.default_rng(7)                                             # håret: glest, tätast i mitten, och en rad ner mot naveln
    for x,y in [(g.normal(0,3.4),g.uniform(30,40.5)) for _ in range(26)]+[(g.normal(0,.7),y) for y in np.linspace(28,18,9)]:
        p=Y.ra((x,y,60),(0,0,-1)); tofs_(d,Y,p,(-x*.12+g.uniform(-.5,.5),-1,0),g.uniform(1.5,2.4),.32,h*g.uniform(.8,1.3),.12,fast=.9) if p is not None else 0
    jb=hx(sp['leg']); J,G=voxel([ell((0,-2,.4),(20.4,10,15.4),26,16),ell((0,-6,0),(18.6,8,12.6),20,12)],.9,5); J,G=snitt(J,G,(0,4.2,0),(0,-1,0)); J,G=glesa(J,G,560); stycke(d,J,G,jb,4.3); YJ=Yta(J,G)      # byxlinningen
    ring(d,YJ,(0,.4),[(3.9,-.2,3.9),(3.8,.9,3.8),(.9,.9,.9),(.8,-.2,.8)],A([.13,.10,.09]),44,3.3); p=YJ.ra((0,2.3,60),(0,0,-1)); ell_=ell((0,2.3,p[2]+1.1),(2.9,1.9,.5),14,8); stycke(d,*ell_,MASS*1.15,3.3)
    # överarmen: från axeln till armbågen, lika tjock som underarmen där de möts
    U=BAS[n+'_up'][0]; O=BAS[n+'_fo'][0]; r1=np.percentile(np.hypot(*O[np.abs(O[:,1])<1.5][:,[0,2]].T),80); L1=24.6; r0=7.3; print('arm',r1,U.min(0),U.max(0),O.min(0),O.max(0))
    p,f=voxel([ror([(0,1.5,0,r0*.86),(0,-4,0,r0),(0,-11,.7,r0*.97),(0,-18,.4,r0*.88),(0,-L1,0,r1*1.0)],16,20),ell((0,-11,2.2),(5.2,6.5,5.6),14,10)],.7,4); stycke(n+'_arm',*glesa(p,f,420),hud,1)
    BAS[n+'_torso']=BAS[n+'_folk']=(Pt,Ft,None,None)
GLYF={'K':[[(0,0),(0,1)],[(.95,1),(.05,.42)],[(.28,.56),(1,0)]],'U':[[(0,1),(.02,.3),(.45,0),(.92,.28),(.95,1)]],'E':[[(0,0),(0,1)],[(0,1),(.85,1.02)],[(0,.52),(.7,.5)],[(0,0),(.9,-.02)]],'N':[[(0,0),(0,1)],[(0,1),(.95,0)],[(.95,0),(.95,1)]],
 'S':[[(.9,.86),(.5,1.02),(.06,.8),(.45,.52),(.92,.26),(.48,-.02),(0,.16)]],'T':[[(-.05,1),(1,1)],[(.48,1),(.48,0)]],'Å':[[(0,0),(.47,.94)],[(.47,.94),(.98,0)],[(.2,.34),(.78,.34)],[(.47,1.04),(.27,1.2),(.47,1.37),(.67,1.2),(.47,1.04)]],'R':[[(0,0),(0,1)],[(0,1),(.75,.98),(.8,.6),(.05,.48)],[(.3,.5),(.95,0)]],'!':[[(.3,1.05),(.25,.34)],[(.22,.07),(.24,-.03)]]}
def ryggtext(d,Y,text,y0,hojd,bredd,lut,farg,seed=1,tj=.62):
    """text målad för hand tvärs över ryggen: varje bokstav sitter lite snett och på sin egen höjd. Följer ryggens rundning"""
    g=np.random.default_rng(seed); aa=np.linspace(math.pi-1.5,math.pi+1.5,61); R=[Y.runt((0,1),a,y0) for a in aa]; ok=[i for i,r in enumerate(R) if r is not None]; aa=aa[ok]; R=A([R[i] for i in ok]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(R,axis=0),axis=1))]; s-=np.interp(math.pi,aa,s)
    B=[.55 if c==' ' else .5 if c=='!' else 1 for c in text]; lucka=.36; tot=sum(B)+lucka*(len(B)-1); k=bredd/tot; x=-bredd/2
    for c,b_ in zip(text,B):
        v=g.uniform(-.24,.24); dy=g.uniform(-1.9,1.9); sk=g.uniform(.84,1.18)
        for st in GLYF.get(c,[]):
            K=[]
            for u,h in st: px,py=(u-.5)*k*sk,(h-.5)*hojd*sk; px,py=px*math.cos(v)-py*math.sin(v),px*math.sin(v)+py*math.cos(v); X=x+b_*k/2+px; q=Y.runt((0,1),float(np.interp(X,s,aa)),y0+dy+py+X*lut); K.append(q) if q is not None else 0
            if len(K)>1: remsa(d,Y,K,tj*g.uniform(.85,1.2),farg,.3,6 if len(K)==2 else 16,False,.32)
        x+=(b_+lucka)*k
def pa_tompa(n,sp):
    bar_tompa(n,sp); OPP=lambda y:6.2+np.maximum(0,30-y)*.2; c=A([.15,.12,.11]); d,Y,w=vast(n,sp,c,3.3,OPP,2.5,2100,True,60,lambda P:np.hypot(np.abs(P[:,0])-22.5,(P[:,1]-38.5)*.8)-8.2,1.1)
    ryggtext(d,Y,'KUKEN STÅR!',21,9.2,40,.15,A([.90,.87,.78]),3)
    for q in(-1,1):
        for y in(34,23,13): h=Y.ra((q*(OPP(y)+2.1),y,50),(0,0,-1)); knapp(d,h,Y.nara(h)[1],.75,MASS) if h is not None and h[2]>0 else 0
    P,F,_,_=BAS[n+'_torso']; B0=Yta(P,F); K=[]                                                  # kedjan till plånboken
    for t in np.linspace(0,1,9): a=1.0+t*1.1; q=B0.runt((0,1),a,4-2*math.sin(t*3.14)); K.append((*(q+A([math.sin(a),0,math.cos(a)])*(1.+1.2*math.sin(t*3.14))-A([0,5*math.sin(t*3.14),0])),.42))
    stycke(d,*ror(K,20,5),A([.66,.64,.58]),3.3)
def pa_mona(n,sp):
    c=A([.72,.52,.28]); d,Y,w=vast(n,sp,c,.3,lambda y:4.2+np.maximum(0,26-y)*.1,11,1700,False); g=np.random.default_rng(4)       # leopardväst i lurvigt tyg
    for s_ in(1,-1):
        for i in range(44):
            x,y=g.uniform(-15,15)*w,g.uniform(13,44); h=Y.ra((x,y,s_*60),(0,0,-s_))
            if h is None or abs(x)<5.4 and s_>0: continue
            r_=g.uniform(.75,1.3); k=[(x+math.sin(a)*r_*g.uniform(.75,1.2),y+math.cos(a)*r_*g.uniform(.75,1.2)) for a in np.arange(7)/7*6.2832]
            try: lapp(d,Y,k,.14,A([.15,.10,.07]),.3,3,s_<0,.05)
            except Exception: pass
    for q in(-1,1):
        for i in range(8): y=43-i*4.2; h=Y.ra((q*(5.0+max(0,26-y)*.1),y,50),(0,0,-1)); tofs_(d,Y,h,(-q*.5,-1,.2),4.4,1.5,c*slump(.85,1.25),.8) if h is not None else 0
    P,F,_,_=BAS[n+'_torso']; B0=Yta(P,F); K=[B0.nara((math.sin(a)*9,44.5+2.6*(1-math.cos(a))-6*max(0,math.cos(a)),math.cos(a)*9+1))[0] for a in np.linspace(-2.4,2.4,15)]; stycke(d,*ror([(*(k+enh(k*A([1,0,1]))*.5),.42) for k in K],22,5),A([.80,.62,.26]),3.3)
def snickarbyxor(n,sp,farg):
    """hängselbyxor: höga i midjan, bröstlapp med ficka, korsade band bak"""
    d=n+'_pa'; w=sp.get('w',1); P,F,_,_=BAS[n+'_torso']; Y=Yta(P,F)
    YB=skaldel(d,n,lambda P:np.minimum(P[:,1]+9.5,np.where(P[:,2]>0,15.5,11.5+np.maximum(0,6-np.abs(P[:,0]))*.9)-P[:,1]),farg,4.3,1500,LUFT+.6,1.4,[([(q*12*w,8,8),(q*15*w,5,0),(q*13*w,6,-8)],1.,.8) for q in(-1,1)],1.3)
    lapp(d,Y,[(-8.6,13.5),(8.6,13.5),(7.2,33.5),(-7.2,33.5)],LUFT+.9,farg*1.04,4.3,2.1); YL=Yta(*ihop([(a,b) for a,b,_,_ in DEL[d]])); lapp(d,YL,[(-4.4,29.5),(4.4,29.5),(4.4,23),(0,21.6),(-4.4,23)],.4,farg*.9,4.3,2.)
    for q in(-1,1):
        remma(d,Y,[(q*6.2,32,30),(q*6.8,38,22),(q*8.2*w,44.5,12),(q*8.4*w,49,1),(q*6.4*w,43,-16),(q*1.2,31,-24),(-q*3.6*w,20,-25),(-q*6*w,11,-24)],1.2,farg*1.02,.4,26,4.3); h=YL.ra((q*6.2,31.8,60),(0,0,-1)); knapp(d,h+A([0,0,.5]),(0,0,1),1.0,MASS)
        remsa(d,YL,[(q*7.6,14.5,40),(q*6.7,32.4,40)],.16,A([.72,.60,.34]),.3,10,False,.1)
    remsa(d,YL,[(-6.6,32.6,40),(0,32.6,40),(6.6,32.6,40)],.16,A([.72,.60,.34]),.3,10,False,.1); ring(d,Yta(P,F),(0,1),[(15.8,LUFT-.2,15.4),(15.7,LUFT+1.1,15.4),(13.4,LUFT+1.1,13.4),(13.2,LUFT,13.4)],farg*.92,40,4.3)
def pa_gote(n,sp): snickarbyxor(n,sp,hx(sp['leg']))
def pa_ingvar(n,sp): hangslen(n,sp,A([.52,.17,.13]),9)
def pa_evald(n,sp): d,*_=hangslen(n,sp,A([.34,.25,.16]),9)
def pa_verner(n,sp): hangslen(n,sp,A([.13,.13,.14]),9)
def pa_oskar(n,sp): d,Y,w=vast(n,sp,A([.33,.23,.15]),3.3,lambda y:np.where(y<32,.6,.6+(y-32)*.42),4,1700,False); [knapp(d,(lambda h:h)(Y.ra((-1.6,y,50),(0,0,-1))),(0,0,1),.8,MASS*.8) for y in(27,20.5,14) if Y.ra((-1.6,y,50),(0,0,-1)) is not None]
def forklade(n,sp,farg,ner,brost,monster=None,band=None):
    """förkläde: ett stycke tyg runt framsidan, med knytning bak. Under midjan hänger det rakt ner från magen"""
    d=n+'_pa'; w=sp.get('w',1); P,F,_,_=BAS[n+'_torso']; UY=larY(n,sp,P,F); Y=Yta(P,F); band=farg*.9 if band is None else band; yy=np.r_[np.linspace(15,0,9),np.linspace(-3,ner,5)]; aa=np.linspace(-1.35,1.35,27); R=[]
    for y in yy:
        r=[]
        for a in aa: v=A([math.sin(a),0,math.cos(a)]); m=[UY.runt((0,1),a,h) for h in(max(y,-3),max(y,-3)+2.5)]; q=max(m,key=lambda q:q@v); q=q+v*(LUFT+1.3+.35*math.cos(a*9)*sm(6,-10,A(y))+.9*float(sm(2,-4,A(y)))*float(sm(-16,-9,A(y)))+max(0,-3-y)*.12); q[1]=y; r.append(q)
        R.append(r)
    G=A(R); k,m=G.shape[:2]; Q=G.reshape(-1,3); f=A([t for i in range(k-1) for j in range(m-1) for t in([i*m+j,i*m+j+1,i*m+j+m+1],[i*m+j,i*m+j+m+1,i*m+j+m])]); f=f if normaler(Q,f)[:,2].mean()>0 else f[:,::-1]
    stycke(d,np.vstack([Q,Q*A([.9,1,.9])]),np.vstack([f,f[:,::-1]+len(Q)]),farg,.3); YF=Yta(Q,f)
    remsa(d,YF,[Q[(k-2)*m+j]*A([1,1,1])+A([0,1.2,0]) for j in range(1,m-1,2)],.5,band,.3,18,False,.5); ring(d,Y,(0,1),[(16.4,LUFT-.2,16),(16.3,LUFT+2.5,16),(13.8,LUFT+2.5,14),(13.6,LUFT,14)],band,40,.3)
    if brost:
        lapp(d,Y,[(-8,15),(8,15),(7,36.5),(-7,36.5)],LUFT+.7,farg,.3,2.1)
        for q in(-1,1): remma(d,Y,[(q*6.4,36,30),(q*7.6*w,43,14),(q*7*w,49.5,1),(q*2.4,47,-12)],.8,band,1.25,14)
    for q in(-1,1): h=YF.ra((q*7.5*w,4,60),(0,0,-1)); lapp(d,YF,[(q*7.5*w-3.4,8),(q*7.5*w+3.4,8),(q*7.5*w+3.1,1.4),(q*7.5*w-3.1,1.4)],.3,farg*.95,.3,2.) if h is not None else 0
    p,f=voxel([ell((q*2.6,15,-15.6-sp.get('b',0)*.4),(2.6,1.6,1.1),12,8) for q in(-1,1)]+[ell((0,15,-15.6-sp.get('b',0)*.4),(1.,1.2,1.2),8,6)],.4,2); h=Y.runt((0,1),math.pi,15); p[:,2]+=h[2]-1.6-p[:,2].max()+.6; stycke(d,*glesa(p,f,160),band,.3)
def pa_britta(n,sp): forklade(n,sp,A([.78,.74,.64]),-15,True,None,A([.55,.24,.20]))
def pa_hedvig(n,sp): forklade(n,sp,A([.52,.42,.34]),-14,False)
def pa_signe(n,sp): forklade(n,sp,A([.84,.80,.72]),-4,True,None,A([.62,.42,.52]))
def pa_elsa(n,sp): forklade(n,sp,A([.20,.31,.25]),-13,True,None,A([.16,.25,.20]))
def stovel():
    """gummistövlar utanpå byxan, relativ färg (.5 är stövelns egen). +x är utsidan"""
    R_=A([.5,.5,.5]); d='stovel'
    p,f=voxel([ror([(0,15,-.4,9.0),(0,7,-.5,9.1),(0,1,-.5,9.2),(0,-2.6,-.6,8.0)],12,26),ell((0,-3.2,-2.2),(5.5,4.0,5.2),20,14),ror([(0,1.4,2.6,7.4),(-.2,-1.0,5.8,6.3),(-.5,-3.2,9.6,4.9),(-.7,-4.1,12,4.2)],10,22,.86,(0,1,.35)),ell((-.7,-4,12),(5.2,2.9,4.2),20,12)],.5,6); nn=normaler(p,f); dd=veck(p,[(5,2,4),(0,4.6,7.6),(-5,2,4)],.8,.8)+veck(p,[(6.4,5.4,-2),(0,4,-9),(-6.4,5.4,-2)],.9,.7)+veck(p,[(-5,-1.5,6.5),(0,1.8,7.4),(5,-1.5,6.5)],.6,.6); p=p+nn*dd[:,None]; p[:,1]=np.maximum(p[:,1],-5); p,f=snitt(p,f,(0,14.6,0),(0,-1,0)); stycke(d,*glesa(p,f,820),R_,3.3); Y=Yta(p,f)
    ring(d,Y,(0,-.4),[(13.0,-.3,13),(13.1,.45,13),(14.9,.5,13.6),(15.2,0,14),(14.6,-1,14),(11,-1.2,12)],R_*.72,30,3.3); ring(d,Y,(0,-.4),[(10.6,0,10.5),(10.5,.3,10.5),(9.7,.3,9.7),(9.6,0,9.7)],R_*1.25,30,3.3)
    T_=[(-7.4,4.4,0),(-4,5.5,0),(1,5.1,-.1),(7,6.2,-.3),(12,5.8,-.6),(16.6,4.2,-.9)]; n=40
    def kont(t,ut):
        z=math.cos(t);x=math.sin(t); Z=4.6+12*np.sign(z)*abs(z)**.9; zz,ww,xx=zip(*T_); return A([np.interp(Z,zz,xx)+abs(x)**.82*np.sign(x)*(np.interp(Z,zz,ww)+ut),0,Z+np.sign(z)*ut*abs(z)])
    R=[]
    for y,ut,mo in((-4.2,-.5,0),(-4.35,.3,0),(-5.6,.35,0),(-5.7,0,0),(-7,-.05,1),(-7.05,-.6,0)):
        r=[]
        for i,t in enumerate(np.arange(n)/n*6.2832): q=kont(t,ut-(.5 if mo and i%2 else 0)); q[1]=y; r.append(q)
        R.append(r)
    p,f=vand(*varv(R)); stycke(d,p,f,lambda P:np.where((P[:,1]>-5.65)[:,None],R_*.8,R_*.5),3.3); c=np.mean(R[-1],axis=0); c[1]=-7; stycke(d,np.vstack([R[-1],[c]]),A([[(i+1)%n,i,n] for i in range(n)]),R_*.4,3.3)
def prova(n):
    """flyttar det som bärs ut till kroppen i spelet: samma avstånd till den som till grundformen, aldrig innanför"""
    d=n+'_pa'; P,F,_,_=BAS[n+'_torso']; YB=Yta(P,F); G,H,_,_=BAS[n+'_folk']; YF=Yta(G,H); ut=[]
    alla=np.vstack([p for p,_,_,_ in DEL[d]]); flytt=np.zeros(len(alla)); R_=np.zeros_like(alla)
    for i,p in enumerate(alla):
        q,nn=YB.nara(p); R_[i]=nn; o=(p-q)@nn; h=YF.ra(q+nn*9,-nn,18); flytt[i]=(h-q)@nn if h is not None else 0
    flytt=np.clip(flytt,-1.5,5); i=0
    for p,f,c,m in DEL[d]:
        v=flytt[i:i+len(p)]; r_=R_[i:i+len(p)]; f=np.asarray(f); E=np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]); E=np.vstack([E,E[:,::-1]]); k=np.bincount(E[:,0],minlength=len(p)).clip(1); s_=v.copy()
        for _ in range(4): t=np.zeros(len(p)); np.add.at(t,E[:,0],s_[E[:,1]]); s_=.5*s_+.5*t/k
        s_=np.maximum(s_,v); ut.append((p+r_*s_[:,None],f,c,m)); i+=len(p)
    DEL[d]=ut
for n,sp in SPK.items():
    rng=np.random.default_rng(sp.get('v',9)); globals()[n](n,sp)
    if 'pa_'+n in globals(): globals()['pa_'+n](n,sp); prova(n)
stovel()
def uppstall(satt):
    for i,n in enumerate(SPK):
        x=(i%7)*58; y=64+150*(i//7==0); P,F,C_,M_=BAS[n+'_folk']; FARDIG['bas']=(P,F,np.broadcast_to(hx(SPK[n]['coat']),(len(P),3)),np.zeros(len(P)),normaler(P,F)); satt('bas',n+' kropp',(x,y,0)); satt(n+'_head',n+' huvud',(x,y+64,1))
        if n+'_pa' in FARDIG: satt(n+'_pa',n+' på',(x,y,0))
    FARDIG.pop('bas'); satt('stovel','Stövel',(-60,40,0))
BILDER=dict(hel=((174,150,0),900,.35,40,26),bak=((174,150,0),900,2.8,40,26),**{n:(((i%7)*58,(64+150*(i//7==0))+48,0),330,.6,20,17) for i,n in enumerate(SPK)},**{n+'_b':(((i%7)*58,(64+150*(i//7==0))+48,0),330,2.6,20,17) for i,n in enumerate(SPK)},stovel=((-60,42,4),120,.7,40,20))
