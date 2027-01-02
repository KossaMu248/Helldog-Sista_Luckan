# Roffes delar. Läses in av bygg.py, som har alla verktyg (ror, ell, varv, voxel, veck, bula, Yta).
W=1.08
# ================= HUVUDET =================
P,F,_,_=BAS['head']
fyll=[ell((k*8.75*W,-.3,-1),(1.75,3.9,3.1),20,12) for k in(-1,1)]                     # de gamla öronhålen fylls
nasa=[ror([(0,2.4,8.9,.9),(0,.4,10.2,1.05),(0,-1.4,11.1,1.45)],8,12),ell((0,-1.85,10.95),(1.8,1.45,1.5)),ell((0,-10.2,5.9),(3.9,2.7,3.0))]+[ell((k*1.55,-2.35,10.1),(1.05,.95,1.3)) for k in(-1,1)]
ogon=[ell((k*3.3*W,.9,7.55),(1.75,1.45,1.75)) for k in(-1,1)]
P,F=voxel([(P,F),*fyll,*nasa,*ogon],.34,5)
k=np.abs(P[:,0]); s_=(k>7)&(P[:,2]<4.2)&(P[:,2]>-6.5)&(np.abs(P[:,1])<6); P=mjuka(P,F,24,s_*1.)
N=normaler(P,F); d=np.zeros(len(P))
for q in(-1,1):
    d+=bula(P,(q*3.7,3.7,8.3),(2.9,.95,2.5),.55)+bula(P,(q*5.9,-1.6,6.3),(1.9,1.5,2.5),.45)+bula(P,(q*6.3,-7.2,3.2),(2,2.4,3.2),.55)
    d+=veck(P,[(q*2.5,-2.3,10),(q*3.9,-3.9,9),(q*5,-6.4,8)],.42,.55)                # näsan till munnen
    d+=veck(P,[(q*2,-.75,9.4),(q*3.6,-1.35,9),(q*5.3,-.7,8)],.3,.28)                    # under ögonen
    d+=veck(P,[(q*7.6,-4.5,1.5),(q*7.7,-8,2.5),(q*6.4,-11.2,4.5)],.6,.4)                # käken mot halsen
    d+=bula(P,(q*1.62,-3.1,10.2),(.55,.5,.8),-.5)                                        # näsborrar
d+=bula(P,(0,2.7,9.6),(.8,1,1.5),-.3)+bula(P,(0,8.5,6.5),(6,3,5),.15)
for y,dj in((5.9,.24),(7.4,.3),(8.8,.2)): d+=veck(P,[(-4.3,y-.35,9),(-1.5,y+.25,9.6),(1.8,y-.05,9.6),(4.4,y-.5,9)],.3,dj)
# nacken: två valkar, syns tydligt bakifrån och från sidan
back=sm(-1.5,-6,P[:,2])
d+=back*(.95*np.exp(-((P[:,1]+5.2+.03*P[:,0]**2)/1.5)**2)+1.15*np.exp(-((P[:,1]+9.3+.03*P[:,0]**2)/1.6)**2)-.75*np.exp(-((P[:,1]+7.2+.03*P[:,0]**2)/.55)**2)-.65*np.exp(-((P[:,1]+3.3+.03*P[:,0]**2)/.55)**2))
P=mjuka(P+N*d[:,None],F,1)
ansikte=sm(2,6,P[:,2])*sm(-13,-9,P[:,1]); nack=sm(-3,-6,P[:,2])*sm(-1,-3,P[:,1])
P,F=glesa(P,F,4300,np.clip(.12+ansikte*.75+nack*.35,0,1)); HY=Yta(P,F)
def hudfarg(P):
    k=np.abs(P[:,0])/W; c=np.broadcast_to(HUD,(len(P),3)).copy()
    c=mix(c,HAR_,.30*sm(2.6,-.4,P[:,2]+np.maximum(0,P[:,1]-5)*.5)*sm(9.6,7,P[:,1])*sm(-5.5,-1.5,P[:,1]+np.maximum(0,-P[:,2]-2)*.35))          # skuggan av det rakade håret
    return c
stycke('head',P,F,hudfarg,1)
# öron
for q in(-1,1):
    def L(u,v,n): # u bakåt, v uppåt, n utåt
        C,S=math.cos(.2),math.sin(.2); u,v=u*C+v*S,-u*S+v*C; return A([q*(9.25*W+n+.3*max(u+.8,0)),v-.35,-.9-u])
    hel=[(-.5,.1,.15,.38),(-1.25,1.1,.35,.5),(-1.25,2.5,.5,.58),(-.1,3.6,.6,.62),(1.45,3.3,.65,.64),(2.35,1.9,.6,.62),(2.3,.2,.5,.56),(1.6,-1.4,.4,.52),(.6,-2.7,.35,.74),(-.7,-3.1,.25,.78),(-1.2,-2.1,.1,.5)]
    an=[(.9,-1.9,.3,.5),(1.3,-.5,.5,.48),(1.15,.9,.6,.45),(.55,2.1,.55,.4)]
    K=lambda X:[(*L(u,v,n),r) for u,v,n,r in X]
    oP,oF=voxel([vand(*ror(K(hel),34,8)),vand(*ror(K(an),14,8)),ell(L(-1.25,-.55,.35),(.6,.75,.55)),ell(L(.5,.45,-.35),(.8,3.55,2.45),18,12),ell(L(.3,.2,-1.4),(1.5,2.6,1.6),14,10),ell(L(1.35,1.5,.1),(.5,2.1,1.05),14,10)],.2,3)
    oP,oF=glesa(oP,oF,900); HEL=kurva(K(hel),60)[:,:3]; ANK=kurva(K(an),30)[:,:3]
    def orfarg(P):
        u=np.linalg.norm((P-L(-.1,-.35,-.1))/A([1.1,1.5,1.25]),axis=1); v=np.linalg.norm((P-L(.9,2.55,.1))/A([1.3,.65,1.0]),axis=1)
        h,_=avst(P,HEL); a,_=avst(P,ANK); m=np.linalg.norm((P-L(.5,.45,0))/A([9,3.5,2.5]),axis=1); ut_=(P[:,0]*q-L(.5,.45,-.35)[0]*q)
        f=sm(.55,1.0,h)*sm(.42,.8,a)*sm(1.05,.85,m)*sm(-.1,.35,ut_)
        return mix(mix(HUD*A([1,.93,.9]),HUD*A([.44,.28,.24]),f*.85),HUD*A([.3,.18,.16]),.9*sm(1.1,.6,u)*sm(-.3,.3,ut_))
    stycke('head',oP,oF,orfarg,1.2)
# skägget: tofsar som följer ansiktet. 2.4 = hår med egen färg per tofs (figur.js)
def tofs(K,b,farg,platt=.55,n=7):
    Q=[]
    for x,y,r,ut in K:
        h=HY.ra((x,y,30),(0,0,-1)); z=h[2] if h is not None else 5.; Q.append((x,y,z+ut,r*b))
    stycke('head',*ror(Q,n,6,platt),farg,2.4)
gra=lambda t,l=1.:mix(SK1*.62,SK2*.98,np.clip(t,0,1))*l
for q in(-1,1):
    for lag,(n,ut,w) in enumerate(((7,.35,1.0),(6,.8,.85))):                              # mustaschen
        for i in range(n):
            t=i/(n-1); x0=.35+t*2.1; j=rng.uniform(-1,1)
            tofs([(q*x0*.8,-3.75-t*.35+lag*.1,.55,ut),(q*(x0+.9+t*.5),-4.35-t*.2-lag*.15,.8,ut+.35),(q*(x0+1.5+t*1.5),-5.0-(1-t)*.35-t*.35,.62,ut+.3),(q*(x0+1.75+t*2.1+j*.12),-5.75-t*1.55+(1-t)*.25,.1,ut+.05)],w,gra(.05+.5*(i%2)*rng.uniform(.4,1)+.12*lag))
    for i in range(5):                                                                     # ner längs munnen
        t=i/4; x=3.3+t*1.75; j=rng.uniform(-.2,.2)
        tofs([(q*(x+.1),-5.2-t*.25,.5,.3),(q*(x+.3),-7.2,.78,.55),(q*(x+.05+j),-9.3,.7,.55),(q*(x-.55+j),-11.4-(1-t)*.5,.1,.3)],.85,gra(.12+.45*(i%2)))
for lag,(n,y0,y1,ut,w) in enumerate(((9,-8.3,-13.2,.5,1.05),(8,-8.5,-12.5,1.15,.9),(5,-8.0,-11.2,1.6,.75))):   # hakan
    for i in range(n):
        t=i/(n-1)*2-1; b=(4.0,3.3,1.9)[lag]; x=t*b; j=rng.uniform(-.25,.25); e=y1+abs(t)**1.6*1.9+rng.uniform(-.4,.4)
        tofs([(x*.92,y0-.25*abs(t),.5,ut-.3),(x,(y0*2+e)/3,.95,ut+.1),(x*.93+j*.5,(y0+2*e)/3,.8,ut+.25),(x*.72+j,e,.1,ut+.1)],w,gra(.58+.5*(1-abs(t))-.34*(i%2)*rng.uniform(.5,1)+.06*lag),.6)
tofs([(0,-7.55,.35,.1),(0,-8.1,.7,.35),(0,-8.9,.2,.6)],1,gra(.6),.6,5)

# ================= BÅLEN =================
P,F,_,_=BAS['torso']; TY=Yta(P,F); N=normaler(P,F); d=np.zeros(len(P))
def T(v,y): return TY.runt((0,1),v,y)
for q in(-1,1):
    for L,b,dj in(
      ([(1.15,41),(.95,36),(.62,32.5)],1.0,.9),([(1.3,36),(1.1,30),(.85,26)],1.1,.9),([(1.45,30),(1.3,23),(1.1,18)],1.1,.8),   # från armhålan, fram
      ([(1.95,42),(2.25,36),(2.55,33)],1.1,.95),([(1.85,34),(2.15,28),(2.5,26)],1.2,1.),([(1.8,25),(2.1,19),(2.5,18)],1.2,.9),  # från armhålan, bak
      ([(.95,8),(1.25,10),(1.6,9)],.9,.8),([(1.05,3.2),(1.45,5),(1.9,4)],.9,.9),([(1.7,12),(2.1,11),(2.6,13)],1.,.9),([(1.9,5.5),(2.4,4.6),(2.9,6.2)],1.,.9),
      ([(.35,4),(.7,2.6),(1.05,1.2)],.8,.7)): d+=veck(P,[T(q*v,y) for v,y in L],b,dj)
d+=veck(P,[T(3.14,42),T(3.10,34),T(3.14,24),T(3.18,15)],1.4,.9)+veck(P,[T(-2.7,38),T(-3.1,35.5),T(2.75,37.5)],1.,.6)   # ryggen
for q in(-1,1): d+=bula(P,T(q*2.55,37),(6,5,5),.5)                                      # skulderbladen
fram=(P[:,2]>4)&(np.abs(P[:,0])<20)&(P[:,1]>7)&(P[:,1]<45); d=np.where(fram,np.minimum(d,0)*.55,d)   # trycket sitter här
P=P+N*d[:,None]
# nederkanten: tröjans kant hänger över byxorna, det under är byxtyg
lag=P[:,1]<-5.2
P2,F2=glesa(P,F,5200,np.clip(.2+np.abs(d)*.5,0,1)); TY2=Yta(P2,F2)
def balfarg(P): return np.where((P[:,1]<-5.4)[:,None],JEANS*.9,TYG)
stycke('torso',P2,F2,balfarg,np.where(P2[:,1]<-5.4,4,0))
def ribb(ringar,farg,d,n,djup=.3,mt=0,mork=.62,fas=0):
    """ringar av punkter med utåtriktning: [(p(a),n(a)) ...]. n ribbor, tre punkter per ribba"""
    R=[];C=[]; m=n*3
    for r in ringar:
        rad=[];
        for i in range(m):
            p,nn,am=r(i/m*2*math.pi); k=(1,1,-1)[i%3]; rad.append(p+nn*(djup*k*am)); C.append(farg*(mork if i%3==2 and am>.4 else 1.06))
        R.append(rad)
    p,f=varv(R); p,f=vand(p,f); stycke(d,p,f,lambda _:A(C),mt)
LT=BAS['th'][0]*A([1,1,1]); LT[:,2]*=np.where(LT[:,2]<0,1-.13*sm(-9,-3,LT[:,1]),1); LAR=Yta(*ihop([(P,F),(LT+A([10,0,0]),BAS['th'][1]),(LT*A([-1,1,1])-A([10,0,0]),BAS['th'][1][:,::-1])]))
def nedre(y,ut,am,yy=None):
    def r(a):
        n=A([math.sin(a),0,math.cos(a)]); H_=(y,) if am==0 and yy is not None and yy>y else np.linspace(y,min(y,yy if yy is not None else y),4)
        p=max((LAR.runt((0,1),a,h) for h in H_),key=lambda p:(p-A([0,p[1],1]))@n) if am else TY.runt((0,1),a,y); q=p+n*ut; q[1]=yy if yy is not None else y; return q,n,am
    return r
ribb([nedre(-.6,-.3,0,-.4),nedre(-1.2,.55,.6,-1.3),nedre(-2.4,.85,1,-3.8),nedre(-3.4,.85,1,-6.8),nedre(-4.2,.55,.6,-9),nedre(-5,-.9,0,-9.5),nedre(-5,-5,0,-7)],TYG*.92,'torso',40,.24)
# kragen: ribbad, ligger an mot halsen och följer axlarna
def hals(a,r):
    x,z=math.sin(a)*r*1.02,2.0+math.cos(a)*r; h=TY.ra((x,80,z),(0,-1,0)); return x,z,(h[1] if h is not None else 40)
am_=np.arange(96)/96*2*math.pi; hy=A([max(min(hals(a,9.9)[2],hals(a,10.9)[2]+1.6),44.6) for a in am_])
for _ in range(14): hy=(np.roll(hy,1)+hy*2+np.roll(hy,-1))/4
hy=np.interp(np.linspace(0,2*math.pi,200),np.r_[am_,2*math.pi],np.r_[hy,hy[0]]); HYF=lambda a:float(np.interp(a%(2*math.pi),np.linspace(0,2*math.pi,200),hy))
def krage(r,dy,am):
    def f(a):
        y=HYF(a)+dy
        if am==0 and r>10.8: y=min(y,hals(a,r)[2]-.5)
        return A([math.sin(a)*r*1.02,y,2.0+math.cos(a)*r]),A([math.sin(a)*.7,.7,math.cos(a)*.7]),am
    return f
ribb([krage(10.9,-1,0),krage(10.75,-.05,.5),krage(10.3,.8,1),krage(9.6,1.3,1),krage(9.0,1.3,.5),krage(8.55,.7,0),krage(8.4,-1.5,0)],TYG*.95,'torso',34,.2)

# ================= ÄRMARNA =================
def cyl(Y,v,y): return Y.runt((0,0),v,y)
def kapa(P,F,y): return snitt(P,F,(0,y,0),(0,1,0)) if y>-90 else (P,F)
def arm(namn,ut,VE,antal,kap=-99):
    P,F,_,_=BAS[namn]
    if namn=='fo': P=P.copy(); P[:,[0,2]]*=(1-.20*sm(-3,-14,P[:,1]))[:,None]   # ärmen smalnar mot handleden
    Y=Yta(P,F); N=normaler(P,F); d=np.zeros(len(P))
    for L,b,dj in VE: d+=veck(P,[cyl(Y,v,y) for v,y in L],b,dj)
    P=P+N*d[:,None]; P,F=kapa(P,F,kap); p,f=glesa(P,F,antal,.3+.6*sm(.1,.7,np.linalg.norm(P-mjuka(P,F,6),axis=1)*3)); stycke(ut,p,f,TYG,0); return Y
arm('up','up',[([(-.9,3),(-.2,-1.5),(.6,-4)],1.1,.8),([(2.2,3),(2.9,-2),(3.6,-5)],1.1,.8),([(-1.6,-7),(-.7,-9.5),(.3,-10)],1.,.75),
  ([(-1.2,-15),(-.2,-17.2),(1,-16)],.85,1.0),([(-1.5,-19.5),(0,-20.3),(1.5,-18.8)],.85,1.1),([(-1.0,-23),(.3,-23.2),(1.3,-22)],.8,.8),([(1.6,-12),(2.5,-14),(3.4,-13)],1.,.7),([(1.8,-18),(2.8,-20),(3.9,-18.5)],1.,.7)],1150)
# sömmen vid axeln
arm('fo','fo',[([(-1.3,1),(-.1,.2),(1.2,1.2)],.8,.9),([(-1.5,-2.4),(0,-3.4),(1.4,-2)],.85,1.),([(-1.2,-7),(-.2,-6.4),(1,-7.6)],.9,.6),([(1.7,-3),(2.7,-5),(3.7,-4)],.9,.6),
  ([(-1.2,-11.8),(.3,-12.6),(1.6,-11.6)],.8,.9),([(1.9,-12.6),(3.1,-13.3),(4.3,-12.4)],.8,.9),([(-.3,-14.8),(1.2,-15.2),(2.8,-14.6)],.7,.8),([(3.1,-14.6),(4.2,-15.2),(5.6,-14.8)],.7,.8),([(-1.4,-16.4),(0,-17),(1.5,-16.2)],.7,.8)],1000,-14.2)
FY=Yta(*BAS['fo'][:2])
def mudd(y,r,am): return lambda a:(A([math.sin(a)*r,y,math.cos(a)*r]),A([math.sin(a),0,math.cos(a)]),am)
# muddan sluter om handleden och slutar strax ovanför den: då går aldrig tummen eller handen genom stickningen, och man ser inte rakt in i en tom ärm (ägaren)
ribb([mudd(-11.9,4.3,0),mudd(-12.0,5.2,0),mudd(-12.6,5.25,.3),mudd(-13.1,5.0,1),mudd(-14.3,4.75,1),mudd(-15.4,4.55,1),mudd(-16.0,4.25,.5),mudd(-15.95,3.7,0),mudd(-13.5,3.5,0)],TYG*.95,'fo',18,.17)
# led: underarmen i bar hud inne i ärmen, ut genom muddan till kulan i handleden. Den sitter på underarmen och fyller ut böjen vilken hand han än har (y -21 är leden, som Monas)
def _led():
    p,f=voxel([ror([(0,-8,0,3.5),(0,-13,0,3.5),(0,-17,0,3.38),(0,-19.3,0,3.22),(0,-21,0,3.15)],18,20),ell((0,-21,0),(3.2,3.1,3.05),18,14)],.3,4); p[:,2]*=.95; stycke('led',*glesa(p,f,420),HUD,1)
_led()

# ================= HÄNDERNA (tummen åt -x, handryggen åt -z) =================
NAG=mix(HUD,A([1,.88,.8]),.38)
def finger(d,K,nagel,s=8,n=11):
    """ett finger med leder. nagel: åt vilket håll nageln sitter, eller None"""
    C=kurva(K,n); u=(np.arange(n)/(n-1)-.16)/.84; C[:,3]*=1+.09*np.exp(-((u-.45)/.1)**2)+.05*np.exp(-((u-.76)/.08)**2)-.05*np.exp(-((u-.62)/.08)**2)
    p,f=ror(C,0,s,.95)
    def fa(P):
        h=np.broadcast_to(HUD,(len(P),3)).copy(); t=np.linalg.norm(P-C[-1,:3],axis=1); return mix(h,HUD*A([.98,.74,.68]),.55*sm(2.4,.6,t))
    stycke(d,p,f,fa,1)
    if nagel is not None:
        e,t=C[-1,:3],C[-1,:3]-C[-3,:3]; t/=np.linalg.norm(t); r=C[-1,3]; a=A(nagel,float); a-=t*a@t; a/=np.linalg.norm(a); b=np.cross(t,a)
        G=[[e-t*.75*r+a*r*1.0+b*(x*.62*r)-a*(x*x*.42*r) for x in(-1,-.5,0,.5,1)],[e+t*.15*r+a*r*1.06+b*(x*.68*r)-a*(x*x*.46*r) for x in(-1,-.5,0,.5,1)],[e+t*.85*r+a*r*.86+b*(x*.55*r)-a*(x*x*.4*r)-t*(x*x*.25*r) for x in(-1,-.5,0,.5,1)]]
        G=A(G).reshape(-1,3); F_=[]
        for i in range(2):
            for j in range(4): q=i*5+j; F_+=[[q,q+1,q+6],[q,q+6,q+5]]
        F_=A(F_); 
        if normaler(G,F_).mean(0)@a<0: F_=F_[:,::-1]
        stycke(d,G+a*.1*r,F_,NAG,1)
def hand(d,lage):
    """lage: ut (finger som är utsträckt, eller None för öppen hand)"""
    ute=lage; opp=ute=='opp'
    X=[-2.7,-.9,.9,2.7]; z0=.1 if opp else .35; tj=1.5 if opp else 2.0
    B_=[ell((0,-3.5,z0),(3.55,3.5,tj),18,12),ror([(0,.8,0,2.3),(0,-2.2,.1,2.75)],4,12),ell((-2.2,-2.9,z0+.95),(1.65,2.4,1.4)),ror([(-1.6,-1.6,z0+.3,1.3),(-3.1,-3.3,z0+1.1,1.15)],4,10),ell((2.1,-3.1,z0+.8),(1.35,2.5,1.2))]
    for i,x in enumerate(X): B_.append(ell((x*.97,-5.6+(.25 if i in(0,3) else 0),-.15 if opp else -.35),(1.04,1.5,1.12),12,8))
    p,f=voxel(B_,.26,4); n=normaler(p,f); dd=np.zeros(len(p))
    for i,x in enumerate(X): dd+=bula(p,(x*.97,-5.7,-1.3),(.6,.7,.8),.16)
    for x in(-1.8,0,1.8): dd+=veck(p,[(x,-3.6,-1.5),(x,-5.2,-1.5),(x,-6.6,-1.1)],.34,.26,.1)
    dd+=veck(p,[(-.6,-1,2),(-.5,-3.2,2.2),(-2.4,-5.2,2)],.4,.3,.2)
    p=p+n*dd[:,None]; p,f=glesa(p,f,420)
    def fa(P):
        h=np.broadcast_to(HUD,(len(P),3)).copy()
        for x in X: h=mix(h,HUD*A([.97,.72,.66]),.5*sm(1.25,.3,np.linalg.norm((P-A([x*.97,-5.9,-1.2]))/A([.8,.9,1]),axis=1)))
        return h
    stycke(d,p,f,fa,1)
    for i,x in enumerate(X):
        l=[0,.7,.5,-.6][i]; r=[.91,.93,.91,.82][i]
        if opp: finger(d,[(x*.9,-3.6,.15,r*.95),(x*.99,-5.5,.0,r*1.24),(x*1.0,-6.75-l*.25,.3,r*1.27),(x*.98,-7.35-l*.4,1.05,r*1.24),(x*.95,-7.45-l*.4,1.95,r*1.18),(x*.93,-7.15-l*.4,2.7,r*1.05)],(0,-1,.5))   # korta, tjocka och halvt böjda: en hand som hänger. Ägaren har klagat två gånger på långa smala fingrar
        elif i==ute: finger(d,[(x*.9,-3.6,.15,.75),(x,-5.6,.1,1.05),(x,-7.5,.05,1.14),(x,-9.4,0,1.1),(x,-10.8,.1,1.05),(x,-11.8,.3,.95)],(0,0,-1))
        else: finger(d,[(x*.9,-3.9,.0,r*.75),(x*.97,-5.8,-.25,r*1.0),(x,-7.05,.55,r*1.06),(x,-7.25,2.1,r*1.04),(x,-6.2,3.45,r),(x,-4.6,3.55,r*.92)],None)
    if opp: finger(d,[(-1.9,-2.5,.9,.95),(-3.7,-3.9,1.9,1.18),(-4.2,-5.2,2.9,1.05),(-3.5,-6.5,3.8,.9)],(-1,-.2,-.5),8,8)
    else: finger(d,[(-2.1,-2.5,1.2,1.0),(-3.5,-4.05,3,1.15),(-2.3,-5.2,4.4,1.02),(.3,-5.6,4.9,.86)],(0,-.45,1),8,8)
exec(compile(open(f'{HAR}/monahand.py',encoding='utf-8').read(),f'{HAR}/monahand.py','exec'),dict(globals()))   # ha: handen i vila, i ett enda skinn
hand('fi',1)   # kn och pe görs i monahand.py

# ================= JEANSEN (+x är utsidan) =================
def denim(P,sl,y0,y1):
    c=np.broadcast_to(JEANS*1.0,(len(P),3)).copy(); return mix(c,mix(JEANS,A([.75,.78,.8]),.42),sl*sm(1.5,6,P[:,2])*sm(6.5,1.5,np.abs(P[:,0]))*sm(y0,y1,P[:,1])) if True else c
def ben(namn,VE,antal,farg,kap=-99):
    P,F,_,_=BAS[namn]; P=P.copy()
    if namn=='th': P[:,2]*=np.where(P[:,2]<0,1-.13*sm(-9,-3,P[:,1]),1)
    else: P[:,[0,2]]*=(1-.1*sm(-3,-12,P[:,1]))[:,None]
    Y=Yta(P,F); N=normaler(P,F); d=np.zeros(len(P))
    for L,b,dj in VE: d+=veck(P,[cyl(Y,v,y) for v,y in L],b,dj)
    P=P+N*d[:,None]; P,F=kapa(P,F,kap); p,f=glesa(P,F,antal,.3+.6*sm(.1,.7,np.linalg.norm(P-mjuka(P,F,6),axis=1)*3)); stycke(namn,p,f,farg,4); return Yta(p,f)
def som_(Y,d,v,y0,y1,r=.3,farg=SOM,n=10,ut=.12):
    K=[]
    for y in np.linspace(y0,y1,n): p=cyl(Y,v,y); K.append((*(p*A([1,1,1])+A([math.sin(v),0,math.cos(v)])*ut),r))
    stycke(d,*ror(K,0,5),farg,3.1)
Y=ben('th',[([(-.9,-2),(-.1,-4.5),(.8,-4)],1.,.8),([(-1.2,-7),(-.3,-9.5),(.6,-10)],1.,.8),([(-1.3,-14),(0,-12.8),(1.3,-14.2)],.9,1.),([(-1.2,-18.5),(.1,-19.6),(1.2,-18.3)],.9,1.1),
  ([(2.2,-9),(3.1,-11),(4.1,-9.5)],1.1,.8),([(2,-15),(3.14,-16.6),(4.3,-15)],1.,1.1),([(2.1,-19.3),(3.14,-20.2),(4.2,-19.2)],.9,1.)],1000,lambda P:denim(P,.8,-3,-14))
som_(Y,'th',math.pi/2,2,-20)
Y=ben('sh',[([(-1.2,-1.5),(0,-3),(1.2,-1.6)],.9,.9),([(2,-1),(3.14,-2.2),(4.2,-.8)],.9,1.),([(-1.4,-6),(-.3,-7.6),(.9,-6.8)],.9,.9),([(1.3,-4.5),(2.4,-6.6),(3.6,-6)],1.,.9),([(-1.3,-9.6),(0,-10.6),(1.5,-9.4)],.8,1.),([(1.9,-9),(3.1,-10.4),(4.4,-9.2)],.8,1.)],900,lambda P:denim(P,.75,-9,-1),-13)
som_(Y,'sh',math.pi/2,2,-10.6)
# uppvikt kant
def upp(y,r,z=0.3): return [A([math.sin(a)*r*1.02,y+.14*(math.cos(a)*r),z+math.cos(a)*r*1.02]) for a in np.arange(26)/26*2*math.pi]
U=mix(JEANS,A([.70,.75,.80]),.42)
p,f=vand(*varv([upp(-10.6,6.9),upp(-10.7,8.05),upp(-11.5,8.35),upp(-14.4,8.3),upp(-15.5,8.1),upp(-15.8,7.4),upp(-12.5,6.7)])); stycke('sh',p,f,U,4)
for y in(-11.6,-14.7): p,f=ror([(*q,.17) for q in upp(y,8.47)]+[(*upp(y,8.47)[0],.17)],0,5,runda=(0,0)); stycke('sh',p,f,SOM,3.1)

# ================= STRUMPAN (när skon är borta: minnesluckan) =================
# samma nollpunkt som kängan, foten står på y = -7.4, stortån är på insidan (-x)
ULL=hx('#a9a595'); ULLM=hx('#6d6a62')
p,f=voxel([ror([(0,7,-.6,4.9),(0,2.5,-.8,4.7),(0,-1.5,-1.1,4.6)],8,20),ell((0,-4.3,-2.3),(4.3,3.6,4.1),18,12),ror([(0,-1.6,1,4.5),(-.2,-4.2,5,4.3),(-.4,-5.1,9,4.0)],9,20,.86,(0,1,.4)),ell((-.5,-5.2,10),(4.7,2.5,3.6),20,12)],.42,5)
n_=normaler(p,f); d=np.zeros(len(p))
for z,y in((1.6,1.6),(3.2,.4),(-4.6,-.6)): d+=veck(p,[(-4.6,y-2.2,z-.6),(0,y+2.6,z+1.4),(4.6,y-2.2,z-.6)],.5,.5)     # hasar ner i veck över vristen
d+=veck(p,[(-5,-4.6,11.2),(-.5,-2.6,12),(4.2,-4.6,11)],.35,.3)                                # tåsömmen
p=p+n_*d[:,None]; p[:,1]=np.maximum(p[:,1],-7.4); p,f=glesa(p,f,900)
def strf(P):
    c=np.broadcast_to(ULL,(len(P),3)).copy(); c=mix(c,ULLM,sm(10.1,10.7,P[:,2]+.0*P[:,0])); c=mix(c,ULLM,sm(3.9,3.5,np.linalg.norm((P-A([0,-5,-5.4]))/A([1.2,1,1]),axis=1)))
    return mix(c,ULLM*.72,.8*sm(-6.3,-7.2,P[:,1]))                                          # grå tå och häl, smutsig under
stycke('st',p,f,strf,2.4)
def resar(y,r,am): return lambda a:(A([math.sin(a)*r,y,-.5+math.cos(a)*r]),A([math.sin(a),0,math.cos(a)]),am)
ribb([resar(-2.0,4.2,0),resar(-1.9,5.3,.5),resar(-.9,5.6,1),resar(1.9,5.7,1),resar(2.6,5.3,.5),resar(2.5,4.3,0)],ULL*1.02,'st',20,.2,2.4)
# hålet: stortån tittar ut
t=A([-3.0,-4.9,12.6]); p,f=ror([(-2.6,-5.0,10.2,1.75),(-2.95,-4.95,12.4,1.8),(-3.05,-4.9,14.1,1.5)],8,12); stycke('st',p,f,lambda P:mix(HUD*A([.98,.84,.78]),HUD*A([1,.72,.64]),sm(13.2,15.2,P[:,2])),1)
q=A([-3.05,-3.5,14.3]); G=A([[x,0,z] for z in(-.95,0,.85) for x in(-.85,0,.85)])*A([1,1,1]); G[:,1]=-.32*G[:,0]**2-.3*np.maximum(G[:,2],0)**2; stycke('st',G+q,A([[i*3+j+a,i*3+j+b,i*3+j+c] for i in(0,1) for j in(0,1) for a,b,c in((0,3,4),(0,4,1))]),NAG,1)
p,f=ror([(t[0]+math.sin(a)*1.95,t[1]+math.cos(a)*1.95,12.35+.35*math.sin(a*3),.36) for a in np.linspace(0,6.2832,17)],0,5,runda=(0,0)); stycke('st',p,f,ULLM*.8,2.4)

DEL['st']=[(np.c_[P[:,0]*1.14,P[:,1],P[:,2]*1.1],F,c,m) for P,F,c,m in DEL['st']]

# ================= KÄNGORNA (+x är utsidan) =================
def fot(t,ut=0):
    """sulans kontur, t runt"""
    z=math.cos(t); x=math.sin(t); Z=4.4+10.9*np.sign(z)*abs(z)**.9; w=np.interp(Z,[-6.5,-3,2.5,8.5,12.5,15.3],[4.3,5.0,4.75,5.9,5.5,4.6]); ned=abs(x)**.8*np.sign(x)
    return A([-.35-(.35*sm(4,12,A(Z)))+ned*(w+ut),0,Z+np.sign(z)*ut*abs(z)])
n=44; tt=np.arange(n)/n*2*math.pi
def sulring(y,ut,mon=0):
    R=[]
    for i,t in enumerate(tt):
        p=fot(t,ut-(.42 if mon and i%2 else 0)); valv=float(sm(-1.2,.6,A(p[2]))*sm(5.2,3.4,A(p[2]))); p[1]=y+(valv*1.25 if y<-6.2 else 0); R.append(p)
    return R
def lock_(R,y,upp_):
    c=np.mean(R,axis=0); c[1]=y; m=len(R); return np.vstack([R,[c]]),A([[i,(i+1)%m,m] if upp_ else [(i+1)%m,i,m] for i in range(m)])
# Roffes egna (ägaren: folket hade nästan samma skor): grova svarta bikerstövlar, slitna ner till tåhättan av stål, med rem, spänne och mörkröd söm
LAD=hx('#2b2829'); LADL=hx('#574539'); STAL=hx('#84888b'); STALM=hx('#5d6063'); ROD=hx('#8e2a20'); GUM=hx('#4a4341')
p,f=vand(*varv([sulring(-4.0,-.7),sulring(-4.1,.35),sulring(-5.2,.45),sulring(-5.35,.1),sulring(-5.9,.1,1),sulring(-7.35,0,1),sulring(-7.4,-.5)]))
stycke('bo',p,f,lambda P:np.where((P[:,1]>-5.28)[:,None],GUM*1.15,GUM*.66),3.3); stycke('bo',*lock_(sulring(-7.4,-.5),-7.2,False),GUM*.5,3.3)
# randsömmen: röda stygn runt hela sulan
R_=sulring(-3.98,.02)
for i in range(0,n,1):
    q,w=R_[i],R_[(i+1)%n]; stycke('bo',*ror([(*mix(q,w,.14),.23),(*mix(q,w,.74),.23)],2,4),ROD,3.3)
# lädret: hög rund tå, kraftig vrist
L=[ror([(0,6.6,-.6,5.0),(0,2.5,-.8,5.0),(0,-1,-1.1,5.1),(0,-3,-.9,5.0)],10,20),ell((-.2,-2.2,-2.2),(5.0,3.8,4.4),20,14),ror([(0,1.3,1.8,4.9),(-.2,-.4,5.2,4.9),(-.5,-1.8,8.4,4.7),(-.7,-2.6,10.4,4.5)],10,20,.9,(0,1,.35)),ell((-.7,-2.5,10.6),(5.3,3.5,4.6),22,16)]
p,f=voxel(L,.5,6); nn=normaler(p,f); d=np.zeros(len(p))
d+=veck(p,[(-5,-2.6,8.0),(-.5,2.4,8.5),(4.8,-2.6,7.9)],.5,.5)+veck(p,[(-5,-1,1.4),(-.3,4.4,2.6),(4.8,-1,1.2)],.55,.5)+veck(p,[(5.2,1,-1),(3,.4,-5.5),(-3,.4,-5.5),(-5.2,1,-1)],.6,.4)
p=p+nn*d[:,None]; p[:,1]=np.maximum(p[:,1],-4.3); pp,ff=p,f; n0=normaler(pp,ff)
def brus_(P,k=1.): return np.sin(P[:,0]*1.3*k+1.1)*np.sin(P[:,2]*1.7*k+.4)+.6*np.sin(P[:,0]*2.9*k+P[:,1]*2.3*k)+.4*np.sin(P[:,2]*3.7*k-P[:,1]*3.1*k)
def lader(P):
    c=np.broadcast_to(LAD,(len(P),3)).copy(); c=mix(c,LADL,.75*sm(.75,1.15,brus_(P))*sm(-1.5,-3.6,P[:,1]))                 # skavt nertill
    c=mix(c,LADL,.7*sm(-5.6,-6.4,P[:,2])*sm(.1,.6,brus_(P,.8))); return mix(c,LAD*.5,sm(-3.7,-4.25,P[:,1])*.7)
p,f=glesa(p,f,1100); stycke('bo',p,f,lader,3.3)
# tåhättan: lädret är bortslitet så att stålet syns
def hatta(P):
    c=lader(P); q=np.linalg.norm((P-A([-.9,.6,13.4]))/A([4.1,2.9,3.1]),axis=1)+.13*brus_(P,1.2)
    c=mix(c,LADL*1.05,sm(1.16,1.06,q)); c=mix(c,STAL,sm(1.0,.95,q)); return mix(c,STAL*1.25,.8*sm(.5,.2,np.linalg.norm((P-A([.2,1.0,13.2]))/A([3.2,1.2,1.6]),axis=1))*(q<.95))
def skal(ut,k,nor,antal,farg,k2=None):
    q=pp+n0*ut; p,f=snitt(q,ff,k,nor)
    if k2 is not None: p,f=snitt(p,f,k2,-A(nor))
    kd=(np.abs((p-A(k))@A(nor))<2e-3)|((np.abs((p-A(k2))@A(nor))<2e-3) if k2 is not None else False); p,f=glesa(p,f,antal,np.where(kd,1,.1)); stycke('bo',p,f,farg,3.3)
def runt_(ut,z,lut,a0=1.8,m=21):
    """punkter runt foten i ett plan genom (0,-2,z) som lutar bakåt med lut, lagda mot lädret"""
    Y=Yta(pp+n0*ut,ff); R=[]
    for a in np.linspace(-a0,a0,m):
        v=A([math.sin(a),math.cos(a),-lut*math.cos(a)]); c=A([-.4,-2.2,z]); h=Y.ra(tuple(c+v*12),tuple(-v/np.linalg.norm(v)))
        if h is not None: R.append((A(h),v/np.linalg.norm(v)))
    return R
skal(.36,(0,0,11),(0,0,1),900,hatta)
def rad_(ut,z,lut,r,farg,streck=0):
    K=[q for q,_ in runt_(ut,z,lut)]
    if not streck: stycke('bo',*ror([(*q,r) for q in K],0,6),farg,3.3); return
    for i in range(len(K)-1): stycke('bo',*ror([(*mix(K[i],K[i+1],.15),r),(*mix(K[i],K[i+1],.75),r)],2,4),farg,3.3)
rad_(.34,11,0,.26,LAD*.6); rad_(.42,11.6,0,.22,ROD,1)
# remmen tvärs över vristen
LU=-.55; nr=A([0,LU,1.]); nr=nr/np.linalg.norm(nr); k0=A([0,-2.2,5.5]); k1=k0+nr*2.7
skal(.75,tuple(k0),tuple(nr),420,lambda P:mix(np.broadcast_to(LAD*.78,(len(P),3)),LADL,.6*sm(.8,1.2,brus_(P,1.4))),tuple(k1))
for k in(k0,k1): rad_(.66,k[2]+(k[1]+2.2)*LU,LU,.22,LAD*.55)
rem=runt_(.8,5.5+1.35*nr[2]+1.35*nr[1]*LU,LU,1.7,25)
for i in(3,6,9,21): q,v=rem[min(i,len(rem)-1)]; stycke('bo',*ell(tuple(q),(.5,.5,.5),8,6),STAL,3.3)
# spännet sitter på utsidan, där det syns
q,v=rem[min(16,len(rem)-1)]; t_=A(rem[min(17,len(rem)-1)][0])-A(rem[15][0]); t_/=np.linalg.norm(t_); w_=np.cross(t_,v); w_/=np.linalg.norm(w_); c=q+v*.45
R4=[c+t_*x*1.75+w_*y*2.15 for x,y in((-1,-.8),(-.8,-1),(.8,-1),(1,-.8),(1,.8),(.8,1),(-.8,1),(-1,.8),(-1,-.8),(-.8,-1))]
stycke('bo',*ror([(*x,.42) for x in R4],0,6,runda=(0,0)),STAL,3.3); stycke('bo',*ror([(*(c-t_*1.7+v*.1),.32),(*(c+v*.35),.32),(*(c+t_*1.8+v*.15),.26)],6,6),STAL*.9,3.3)
# hälkappan och skaftets krage
skal(.34,(0,-.6,-3.4),(0,-.35,-.94),380,lader)
p,f=vand(*varv([[A([math.sin(a)*r,y,-.6+math.cos(a)*r]) for a in np.arange(20)/20*2*math.pi] for y,r in((5.0,4.9),(5.4,5.5),(6.4,5.7),(7.2,5.3),(7.3,4.6),(5.4,4.4))])); stycke('bo',p,f,LAD*1.15,3.3)

# så stora att de bär honom: uppvikta byxan är 16 bred, och skon ska synas framför och på sidan om den
DEL['bo']=[(P*A([1.3,1,1.17]),F,c,m) for P,F,c,m in DEL['bo']]

# vinterkängorna han hittar (klader.js): vanlig snörkänga
p,f=vand(*varv([sulring(-4.3,-.7),sulring(-4.45,.25),sulring(-5.3,.3),sulring(-5.45,0),sulring(-6.0,0,1),sulring(-7.35,-.1,1),sulring(-7.4,-.5)])); 
stycke('ka',p,f,lambda P:np.where((P[:,1]>-5.38)[:,None],SULA*1.35,SULA*.72),3); stycke('ka',*lock_(sulring(-7.4,-.5),-7.2,False),SULA*.6,3)
# lädret
L=[ror([(0,6,-.6,4.6),(0,2.5,-.8,4.7),(0,-1,-1.1,5.0),(0,-3,-.9,5.0)],10,20),ell((-.2,-2.2,-2.2),(5.0,3.6,4.3),20,14),ror([(0,.3,1.8,4.6),(-.2,-1.6,5.2,4.7),(-.5,-2.9,8.6,4.7),(-.7,-3.6,10.8,4.4)],10,20,.86,(0,1,.35)),ell((-.7,-3.5,10.9),(5.0,2.9,4.2),20,14)]
p,f=voxel(L,.5,6); nn=normaler(p,f); d=np.zeros(len(p))
d+=veck(p,[(-5,-3,7.2),(-.5,1.5,7.6),(4.6,-3,7)],.5,.45)+veck(p,[(-5,-2.5,5.4),(-.3,2.6,5.6),(4.8,-2.5,5.2)],.55,.45)+veck(p,[(5.2,1,-1),(3,.4,-5.5),(-3,.4,-5.5),(-5.2,1,-1)],.6,.35)
p=p+nn*d[:,None]; p[:,1]=np.maximum(p[:,1],-4.6); LY=Yta(p,f); pp,ff=p,f
p,f=glesa(p,f,850); stycke('ka',p,f,SKO,3)
# tåhättan: ett eget skal utanpå, med söm
p,f=snitt(pp+nn*0+normaler(pp,ff)*.34,ff,(0,0,11),(0,.0,1)); ka=np.abs(p[:,2]-11)<1e-3; p,f=glesa(p,f,420,np.where(ka,1,.1)); stycke('ka',p,f,TA,3)
q=pp+normaler(pp,ff)*.3; rand_=[]
for a in np.linspace(-1.75,1.75,19):
    h=Yta(q,ff).ra((-.6+math.sin(a)*12,-3.6+math.cos(a)*12,11),(-math.sin(a),-math.cos(a),0))
    if h is not None: rand_.append((*h,.36))
stycke('ka',*ror(rand_,0,6),TA*.55,3)
# hällappen, kragen, plösen
p,f=vand(*varv([[A([math.sin(a)*r,y+.9*math.cos(a)*0,-.6+math.cos(a)*r]) for a in np.arange(18)/18*2*math.pi] for y,r in((4.6,4.5),(5,5.0),(6,5.15),(6.8,4.8),(6.9,4.2),(5,4))])); stycke('ka',p,f,SKO*1.5,3)
# snörning: kors över plösen och öljetter, det som syns nedanför byxan
def pa(x,z): h=LY.ra((x,14,z+3),(0,-1,-.25)); return h if h is not None else A([x,0,z])
rad=[(2.3,7.1),(2.45,8.6),(2.4,10)]
for i,(x,z) in enumerate(rad):
    for s in(-1,1):
        p=pa(s*x,z); stycke('ka',*ell(p,(.55,.45,.55),8,6),A([.50,.45,.34]),3)
        if i: a=pa(s*rad[i-1][0],rad[i-1][1]); m_=pa(0,(z+rad[i-1][1])/2); b=pa(-s*x,z); stycke('ka',*ror([(*a+A([0,.3,0]),.4),(*m_+A([0,.55+.25*(s>0),0]),.42),(*b+A([0,.3,0]),.4)],7,6),SNORE,3)
a=pa(-rad[0][0],rad[0][1]);b=pa(rad[0][0],rad[0][1]);c=pa(0,rad[0][1]); stycke('ka',*ror([(*a+A([0,.3,0]),.4),(*c+A([0,.6,0]),.42),(*b+A([0,.3,0]),.4)],6,6),SNORE,3)

# lika stor som stöveln
DEL['ka']=[(P*A([1.3,1,1.17]),F,c,m) for P,F,c,m in DEL['ka']]

# hela figuren uppställd i .blend-filen
def uppstall(satt):
    H=17+14.5+6.9; SW=17.5*1.2*.94+8*.4
    satt('torso','Bål',(0,H,0)); satt('head','Huvud',(0,H+59.5,2))
    for s,n in((1,'V'),(-1,'H')):
        u=satt('up','Överarm '+n,(s*SW,H+39.5,-1),(s,1,1),(0,0,0)); u.rotation_euler=(0,-.16*s,0); f=satt('fo','Underarm '+n,(0,-22,0),par=u); f.rotation_euler=(-.25,.0,0); h=satt('ha','Hand '+n,(0,-18,0),(1.4,1.4,1.4),par=f)
        l=satt('th','Lår '+n,(s*10,H,0),(s,1,1)); k=satt('sh','Smalben '+n,(0,-17,0),par=l); satt('bo','Känga '+n,(0,-14.5,0),par=k)
    for i,d in enumerate(('kn','pe','fi')): satt(d,{'kn':'Knytnäve','pe':'Pekande hand','fi':'Långfinger'}[d],(60+i*22,H+30,0),(1.4,1.4,1.4))
_u=uppstall
def uppstall(satt): _u(satt); satt('st','Strumpa',(-70,7.4,0))
BILDER=dict(hel=((0,66,0),430,.5,30,19),bak=((0,66,0),430,2.7,30,19),huvud=((0,96,0),170,.55,10,13),sida=((0,96,0),170,1.5,5,13),nacke=((0,94,0),170,2.6,20,13),hand=((27,26,8),120,.9,15,14),nave=((82,62,0),200,.5,20,20),naveb=((82,62,0),200,2.9,20,20),sko=((8,8,5),150,.7,60,14),strumpa=((-70,10,4),120,-.5,50,18),strumpb=((-70,10,4),120,1.9,30,18))
