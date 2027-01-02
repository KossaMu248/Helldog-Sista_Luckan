# Ägarens tre beaglar, skulpterade efter ägarens bilder. Det är porträtt av riktiga hundar: jämför alltid med bilderna innan något ändras.
# 0: bred bläs, sadeln tonar ut i brunt bakåt, låg svans vit till hälften. 1: tunn bläs ända upp, svart med grå strån från nacken till höften, kort svans. 2: rynkad panna, bläsen slutar mellan ögonen, fräknig nos, ren svart sadel, hög mörk svans.
# Läses in av bygg.py. Lederna är desamma som i BEAGLG() i hundar.js: bålen i stående mått (marken y 0, z framåt), huvudet kring nacken, öronen kring fästet, benen kring bog och knä.
# Delarna heter d<hund><del>: t bål, h huvud, e ögon, l ögonlock (syns bara när hunden blundar), o höger öra (vänster speglas i spelet), s svans, f0 f1 b0 b1 övre ben (0 vänster, 1 höger), g0 g1 c0 c1 nedre ben (inte stora bokstäver: Windows skiljer inte på dem i filnamn). m är morrhåren
import openvdb
_s=open(f'{HAR}/stuga.py',encoding='utf-8').read(); exec(compile(_s[:_s.index('# ---------- spisen')],f'{HAR}/stuga.py','exec'))
rng=np.random.default_rng(77)
_st,_ba=stycke,[b for b in os.environ.get('BARA','').split(',') if b]
def stycke(d,*a): return _st(d,*a) if not _ba or d in _ba else None
vill=lambda d:not _ba or d in _ba
# ---------- mjuka former: avståndsfält på ett rutnät, nätet tas ut med OpenVDB ----------
def smi(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def sma(a,b,k): return -smi(-a,-b,k)
def E_(Q,c,r,rx=0.,ry=0.,rz=0.):
    q=Q-A(c,np.float32)
    if rx or ry or rz: q=q@vr(rx,ry,rz).astype(np.float32)
    r=A(r,np.float32); a=np.linalg.norm(q/r,axis=-1); b=np.linalg.norm(q/(r*r),axis=-1); return a*(a-1)/np.maximum(b,1e-6)
def C_(Q,a,b,ra,rb):
    a,b=A(a,np.float32),A(b,np.float32); d=b-a; t=np.clip(((Q-a)@d)/(d@d),0,1); return np.linalg.norm(Q-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
def B_(Q,c,h,r): q=np.abs(Q-A(c,np.float32))-A(h,np.float32)+r; return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def form(f,lo,hi,cell,namn=None):
    lo,hi=A(lo,float),A(hi,float); ax=[np.arange(lo[i],hi[i]+cell,cell,dtype=np.float32) for i in range(3)]; Q=np.stack(np.meshgrid(*ax,indexing='ij'),-1); D=f(Q); g=openvdb.FloatGrid(9.); g.copyFromArray(np.clip(D/cell,-3,3).astype(np.float32)); p,t,q=g.convertToPolygons(0.,0.); P=p*cell+lo; q=A(q,int); F=np.vstack([q[:,[0,1,2]],q[:,[0,2,3]]])
    N=normaler(P,F); e=cell*.5
    if (f((P+N*e).astype(np.float32))-f((P-N*e).astype(np.float32))).mean()<0: F=F[:,::-1]
    return P,F
def linje(P,K):
    """avståndet till en bruten linje"""
    K=A(K,float); ut=np.full(len(P),99.)
    for a,b in zip(K[:-1],K[1:]): d=b-a; t=np.clip(((P-a)@d)/(d@d+1e-9),0,1); ut=np.minimum(ut,np.linalg.norm(P-a-t[:,None]*d,axis=1))
    return ut
def vbr(P,s=0):
    i=np.floor(P).astype(np.int64); f=P-i; f=f*f*(3-2*f); ut=0.
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): h=((i[:,0]+a)*73856093^(i[:,1]+b)*19349663^(i[:,2]+c)*83492791^(s*2654435+977))&0x7fffffff; h=(h*1103515245+12345)&0x7fffffff; h=((h>>9)*69069+1)&0xfffff; ut=ut+h/0xfffff*(f[:,0] if a else 1-f[:,0])*(f[:,1] if b else 1-f[:,1])*(f[:,2] if c else 1-f[:,2])
    return ut*2-1
G=lambda d,b: np.exp(-(d/b)**2)
# ---------- hundarna: färger och mått (samma som BGL i beagle.js) ----------
hx=lambda s:A([int(s[j:j+2],16)/255 for j in(1,3,5)])
HD=[dict(tan='#b5784a',ora='#aa6e45',vit='#ece5da',sva='#28211f',sil='#7a5033',b=1.12,el=.98,eb=.93,nl=-.45,nb=1.10,sv=(14.5,.48,1.22)),
    dict(tan='#bb8759',ora='#a5754f',vit='#efede8',sva='#1e1d1f',sil='#8f826f',b=1.08,el=1.06,eb=1.07,nl=.1,nb=.98,sv=(7.6,.62,.85)),
    dict(tan='#b98350',ora='#a0724e',vit='#eeebe5',sva='#18181a',sil='#6b5540',b=1.02,el=1.10,eb=1.04,nl=-.25,nb=1.08,sv=(15.5,.3,1.08))]
LAPP_=A([.15,.105,.10]); NOS=A([.085,.075,.075]); ROSA=A([.72,.53,.49])
def hund(i):
    H=HD[i]; T_,O_,V_,S_,G_=(hx(H[k]) for k in('tan','ora','vit','sva','sil')); B=H['b']; d=f'd{i}'
    # hårstrån: bruset dras ut längs pälsen, så att kanten mellan två färger blir luddig och inte rund
    FL=dict(b=A([[1,0,0],[0,.90,-.44],[0,.44,.90]]),h=np.eye(3),l=A([[1,0,0],[0,0,1],[0,-1,0]]))              # pälsens riktning: bakåt och nedåt på kroppen, bakåt på huvudet, nedåt på benen
    fl=['b']
    def stra(P,s=0): q=P@FL[fl[0]].T; return np.clip(.75*vbr(q*A([1.75,1.75,.42])+s*7.3,s+i)+.55*vbr(q*A([2.6,2.6,.7])+s*3.1,s+40+i),-1,1)
    kant=lambda P,s=1.:(vbr(P*.16+11.,i*3)*1.5+vbr(P*.45+5.,i*3+1)*.7+stra(P,9)*1.15)*s
    mj=lambda q,w=1.1:sm(-w*.62,w*.62,q)
    def hud(P,c,am=.055):                                                                 # liv i pälsen: ljusa och mörka testar längs hårens riktning
        return np.clip(c*(1+am*1.5*stra(P)+am*.9*vbr(P*.3,31+i)+.018*rng.normal(0,1,len(P)))[:,None],0,1)
    def kropp(P,N):                                                                       # bålens teckning, i stående mått
        x,y,z=P.T; k=np.abs(x); e=kant(P); n=len(P); gr_=stra(P,5); vit=np.zeros(n); mork=np.zeros(n); S=np.tile(S_,(n,1))
        front=mj(N[:,2]-(.1 if i==1 else .28)-e*.06,.10)*mj(z-8+e*.3,.5)*mj((5.5 if i==1 else 4.9)+e*.4-k,.35)*(y<34.5)
        # det vita i bringan går ihop med benen nertill, som en väst
        front=np.maximum(front,mj(z-6.5+e*.4,.6)*mj(17.2+e*.5-y,.5)*mj(5.6-k+e*.3,.5))
        if i==0:
            vit=np.maximum(front,mj(17+e*.55-(z>4)*1.2-y,.5)*mj(8-z,.5)); a=np.minimum(mj(y-17.6-e*.6-np.maximum(0,-4-z)*.95,1.5),mj(4.1+e*.6-z,1.1)); bak=sm(-1.5,-10.5,z); ry=mj(y-25.2-e*.4,1.8)*sm(-17,-13,z)*sm(10.5,6,z)
            mork=np.maximum(a*(1-bak*.72)*(1-.32*sm(.15,.75,gr_)*(.45+bak)),ry*np.where(z>4,.55,.74-bak*.12)*(1-.35*sm(.1,.7,gr_)))
            vit=np.maximum(vit,.75*G(np.hypot((z+14.2)/1.3,(y-26.4)/1.1),1.)*sm(-.2,.5,gr_+.3)*(x>0)); vit=np.maximum(vit,mj(-15.4-z,.5)*mj(23-y,.8)*mj(2.3+e*.2-k,.3))
        elif i==1:
            vit=np.maximum(front*(1-mj(y-24,.6)*mj(k-3.7-e*.25,.3)),mj(15.8+e*.5-y,.45)*mj(6-z,.5)); hals=mj(z-8.2-e*.5,1)*mj(y-22.2-e*.6,1)*mj(k-2.,.8); man=mj(y-26-e*.5,1.2)*sm(-16,-12.5,z); kro=mj(2.4+e*.6-z,1.1)*mj(z+11.4-(y<20)*3-e*.8,1.2); mork=np.maximum.reduce([hals,man,kro])
            g=np.clip(sm(2,-6,z)*sm(16,25,y)*.95+hals*.35+.12,0,1)*(.45+.55*sm(-.3,.7,gr_)); S=mix(S,G_,.46*g)
        else:
            vit=np.maximum(front,mj(15.9+e*.4-y,.5)*mj(5-z,.5)); sa=mj(y-17.2-e*.35-np.where(z<-3,(-3-z)*.95,0),.9)*mj(4.4+e*.35-np.where(y<22,(22-y)*.3,0)-z,.8)*mj(z+11.2-e*.4,1.3); na=mj(y-26.6,1.1)*sm(3,5,z)*np.where(z<12,.78,.62)*(1-.5*sm(-.1,.5,gr_)); bo=.5*sm(3.6,.6,np.hypot((z-7.8)*.9,(y-23.4)*.75)+e*.35)*(1-.65*sm(-.25,.4,gr_)); hk=np.where(k>2.6,.6*mj(z-9,1.6)*mj(y-24.5,1.6),0)*(1-.5*sm(-.1,.5,gr_)); mork=np.maximum.reduce([sa,na,bo,hk])
        c=mix(hud(P,T_),hud(P,S,.10),np.clip(mork,0,1)); c=mix(c,A([.94,.72,.48])*T_/T_.max(),.22*sm(.1,.8,gr_)*(1-mork)*sm(24,18,y)); v=hud(P,V_,.028); v=mix(v,V_*A([.90,.84,.78]),.45*sm(18,13,y)*(z<4))
        if i==0: v=mix(v,A([.30,.25,.25]),.85*np.maximum.reduce([G(np.hypot(x-sx,z-sz),r) for sx,sz,r in((2.1,-5.2,.75),(2.5,-7.4,1.1),(1.5,-8.6,.8),(-1.8,-7.9,.9))])*(y<17)); v=mix(v,ROSA*1.12,.45*sm(-5,-9,z)*sm(17,15.5,y))
        return mix(c,v,np.clip(vit,0,1))
    def ben_f(P,N,k,fram,skinn):                                                          # P i stående mått
        x,w,z=P.T; e=kant(P); ut=x*k-(4.*B if fram else 4.1*B); n=len(P); Zl=z-(8 if fram else -11.3)
        if fram:
            g=14.2+e*.6 if i==0 else 13.4+e*.6 if i==1 else (12.2 if k>0 else 9.6)+e*.5; t=mj(w-g,.35)
            if i==1: t=t*mj(ut+1.4-e*.3,.3)
            if i==2: t=t*np.where(w<13,mj(ut+1.6,.4),1)
        elif i==0: t=mj(w-14.8-e*.6,.35)*(1-mj(-3.3-Zl+e*.2,.3)*mj(21-w,.8))
        elif i==1: t=mj(w-13.4-e*.6,.35)*(1-mj(Zl-.4-e*.4,.25)*mj(3.0+e*.2-Zl,.25)*mj(20-w,.6))
        else: t=mj(w-7-e*.5,.35)*np.maximum(mj(np.interp(w,[7,10,13,16],[-1.5,-.2,1.7,3.4])+e*.5-Zl,.35),mj(w-15.5-e*.4,.4)*mj(ut,.4))*mj(ut+1.2,.4)
        v=hud(P,V_,.03); v=mix(v,V_*A([.84,.78,.72]),.35*sm(3.2,0,w)); c=mix(v,hud(P,T_),t)
        if i==2 and not fram: c=mix(c,S_,.0)
        if i==1 and fram and k<0: c=mix(c,A([.33,.28,.26]),.75*sm(.12,.55,brus(P*A([1,.7,1]),.55,4))*sm(3.3,2.2,w)*(N[:,2]>-.2))
        return mix(c,skinn[0],skinn[1])
    # ---------- bålen ----------
    if vill(d+'t'):
        def f(Q):
            q=np.stack([np.abs(Q[...,0]),Q[...,1],Q[...,2]],-1)
            D=E_(q,(0,21.7,4.4),(5.7*B,7.3,8.6)); D=smi(D,C_(q,(0,22.6,0),(0,23.3,-9.5),5.35*B,4.95*B),3.); D=smi(D,E_(q,(0,23,-11.2),(5.2*B,5.5,5.5)),3.)
            D=smi(D,C_(q,(0,24.6,8),(0,33.6,12.4),5.5,4.55),3.4); D=smi(D,E_(q,(0,20.2,10.3),(3.7*B,5.6,4.4)),2.4)
            D=smi(D,E_(q,(4*B,20.4,7.7),(2.7,6.7,4.6),rx=.16),2.); D=smi(D,E_(q,(3.4*B,26,4.4),(1.9,4.2,3.4),rx=-.35),1.9)     # bogen och skulderbladet
            D=smi(D,E_(q,(3.65*B,20.2,-11.2),(3.2,6.6,5.3)),2.2); D=smi(D,E_(q,(1.5,27.6,-3),(1.7,1.5,10)),1.6)                    # låret och ryggmusklerna
            D=smi(D,C_(q,(0,28.3,4),(0,28.2,-12),1.1,1.0),1.5); D=D+.34*G(q[...,0],.75)*sm(8,10,q[...,2])*sm(15,18,q[...,1])*sm(27,23,q[...,1])                # ryggraden, fåran mitt i bringan
            D=sma(D,-E_(q,(0,12.4,-6.4),(5.5,3.4,6.2)),2.6); D=smi(D,C_(q,(2.1,26,12.1),(1.1,17.8,13.6),1.,.7),1.7)                 # uppdragen buk, halsens två muskler
            r=q[...,2]; D=D+.10*np.sin(r*2.1)*sm(3,0,r)*sm(-8,-5,r)*sm(3.2,4.4,q[...,0])*sm(25,22,q[...,1])                       # en aning revben
            return D
        P,F=form(f,(-9,11,-19.5),(9,40.5,18.5),.34); N=normaler(P,F)
        P=P+N*(.085*stra(P,2)+.13*brus(P,.24,8))[:,None]; stycke(d+'t',P,F,kropp(P,N),.3)
    # ---------- huvudet ----------
    GL={0:1.,1:.35,2:0.}[i]                                                                    # hur glad den ser ut. Hund 0 ler på bilden: mungiporna upp, öppna ögon, lyfta bryn
    EP=A([3.0,2.25,5.75]); en=enh(A([.40,.02,.92])); eu=enh(np.cross([0,1,0],en)); ev=np.cross(en,eu); lut={0:-.20,1:-.30,2:-.30}[i]; eu,ev=eu*math.cos(lut)+ev*math.sin(lut),ev*math.cos(lut)-eu*math.sin(lut); RO=1.16
    OP={0:(1.14,.90,.50),1:(1.13,.80,.52),2:(1.12,.80,.58)}[i]                                # ögonspringan: halva bredden, upp, ner
    # nospartiet är kort och trubbigt: det som ligger mellan ögonen och läpparna trycks ihop (KORT), nosen och läpparna behåller sin storlek. Och det hänger neråt
    KORT,DROP=2.3,1.25
    def uw(P): P=np.array(P,copy=True); P[...,2]+=KORT*np.clip((P[...,2]-6.4)/2.3,0,1); P[...,1]+=DROP*np.clip((P[...,2]-6.6)/5.9,0,1.15); return P
    def ner(p): z=p[2]; p=A(p,float); p[1]-=DROP*min(max((z-6.6)/5.9,0),1.15); p[2]=z if z<6.4 else 6.4+(z-6.4)*2.3/(2.3+KORT) if z<8.7+KORT else z-KORT; return p
    def huv(Q): return huv0(uw(Q))
    def huv0(Q):
        """pannan, nosen, läpparna och ögonhålorna. Räknas på en sida och speglas"""
        q=np.stack([np.abs(Q[...,0]),Q[...,1],Q[...,2]],-1); t=sm(6,10.5,q[...,2]); q=np.stack([q[...,0]/(1+(H['nb']-1)*t),q[...,1],q[...,2]-H['nl']*t],-1)
        D=E_(q,(0,2.9,.3),(5.35,4.95,5.9)); D=smi(D,E_(q,(0,-.5,1.6),(4.7,4.5,5)),2.4); D=smi(D,E_(q,(0,-1.4,-1.6),(4.3,4.5,3.8)),2.4); D=smi(D,E_(q,(1.9,5.3,3.2),(2.3,2.,2.8)),1.6)
        D=smi(D,B_(q,(0,-1.1,8.2),(2.55,2.35,4.3),1.9),1.9); D=smi(D,C_(q,(0,1.35,5.6),(0,.45,11.3),1.75,1.5),1.2)                                           # nosryggen
        D=smi(D,E_(q,(1.5,-2.5,10.1),(1.6,2.25,2.6)),.8); D=smi(D,E_(q,(2.1,-3.1,8.3),(1.35,1.9,2.8),rx=.12),.9)                                          # läpparna hänger
        D=smi(D,E_(q,(0,-4.3,8.3),(1.7,.95,3.05)),.22); D=smi(D,E_(q,(3.25,-1.,3.6),(1.95,3.,2.9)),1.9); D=smi(D,E_(q,(3.1,4.75+.35*GL,4.3),(1.9,1.0,1.45),rz=-.12),1.7)  # haka, kind, ögonbryn
        D=D+.36*G(q[...,0],.55)*sm(3.2,5,q[...,2])*sm(7.6,5,q[...,1])*sm(1.8,3,q[...,1]); D=smi(D,E_(q,(0,-2.9,10.9),(1.1,1.35,1.35)),.5); D=D+.22*G(q[...,0],.2)*sm(10.6,11.4,q[...,2])*sm(-.4,-1,q[...,1])*sm(-4.,-3.4,q[...,1])                 # fåran i pannan och under nosen
        D=smi(D,E_(q,(3.35,-1.15,4.9),(1.15,1.05*GL+.05,1.3)),.9) if GL>.5 else D                                                                          # kinden trycks upp av leendet
        D=sma(D,-E_(q,EP+en*1.55,(1.2,.8,1.05)),1.1)                                                                                                      # ögonhålan
        v=q-EP.astype(np.float32); a=v@eu.astype(np.float32); b=v@ev.astype(np.float32); c_=v@en.astype(np.float32); L=np.linalg.norm(v,axis=-1)
        D=smi(D,L-(RO+.27),.55); u=np.clip(a/OP[0],-1,1); h=np.where(b>0,OP[1],OP[2])*(1-u*u)**.8; hal=np.maximum(np.abs(b)-h,np.abs(a)-OP[0]); D=sma(D,-np.maximum(hal,-c_+.1),.10); D=sma(D,-(L-RO+.03),.06)   # locken runt ögat
        D=smi(D,C_(q,EP+en*.72+ev*.80-eu*.75,EP+en*.72+ev*.82+eu*.75,.22,.18),.4)                                                                          # vecket ovanför
        n_=smi(E_(q,(.5,.5,12.4),(1.12,1.0,.95)),B_(q,(0,.08,12.3),(1.02,.95,.9),.55),.5); n_=sma(n_,-E_(q,(.80,.38,13.2),(.40,.30,.72),rz=.5),.12); n_=sma(n_,-C_(q,(1.1,.18,13.),(1.6,-.05,12.4),.17,.12),.1); n_=n_+.16*G(q[...,0],.13)*sm(12.6,13,q[...,2])   # nosen: näsborrar med skåra utåt
        return smi(D,n_,.16)
    LAPPS=lambda q:np.minimum.reduce([E_(q,(1.5,-2.5,10.1),(1.6,2.25,2.6)),E_(q,(2.1,-3.1,8.3),(1.35,1.9,2.8),rx=.12),B_(q,(0,-1.1,8.2),(2.55,2.35,4.3),1.9)]); HAKA=lambda q:E_(q,(0,-4.3,8.3),(1.7,.95,3.05))
    def mun(P):
        q=np.c_[np.abs(P[:,0]),P[:,1],P[:,2]-H['nl']*sm(6,10.5,P[:,2])]; w=1+(H['nb']-1)*sm(6,10.5,P[:,2]); q[:,0]/=w; m=G(LAPPS(q)-HAKA(q),.22)*sm(-2.2,-2.9,P[:,1])*(HAKA(q)<.9); g=G(linje(P[:,[1,2]]@A([[1,0,0],[0,1,0]]),[(-3.9,8.6,0),(-3.55+.25*GL,7.2,0),(-3.1+.85*GL,5.9,0)]+([(-2.25+.75*GL,5.9-.9*GL,0)] if GL>.5 else [])),.2+.1*GL)*(np.abs(P[:,0])>1.4); return np.maximum(m,g)
    my=-3.45 if i==2 else -3.3
    def blas(y):
        s=lambda X,Y: np.interp(y,X,Y)
        return s([.5,1.6,2.6,4,7.6],[2.9,2.3,1.5,.85,.34]) if i==0 else s([.5,1.6,2.6,4,7.6],[2.8,1.9,1.1,.56,.36]) if i==1 else s([.5,1.5,2.5,4.6,5.2],[2.7,1.5,.5,.16,0])
    def huvf(P,N):
        P=uw(P); x,y,z=P.T; k=np.abs(x); e=kant(P*1.5,.34); T=hud(P,T_,.05); n=len(P); S=stra(P*1.5,3)
        vit=mj(z-(7.3 if i==2 else 6.9)-e-.95*np.maximum(0,k-2.55)-.18*np.maximum(0,y+1),.4); vit=np.maximum(vit,mj(z-.2,.5)*mj(blas(y)+e*.35-k,.16)*np.where(blas(y)>.02,1,0)*(y>.4)); vit=np.maximum(vit,mj(.6-y,.3)*mj(z-5.8-e*.4-k*.25,.35))
        if i<2: vit=np.maximum(vit,mj(y-6.2,.5)*mj(.44+e*.25-k,.16)*mj(z+1.5,.4))
        vit=np.maximum(vit,mj(-3.1+e-y,.4)*mj(7.5-z,.4)*mj(z-.6-e,.5)*(mj(2.6+e-k,.3) if i==2 else 1))
        c=mix(T,T_*A([1.18,1.22,1.25]),.55*np.maximum(G(np.hypot(k-3.3,y-4.9),1.15)*(z>2.5),.5*G(np.hypot(k-4.4,y-.6),1.6)*(z>3)))                                                  # ljusare över ögonen och på kinden
        c=mix(c,T_*.68,.42*np.maximum(G(np.hypot(k-2.5,y-.9,z-7.4) if 0 else np.sqrt((k-2.6)**2+(y-.7)**2+(z-6.9)**2),1.1),G(linje(np.c_[k,y,z],[(4.9,2.6,3.6),(5.1,-.6,3.3),(4,-3.3,4.4)]),.6)))
        if i==1: c=mix(c,hud(P,S_,.1),mj(-1.2-z+e,.4)*mj(1.2+e-y,.4))
        v=hud(P,V_,.025); v=mix(v,V_*A([.83,.76,.73]),.5*G(linje(np.c_[k,y,z],[(0,-.9,12.8),(.5,-2.6,12.9),(1.6,-3.5,12.1),(2.6,-3.7,10)]),.8)); c=mix(c,v,np.clip(vit,0,1))
        Q=np.c_[k,y,z-H['nl']*sm(6,10.5,z)]; Q[:,0]/=1+(H['nb']-1)*sm(6,10.5,z)
        pr=np.zeros(n)
        for a in range(3):
            for b_ in range(4): pr=np.maximum(pr,G(np.linalg.norm((Q-A([2.1+.16*b_*(1-.2*a),-1.05-a*.62+b_*.05,11.4-b_*.95]))*A([.5,1,1]),axis=1),.17))
        c=mix(c,A([.40,.33,.30]),.62*pr)
        if i==2: fr=sm(.62,.80,brus(P,2.7,5)+.15*brus(P,.5,9))*mj(z-7.2,.4)*mj(y+2.3,.5)*(z<12.2); c=mix(c,T_*.92,.62*fr*(k<2.9))
        # pannans rynkor: två djupa streck mellan brynen och bågar ovanför
        if i==2:
            r=np.zeros(n)
            for K,a,b_ in(([(.55,2.9,6.6),(.85,4.4,5.9),(.6,6.2,4.8),(.5,7.3,3)],.8,.26),([(1.5,4.3,6.1),(2.,5.5,5.5),(1.6,6.9,4.2)],.6,.24),([(1.5,3.7,6.5),(2.9,4.9,6.1),(4.5,4.3,4.8)],.5,.22),([(2.6,5.9,5.3),(3.9,5.9,4.2)],.4,.22)): r=np.maximum(r,a*G(linje(Q,K),b_))
            c=mix(c,T_*.55,.75*r)
        elif 1: c=mix(c,T_*.62,(.42 if i==0 else .26)*np.maximum(G(linje(Q,[(1.6,3.6,6.6),(2.8,4.6,6.2),(4.4,4.1,5)]),.22),.6*G(linje(Q,[(1.3,4.1,6.3),(1.5,5.3,5.6)]),.22))*(1-vit))
        # svart runt ögonen, läppar, nos
        w=Q-EP; a=w@eu; b=w@ev; f_=w@en; u=np.clip(a/OP[0],-1,1); hh=np.where(b>0,OP[1],OP[2])*(1-u*u)**.8; kd=np.hypot(np.maximum(np.abs(a)-OP[0],0),np.maximum(np.abs(b)-hh,0)); kl=sm(.33 if i!=1 else .42,.10,kd-.16*(a<-.9)-.10*(b<0))*(f_>.2); c=mix(c,A([.085,.06,.055]),kl)
        c=mix(c,A([.085,.06,.055]),.45*G(linje(Q,[EP+en*.9-eu*1.3,EP+en*.95-eu*1.45-ev*.1]),.13))
        c=mix(c,LAPP_,np.clip(mun(P)*1.5-.15,0,1)); c=mix(c,A([.42,.33,.31]),(.6 if i==0 else .3)*sm(1.1,.3,np.abs(k-.1))*sm(-.7,-1.1,y)*sm(-3.4,-2.6,y)*(z>12))
        nd=smi(E_(Q,(.5,.5,12.4),(1.12,1.0,.95)),B_(Q,(0,.08,12.3),(1.02,.95,.9),.55),.5); nc=NOS*(1.9 if i==0 else 1.)*A([1.,.94,.95] if i==0 else [1,1,1]); nc=nc*(1+.35*sm(.2,.9,N[:,1])+.10*brus(P,1.9))[:,None]; nc=mix(nc,A([.02,.015,.015]),.95*sm(.1,-.06,np.minimum(E_(Q,(.80,.38,13.2),(.44,.34,.78),rz=.5),C_(Q,(1.1,.18,13.),(1.6,-.05,12.4),.2,.15)))); return mix(c,nc,sm(.20,.05,nd))
    fl[0]='h'
    if vill(d+'h'):
        P,F=form(huv,(-7.5,-7,-7.5),(7.5,9.5,15.2),.22); N=normaler(P,F); U=uw(P); x,y,z=U.T; Q=np.c_[np.abs(x),y,z-H['nl']*sm(6,10.5,z)]; g=-.16*mun(U)
        if i==2:
            for K,a,b_ in(([(.55,2.9,6.6),(.85,4.4,5.9),(.6,6.2,4.8),(.5,7.3,3)],.26,.3),([(1.5,4.3,6.1),(2.,5.5,5.5),(1.6,6.9,4.2)],.20,.28),([(1.5,3.7,6.5),(2.9,4.9,6.1),(4.5,4.3,4.8)],.2,.25),([(2.6,5.9,5.3),(3.9,5.9,4.2)],.14,.26)): g-=a*G(linje(Q,K),b_)
        P2=P+N*(g+.035*stra(P*1.4)*(z<11.3)+.06*brus(P,.4,3)*(z<8))[:,None]; stycke(d+'h',P2,F,huvf(P,N),.3)
    for s in(-1,1):                                                                           # ögonen: mörkbruna, med glans
        if vill(d+'e'):
            M=np.c_[eu*A([s,1,1]),ev*A([s,1,1]),en*A([s,1,1])]; c=EP*A([s,1,1])*A([1+(H['nb']-1)*.0,1,1]); p,f=ell((0,0,0),(RO,RO,RO),30,20); p=p@vr(math.pi/2,0,0).T; r=np.hypot(p[:,0]-.0,p[:,1]-.03); fr_=p[:,2]>0
            col=np.where(((r<.42)&fr_)[:,None],A([.015,.01,.01]),np.where(((r<.84)&fr_)[:,None],mix(A([.26,.12,.055]),A([.55,.29,.13]),sm(.15,-.6,p[:,1])),A([.17,.115,.10]))); col=mix(col,A([.02,.015,.012]),.8*sm(.70,.82,r)*sm(.98,.86,r)*fr_); P=p@M.T+c
            if s<0: f=f[:,::-1]
            if (normaler(P,f)*(P-c)).sum()<0: f=f[:,::-1]
            stycke(d+'e',P,f,col,3.3); q,f=ell(c+(en*1.21+eu*-.28*s*s+ev*.40)*A([s,1,1]) if 0 else A([s*(EP+en*.98)[0]-.24,(EP+en*.98)[1]+.27,(EP+en*.98)[2]]),(.12,.12,.09),8,6); stycke(d+'e',q,f,A([1,1,.97]),3.3)
        if vill(d+'l'):
            p,f=ell((0,0,0),(RO+.10,)*3,26,18); p=p@vr(math.pi/2,0,0).T; M=np.c_[eu*A([s,1,1]),ev*A([s,1,1]),en*A([s,1,1])]; P=p@M.T+EP*A([s,1,1]); f=f if (normaler(P,f)*(P-EP*A([s,1,1]))).sum()>0 else f[:,::-1]; f=f[(p[f][:,:,2]>.1).all(1)]; stycke(d+'l',P,f,mix(np.tile(T_*.82,(len(P),1)),A([.07,.05,.045]),sm(.26,.10,np.abs(p[:,1]+.22-.16*(p[:,0]/RO)**2*-1))),.3)
    # ---------- örat: långt, tunt och mjukt, framkanten viker sig ---------- x utåt, origo i fästet
    fl[0]='l'
    if vill(d+'o'):
        l,b=12.4*H['el'],H['eb']
        def yt(s,z): return np.interp(s,[-.1,0,.12,.35,.7,1],[-1.,.0,1.15,1.95,2.15,1.7])
        def f(Q):
            R_=vr(0,-.28,0).astype(np.float32); q=(Q-A([.2,0,0],np.float32))@R_; x,y,z=q[...,0],q[...,1],q[...,2]; s=-y/l; w=b*np.interp(s,[-.08,0,.15,.4,.62,.75,.85,.92,.97,1.0],[.9,1.8,2.5,3.2,3.55,3.45,3.0,2.25,1.4,.3]); zc=b*np.interp(s,[0,.3,.7,1],[-.2,.0,.35,.7]); u=(z-zc)/np.maximum(w,.2); X=yt(s,z)-.55*u*u+.35*np.exp(-((u-.88)/.2)**2)*sm(.05,.3,s)*sm(1,.7,s)+.14*np.sin(s*9+u*2)
            t=.46+.18*sm(.3,0,s); a=np.abs(x-X)-t; c=np.abs(z-zc)-w; e=np.maximum(-y-l,y-.9); return sma(sma(a*.85,c*.8,.5),e,.4)
        P,F=form(f,(-5,-l-1,-6.5),(6.5,2.2,6.5),.25); N=normaler(P,F); P=P+N*(.03*stra(P*1.3))[:,None]; x,y,z=P.T
        u=(z-.2)/(3.3*b); c=hud(P,O_,.06); c=mix(c,hud(P,T_,.05),.75*sm(.55,1.,u)+.5*sm(-2.6,0,y)*(1-sm(.55,1.,u))); c=mix(c,O_*.80,.35*G((u+.1)/.5,1.)*sm(-3,-6,y)); c=mix(c,T_*A([.86,.70,.66]),.5*(N[:,0]<-.3)); stycke(d+'o',P,F,np.clip(c,0,1),.3)
    # ---------- svansen ----------
    fl[0]='h'
    if vill(d+'s'):
        L,vit_,rr=H['sv']; K=[(0,L*.16*t*t,-t*L) for t in np.linspace(0,1,9)]; R=[(1.72-.35*t+.55*math.sin(t*3.1))*rr*np.interp(t,[0,.7,.88,1],[1,1,.86,.38]) for t in np.linspace(0,1,9)]
        def f(Q):
            D=E_(Q,(0,0,.6),(1.7*rr,1.7*rr,1.8))
            for a in range(8): D=smi(D,C_(Q,K[a],K[a+1],R[a],R[a+1]),.5)
            return D
        P,F=form(f,(-4,-4,-L-3),(4,L*.16+4,4),.27); N=normaler(P,F); P=P+N*(.13*brus(P*A([1.5,1.5,.45]),.8,4))[:,None]; x,y,z=P.T; t=-z/L; e=kant(P,.055); o=sm(-1.4,1.2,y-L*.16*t*t); g=stra(P*A([1,1,1.]),6)
        am={0:.16+o*.42,1:.55+o*.4,2:.42+o*.5}[i]*(1-.4*sm(.05,.6,g)); c=mix(hud(P,T_),hud(P,S_,.1),np.clip(am,0,1)); stycke(d+'s',P,F,mix(c,hud(P,V_,.03),mj(t-1+vit_-e,.035)),.3)
    # ---------- benen ----------
    fl[0]='l'
    def tassar(Q,z0,y0,D,br):
        D=smi(D,E_(Q,(0,y0+1.35,z0),(2.1*br,1.35,2.5)),.8)
        for q,f_ in((-1.45,-.35),(-.5,.1),(.5,.1),(1.45,-.35)): D=smi(D,E_(Q,(q*br,y0+1.05,z0+1.95+f_),(.66*br,1.02,1.15)),.22)
        return D
    def tassf(P,z0,y0,br):                                                                    # skåror mellan tårna och klor
        m=np.zeros(len(P))
        for q in(-1.,0,1.): m=np.maximum(m,G(P[:,0]-q*br,.13)*sm(z0+1.2,z0+2,P[:,2])*sm(y0+2.6,y0+1.7,P[:,1]))
        return m
    for j,k in((0,-1),(1,1)):
        for fram in(1,0):
            X,Y,Z=k*(4*B if fram else 4.1*B),17 if fram else 18,8 if fram else -11.3; a_,b_=('f','g') if fram else ('b','c')
            if vill(d+a_+str(j)):
                if fram: fu=lambda Q:smi(smi(C_(Q,(-k*.5,1.,0),(0,-6.4,-.4),2.35,2.05),E_(Q,(-k*.3,.2,-.2),(2.35,4.2,3.)),1.2),E_(Q,(k*.2,-4.,-1.3),(1.7,2.7,1.5)),.9)
                else: fu=lambda Q:smi(smi(E_(Q,(-k*.35,-.4,-.2),(2.65,5.9,4.4),rx=-.18),C_(Q,(0,-1,.6),(k*.2,-6.2,2.3),2.7,2.1),1.5),C_(Q,(0,-2.5,-2.2),(0,-6.6,-.6),1.9,1.2),1.3)
                P,F=form(fu,(-5,-10,-7),(5,7.5,7),.36); N=normaler(P,F); P=P+N*(.05*stra(P)+.07*brus(P,.3,6))[:,None]; stycke(d+a_+str(j),P,F,ben_f(P+A([X,Y,Z]),N,k,fram,(V_,0.)),.3)
            if vill(d+b_+str(j)):
                if fram: y0,z0,br=-10.8,1.3,1.; fn=lambda Q:tassar(Q,z0,y0,smi(smi(C_(Q,(0,.4,0),(0,-5.6,.1),2.05,1.6),C_(Q,(0,-5.6,.1),(0,-9.3,.5),1.62,1.55),.8),E_(Q,(0,-5.7,.35),(1.75,1.3,1.6)),.7),br)
                else: y0,z0,br=-11.8,-1.9,.95; fn=lambda Q:tassar(Q,z0,y0,smi(smi(smi(C_(Q,(0,.3,0),(0,-4.1,-3.4),2.25,1.35),C_(Q,(0,-4.3,-3.7),(0,-10.4,-2.7),1.45,1.4),.8),E_(Q,(0,-3.7,-4.5),(.95,1.25,1.0)),.6),C_(Q,(0,-.6,-2.4),(0,-3.7,-4.5),.8,.55),.7),br)
                P,F=form(fn,(-3.6,y0-.6,-7),(3.6,3.3,6),.29); N=normaler(P,F); m=tassf(P,z0,y0,br); P2=P-N*(.17*m)[:,None]+N*(.03*stra(P))[:,None]; P2[:,1]=np.maximum(P2[:,1],y0+.02); hopp=-6.2; oz=-.4 if fram else 2.3
                stycke(d+b_+str(j),P2,F,ben_f(P+A([X,Y+hopp,Z+oz]),N,k,fram,(A([.45,.36,.33]),.6*m)),.3)
                for q,f_ in((-1.45,-.35),(-.5,.1),(.5,.1),(1.45,-.35)): p=A([q*br,y0+.75,z0+2.95+f_]); rep(d+b_+str(j),[(*p,.27),(*(p+A([0,-.15,.42])),.2),(*(p+A([0,-.5,.66])),.05)],A([.52,.40,.36]),5,6,3.3)
for i_ in range(3): hund(i_)
if vill('m'):
    # läggs på hund 1:s nos: de tre är så lika att det räcker
    for s in(-1,1):
        for a in range(3):
            for b in range(2+a%2):
                z=10.9-b*1.25; y=-1.05-a*.62; p=A([s*(2.75+.1*b),y-1.25*(z-6.6)/5.9,z-2.3 if z>11 else 6.4+(z-6.4)*.5]); l=slump(1.7,2.7); rep('m',[(*p,.03),(*(p+A([s*l*.55,.06-a*.14,.1*l])),.022),(*(p+A([s*l,-.25-a*.35,-.05*l])),.008)],A([.90,.88,.85]),5,3)
def uppstall(satt_):
    satt=lambda d,*a,**k: satt_(d,*a,**k) if d in FARDIG else None
    SK=((1.15,1.,1.16,1.02),(1.12,.98,1.1,.99),(1.16,1.1,1.12,1.03))
    for i in range(3):
        X=i*60-60; d=f'd{i}'; B=HD[i]['b']; sk,ls,lb,hb=SK[i]; hy=18*(ls-1)
        satt(d+'t',d+'t',(X,hy,0)); hp=(X,34.6+hy,12.4)
        for q in('h','e','l'):
            if q!='l': satt(d+q,d+q,hp,(hb,1,1))
        satt('m',d+'m',hp,(hb,1,1)) if d+'h' in FARDIG else None
        for s in(-1,1): satt(d+'o',d+'o'+str(s),(X+s*4.6,34.6+hy+5.5,12.2),(s,1,1),(0,-s*.55,s*.15))
        satt(d+'s',d+'s',(X,23.6+hy,-15.4),vr=((-.12,.8,1.)[i],0,0))
        for j,k in((0,-1),(1,1)): satt(d+'f'+str(j),d+'f'+str(j),(X+k*4*B,17*ls,8),(lb,ls,lb)); satt(d+'g'+str(j),d+'g'+str(j),(X+k*4*B,10.8*ls,7.6),(lb,ls,lb)); satt(d+'b'+str(j),d+'b'+str(j),(X+k*4.1*B,18*ls,-11.3),(lb,ls,lb)); satt(d+'c'+str(j),d+'c'+str(j),(X+k*4.1*B,11.8*ls,-9),(lb,ls,lb))
BILDER={'hel':((0,22,0),300,.5,30,34)}
for i_ in range(3): X_=i_*60-60; BILDER[f'{i_}sida']=((X_,24,-1),190,(.95,-.95,-.95)[i_]*1.15,22,20); BILDER[f'{i_}fram']=((X_,24,4),185,.12,10,19); BILDER[f'{i_}huv']=((X_,35,14),120,(.5,-.55,-.4)[i_],6,15)
