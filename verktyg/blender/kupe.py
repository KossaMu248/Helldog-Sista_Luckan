# Insidan av Roffes DeSoto från 1952: tre rader säten, plåtbräda med krom, stor ratt, delad vindruta. Läses in av bygg.py (behöver ingen grundform ur spelet).
# Mått som i filmens kupéer (bil() i biogfx.js): x är bilens vänster (Roffe sitter på +x), y upp, z framåt. Golvet på -16, taket på 123. En människa är 135 hög.
# Samma former syns genom rutorna utifrån (desoto.js), i mindre skala. Mätare, radioskala, klocka och utsikt läggs på i spelet: lägena står i KUPM i kupe.js.
exec(compile(open(f'{HAR}/former.py',encoding='utf-8').read(),f'{HAR}/former.py','exec'))
rng=np.random.default_rng(52)
SKINN=A([.43,.115,.085]); OXB=A([.255,.070,.055]); PIP=A([.62,.53,.40]); PLAT=A([.235,.150,.105]); PLAT2=A([.36,.245,.165]); KROM=A([.72,.74,.73]); KROMM=A([.47,.48,.47]); BAK=A([.74,.66,.49]); SV=A([.055,.055,.062]); MATTA=A([.125,.105,.095]); TYG_=A([.50,.44,.345]); TYGM=A([.36,.31,.245]); FILT=A([.20,.26,.20]); MASS=A([.66,.50,.24]); TEJP=A([.50,.52,.53]); KART=A([.50,.36,.22])
n1=lambda P,f=1.,s=0.:np.sin(P[:,0]*.31*f+np.sin(P[:,2]*.27*f+s)*2.1)*np.sin(P[:,1]*.37*f+P[:,2]*.19*f+s)*.6+np.sin(P[:,0]*.9*f+P[:,1]*1.1*f+s)*np.sin(P[:,2]*.83*f-P[:,1]*.4*f)*.4
def skinn(f,slit=1.):
    """läder: blekt på valkarna, mörkt i fårorna, sprucket där folk har suttit"""
    return lambda P:mix(mix(f,f*1.38+.02,sm(.15,.8,n1(P,.8))*.55*slit),f*.52,sm(.2,.85,n1(P,1.7,3))*.5)
plat=lambda f,rost=.3:(lambda P:mix(mix(f,f*1.18,sm(0,.8,n1(P,.3))*.5),A([.30,.15,.075]),rost*sm(.45,.8,n1(P,1.3,5))))
kr=lambda P:mix(KROM,KROMM*.8,sm(.25,.9,n1(P,1.5,2))*.6)
tyg=lambda f:(lambda P:f*(1+.10*np.sin(P[:,0]*2.6)*np.sin(P[:,2]*2.6)+.12*n1(P,.5))[:,None])
def dyna(d,prof,x0,x1,farg,kant,band=9.,bredd=7.4,puff=1.25,mt=.9,sidor=True,n=None):
    """stoppad dyna: profilen (z,y) dras längs x. Mitten har stående valkar, kanterna är släta. Returnerar inget"""
    pr=kurva([(z,y,0,0) for z,y in prof],n or 40)[:,:2]; T=np.gradient(pr,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; N_=np.c_[T[:,1],-T[:,0]]; c=pr.mean(0); 
    if ((pr-c)*N_).sum()<0: N_=-N_
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))]; L/=L[-1]; fr=np.sin(np.clip(L,0,1)*math.pi)**.45
    nx=int((x1-x0)/1.25); X=np.linspace(x0,x1,nx); R=[]; M=[]
    for x in X:
        e=min(x-x0,x1-x); i=e>band; q=abs(math.sin((x-x0-band)/bredd*math.pi))**.55 if i else .55+.45*math.sin(min(1,e/band)*math.pi); k=puff*fr*(q if i else q*1.1)-(.9 if 0<=e-band<.9 else 0); r=max(0,1-e/3.2)**2*3.0; p=pr+N_*(np.asarray(k)-r)[:,None]; R.append([(x,y,z) for z,y in p]); M.append(np.full(len(pr),1. if i else 0.))
    P=A(R).reshape(-1,3); m=A(M).ravel(); a=len(pr); F=[]
    for i in range(nx-1):
        for j in range(a-1): q=i*a+j; F+=[[q,q+1,q+a+1],[q,q+a+1,q+a]]
    F=A(F); s=normaler(P,F); z=(s*(P-P.mean(0))).sum(1).mean(); F=F if z>0 else F[:,::-1]; f_=skinn(farg); g_=skinn(kant,.7); stycke(d,P,F,lambda P:mix(g_(P),f_(P),m),mt)
    if sidor:
        for e,w in((0,-1),(nx-1,1)):
            r=A(R[e]); q=np.vstack([r,[r.mean(0)]]); f=A([[j,(j+1)%a,a] for j in range(a)]); f=f if np.cross(q[f[2][1]]-q[f[2][0]],q[f[2][2]]-q[f[2][0]])[0]*w>0 else f[:,::-1]; stycke(d,q,f,g_,mt)
    for x,i in((x0+band,int(band/1.25)),(x1-band,nx-1-int(band/1.25)),(x0+1.2,1),(x1-1.2,nx-2)):                        # keder i ljus galon
        r=A(R[i]); stycke(d,*ror([(*(r[j]+A([0,N_[j,1],N_[j,0]])*.35),.42) for j in range(0,a,2)],0,5),PIP*.9,mt)
def soffa(d,zf,zb,x0,x1,hojd,farg=SKINN,kant=OXB,lut=.13,y0=2.,tj=13.):
    """en hel soffa: dyna och ryggstöd. zf framkanten på dynan, zb ryggens framsida vid sitsen"""
    dyna(d,[(zb-6,y0),(zb-6,y0+13),(zb+4,y0+18),((zf+zb)/2,y0+19.5),(zf-7,y0+19),(zf-.5,y0+15),(zf,y0+7),(zf-3,y0)],x0,x1,farg,kant)
    z=lambda y:zb-(y-y0-14)*lut; t=hojd; dyna(d,[(z(y0+12)+1,y0+12),(z(30)+2.2,30),(z(46)+1.6,46),(z(t-12)+.6,t-12),(z(t)-2.2,t-1.5),(z(t)-6,t+.8),(z(t)-tj*.8,t-2.5),(z(t-10)-tj,t-12),(z(30)-tj,30),(z(y0)-tj,y0)],x0,x1,farg,kant,puff=1.45)
B_=lambda d,*a,f=SV,mt=.5,r=2.:stycke(d,*lada(*a,r),f,mt)
# ---------- golvet, tunneln, mattorna ----------
B_('golv',(0,-19,-4),(73,3,146),f=MATTA,r=1); stycke('golv',*voxel([ror([(0,-17,128,13),(0,-16,96,10.5),(0,-17,40,8),(0,-18,-130,7)],30,14)],1.6,3),MATTA*1.15,.4)
for q in(-1,1):
    for z0,z1 in((62,118),(-50,18)):                                   # räfflade gummimattor
        B_('golv',(q*37,-15.6,(z0+z1)/2),(23,.7,(z1-z0)/2),f=SV*1.1,r=.5)
        for x in np.arange(-20,21,4.): B_('golv',(q*37+x,-14.7,(z0+z1)/2),(.9,.5,(z1-z0)/2-3),f=SV*1.7,r=.3)
for x,w in((48,5),(33,5),(17,3.6)): p,f=lada((0,0,0),(w,5.4 if w>4 else 9,1.1),.8); v=.6; p=np.c_[p[:,0],p[:,1]*math.cos(v)-p[:,2]*math.sin(v),p[:,1]*math.sin(v)+p[:,2]*math.cos(v)]+A([x,-5,117]); stycke('golv',p,f,SV*1.4,.6); stycke('golv',*ror([(x,-4,118,.9),(x,10,127,.9)],3,7),KROMM*.7,2)
# ---------- sofforna ----------
soffa('fram',90,48,-65,65,75); soffa('bak',-62,-103,-65,65,79,tj=10)
# lagad med silvertejp där Roffe alltid har suttit
Yb=None
for P,F,c,m in DEL['fram'][:1]: Yb=Yta(P,F)
for a,b in(((20,76),(33,84)),((23,84),(31,75))): C=[Yb.ra((a[0]+(b[0]-a[0])*t,60,a[1]+(b[1]-a[1])*t),(0,-1,0)) for t in np.linspace(0,1,8)]; stycke('fram',*ror([(*(p+A([0,.25,0])),2.1) for p in C if p is not None],0,6,.16,(0,1,0)),TEJP,1.6)
# framsoffans baksida: det man ser från baksätet. Plåtram, stoppad panel, repet att hålla i, askkopp och de två fällsätena
B_('fram',(0,8,27),(63,20,2.4),f=plat(PLAT),mt=1.2,r=1.5)
p,f=lada((0,0,0),(60,21,1.5),1.4); v=-.13; p=np.c_[p[:,0],p[:,1]*math.cos(v)-p[:,2]*math.sin(v),p[:,1]*math.sin(v)+p[:,2]*math.cos(v)]+A([0,47,28.0]); stycke('fram',p,f,skinn(OXB*1.1),.9)
for x in np.arange(-54,55,9.): stycke('fram',*ror([(x,30,28.6,2.4),(x,47,26.2,3.6),(x,63.5,24.2,2.4)],9,8,.62,(0,0,1)),skinn(SKINN*.86),.9)
for y,z in((27.5,29.2),(67,24)): stycke('fram',*ror([(-62,y,z,.9),(0,y,z-.3,.9),(62,y,z,.9)],20,7),kr,3.3)
stycke('fram',*ror([(-50,64,22.5,1.3),(-44,61.4,20,1.5),(0,55.5,17.6,1.6),(44,61.4,20,1.5),(50,64,22.5,1.3)],40,9),lambda P:mix(MASS*.8,MASS*.45,.5+.5*np.sin(P[:,0]*1.6+P[:,1]*2)),.9)            # filtrepet
for x in(-50,50): stycke('fram',*ell((x,64.6,22),(3,3,2.4),12,8),kr,3.3)
B_('fram',(0,43,22.5),(8,4.4,2.6),f=kr,mt=3.3,r=1.2); B_('fram',(0,47.8,21.6),(8.4,.9,3.4),f=KROMM,mt=3.3,r=.5); stycke('fram',*ell((0,43,19.6),(1.5,1.5,1),10,7),BAK,1.5); stycke('fram',*ror([(3,48.4,21,.55),(7,49.4,16.5,.5)],3,6),A([.82,.78,.68]),.3)
for q in(-1,1):                                                        # fällsätena, hopfällda mot ryggen
    dyna('fram',[(22,-9),(15.5,-7),(13.6,8),(14,20),(17,25),(23,25)],q*35-19,q*35+19,SKINN*.92,OXB,band=5,bredd=5.6,puff=.9); B_('fram',(q*35,8,22.5),(20,18,1.6),f=plat(PLAT*.8),mt=1.2,r=1)
    for x in(-16,16): stycke('fram',*ror([(q*35+x,-15,8,1.2),(q*35+x,-6,16,1.2),(q*35+x,9,20,1.2)],9,8),kr,3.3); stycke('fram',*ell((q*35+x,-6,15.6),(2,2,2),10,7),KROMM,3)
# baksätet: fällbart armstöd i mitten, filt, lådan med korv och tomflaskor
B_('bak',(0,31,-84),(9,5,17),f=skinn(OXB*1.2),mt=.9,r=3.4); stycke('bak',*ror([(-7.6,36,-98,.5),(-7.6,36.1,-70,.5),(7.6,36.1,-70,.5),(7.6,36,-98,.5)],12,5),PIP,.9)
p,f=voxel([ror([(-60,26,-76,6),(-46,27.5,-79,7.5),(-32,26,-75,6)],12,14,.6,(0,1,0)),ror([(-58,31,-83,5),(-45,33,-85,6.5),(-34,31,-82,5)],12,14,.6,(0,1,0)),ell((-62,18,-64),(4,11,7))],.9,4); p=p+normaler(p,f)*(.7*np.sin(p[:,0]*.7+np.sin(p[:,2]*.5)*2))[:,None]
stycke('bak',*glesa(p,f,1500),lambda P:mix(FILT,A([.50,.20,.12]),(np.abs(np.sin(P[:,0]*.22))>.94)*.9+0.),.3)
L0=lada((41,31,-80),(15,10,11),.8); stycke('bak',*L0,lambda P:KART*(1+.1*n1(P,1.2))[:,None],.3); B_('bak',(41,41.2,-80),(2.6,.25,11.2),f=A([.66,.55,.36]),r=.2); B_('bak',(41,31,-68.9),(2.6,10,.3),f=A([.66,.55,.36]),r=.2)
for x,z,v in((-16,-56,1.3),(-9,-47,.5),(17,-52,2.2)): a=A([math.sin(v),0,math.cos(v)]); c=A([x,-12.8,z]); stycke('bak',*ror([(*(c-a*7),2.5),(*(c+a*2),2.5),(*(c+a*5),1.2),(*(c+a*9),1.0)],12,10),A([.16,.24,.13]),3)
# hatthyllan
B_('bak',(0,77,-124),(66,2.2,17),f=tyg(TYGM),r=1.5); 
for q in(-1,1): stycke('bak',*cyl((q*40,79.6,-122),11,1,1,26),SV*1.5,.5); [stycke('bak',*ror([(q*40+math.cos(a)*r,80.5,-122+math.sin(a)*r,.5) for a in np.linspace(0,6.2832,25)],0,5,runda=(0,0)),kr,3) for r in(4,7.4,11)]
# ---------- sidorna ----------
def vagg(x0y,zs,ys,farg,puff=0,mt=.9,delar=7.):
    """stoppad dörrsida: en yta i z och y vid x0y(y), valkar på höjden"""
    Z=np.linspace(zs[0],zs[1],max(6,int((zs[1]-zs[0])/1.3))); H=np.linspace(ys[0],ys[1],16); pk=[]
    for z in Z:
        for y in H: e=min(z-zs[0],zs[1]-z,y-ys[0],ys[1]-y); pk.append((z,y,puff*min(1,max(0,e)/1.6)**.5*(.35+.65*abs(math.sin((z-zs[0])/delar*math.pi))**.5)))
    return Z,H,pk
def sida(q,zs,ys,farg,x=66.,puff=1.6,delar=7.,mt=.9):
    Z,H,pk=vagg(0,zs,ys,farg,puff,mt,delar); P=A([(q*(x-h),y,z) for z,y,h in pk]); a=len(H); F=[]
    for i in range(len(Z)-1):
        for j in range(a-1): k=i*a+j; F+=[[k,k+1,k+a+1],[k,k+a+1,k+a]]
    F=A(F); F=F if normaler(P,F)[len(P)//2][0]*-q>0 else F[:,::-1]; stycke('sidor',P,F,skinn(farg),mt)
DORR=[(28,112),(-54,20)]
for q in(-1,1):
    B_('sidor',(q*70,22,-6),(3.4,40,142),f=plat(PLAT),mt=1.2,r=1)
    for z0,z1 in DORR+[(-134,-62)]:
        sida(q,(z0+3,z1-3),(16,43),SKINN); sida(q,(z0+3,z1-3),(-12,12),MATTA*1.3,66.2,.3,200,.3)
        for y in(14,45): stycke('sidor',*ror([(q*65.6,y,z0+2,.8),(q*65.4,y,z1-2,.8)],8,7),kr,3.3)
        stycke('sidor',*lada((q*66.4,51.5,(z0+z1)/2),(1.6,5.4,(z1-z0)/2-2),1.3),plat(PLAT2,.5),1.4)                 # lackerad plåt under rutan
        for z in(z0,z1): B_('sidor',(q*66.9,22,z),(.5,40,.5),f=SV,r=.2)
    for (z0,z1) in DORR:                                               # armstöd, vev och handtag
        zm=(z0+z1)/2; B_('sidor',(q*61,31,zm-8),(5,3.2,14),f=skinn(OXB*1.25),mt=.9,r=3); stycke('sidor',*ror([(q*65,27,zm-18,1.6),(q*60,27.6,zm-8,2),(q*65,27,zm+4,1.6)],9,8),kr,3.3)
        zv=zm+20; stycke('sidor',*cyl((q*64.6,39,zv),3.6,2,0,18,.2),kr,3.3); stycke('sidor',*ror([(q*63,39,zv,1.2),(q*62,34,zv-5,1.),(q*61.6,29.6,zv-9,1.1)],7,8),kr,3.3); stycke('sidor',*ror([(q*61.6,29.6,zv-9,1.5),(q*57.6,29.6,zv-9,2.3),(q*55,29.6,zv-9,1.7)],6,10),BAK,1.6)
        zh=zm+32; stycke('sidor',*cyl((q*64.6,46,zh),3,2,0,16,.2),kr,3.3); stycke('sidor',*ror([(q*63,46,zh,1.2),(q*61.8,45.6,zh-5,1.5),(q*62,44.8,zh-10,1.0)],8,8,.6,(1,0,0)),kr,3.3)
# ---------- stolparna, takramen, himlen ----------
xT=lambda y:np.interp(y,[56,84,112],[68,65.5,58]); STOLP=[(24,6.,plat(PLAT2,.3)),(-58,6.,plat(PLAT2,.3)),(-128,9.,tyg(TYG_))]
for q in(-1,1):
    for z,b,f in STOLP: stycke('ram',*ror([(q*xT(y),y,z-(y-56)*(.0 if z>-100 else -.12),b) for y in(54,70,90,106,114)],10,12,.5,(q,0,0),(0,0)),f,1.2)
    stycke('ram',*ror([(q*69,54,141,4.2),(q*66.5,70,134,3.7),(q*62,92,121,3.5),(q*58,112,106,3.6)],14,12),plat(PLAT2,.3),1.3)                                      # vindrutestolpen
    stycke('ram',*ror([(q*58,113,110,4.6),(q*59.4,113.6,60,4.8),(q*59.6,113.8,-20,4.8),(q*58,112.6,-100,4.8),(q*54,108,-136,4.8)],30,12),tyg(TYGM),.3)               # takramen
    stycke('ram',*ror([(q*68.2,57,138,1.6),(q*68.4,57.6,40,1.6),(q*68.4,57.6,-60,1.6),(q*66,58,-132,1.6)],20,8),kr,3.3)                                                # kromen under rutorna
    for z0,z1 in((20,-54),(104,28)):                                   # runt varje sidoruta: smal krom
        stycke('ram',*ror([(q*67.6,59,z0-3,.7),(q*65,84,z0-4.,.7),(q*59.6,108.6,z0-7,.7),(q*59.6,109.4,(z0+z1)/2,.7),(q*59.6,108.6,z1+7,.7),(q*65,84,z1+4,.7),(q*67.6,59,z1+3,.7)],34,6),kr,3.3)
    stycke('ram',*ror([(q*67.6,58,88,1.1),(q*64.6,84,88.6,1.),(q*60.4,106,89,1.)],8,7),kr,3.3); stycke('ram',*ror([(q*64,70,90,.8),(q*61.6,70,91.6,1.1),(q*61.2,67.4,91.6,1.1)],4,7),kr,3.3)               # ventilationsrutan
    stycke('ram',*ror([(q*60,108,20,1.3),(q*58.4,98,19,1.6),(q*57.6,92,14,1.5),(q*58.4,98,8,1.6),(q*60,108,7,1.3)],22,8,.45,(q,0,0)),skinn(OXB*1.2),.9)                 # läderslingan att hålla i
    for z in(20,7): stycke('ram',*ell((q*59.4,108.6,z),(2,2.2,2.6),10,7),kr,3.3)
    # solskydden
    p,f=lada((0,0,0),(25,8,1.1),1.1); v=-1.02 if q>0 else -.62; p=np.c_[p[:,0],p[:,1]*math.cos(v)-p[:,2]*math.sin(v),p[:,1]*math.sin(v)+p[:,2]*math.cos(v)]+A([q*30,112 if q>0 else 109.6,100]); stycke('ram',p,f,tyg(TYGM*.9),.3); stycke('ram',*ror([(q*4,114,106,.8),(q*56,113,104,.8)],8,7),kr,3.3)
B_('ram',(33,110.6,97.8),(12,.5,.9),f=SV,r=.3)
def himmel():
    Z=np.linspace(-134,110,122); X=np.linspace(-1,1,25); P=[]
    for z in Z:
        b=abs(math.sin((z+134)/24.4*math.pi))**.6; top=np.interp(z,[-134,-100,-20,70,110],[111,118.5,123,121.5,114.5]); w=np.interp(z,[-134,-100,60,110],[54,58,59,57.5])
        for u in X: P.append((u*w,111.5+(top-111.5)*(1-abs(u)**2.3)-.0-1.0*b*(1-u**6)+1.0,z))
    P=A(P); a=25; F=A([t for i in range(121) for j in range(24) for k in [i*a+j] for t in([k,k+1,k+a+1],[k,k+a+1,k+a])]); F=F if normaler(P,F)[1500][1]<0 else F[:,::-1]
    rok=lambda P:np.exp(-(((P-A([30,120,52]))/A([30,40,42]))**2).sum(1))                                                                                       # tjugo års rök rakt ovanför Roffe
    t=tyg(TYG_); stycke('tak',P,F,lambda P:mix(t(P),A([.36,.25,.12]),.75*rok(P)),.3)
    for z in np.arange(-134+24.4,110,24.4): i=np.abs(Z-z).argmin(); stycke('tak',*ror([(*(P[i*a+j]+A([0,-.3,0])),.5) for j in range(1,24)],0,5),TYGM,.3)
himmel(); stycke('tak',*cyl((0,121.4,-8),9,2,1,28,.2),kr,3.3); stycke('tak',*ell((0,120.6,-8),(7,2.8,7),20,8),A([.80,.74,.58]),1.6)
# ---------- instrumentbrädan ----------
BR=[(146,62),(137,65.6),(126,66.4),(117,65),(111.4,61),(109.2,55),(109.6,48),(112,41),(116.5,36),(124,33.5)]
def brada():
    pr=kurva([(z,y,0,0) for z,y in BR],46)[:,:2]; X=np.linspace(-68,68,96); P=[]
    for x in X:
        for z,y in pr: bul=3.2*math.exp(-((x-32)/25)**4)*math.exp(-((y-54)/15)**2)+2.2*math.exp(-((x)/14)**4)*math.exp(-((y-50)/14)**2); P.append((x,y+(1.6*math.exp(-((x-32)/24)**4) if y>62 else 0),z-bul+abs(x/68)**4*2))
    P=A(P); a=46; F=A([t for i in range(95) for j in range(45) for k in [i*a+j] for t in([k,k+1,k+a+1],[k,k+a+1,k+a])]); F=F if normaler(P,F)[a*48+20][2]<0 else F[:,::-1]; f1,f2=plat(PLAT*.9,.35),plat(PLAT2,.35)
    stycke('brada',P,F,lambda P:mix(f1(P),f2(P),sm(62.6,61.8,P[:,1])*sm(44,44.8,P[:,1])),1.6); return Yta(P,F)
Yd=brada()
def pa(x,y,ut=.0): h=Yd.ra((x,y,60),(0,0,1)); return A([x,y,(h[2] if h is not None else 112)-ut])
for y,r in((62.2,.8),(44.4,.9),(41.6,.5)): stycke('brada',*ror([(*pa(x,y,.2),r) for x in np.linspace(-66,66,60)],0,7),kr,3.3)
def rund(x,y,r,b=1.5,djup=2.2,inne=SV):
    c=pa(x,y); z=c[2]; stycke('brada',*ror([(x+math.cos(a)*r,y+math.sin(a)*r,z-djup,b) for a in np.linspace(0,6.2832,41)],0,9,runda=(0,0)),kr,3.3); stycke('brada',*cyl((x,y,z-djup/2+.3),r,djup+.6,2,36),inne,.5)
rund(32,54.6,8.6,1.5,4.2); rund(50.5,53.6,5.4,1.1,3.4); rund(13.6,53.6,5.4,1.1,3.4); rund(-22,54,5.6,1.3,2.6)
# radion mitt i brädan, med galler i krom, och klockan till höger om den. Rattarna är av bakelit
zr=pa(0,50)[2]; B_('brada',(-2.6,53.6,zr-.4),(9.6,4.2,1.6),f=kr,mt=3.3,r=1.1); B_('brada',(-2.6,53.8,zr-1.6),(8,2.5,.8),f=SV,r=.4)
for x in np.arange(-10.4,6,2.6): stycke('brada',*ror([(*pa(x,47.6,1.6),.7),(*pa(x,40,1.6),.8),(*pa(x,35.4,1.2),.6)],8,6),kr,3.3)
stycke('brada',*ror([(*pa(x,48.6,1.2),.9) for x in np.linspace(-13,8,12)],0,7),kr,3.3)
def knopp(x,y,r,f=BAK): c=pa(x,y); stycke('brada',*ror([(x,y,c[2]+.5,r*.5),(x,y,c[2]-2,r*.55),(x,y,c[2]-2.6,r),(x,y,c[2]-5,r*.92),(x,y,c[2]-5.8,r*.6)],0,16),f,1.8); stycke('brada',*ell((x,y,c[2]-5.9),(r*.42,r*.42,.5),12,6),kr,3.3)
for x,y,r in((20.6,42.,1.7),(44,42.,1.7),(50,42.,1.7),(56,42.,1.7),(26.5,42.,1.5)): knopp(x,y,r)
for i in range(5): B_('brada',(-7.8+i*2.6,50.2,zr-2.4),(1.,.7,1.6),f=BAK,mt=1.8,r=.4)
# handskfacket
zg=pa(-45,53)[2]; 
pk=[(-58,46.6),(-58,60),(-32.5,60),(-32.5,46.6),(-58,46.6)]; stycke('brada',*ror([(*pa(x,y,.1),.35) for (a,b),(c,d) in zip(pk,pk[1:]) for x,y in[(a+(c-a)*t,b+(d-b)*t) for t in np.linspace(0,1,10)]],0,5),SV,.5); stycke('brada',*ell((*pa(-45,49.4,1.6)[:2],pa(-45,49.4,1.6)[2]),(3,1.5,1.8),12,8),kr,3.3); stycke('brada',*ror([(*pa(x,56,.5),.45) for x in np.linspace(-55,-36,14)],0,6),MASS,2.5)
# högtalargaller mot vindrutan
for x in np.arange(-16,17,4.): stycke('brada',*ror([(x,67.1,118,.5),(x,67.3,132,.5)],3,5),KROMM*.7,2)
# under brädan: handbromsen, kablar som hänger
stycke('brada',*ror([(60,34,118,1.),(60,31,106,1.1),(60,30.4,101,1.1)],6,8),kr,3.3); stycke('brada',*ror([(55,30.6,100.6,1.3),(65,30.6,100.6,1.3)],3,8),SV*1.6,1)
for x,d_ in((8,9),(3,13),(-14,7)): stycke('brada',*ror([(x,35,119,.45),(x-3,35-d_,115,.45),(x-9,34,120,.45)],14,5),(A([.45,.10,.07]) if d_==9 else A([.52,.43,.10]) if d_==13 else SV*1.5),.5)
# ---------- ratten: nollan i navet, lutningen ligger i spelet. Cremefärgad bakelit, sprucken, med kromat signalhorn ----------
r=19.; stycke('ratt',*ror([(math.cos(a)*r,math.sin(a)*r,(.28*math.cos(a*18)),1.28+.13*math.cos(a*36)) for a in np.linspace(0,6.2832,109)],0,10,runda=(0,0)),lambda P:mix(BAK,A([.30,.22,.13]),.75*sm(.55,.9,np.sin(np.arctan2(P[:,1],P[:,0])*23+1))*sm(.2,.6,n1(P,2)+.3)+.25*sm(0,.6,P[:,1]/19)),2)
for a in(math.pi*.02,math.pi*.98,-math.pi/2): c,s=math.cos(a),math.sin(a); stycke('ratt',*ror([(c*4,s*4,4.4,2.1),(c*11,s*11,2.4,1.6),(c*18.6,s*18.6,.2,1.3)],9,9,.6,(0,0,1)),BAK*.96,2)
stycke('ratt',*ror([(math.cos(a)*12.6,math.sin(a)*12.6,-1.6,.55) for a in np.linspace(math.pi*1.02,math.pi*1.98,30)],0,8),kr,3.3); stycke('ratt',*ror([(-12.6,-.6,-1.6,.55),(-5,-.4,-2,.7)],3,7),kr,3.3); stycke('ratt',*ror([(12.6,-.6,-1.6,.55),(5,-.4,-2,.7)],3,7),kr,3.3)
stycke('ratt',*ell((0,0,1.6),(6.,6.,4.4),24,12),BAK*.9,2); stycke('ratt',*ror([(math.cos(a)*4.6,math.sin(a)*4.6,-1.4,.6) for a in np.linspace(0,6.2832,29)],0,7,runda=(0,0)),kr,3.3); stycke('ratt',*ell((0,0,-1.9),(3.6,3.6,1.5),18,8),A([.42,.07,.05]),3)
stycke('ratt',*ror([(0,0,3,3.),(0,0,14,2.7),(0,0,34,2.9)],8,14),plat(PLAT,.3),1.5); stycke('ratt',*ror([(-3,2,9,.9),(-12,5,8,.9),(-19,8,6.6,.8)],9,8),kr,3.3); stycke('ratt',*ell((-20.4,8.5,6.4),(2.2,1.9,1.9),14,9),BAK,2)                                          # växelspaken på rattstången
# ---------- vindrutan: delad i mitten, V-formad ----------
VR=lambda u:A([u*61*(1-.0),0,0])
for q in(-1,1): stycke('glasram',*ror([(0,65.6,146,1.5),(q*34,65,144,1.5),(q*64,64,137,1.5),(q*63.6,70,133.4,1.5),(q*59,92,120.6,1.5),(q*55.4,108,110.6,1.5),(q*50,111.6,109.6,1.5),(q*26,112.6,113.6,1.5),(0,112.8,115,1.5)],44,8),SV*1.3,.6); stycke('glasram',*ror([(0,66.8,145,.6),(q*34,66.2,142.8,.6),(q*62.6,65.4,135.6,.6),(q*57.8,92,119.6,.6),(q*54,107.4,110,.6),(q*26,111.4,112.6,.6),(0,111.6,114,.6)],44,6),kr,3.3)
stycke('glasram',*ror([(0,65,146,1.5),(0,88,131,1.3),(0,113,114.6,1.5)],10,9),kr,3.3); stycke('glasram',*ror([(-55,113.6,110,3.2),(0,115.4,116,3.2),(55,113.6,110,3.2)],20,10),tyg(TYGM),.3)
# backspegeln hänger i mitten
stycke('spegel',*ror([(0,113,112,.9),(0,109,108.4,.9),(0,106,108,.9)],6,8),kr,3.3); B_('spegel',(0,103.4,107),(13.6,4.4,1.5),f=kr,mt=3.3,r=2.6); B_('spegel',(0,103.4,105.6),(12.4,3.4,.3),f=A([.20,.25,.29]),mt=4,r=.28)
# det som hänger i spegeln: en korv av plast. Nollan i snörets fäste
stycke('korv',*ror([(0,0,0,.18),(0,-9,0,.18)],3,5),A([.8,.76,.66]),.3); stycke('korv',*ror([(-5,-10.6,0,1.9),(-2.6,-11.9,0,2.5),(2.6,-11.9,0,2.5),(5,-10.6,0,1.9)],12,12),A([.72,.47,.22]),1); stycke('korv',*ror([(-6.8,-9.6,0,1.1),(-3,-10.5,0,1.35),(3,-10.5,0,1.35),(6.8,-9.6,0,1.1)],12,10),A([.56,.15,.08]),2.4); stycke('korv',*ror([(-5+i*1.25,-9.1+(i%2)*.5-.5*(1-abs(i-4)/4),1.0-(i%2)*1.6,.34) for i in range(9)],24,5),A([.84,.60,.10]),2)
# ---------- huven sedd inifrån: den långa nosen med gula remsan och figuren längst fram ----------
def huv():
    Z=np.linspace(140,262,46); X=np.linspace(-1,1,41); P=[]
    for z in Z:
        t=(z-140)/122; w=74-8*t*t; y=60.5-4*t-15*max(0,t-.78)**1.5*3
        for u in X: a=abs(u); P.append((u*w,y+2.2*math.exp(-(u/.05)**2)+1.6*(1-a**2)-7.5*sm(.50,.62,A(a))+6.5*math.exp(-((a-.84)/.13)**2)*(1-.1*t)-9*max(0,a-.9)*10*.5,z))
    P=A(P); a=41; F=A([q for i in range(45) for j in range(40) for k in [i*a+j] for q in([k,k+1,k+a+1],[k,k+a+1,k+a])]); F=F if normaler(P,F)[900][1]>0 else F[:,::-1]; L=A([.085,.088,.105]); stycke('huv',P,F,lambda P:mix(mix(L,A([.46,.17,.10]),.95*sm(.5,.6,n1(P,.55,4)+.25*np.abs(P[:,0])/70)),A([.72,.55,.13]),(np.abs(P[:,0])<15)*(P[:,2]>226)*(P[:,2]<243)*.95),2.6); return Yta(P,F)
Yh=huv(); stycke('huv',*ror([(*(Yh.ra((0,90,z),(0,-1,0))+A([0,.3,0])),.6) for z in np.linspace(142,222,20)],0,7),kr,3.3); stycke('huv',*ror([(0,58,246,1.5),(0,61.4,250,2.1),(0,63.6,256,1.7),(0,64,263,.7)],12,12),kr,3.3)
for q in(-1,1): stycke('huv',*ell((q*3.4,63,253),(3.4,.6,4.4),12,6,q*.5),kr,3.3); stycke('huv',*ror([(q*12,64,145,.6),(q*20,66,143,.5),(q*44,67,140.6,.5)],9,6),SV,.6); stycke('huv',*ell((q*13,63.4,146),(2,1.6,2),10,6),kr,3)          # torkarna
def uppstall(satt):
    for d in DEL: satt(d,d,(32,58,92) if d=='ratt' else (0,102,106) if d=='korv' else (0,0,0),vr=(0,0,0))
    for d in('tak','huv'): bpy.data.objects[d].hide_render=True
BILDER={'hel':((0,40,0),520,2.5,330,34),'bak':((0,50,60),190,3.14,62,52),'fram':((0,50,20),175,.0,66,54),'brada':((4,54,118),92,3.2,26,54)}
