# Sköterskan: landstingets bussarong med v-ringning och bröstficka, vit tröja under, brickan i ett band runt halsen, lösa byxor med knytband, vita träskor. Kort mörkt lockigt hår. Läses in av raggare.py.
# ---- huvudet och lockarna ----
d,W,hud,Y,P,F=huvud(n,sp,0,.25); h=hx(sp['hair'])
P,F=voxel([ell((0,5.0,-2.2),(9.9*W,10.0,10.4),28,20),ell((0,10.8,1.4),(8.0*W,4.6,8.0),22,14),ell((0,-2.5,-6.4),(8.4*W,8.5,5.0),24,18)],.55,6)
m=np.where(P[:,2]>.2,1-np.hypot(P[:,0]/(7.9*W),(P[:,1]+3.0)/11.2),np.where(np.abs(P[:,0])>6.8*W,1-np.hypot((P[:,2]+.4)/3.6,(P[:,1]+3.4)/5.6),-1))<=0; m&=P[:,1]>-9.5; f=F[m[F].all(1)]; u=np.unique(f); ix=np.full(len(P),-1); ix[u]=np.arange(len(u)); skalhar(P[u],ix[f],h); YH=Yta(P[u],ix[f]); Ph,Fh=P[u],ix[f]; Nh=normaler(Ph,Fh)
I=[]                                                                                       # lockarna sitter tätt men aldrig på varandra
for i in rng.permutation(len(Ph)):
    if all(np.linalg.norm(Ph[i]-Ph[j])>1.75 for j in I): I.append(i)
for i in I:
    q,nn=Ph[i],Nh[i]; a=enh(np.cross(nn,A([.3,1,.2])+rng.normal(0,.3,3))); b=np.cross(nn,a); v0=rng.uniform(0,6.28); s_=1 if rng.uniform()<.5 else -1; r0=rng.uniform(.75,1.15); l=rng.uniform(1.5,2.5)*(1.25 if q[1]>6 else .8); K=[]
    for t in np.linspace(0,1,9): v=v0+s_*t*7.4; r=r0*(.35+.75*math.sin(min(1,t*1.25)*2.2)); K.append((*(q+nn*(.1+l*t)+(a*math.cos(v)+b*math.sin(v))*r),(.55,.7,.75,.75,.72,.68,.6,.5,.25)[round(t*8)]))
    bunt(K,6,h*rng.uniform(.85,1.5),.8,nn,.85,.2,.8,.5)
harklar(3000,.5); tid('har')
# ---- bålen: halsen och den vita tröjan ----
_hud=hudfarg; hudfarg=lambda P,N,sol=None,frak=1.,seed=1:_hud(P,N,None,.06,seed)          # jämn hy, samma som ansiktet
BLA=hx(sp['coat']); BYX=hx(sp['leg']); VITT=A([.86,.86,.82])
P,F=kropp_(n,[ell((0,35.2,-.8),(12.2,10,7.6),26,18),ror([(0,30,-.3,10.3),(0,22,-.2,9.6),(0,15,-.2,9.3),(0,8,-.5,10.),(0,2,-.8,10.8)],18,26,.80,(0,0,1)),ell((0,.5,-1.),(11.6,8.6,8.8),26,18),ror([(0,43,-1.4,4.9),(0,54,.2,4.4)],10,18)]+[ell((q*4.6,33.2,3.8),(5.2,5.2,4.6),18,14) for q in(-1,1)]+[ror([(q*3,44.4,-1.3,3.8),(q*8,43.2,-1.2,4.2),(q*13.6,41,-1,4.5)],12,16) for q in(-1,1)],.58,5)
P=hudform(P,F,[x for q in(-1,1) for x in(('v',[(q*1.2,42.6,6),(q*5,43,5),(q*9.6,43.6,1.5)],.45,-.4),('v',[(q*.8,52,4),(q*1.1,47,4.8),(q*1,43.6,5.6)],.42,-.3))]); BAS[n+'_torso']=(P,F,None,None); p_,f_=fin(P,F,1); m=(p_[:,1]>37.4)&(np.abs(p_[:,0])<9.5); c=hudfarg(p_,normaler(p_,f_),None,.25,2); H_('bal',p_,f_[m[f_].all(1)],c,1,700); Y=Yta(P,F)
def vav(farg,tat=5.2,seed=3):
    """landstingets bomull: fin väv, tvättad hundra gånger, lite blekare på veckens ryggar"""
    def f(Q,P,N):
        t=np.sin(Q[:,0]*tat*2+Q[:,2]*tat)*np.sin(Q[:,1]*tat*2.2); k=brus(Q,.18,seed); v=brus(Q,.9,seed+2); dd=np.einsum('ij,ij->i',P-Q,N); c=farg*(1+.05*t+.07*k+.03*v)[:,None]; c=mix(c,farg*1.22+.03,.35*sm(.1,.8,dd)); c=mix(c,farg*.72,.4*sm(-.1,-.8,dd)); return c,.035*t+.05*v
    return f
T0_,G=skal_(P,F,lambda P:np.minimum(P[:,1]-26,45.2-np.abs(P[:,0])*.1-np.maximum(P[:,2],0)*.18-P[:,1]+9*(np.hypot(P[:,0],P[:,2]+.6)>6.4)),.4); p,f=fin(T0_,G,1); N=normaler(p,f); rb=.5+.5*np.cos(bage(p)*2*math.pi/.5); p,f=tjock(p+N*(.07*rb)[:,None],f,.35); c=VITT*(.86+.16*np.r_[rb,rb])[:,None]; m=(np.abs(p[:,0])<9); H_('bal',p,f[m[f].all(1)],c,.3,520)
# ---- bussarongen ----
RING=lambda P:np.where(P[:,2]>0,np.abs(P[:,0])-np.clip((P[:,1]-34.6)*.52,0,6.6)*1.,np.hypot(P[:,0],P[:,2]+.6)-6.2+np.where(P[:,1]<44.6,9,0))
hal=lambda P:np.hypot(np.abs(P[:,0])-18.2,(P[:,1]-37.2)*.72)-4.3
LIV,LF=voxel([(P,F),ror([(0,30,-.2,12.0),(0,20,0,12.0),(0,8,-.2,12.4),(0,-4,-.5,12.9),(0,-9,-.5,13.1)],16,28,.78,(0,0,1))],.8,8)                      # den hänger rakt ner från bröstet, inte in i midjan
V0,G=skal_(LIV,LF,lambda P:np.minimum.reduce([P[:,1]+5.4,48-P[:,1],hal(P),RING(P)]),.9); nal=sm(37,42,V0[:,1]); V1=duk(V0,G,(P,F),np.maximum(nal,.16),.05,34,.8,.3,.45,1.,2.2,8,False,.25)
p,f,q=fin(V1,G,2,V0); N=normaler(p,f); c,hh=vav(BLA)(q,p,N); z=normaler(q,f)[:,2]; u=bage(q); from mathutils.kdtree import KDTree
e=np.unique(kant(f)); kd=KDTree(len(e)); [kd.insert(q[i],k) for k,i in enumerate(e)]; kd.balance(); de=A([kd.find(x)[2] for x in q]); ri=RING(q)
def som(L,farg,djup=.13):                                                                  # en söm: fåran och stygnen bredvid
    global c,hh
    hh=hh-djup*sm(.13,.04,L); c=mix(c,farg*.62,.55*sm(.13,.04,L)); s=sm(.08,.035,np.abs(L-.36))*(np.sin((q[:,0]+q[:,1]+q[:,2])*6.5)>-.35); c=mix(c,farg*1.38+.04,.7*s)
kr=sm(1.75,1.6,ri)*(q[:,1]>33.4); c=mix(c,BLA*.66,kr); hh=hh+.2*kr; som(np.abs(ri-1.68)+9*(q[:,1]<33.6),BLA)            # halslinningen i mörkare tyg
som(np.abs(de-1.5)+9*(q[:,1]>6),BLA); som(np.abs(q[:,1]-42.6+np.abs(u)*.03)+9*(ri<1.9),BLA); som(np.abs(np.abs(u)-14.6)+9*(q[:,1]>32),BLA)
p,f=tjock(p+N*hh[:,None],f,.45); H_('bal',p,f,np.vstack([c,c*.55]),.3,2300); Yv=Yta(V1,G); tid('bussarong')
def lapp(x0,x1,y0,y1,lyft,farg,antal=150,oppen=True):
    """fickan: ett tyg ovanpå, lite buktigt, med fåll upptill"""
    nx,ny=34,38; R=[]
    for y in np.linspace(y1,y0,ny):
        r=[]
        for x in np.linspace(x0,x1,nx): a=Yv.ra((x+(1 if y<y0+1.2 else 0)*0,y,60),(0,0,-1)); ku=math.sin((x-x0)/(x1-x0)*math.pi)**.6; r.append(a+A([0,0,lyft+.55*ku*sm(y0,y1,y)]))
        R.append(r)
    P=A(R).reshape(-1,3); f=A([t for i in range(ny-1) for j in range(nx-1) for a in [i*nx+j] for t in([a,a+nx,a+1],[a+1,a+nx,a+nx+1])]); f=f if normaler(P,f).mean(0)[2]>0 else f[:,::-1]; P=mjuka(P,f,2); N=normaler(P,f); c,hh=vav(farg,5.2,8)(P,P,N); X,Y_=P[:,0],P[:,1]; L=np.minimum.reduce([X-x0,x1-X,Y_-y0]); st=sm(.1,.04,np.abs(L-.4))*(np.sin((X+Y_)*7)>-.3); c=mix(c,farg*1.4+.04,.7*st); fa=sm(.1,.04,np.abs(Y_-y1+1.5)); c=mix(c,farg*.6,.6*fa); hh=hh-.1*fa+.12*sm(1.5,1.35,y1-Y_); p,f=tjock(P+N*hh[:,None],f,.5); H_('pa',p,f,np.vstack([c,c*.55]),.3,antal)
lapp(3.6,10.2,26.2,34.2,.55,BLA*1.02)
for x,fa,l in((8.2,A([.10,.14,.42]),2.6),(9.2,A([.62,.10,.09]),2.0),(7.1,A([.85,.84,.78]),1.5)):                            # pennorna
    a=Yv.ra((x,33,60),(0,0,-1))+A([0,0,.62]); H_('pa',*ror([(x,30,a[2]+.1,.36),(x,34.6+l,a[2]+.3,.36),(x,34.8+l,a[2]+.3,.2)],10,12),fa,3.3,46); H_('pa',*ror([(x,34.2+l,a[2]+.75,.13),(x,32.9,a[2]+.95,.13)],6,8),KROM_,3.3,20)
# ---- bandet runt halsen, hela vägen runt, och brickan ----
L=[]
for t in np.linspace(0,1,61):                                                              # bakom nacken, över axlarna, ner i en spets
    v=t*2-1; s_=np.sign(v) if v else 1; b=1-abs(v)                                          # b: 0 nere vid brickan, 1 i nacken
    if b>.62: a=(1-b)/.38*1.9; x,y,z=s_*6.0*math.sin(a),45.6-1.0*(1-math.cos(a))*.6,-math.cos(a)*5.6-1.0
    else: k=b/.62; x,y,z=s_*(.5+5.2*k**1.15),22.5+(44.6-22.5)*k,0
    if b<=.62 or abs(x)>5.2:
        q_=Yv.ra((x,y,60),(0,0,-1)); z=(q_[2] if q_ is not None and q_[2]>-3 else z)+.5
    L.append((x,y,z))
L=A(L); L[1:-1]=(L[:-2]+L[1:-1]*2+L[2:])/4; L[1:-1]=(L[:-2]+L[1:-1]*2+L[2:])/4
p,g=ror([(*x,.5) for x in L],90,10,.36,(0,.2,1),runda=(0,0)); t=.5+.5*np.sin(p[:,1]*5+p[:,0]*5); H_('pa',p,g,mix(A([.16,.30,.52]),A([.24,.40,.64]),t),.3,420)
zb=Yv.ra((0,19,60),(0,0,-1))[2]+.9; H_('pa',*ell((0,22.2,zb),(.55,.9,.4),12,10),KROM_,3.3,40)
def platta(x0,x1,y0,y1,z,t,farg,mt=3.3,antal=60): p,f=voxel([ror([(x0+.5,(y0+y1)/2,z,(y1-y0)/2),(x1-.5,(y0+y1)/2,z,(y1-y0)/2)],8,24,1)],.3,0); return p,f
bx,by,bz=2.9,3.9,.22; nx,ny=40,54; gx,gy=np.meshgrid(np.linspace(-bx,bx,nx),np.linspace(-by,by,ny)); p=np.c_[gx.ravel(),gy.ravel()+17.4,np.full(nx*ny,zb+.1)]; f=A([t for i in range(ny-1) for j in range(nx-1) for a in [i*nx+j] for t in([a,a+1,a+nx],[a+1,a+nx+1,a+nx])]); X,Y_=p[:,0],p[:,1]-17.4; c=np.tile(A([.93,.93,.89]),(len(p),1)); c[(Y_>2.3)]=A([.12,.34,.58])
m=(np.hypot((X+1.2)/.75,(Y_-.95)/.9)<1)|((np.abs(X+1.2)<1.05)&(Y_<-.05)&(Y_>-.95)); foto=(np.abs(X+1.2)<1.2)&(Y_<2.05)&(Y_>-.95); c[foto]=A([.55,.66,.68]); c[m&foto]=HY*.95; c[foto&(np.hypot((X+1.2)/.8,(Y_-1.5)/.6)<1)]=h*1.2
for i,(y,l) in enumerate(((1.4,2.2),(.6,1.7),(-.2,2.0))): c[(np.abs(Y_-y)<.16)&(X>.35)&(X<.35+l)]=A([.15,.15,.17])
c[(np.abs(Y_+2.4)<.5)&(np.abs(X)<2.3)&(np.sin(X*17)>-.1)]=A([.1,.1,.11]); p,f=tjock(p,f,.35); H_('pa',p,f,np.vstack([c,c*.7]),3.3,90); tid('band')
# ---- byxlinningen syns under fållen, ärmar, armar ----
p,g=voxel([ell((0,-1.5,-.3),(12.3,8.6,9.4),30,20),ell((0,-6,-.4),(11.6,7.6,8.6),24,14)],.6,5); N=normaler(p,g); p=p+N*(sum(veck(p,[(q*2,-8,8),(q*7,-4.4,8),(q*11,-2,3)],.8,.5) for q in(-1,1)))[:,None]; p,g=fin(p,g,1); N=normaler(p,g); c,hh=vav(BYX,5.2,12)(p,p,N); H_('bal',p+N*hh[:,None],g,c,.3,620)
for q_,nam in((1,'armv'),(-1,'armh')):
    arm(nam,4.5,3.35,None,q_,.5,4+q_); x_=ATL[n][nam].pop(); k_=x_[0][:,1]<-5; ATL[n][nam].append((x_[0],x_[1][k_[x_[1]].all(1)],*x_[2:])); rortyg(nam,[(y,np.interp(y,[-14,-8,0,3.2],[6.3,6.1,5.7,3.6]),0) for y in np.linspace(3.2,-13.6,26)],lambda y:np.maximum(sm(-2.5,1.5,y),.06),vav(BLA,5.2,6+q_),.3,420,.05,26,.5,.3,1.2,40,1.,.45)
    p,f=ell((-q_*.7,-.6,0),(6.9,5.5,6.3),40,28); N=normaler(p,f); c,hh=vav(BLA,5.2,10)(p,p,N); H_(nam,p+N*hh[:,None],f,c,.3,150)                                 # axeln under tyget: armen syns aldrig ovanför ärmen
    p,f=vand(*varv([[(math.sin(a)*r,y,math.cos(a)*r) for a in np.arange(64)/64*6.2832] for y,r in((-11.6,6.5),(-11.7,7.0),(-14.1,7.1),(-14.3,6.7),(-14.0,5.9))])); p,f=fin(p,f,2); c,hh=vav(BLA*.66,5.2,9)(p,p,normaler(p,f)); H_(nam,p,f,c,.3,170)                    # ärmens mörka kant
    under('under'+nam[-1],3.5,q_,None,5+q_,None,.6)
tid('armar')
# ---- byxorna: raka och för långa ----
rortyg('lar',[(y,np.interp(y,[-31,-29.4,-27,-20,-10,-2,4],[4.7,5.35,5.6,5.9,6.5,7.0,6.6]),np.interp(y,[-31,-13,4],[.2,.1,-.4])) for y in np.linspace(4,-31,40)],lambda y:np.maximum(sm(-1,3,y),sm(-28.5,-30.5,y)),vav(BYX,5.2,13),.3,640,.055,30,.5,.3,1.2,44)
p,f=ell((0,-28,.3),(5.5,5.2,5.6),44,30); N=normaler(p,f); c,hh=vav(BYX,5.2,14)(p,p,N); p=p+N*(hh+.3*brus(p*A([.5,1.5,.5]),.35,3))[:,None]; H_('lar',p,f,c,.3,110)
rortyg('smal',[(y,np.interp(y,[-26,-20,-8,-1,3],[5.6,5.4,5.3,5.2,4.5]),np.interp(y,[-26,-9,3],[.4,-.5,.1])) for y in np.linspace(3,-25.8,36)],lambda y:np.maximum(sm(-1,2,y),.05),vav(BYX,5.2,15),.3,620,.08,32,.5,.3,1.2,44)
p,f=vand(*varv([[(math.sin(a)*(r+.1*math.sin(a*4)),y+.2*math.sin(a*3),math.cos(a)*r+.4) for a in np.arange(64)/64*6.2832] for y,r in((-23.6,5.5),(-23.7,5.8),(-26,5.95),(-26.2,5.5),(-25.9,5.1))])); p,f=fin(p,f,2); c,hh=vav(BYX*.95,5.2,16)(p,p,normaler(p,f)); H_('smal',p,f,c,.3,150)
# ---- träskorna: vitt skinn, nitar, träsula ----
H_('sko',*ror([(0,2.4,0,2.9),(0,-1.4,.2,3.0),(0,-3.4,1.5,3.1)],10,20),VITT*.92,.3,90)
p,f=voxel([ell((0,-3.4,6.4),(4.5,3.4,6.6),26,18),ell((0,-3.9,10.4),(4.2,2.5,3.8),22,14),ror([(0,-1.2,2.6,4.2),(0,-3.4,5,4.4)],8,20,.8,(0,1,0))],.34,4); p[:,1]=np.maximum(p[:,1],-5.1); m=(p[:,2]>1.6+.25*(p[:,1]+5)); f=f[m[f].all(1)]; p,f=fin(p,f,1); N=normaler(p,f); k=brus(p,.5,4); hh=sum(veck(p,[(-4.2,-2.6,5.2+o),(0,-.2,5.8+o),(4.2,-2.6,5.2+o)],.35,.25) for o in(0,1.4)); c=mix(A([.90,.89,.84])*(1+.05*k)[:,None],A([.55,.52,.46]),.45*sm(.2,.6,k)*sm(-2.5,-5,p[:,1])); p,f=tjock(p+N*hh[:,None],f,.45); H_('sko',p,f,np.vstack([c,c*.6]),3.3,420)
G_=[(math.sin(a)*(4.5+.35*math.cos(a)),math.cos(a)) for a in np.arange(60)/60*6.2832]; R=[[(x*k,y+(.9 if z_<-.2 else 0)*(y>-5.6)*.4,4.6+z_*(9.9 if z_>0 else 8.6)*k) for x,z_ in G_] for y,k in((-4.7,.2),(-4.7,.97),(-4.9,1.02),(-6.3,1.03),(-6.9,.98),(-6.9,.1))]; p,g=vand(*varv(R)); p,g=fin(p,g,2); t=.5+.5*np.sin(p[:,1]*7+brus(p,.3,3)*3); c=mix(A([.62,.44,.27]),A([.76,.58,.38]),t); c=mix(c,A([.16,.14,.13]),sm(-6.35,-6.5,p[:,1])); H_('sko',p,g,c,.3,240)
B=[]
for a in np.linspace(-1.75,1.75,13): B.append(ell((math.sin(a)*4.62,-4.75,5.4+math.cos(a)*8.6),(.26,.26,.26),8,6))
p,f=ihop(B); H_('sko',p,f,KROM_,3.3,160); tid('ben')
