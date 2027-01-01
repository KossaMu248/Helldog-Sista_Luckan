# Helveteshundens delar. Läses in av bygg.py, som har alla verktyg. Ögonen, trycket och det han håller i läggs på i gfx.js: ögonhålorna måste sitta kvar vid (±4.7, 3.1, 10.9).
# Ägarens bild är förlagan: nästan svart, rena stora former, få men spetsiga tofsar, flammor i rött, knutna nävar, höga snörkängor. Inga fjäll av tofsar över hela kroppen.
rgb=lambda *c:A(c)/255
# varmare och lite ljusare än förlagan: gatans ljus är blått och mörkt
PALS=rgb(62,54,47); NOS=rgb(84,72,61); TEE=rgb(44,42,42); BYX=rgb(40,38,39); HORN=rgb(158,130,98); BEN=rgb(214,198,164); ROD=rgb(196,44,31); SOMH=rgb(184,168,142); KANGA=rgb(50,46,44); TAH=rgb(138,112,85); SUL=rgb(112,91,69); BAND=rgb(158,31,24); METALL=rgb(178,172,160); KOTT=rgb(96,26,22)
PULS=5.  # mt: rött som pulserar (figur.js). Tiondelarna säger hur långt ut på armen: 5 överarm, 5.2 underarm, 5.4 hand
SKOR='--skor' in sys.argv   # ägaren föreslog utan skor: byxan är söndertrasad nertill och tassarna syns
enh=lambda v:A(v,float)/max(np.linalg.norm(v),1e-9)
def tuva(d,Y,p,flode,l,b,farg,lyft=.25,platt=.45,n=5,s=5,djup=.5,bojd=.0):
    """en hårtofs: roten i ytan, spetsen åt flödets håll. lyft: hur mycket den står ut. bojd: hur mycket den viker ner i spetsen"""
    q,nn=Y.nara(p); f=A(flode,float); f=f-nn*(f@nn); f=enh(f); ut=enh(f+nn*lyft)
    a=q-nn*b*djup; K=[(*a,b),(*(a+ut*l*.3+nn*b*.2),b*.92),(*(a+ut*l*.65+nn*b*.1+A([0,-bojd*l*.3,0])),b*.52),(*(a+ut*l-nn*l*.04+A([0,-bojd*l,0])),b*.04)]
    stycke(d,*ror(K,n,s,platt,nn,(0,0)),farg,2.4)
def pals(l): return PALS*l
def slump(a,b): return float(rng.uniform(a,b))
def rem(d,Y,L,b,farg,lyft=.14,n=14,taggig=.25,mt=3.3):
    """en rem eller rispa som ligger på ytan, spetsig i båda ändar. b: halva bredden"""
    C=kurva(L,n); T=np.gradient(C,axis=0); R=[]
    for i,(c,t) in enumerate(zip(C,T)):
        q,nn=Y.nara(c); s=enh(np.cross(t,nn)); w=b*max(math.sin((i+.0)/(n-1)*math.pi),0)**.55*(1+slump(-taggig,taggig))
        for x in(-1,0,1):
            p,m=Y.nara(q+s*x*max(w,.02)); R.append(p+m*(lyft+(.06 if x==0 else 0)))
    F=[]
    for i in range(n-1):
        for j in(0,1): a=i*3+j; F+=[[a,a+1,a+4],[a,a+4,a+3]]
    P=A(R);F=A(F); 
    if (normaler(P,F)[n//2*3+1]@Y.nara(P[n//2*3+1])[1])<0: F=F[:,::-1]
    stycke(d,P,F,farg,mt)
def flamma(d,Y,pk,b,mt=3.3,farg=None,lyft=.16,n=12):
    """en spetsig tunga som ligger på ytan: bredast en tredjedel in, vass i båda ändar"""
    C=kurva(pk,n); T=np.gradient(C,axis=0); R=[]
    for i,(c,t) in enumerate(zip(C,T)):
        q,nn=Y.nara(c); s=enh(np.cross(t,nn)); u=i/(n-1); w=b*max(math.sin(u**.62*math.pi),0)**.85
        for x in(-1,-.4,.4,1): p_,m=Y.nara(q+s*x*max(w,.02)); R.append(p_+m*lyft)
    F=[]
    for i in range(n-1):
        for j in range(3): a=i*4+j; F+=[[a,a+1,a+5],[a,a+5,a+4]]
    P=A(R);F=A(F)
    if normaler(P,F)[n//2*4+1]@Y.nara(P[n//2*4+1])[1]<0: F=F[:,::-1]
    stycke(d,P,F,ROD if farg is None else farg,mt)
def blixt(d,Y,cyl_,gr,mt):
    """flera tungor: gr = [(bredd, (vinkel, höjd), ...), ...] på en arm eller ett ben"""
    for b,*pk in gr: flamma(d,Y,[cyl_(Y,v,y) for v,y in pk],b,mt)
def somm(d,Y,pk,r=.3,farg=None,n=14,mt=.3,slut=False):
    """söm som följer ytan"""
    if slut: pk=list(pk)+[pk[0]]; n=max(n,40)
    C=kurva(pk,n); T=np.gradient(C,axis=0); R=[]                                          # en platt remsa: rör får tuschkant på båda sidor och blir streckade
    if slut: T[0]=T[-1]=C[1]-C[-2]
    for c,t in zip(C,T):
        q,nn=Y.nara(c); b=enh(np.cross(t,nn))
        for x in(-1,0,1): p_,m=Y.nara(q+b*x*r); R.append(p_+m*(.13+(.05 if x==0 else 0)))
    F=[]
    for i in range(n-1):
        for j in(0,1): a=i*3+j; F+=[[a,a+1,a+4],[a,a+4,a+3]]
    P=A(R);F=A(F)
    if normaler(P,F)[n//2*3+1]@Y.nara(P[n//2*3+1])[1]<0: F=F[:,::-1]
    stycke(d,P,F,BYX*.45 if farg is None else farg,mt)
def tand(d,p,r,l,rikt,boj=(0,0,0),s=6):
    a=A(p,float); e=enh(rikt); b=A(boj,float); stycke(d,*ror([(*(a-e*.8),r*.92),(*(a+e*l*.35+b*.25),r),(*(a+e*l*.72+b*.7),r*.62),(*(a+e*l+b),r*.06)],6,s,.85,None,(0,0)),lambda P:mix(BEN*A([.72,.6,.42]),BEN,sm(0,l*.45,(P-a)@e)),3.3)
# ================= HUVUDET =================
P,F,_,_=BAS['head']; N=normaler(P,F); d=np.zeros(len(P))
for q in(-1,1):
    d+=bula(P,(q*4.6,7.1,10.8),(3.4,1.4,2.6),1.9)+bula(P,(q*2.6,5.3,12.4),(1.6,1.2,2),.9)+bula(P,(q*3.3,-3.9,20.5),(1.5,1.6,2.8),.75)+bula(P,(q*7.4,-.4,8.2),(2.2,1.6,3),.6)   # ögonbryn, läppen över hörntanden, kindben
    d+=bula(P,(q*6.6,-3.2,12),(1.6,2,3),-.5)+bula(P,(q*8.5,-7.5,2),(2.5,3,4),.7)
    for a in range(4): z=20.6-a*2.1; d+=veck(P,[(q*.5,2.1+a*.45,z+.6),(q*2.5,1.3+a*.5,z-.2),(q*4.1,-1.0+a*.3,z-1.2)],.48,.62)          # morrveck på nosen
    d+=veck(P,[(q*1.9,3.4,13.5),(q*1.6,5.5,12.3),(q*2.4,7.6,10.8)],.45,.6)
d+=veck(P,[(0,3.6,16),(0,5.6,13),(0,9,10)],.6,.45)
P=P+N*d[:,None]; m=(P[:,2]>21)[:,None]; P=np.where(m,A([0,-.4,21])+(P-A([0,-.4,21]))*A([.72,.72,.62]),P); P=mjuka(P,F,3,sm(18,21,P[:,2])); nos=sm(6,13,P[:,2]); P,F=glesa(P,F,2300,.15+.75*nos); HY=Yta(P,F)
def huvfarg(P):
    k=np.abs(P[:,0]); c=mix(PALS,NOS,sm(9,15,P[:,2])*sm(6,2,P[:,1])); c=mix(c,PALS*.35,sm(4.2,2.0,np.linalg.norm((P-np.c_[np.sign(P[:,0])*4.9,np.full(len(P),3.1),np.full(len(P),11.0)])/A([1.1,.85,1]),axis=1)))
    return mix(c,KOTT,sm(-5.6,-6.8,P[:,1])*sm(6,9,P[:,2]))
stycke('head',P,F,huvfarg,2.4)
# nosen
p,f=voxel([ell((0,0,23.6),(3.5,2.5,2.5)),ell((0,1.1,22.6),(3.1,2,2.6)),*[ell((q*1.95,-.4,23.9),(1.4,1.55,1.7)) for q in(-1,1)],ell((0,-2.2,23.4),(1.0,1.9,1.6))],.3,4)
nn=normaler(p,f); dd=np.zeros(len(p))
for q in(-1,1): dd+=bula(p,(q*1.75,-.5,25.9),(.85,.75,1.1),-1.15)+veck(p,[(q*2.3,-.9,25.2),(q*3.3,-.5,24),(q*3.7,.3,22.8)],.3,.4)
dd+=veck(p,[(0,.6,26),(0,-1.5,25.8),(0,-3.6,24.4)],.3,.5); p=p+nn*dd[:,None]; p,f=glesa(p,f,420)
stycke('head',p,f,lambda P:mix(rgb(20,18,18),rgb(4,4,4),sm(1.5,.9,np.linalg.norm((np.abs(P)-A([1.75,.5,25.4]))/A([1,1,1.4]),axis=1)*(P[:,1]<.4)+9*(P[:,1]>=.4))),3.3)
# tandköttet och tänderna i överkäken
def kak(z,y):
    h=HY.ra((40,y,z),(-1,0,0)); return h[0] if h is not None else 2.
zz=np.linspace(7.5,20.5,9); sida=[(kak(z,-5.7)-.25,-5.85-.02*(z-7),z) for z in zz]; BAGE=sida+[(2.6,-6.3,22.3),(0,-6.4,23.0)]
BAGE=BAGE+[(-x,y,z) for x,y,z in BAGE[-2::-1]]
stycke('head',*ror([(*p,.8) for p in BAGE],40,7,1.),KOTT,3.3); stycke('head',*ror([(p[0]*1.06,p[1]+.75,p[2]+.2,1.0) for p in BAGE],40,7,1.),NOS*.72,2.4)
for q in(-1,1):
    tand('head',(q*2.9,-6.4,21.9),1.25,3.7,(q*.1,-1,.12),(0,-.1,-.7),8)
    for i,x in enumerate((.65,1.75)): tand('head',(q*x,-6.5,22.9-.2*i),.66,1.7+.3*i,(0,-1,.1))
    for i in range(5): z=18.6-i*2.3; x=np.interp(z,zz,[s[0] for s in sida]); tand('head',(q*(x-.1),-6.2,z),1.2-.05*i,[2.5,2.0,2.9,2.2,1.9][i],(q*.08,-1,0),(0,0,-.4))
# hornen: räfflade, böjda ut och upp, mörka i fårorna och i spetsen
for q in(-1,1):
    K=kurva([(6.6,8.2,.2,5.0),(8.8,15,-1.2,4.7),(13,19.6,-1.2,4.1),(18.2,20.4,0,3.3),(22.4,18.9,1.4,2.3),(25.2,19.6,2.2,1.35),(26.8,22.4,2.5,.12)],44); u=np.arange(44)/43; K[:,0]*=q; K[:,3]*=.92
    K[:,3]*=1+.05*np.sin(np.minimum(u,.45)/.45*math.pi*9)*(u<.45)                       # några få ringar närmast huvudet
    def hf(P,K=K,u=u): i=np.argmin(((P[:,None,:]-K[None,:,:3])**2).sum(2),axis=1); t=u[i]; return mix(mix(HORN*.62,HORN*1.08,sm(.0,.42,t)),HORN*.5,sm(.72,1.,t))
    stycke('head',*ror(K,0,10,1.,None,(0,0)),hf,3.3)
# öronen: spetsiga, kupade, med ett jack i kanten
for q in(-1,1):
    rot,spets,bred=A([8.6,6.2,-3.6]),A([17.8,11.2,-7.6]),A([-.25,.85,.5]); bred=enh(bred); led=enh(spets-rot); ut=enh(np.cross(led,bred)); ut=ut if ut[2]>0 else -ut
    def ora(dj,sk):
        R=[]
        for i in range(10):
            t=i/9; w=4.7*math.sin(min(1,t*.72+.3)*math.pi)**.75*(1-t**3) ; c=rot+(spets-rot)*t+A([0,-1,0])*math.sin(t*math.pi)*.6
            for j in range(7):
                v=j/6*2-1; W_=w*sk*(1-(.45 if i==5 and j==0 else 0)-(.3 if i==6 and j==0 else 0)); R.append(c+bred*v*W_+ut*((v*v*1.5-.9)*w*.42+dj))
        F=[]
        for i in range(9):
            for j in range(6): a=i*7+j; F+=[[a,a+1,a+8],[a,a+8,a+7]]
        P=A(R); P[:,0]*=q; return P,A(F)
    for dj,sk,farg,vn in((.0,1.,PALS*.95,-1),(.28,.86,rgb(104,34,28),1)):
        P,F=ora(dj,sk); N_=normaler(P,F); ri=(ut*A([q,1,1]))*vn
        if (N_.mean(0)@ri)<0: F=F[:,::-1]
        stycke('head',P,F,farg,2.4)
    for i in range(4): t=i*.08; tuva('head',HY,(rot+(spets-rot)*t)*A([q,1,1])+A([0,(-2.5,2.5,-1,1)[i],(0,1,2,0)[i]]),(q*.8,.15,-.5),5.,1.7,PALS*slump(.85,1.15),.45)
# ögonlocken: tunga, sneda in mot nosen, så att ögonen (gjorda i gfx.js) blir smala och arga
for q in(-1,1):
    for r_,pl,ri in((A([2.75,1.95,2.15]),(q*4.7,3.2,11),(-q*.5,1,0)),(A([2.65,1.8,2.0]),(q*4.7,2.15,11),(q*.16,-1,0))):
        p,f=snitt(*ell((q*4.75,3.05,10.75),r_,18,12),pl,ri); stycke('head',p,f,PALS*.42,2.4)
# pälsen: slät kropp, bara spetsiga tofsar i kanterna
def falt(d,Y,pk,flode,l,b,lj,lyft,**k):
    for p in pk: tuva(d,Y,p,flode(A(p)),l*slump(.8,1.2),b*slump(.9,1.1),PALS*slump(*lj),lyft,**k)
for q in(-1,1):
    falt('head',HY,[(q*11,7,-2),(q*11,3.5,-.5),(q*11,0,1),(q*11,-3.5,2.5),(q*10,-7,3.5),(q*9,-10,3.5)],lambda p:(q*.55,-.45,-.75),7.5,2.3,(.9,1.2),.42)   # polisongen
    falt('head',HY,[(q*11,5.5,-6),(q*11,1.5,-5),(q*11,-2.5,-4),(q*10,-6.5,-3),(q*9,-10.5,-2)],lambda p:(q*.45,-.5,-.8),8,2.5,(.8,1.1),.42)
falt('head',HY,[(x,y,-14) for y,X_ in((9,(-4,0,4)),(5,(-6,-2,2,6)),(1,(-7,-3,1,5)),(-3.5,(-6,-2,2,6)),(-8,(-4,0,4))) for x in X_],lambda p:(p[0]*.05,-.9,-.5),8.5,2.6,(.8,1.15),.55)
for x,z,l in((0,5.5,8.5),(-2.2,3,7),(2.1,2.2,7.5),(-.6,-1.5,8),(1.6,-4.5,7.5),(-1.8,-6.5,7.5)): tuva('head',HY,(x,14,z),(x*.06,.55,-1),l,2.1,PALS*slump(.85,1.15),.75)   # kammen
# krigsmålningen
for q in(-1,1):
    flamma('head',HY,[(q*2.3,6.6,13.4),(q*4.2,8.8,11.4),(q*6.3,11.4,8.6)],1.25)
    flamma('head',HY,[(q*6.2,.2,13.5),(q*7.6,-1.3,11),(q*8.9,-1.9,8.6)],.7)
    flamma('head',HY,[(q*9.4,-.6,8),(q*9.8,1.6,5.6),(q*10.4,3.6,2.6)],1.); flamma('head',HY,[(q*9.3,-.4,8),(q*9.9,-2.2,5.6),(q*9.6,-6.2,4.8)],.9)
# ================= UNDERKÄKEN =================
P,F,_,_=BAS['jaw']; N=normaler(P,F); P[:,1]=np.where(P[:,1]<-8.5,-8.5+(P[:,1]+8.5)*.68,P[:,1]); P,F=glesa(P,F,620); JY=Yta(P,F)
stycke('jaw',P,F,lambda P:mix(PALS*.95,KOTT*.8,sm(-7.2,-5.9,P[:,1])),2.4)
def jk(z): h=JY.ra((30,-7.2,z),(-1,0,0)); return h[0] if h is not None else 2.5
jz=np.linspace(6.5,18.5,7); JB=[(jk(z)-.35,-6.1,z) for z in jz]+[(2.4,-6.3,21.2),(0,-6.4,22.3)]; JB=JB+[(-x,y,z) for x,y,z in JB[-2::-1]]
stycke('jaw',*ror([(*p,.95) for p in JB],34,7),KOTT,3.3); stycke('jaw',*ror([(p[0]*1.06,p[1]-.8,p[2]+.15,.95) for p in JB],34,7),NOS*.72,2.4)
for q in(-1,1):
    tand('jaw',(q*2.0,-6.1,21.3),1.2,4.2,(q*.16,1,.12),(0,.1,-.6),8); tand('jaw',(q*.7,-6.2,22),.55,1.7,(0,1,.1))
    for i in range(4): z=17-i*2.5; tand('jaw',(q*(np.interp(z,jz,[s[0] for s in JB[:7]])-.5),-6.1,z),1.05,[2.0,2.5,2.0,1.8][i],(0,1,0),(0,0,-.3))
p,f=ror([(0,-6.6,4,2.6),(0,-5.4,9,3.0),(0,-5.5,14,2.9),(0,-5.9,17.6,2.2),(0,-6.1,19.4,1.2)],14,12,.42,(0,1,0)); nn=normaler(p,f); p=p+nn*veck(p,[(0,-4,5),(0,-4,11),(0,-4.9,18.5)],.5,.5)[:,None]; stycke('jaw',p,f,hx('#8e2c28'),3.3)
for x in(-2.4,0,2.4): tuva('jaw',JY,(x,-14,15.5-abs(x)),(x*.08,-.8,-.7),4.2,1.6,PALS*slump(.9,1.1),.5)
for q in(-1,1):
    for i in range(2): tuva('jaw',JY,(q*6,-10.5,8-i*4),(q*.3,-.6,-.9),6,2.1,PALS*slump(.85,1.1),.4)
# ================= BÅLEN: tröja, hals, halsband, bälte =================
P,F,_,_=BAS['torso']; TY0=Yta(P,F); N=normaler(P,F); d=np.zeros(len(P)); T=lambda v,y:TY0.runt((0,1),v,y)
for q in(-1,1):
    for L,b,dj in(([(1.25,40),(1.0,34),(.62,27),(.2,25.4)],1.3,1.5),([(1.35,35),(1.15,28),(.9,22)],1.1,1.),([(1.5,29),(1.3,21),(1.05,15)],1.1,1.),([(1.9,40),(2.3,33),(2.7,29)],1.3,1.4),([(1.8,31),(2.15,23),(2.6,19)],1.2,1.2),
      ([(.5,13),(.95,11),(1.4,13)],1.,1.),([(.7,7.5),(1.15,6),(1.6,7.6)],.9,1.),([(1.7,10),(2.2,8.4),(2.8,10.5)],1.,1.),([(1.8,4.5),(2.4,3.4),(3,5)],.9,.9)): d+=veck(P,[T(q*v,y) for v,y in L],b,dj)
    d+=bula(P,T(q*2.5,39),(7,6,5),.8)
d+=veck(P,[T(3.14,48),T(3.1,38),T(3.14,26),T(3.18,14)],1.5,1.3)
fr=(P[:,2]>4)&(np.abs(P[:,0])<16.5)&(P[:,1]>8)&(P[:,1]<41); d=np.where(fr,np.minimum(d,0)*.7,d); P=P+N*d[:,None]
p,f=snitt(P,F,(0,-.5,0),(0,1,0)); p,f=snitt(p,f,(0,52.2,4.7),(0,-math.cos(.42),-math.sin(.42))); p,f=glesa(p,f,3000,.2+.7*sm(.1,.7,np.linalg.norm(p-mjuka(p,f,6),axis=1)*3)); TY=Yta(p,f); stycke('torso',p,f,TEE,.3)
p,f=snitt(P,F,(0,1.5,0),(0,-1,0)); p,f=glesa(p,f,520); stycke('torso',p,f,BYX*.9,4.3)
LT=BAS['th'][0]*A([1,1,1]); LT[:,2]*=np.where(LT[:,2]<0,1-.12*sm(-9,-3,LT[:,1]),1); LAR=Yta(*ihop([(P,F),(LT+A([11,0,0]),BAS['th'][1]),(LT*A([-1,1,1])-A([11,0,0]),BAS['th'][1][:,::-1])]))
def kant(d,Y,c,ys,farg,n,mt,tagg=None):
    """band runt kroppen: ys = [(höjd, utanför ytan, höjd att mäta vid)]"""
    R=[]
    for y,ut,ym in ys:
        R.append([])
        for i in range(n):
            a=i/n*2*math.pi; v=A([math.sin(a),0,math.cos(a)]); q=max((Y.runt(c,a,h) for h in np.atleast_1d(ym)),key=lambda q:(q-A([c[0],q[1],c[1]]))@v); q=q+v*ut; q[1]=y+(tagg[i] if tagg is not None and y<1 else 0); R[-1].append(q)
    p,f=vand(*varv(R)); stycke(d,p,f,farg,mt)
kant('torso',LAR,(0,1),[(5.6,-.6,5),(5.2,.35,(5,3)),(3.4,.95,(4,1)),(1.2,1.15,(3,-1)),(-.9,1.0,(2,-2)),(-1.6,.2,(1,-2)),(-1.2,-1.2,(1,-2))],TEE*.96,40,.3)                # nederkanten: en rejäl vikt fåll
PY=Yta(P,F); somm('torso',PY,[(0,-2,20),(0,-6,16),(0,-10,10)],.3)                         # gylfen
# raglansömmarna
for q in(-1,1):
    for s_ in(1,-1):
        L=[]
        for y in np.linspace(49.5,37,9):
            x=q*(10.5+(50.5-y)*.92); h=(TY.ra((x,y,s_*60),(0,0,-s_)) if s_>0 else TY.ra((x,y,s_*60),(0,0,-s_))); 
            if h is not None: L.append(h)
        if len(L)>3: somm('torso',TY,L,.8,SOMH,18)
# halsen och kragen av päls
HALS=voxel([ror([(0,45,0,12.2),(0,52,3.2,11.6),(0,60,8,10.6)],8,22)],.9,3); hp,hf_=glesa(*HALS,420); HAY=Yta(*HALS); stycke('torso',hp,hf_,PALS*.7,2.4)
LU=.42
def halsp(a,r,dy): y,z=dy,math.cos(a)*r; return A([math.sin(a)*r,53+y*math.cos(LU)-z*math.sin(LU),5+y*math.sin(LU)+z*math.cos(LU)])
for lag,(dy,r,l) in enumerate(((6.5,12,8),(4.0,12.6,7.5))):                                        # raggen ovanför halsbandet, mest bak
    for i in range(14):
        a=(i+.5*lag)/14*6.283; v=A([math.sin(a),0,math.cos(a)]); bak=.5-.5*v[2]; tuva('torso',HAY,halsp(a,r,dy),(v[0]*.5,-1,v[2]*.5-.2),l*(.6+.6*bak)*slump(.85,1.15),2.5,PALS*slump(.82,1.12),.22+.4*bak)
# halsbandet: tjockt läder, sömmar, nitar och en ring fram
p,f=vand(*varv([[halsp(a,r,y) for a in np.arange(40)/40*6.2832] for y,r in((-1.8,13.4),(-2,14.7),(-1.5,15.2),(0,15.35),(1.5,15.2),(2,14.7),(1.8,13.4))])); stycke('torso',p,f,BAND,3.3)
for i in range(10):
    a=(i+.5)/10*6.283; c,ut_=halsp(a,15.1,0),enh(halsp(a,20,0)-halsp(a,10,0)); stycke('torso',*ror([(*c,1.5),(*(c+ut_*.55),1.35)],0,8,1.,None,(0,1)),METALL*.6,3.3); stycke('torso',*ror([(*(c+ut_*.4),1.05),(*(c+ut_*1.9),.7),(*(c+ut_*3.6),.05)],0,7,1.,None,(0,0)),METALL,3.3)
somm('torso',TY,[halsp(a,16.6,-3.6) for a in np.linspace(0,6.2832,25)[:-1]],.34,TEE*.5,40,.3,True)          # halsringningens söm
# ================= ARMARNA =================
CY=lambda Y,v,y:Y.runt((0,0),v,y)
def muskel(P,F,L):
    N=normaler(P,F); return P+N*sum(bula(P,c,r_,h) for c,r_,h in L)[:,None]
P,F,_,_=BAS['up']; P=muskel(P*A([1.03,1,1.03]),F,[((0,-18,8),(5,5,4),1.9),((0,-16,-8),(6,6,4),1.5),((8,-4,0),(4,6,7),.9)]); UY0=Yta(P,F); N=normaler(P,F); d=np.zeros(len(P))
for L,b,dj in(([(-1,4),(-.2,0),(.7,-2)],1.2,.9),([(2.2,4),(3,-1),(3.8,-3)],1.2,.9),([(-1.7,-5),(-.8,-8),(.2,-8.6)],1.,.8),([(1.5,-5),(2.5,-8),(3.5,-7)],1.,.8)): d+=veck(P,[CY(UY0,v,y) for v,y in L],b,dj)
d+=(P[:,1]<-13)*veck(P,[CY(UY0,1.45,-13),CY(UY0,1.3,-18),CY(UY0,1.35,-25)],.9,.9)
P=P+N*d[:,None]; p,f=snitt(P,F,(0,-12.3,0),(0,1,0)); p,f=glesa(p,f,620); SY=Yta(p,f); stycke('up',p,f,TEE,.3)
p,f=snitt(P,F,(0,-11,0),(0,-1,0)); p,f=glesa(p,f,520); UY=Yta(p,f); stycke('up',p,f,PALS,2.4)
RK=lambda y,ut,am=24:[CY(UY0,a,y)+A([math.sin(a),0,math.cos(a)])*ut for a in np.arange(am)/am*6.2832]
p,f=vand(*varv([RK(-10.8,-.4),RK(-11.2,.55),RK(-12,.75),RK(-12.9,.75),RK(-13.3,.45),RK(-13.1,-.5)])); stycke('up',p,f,SOMH,3.3)          # den ljusa kanten på ärmen
somm('up',SY,[CY(SY,-.62,-1),CY(SY,-.3,-6),CY(SY,-.02,-11.5)],.8,SOMH,14,.3)                          # raglansömmen går vidare ner till kanten
blixt('up',UY,CY,[(1.25,(.95,-14.2),(1.15,-17.5),(.8,-22.5)),(.95,(.9,-18),(.62,-19.5),(.45,-23.5)),(.8,(1.25,-15),(1.6,-17.5),(1.75,-21))],PULS)
P,F,_,_=BAS['fo']; P=P*A([1.08,1,1.08]); P=muskel(P,F,[((6.5,-6,2),(4,6,6),1.9),((-6.5,-7,1),(4,6,6),1.2),((0,-5,7),(5,5,4),.7)]); w_=sm(-9,-17,P[:,1]); P[:,[0,2]]*=(1+.06*w_)[:,None]
N=normaler(P,F); Y0=Yta(P,F); d=veck(P,[CY(Y0,.75,-1),CY(Y0,.3,-7),CY(Y0,.1,-15)],.8,.7)+veck(P,[CY(Y0,-.7,-2),CY(Y0,-.5,-8),CY(Y0,-.4,-14)],.8,.6)
P=P+N*d[:,None]; p,f=glesa(P,F,720); FY=Yta(p,f); stycke('fo',p,f,PALS,2.4)
for a,y,l in((1.9,-1.5,7.5),(2.3,-.5,8),(1.7,-5.5,7),(2.15,-5,7.5),(1.85,-9.5,6.5),(2.6,-3.5,7)): tuva('fo',FY,CY(FY,a,y),(math.sin(a)*.5,.15 if y>-3 else -.1,math.cos(a)*.5-.2),l,2.2,PALS*slump(.85,1.1),.75)      # taggig päls på armbågen
blixt('fo',FY,CY,[(1.5,(.55,-17.5),(.62,-11),(.25,-3.5)),(1.2,(.68,-13),(1.05,-9.5),(1.3,-4.5)),(.9,(.35,-9.5),(.0,-6.8),(-.15,-3)),(1.,(1.25,-18),(1.4,-13.5),(1.65,-9)),(.8,(-.85,-15.5),(-.75,-11.5),(-1.0,-7.5))],PULS+.2)
# näven: knuten, handryggen fram (+z), tummen åt -x
X=[-5.0,-1.7,1.65,4.9]; B_=[ell((0,-5.2,.9),(7.0,6.0,5.2),20,14),ror([(0,2,0,6.6),(0,-3,.4,6.8)],4,14)]+[ell((x,-9.2,3.3),(2.35,2.3,2.5),12,8) for x in X]+[ell((-5.2,-4.8,0),(2.9,3.9,3.4),12,8)]
p,f=voxel(B_,.55,4); n_=normaler(p,f); d=sum(veck(p,[(x,-4.5,6),(x,-7.5,6),(x,-10,5)],.5,.5) for x in(-3.3,0,3.3)); p=p+n_*d[:,None]; p,f=glesa(p,f,460); HAY2=Yta(p,f); stycke('ha',p,f,PALS*1.03,2.4)
for i,x in enumerate(X):
    l=(0,.5,.3,-.5)[i]; K=[(x*.96,-7.8,2.9,2.0),(x,-10.2-l*.5,4.2,2.3),(x*1.01,-13.2-l,3.0,2.2),(x*1.01,-13.9-l,-.4,2.05),(x*1.0,-11.4,-3.0,1.85),(x*.98,-8.6,-2.9,1.6)]
    p,f=ror(K,13,9,.97); FI=Yta(p,f); stycke('ha',p,f,lambda P:mix(PALS*1.05,PALS*.72,sm(1.5,-2.5,P[:,2])),2.4)
    alla=Yta(*ihop([(p,f),(HAY2_p:=A(DEL['ha'][0][0]),DEL['ha'][0][1])])); flamma('ha',alla,[(x*1.02,-13.6-l,6.5),(x*1.0,-10.5,11),(x*.9,-4.2+(.9,-.9,.2,1.2)[i],11)],1.9,PULS+.4,None,.42); flamma('ha',FI,[(x*1.01,-12.6-l,-6),(x*1.0,-10.6,-7),(x*.99,-8.2,-6.5)],.95,PULS+.4,None,.2)
p,f=ror([(-5.4,-3.6,1.6,2.5),(-7.3,-7,2.2,2.3),(-6.6,-10.6,1.2,2.05),(-3.6,-12.2,-2.4,1.9),(-1.2,-12.1,-3.9,1.65)],11,9); stycke('ha',p,f,PALS*1.02,2.4); flamma('ha',Yta(p,f),[(-8.5,-9.6,3.6),(-9,-7.2,4),(-7,-4,5)],.95,PULS+.4,None,.2)
# handryggen ska peka utåt när armen hänger, med tummen fram: vänd i djupled
DEL['ha']=[(P*A([1,1,-1]),F[:,::-1],c,m) for P,F,c,m in DEL['ha']]
# ================= BENEN (+x är utsidan) =================
def ben(namn,VE,antal,kap,just=None):
    P,F,_,_=BAS[namn]; P=P.copy(); 
    if just: P=just(P)
    Y=Yta(P,F); N=normaler(P,F); d=np.zeros(len(P))
    for L,b,dj in VE: d+=veck(P,[CY(Y,v,y) for v,y in L],b,dj)
    P=P+N*d[:,None]; 
    if kap: P,F=snitt(P,F,(0,kap,0),(0,1,0))
    p,f=glesa(P,F,antal,.3+.6*sm(.1,.7,np.linalg.norm(P-mjuka(P,F,6),axis=1)*3)); stycke(namn,p,f,lambda P:mix(BYX,BYX*1.18,sm(2,7,P[:,2])*sm(7,2,np.abs(P[:,0]))*.6),4.3); return Yta(p,f)
def lar(P): P[:,2]*=np.where(P[:,2]<0,1-.12*sm(-9,-3,P[:,1]),1); return P
Y=ben('th',[([(-1,-3),(-.2,-6),(.8,-5.5)],1.1,1.),([(-1.2,-10),(-.3,-13),(.7,-13)],1.1,1.),([(-1.3,-19),(0,-17.6),(1.3,-19.2)],1.,1.3),([(-1.2,-24.5),(.1,-25.8),(1.2,-24)],1.,1.4),([(2.1,-9),(3.1,-12),(4.2,-10)],1.2,1.),([(2,-19),(3.14,-21),(4.3,-19)],1.1,1.3),([(2.1,-25),(3.14,-26.5),(4.2,-25)],1.,1.3)],900,None,lar)
somm('th',Y,[CY(Y,math.pi/2,y) for y in(3,-8,-18,-27)]); somm('th',Y,[CY(Y,.35,2),CY(Y,.75,-4),CY(Y,1.45,-6.5)],.34)     # sidsöm och ficka
somm('th',Y,[CY(Y,a*.72,-22.5+b*5.2) for a,b in((-1,0),(-.72,.75),(0,1.05),(.72,.75),(1,0),(.8,-.7))],.26)                      # knälappen
def smal(P): P[:,[0,2]]*=(1+.05*sm(-6,-9,P[:,1])-(.27 if SKOR else .04)*sm(-8.5,-12.5,P[:,1]))[:,None]; return P
Y=ben('sh',[([(-1.2,-1),(0,-2.8),(1.2,-1.2)],1.,1.1),([(2,-1),(3.14,-2.4),(4.2,-.8)],1.,1.2),([(-1.4,-6.5),(-.3,-8.4),(.9,-7.4)],1.,1.1),([(1.3,-5),(2.4,-7.4),(3.6,-6.6)],1.,1.1),([(-1.3,-11.4),(0,-12.6),(1.5,-11.2)],.9,1.3),([(1.9,-11),(3.1,-12.6),(4.4,-11)],.9,1.3),([(-1.5,-15),(0,-16.2),(1.5,-15)],.9,1.2),([(1.8,-15),(3.1,-16.4),(4.4,-15)],.9,1.2)],900,-14.5,smal)
somm('sh',Y,[CY(Y,math.pi/2,y) for y in(3,-4,-12)])
blixt('sh',Y,CY,[(1.35,(.75,-13),(.95,-8.5),(.62,-2.5)),(1.,(.9,-10),(1.25,-8),(1.4,-4.2)),(.95,(.35,-13.2),(.55,-10.5),(.3,-7.5)),(.9,(-.75,-13),(-.6,-10.5),(-.85,-7.6))],3.3)
# ================= fötterna: bara tassar, eller kängor med --skor
exec(compile(open(f'{HAR}/hund_{"kangor" if SKOR else "tassar"}.py',encoding='utf-8').read(),'fot','exec'))
# nosen kortare och bredare, som på förlagan. Görs sist så att allt på den följer med
def kort(P): P=P.copy(); t=sm(12,20,P[:,2]); P[:,0]*=1+.14*t; P[:,1]=P[:,1]*(1+.08*t); P[:,2]=np.where(P[:,2]>12,12+(P[:,2]-12)*.82,P[:,2]); return P
for d in('head','jaw'): DEL[d]=[(kort(P),F,c,m) for P,F,c,m in DEL[d]]
# ================= uppställd =================
def uppstall(satt):
    H=26+17+20.2
    satt('torso','Bål',(0,H,0)); h=satt('head','Huvud',(0,H+66,13)); satt('jaw','Käke',(0,-1.2,0),par=h).rotation_euler=(.12,0,0)
    for s,n in((1,'V'),(-1,'H')):
        u=satt('up','Överarm '+n,(s*27,H+42,-2),(s,1,1)); u.rotation_euler=(0,-.12*s,0); f=satt('fo','Underarm '+n,(0,-24,0),par=u); f.rotation_euler=(-.25,0,0); satt('ha','Tass '+n,(0,-19,0),(-1,1,1),par=f)
        l=satt('th','Lår '+n,(s*11,H,0),(s,1,1)); k=satt('sh','Smalben '+n,(0,-26,0),par=l); satt('bo','Känga '+n,(0,-17,0),par=k)
BILDER=dict(hel=((0,78,0),520,.5,40,20),bak=((0,78,0),520,2.7,60,20),huvud=((0,128,14),260,.6,25,14),fram=((0,128,14),260,0,5,14),sida=((0,128,14),260,1.5,10,14),arm=((34,62,4),200,.5,15,17),sko=((12,16,8),200,.7,80,15),mage=((0,80,0),300,.2,20,15),nave=((30,38,6),150,0,10,14),naveb=((30,38,6),150,-1.5,10,14),navec=((30,38,6),150,1.5,10,14))
