# Mossan på den gamla luckan i skogen: kuddar som har vuxit ihop på taket, trådar som hänger över kanten, ormbunkar, sporstjälkar och löv, och det som klättrar upp för disken.
# Läses in av bygg.py (behöver ingen grundform). Används av skogen.js (MOSDEL). tak: takets egna mått (164 x 5 x 80, mitten på 0). disk: luckans mått, framsidan på z 30.
exec(compile(open(f'{HAR}/delat.py',encoding='utf-8').read(),f'{HAR}/delat.py','exec'))
rng=np.random.default_rng(31); DJUP=A([.07,.10,.035]); GRON=A([.19,.26,.08]); LJUS=A([.38,.45,.14]); GUL=A([.56,.53,.20]); BRUN=A([.33,.24,.12])
br=lambda P,f,s=0.:np.sin(P[:,0]*f+s)*np.sin(P[:,1]*f*1.17+1.3+s*2)*np.sin(P[:,2]*f*.93+.7-s)
def brus(P,f,s=0.): return br(P,f,s)+.6*br(P@A([[.8,.36,-.48],[-.6,.48,-.64],[0,.8,.6]]),f*1.9,s+2)
def farg(P,F,topp=(0,1,0)):
    """mörk i vecken, grön på sidorna och gulgrön i topparna. Fläckar av torr mossa"""
    N=normaler(P,A(F)); S_=mjuka(P,F,10); h=((P-S_)*N).sum(1); c=mix(DJUP,GRON,sm(-.75,.15,h)); c=mix(c,LJUS,sm(.0,.95,h+.35*(N@A(topp))-.1)); c=mix(c,GUL,.55*sm(.5,1.1,brus(P,.085,3))); c=mix(c,BRUN,.6*sm(.65,1.1,brus(P,.11,9)))
    return np.clip(c*(1+.20*rng.uniform(-1,1,len(P)))[:,None],0,1)
def matta(d,L,cell,antal,topp=(0,1,0),ludd=1.,blad=9000,stor=1.):
    """kuddarna blir ett enda skinn, och ytan får mossans täta ludd"""
    P,F=voxel(L,cell,2); N=normaler(P,F); P=P+N*(brus(P,.42)*.75+brus(P,1.25,4)*.62+rng.uniform(-.35,.5,len(P)))[:,None]*ludd; P,F=glesa(P,F,antal); C=farg(P,F,topp); stycke(d,P,F,C*.8,.3); barr(d+'_l',P,A(F),C,topp,blad,stor); return Yta(P,F)
def barr(d,P,F,C,topp,antal,stor):
    """mossans små blad: korta spetsar åt alla håll, tätast där man ser dem. Egen del (_l), som ritas utan tuschlinje"""
    a,b,c=P[F[:,0]],P[F[:,1]],P[F[:,2]]; n=np.cross(b-a,c-a); ar=np.linalg.norm(n,axis=1); n=n/np.maximum(ar,1e-9)[:,None]; w=ar*np.clip(.55+(n@enh(topp))+.5*n[:,2],0.02,1.5); i=rng.choice(len(F),antal,p=w/w.sum()); u=rng.random((antal,2)); u[u.sum(1)>1]=1-u[u.sum(1)>1]
    p=a[i]+(b-a)[i]*u[:,:1]+(c-a)[i]*u[:,1:]; n=n[i]; v=n+rng.normal(0,.55,(antal,3)); v/=np.linalg.norm(v,axis=1)[:,None]; s=np.cross(v,rng.normal(0,1,(antal,3))); s/=np.linalg.norm(s,axis=1)[:,None]; l=rng.uniform(.9,2.3,antal)[:,None]*stor; q=np.stack([p-n*.25-s*l*.24,p-n*.25+s*l*.24,p+v*l],1); up=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); vd=(up*(n+A([0,.6,.5]))).sum(1)<0; q[vd]=q[vd][:,[1,0,2]]
    k=(C[F[i]].mean(1))*rng.uniform(.75,1.5,(antal,1)); k=mix(k,GUL*1.1,.5*(rng.random(antal)<.10)); stycke(d,q.reshape(-1,3),np.arange(antal*3).reshape(-1,3),np.clip(np.stack([k*.62,k*.62,k*1.35],1).reshape(-1,3),0,1),.3)
def spor(d,p,n,l):
    """sporstjälk: en tunn röd tråd med en kapsel som hänger"""
    n=enh(A(n)+rng.normal(0,.22,3)); q=A(p); b=enh(A([slump(-1,1),0,slump(-1,1)])); K=[(*(q-n*.5),.17),(*(q+n*l*.6),.14),(*(q+n*l+b*.5),.13)]; stycke(d,*ror(K,4,4,runda=(0,0)),A([.50,.20,.10]),.3); stycke(d,*ell(q+n*(l+.1)+b*.9,(.42,.72,.42),6,5),A([.60,.42,.16]),1)
def strank(d,p,l,r):
    """tråd av mossa som hänger"""
    p=A(p); K=[(*p,r),(*(p+A([slump(-.8,.8),-l*.35,slump(.1,.9)])),r*.95),(*(p+A([slump(-1.2,1.2),-l*.7,slump(-.2,.8)])),r*.62),(*(p+A([slump(-1.6,1.6),-l,slump(-.4,.6)])),.12)]; q,f=ror(K,8,4); q=q+normaler(q,f)*(rng.uniform(-.3,.45,len(q))*min(1,r))[:,None]; stycke(d+'_l',q,f,lambda P:mix(DJUP*1.2,LJUS*.95,np.clip(.25+.6*sm(p[1],p[1]-l,P[:,1])+rng.uniform(-.2,.2,len(P)),0,1)),.3)
# trådarna är tunna och många
def ormbunke(d,p,n_=6,l=13,ut=(0,1,0)):
    """några blad ur samma punkt, med flikar som blir kortare mot spetsen"""
    a0=slump(0,6.28)
    for k in range(n_):
        a=a0+k/n_*6.283+slump(-.25,.25); v=A([math.cos(a),0,math.sin(a)]); L=l*slump(.7,1.1); K=kurva([(*(A(p)+v*L*t+A(ut)*L*(.95*t-.78*t*t)),0) for t in(0,.33,.66,1)],13)[:,:3]; c=A([.20,.36,.10])*slump(.85,1.3); P=[];F=[]
        for i in range(1,13):
            t=i/12; T_=enh(K[i]-K[i-1]); s=enh(np.cross(T_,ut)); w=L*.30*math.sin(min(1,t*1.15+.12)*math.pi*.93)+.15
            for q in(-1,1): b=K[i]; m=len(P); P+=[b-T_*L*.030,b+T_*L*.030,b+s*q*w+T_*w*.45-A(ut)*w*.16]; F+=[[m,m+1,m+2] if q<0 else [m,m+2,m+1]]
        P=A(P); stycke(d,P,A(F),np.clip(mix(c*.72,c*1.35,np.tile([0,0,1.],len(P)//3)),0,1),.3); stycke(d,*ror([(*q,.22*(1-i/14)) for i,q in enumerate(K)],0,4,runda=(0,0)),A([.26,.25,.09]),.3)
def lov(d,Y,x,z,y=40):
    h=Y.ra((x,y,z),(0,-1,0),90)
    if h is None: return
    a=slump(0,6.28); u=A([math.cos(a),slump(-.2,.3),math.sin(a)]); w=A([-math.sin(a),slump(-.3,.3),math.cos(a)]); r=slump(1.3,2.1); c=A([[.72,.52,.14],[.62,.36,.12],[.55,.24,.10]][int(rng.integers(3))]); P=A([h+A([0,.55,0])+u*r*i+w*r*.72*j+A([0,.25*abs(j),0]) for i,j in((-1,0),(-.35,.8),(.45,.62),(1.15,0),(.45,-.62),(-.35,-.8),(.1,0))]); F=[[6,i,(i+1)%6] for i in range(6)]; stycke(d,P,A(F if np.cross(P[0]-P[6],P[1]-P[6])[1]>0 else [q[::-1] for q in F]),lambda P:c*A([1,1,1,1,1,1,.72])[:,None],.3)
# ---------- taket ----------
L=[]
for i in range(15):                                                                   # en låg matta under allt, tunnare i vänstra bakkanten där brädorna syns
    for j in range(7):
        x=-77+i*11+slump(-2,2); z=-37+j*12.4+slump(-2,2)
        if x<-48 and z<-14 and rng.random()<.7: continue
        L.append(ell((x,2.6,z),(slump(8,11),slump(1.8,3.2),slump(8,11)),12,7))
for i in range(118):                                                                  # kuddarna: många små, några stora
    r=slump(3.2,6.5) if i%4 else slump(7.5,12.5); x,z=slump(-80,80),slump(-39,40); L.append(ell((x,2.8+r*.10,z),(r,r*slump(.50,.72),r*slump(.85,1.15)),12,8))
for i in range(40): x=-82+i*4.2+slump(-1.2,1.2); r=slump(3.2,5.6); L.append(ell((x,slump(-1.6,1.6),41.2+slump(-.6,1.2)),(r,r*slump(.8,1.15),r*.62),11,8))         # över framkanten
for s in(-1,1):
    for i in range(15): z=-34+i*5.3; r=slump(3,5); L.append(ell((s*82.6,slump(-1.2,1.4),z),(r*.6,r*.95,r),10,7))
Y=matta('tak',L,1.6,4600,blad=9500)
for i in range(150):                                                                   # trådarna: i klungor, olika långa
    k=(-66,-41,-8,19,52,73)[int(rng.integers(6))]; x=float(np.clip(k+rng.normal(0,9),-81,81)); strank('tak',(x,slump(-4,-1),slump(41,44)),slump(3,8) if i%4 else slump(9,17),slump(.22,.5))
for s in(-1,1):
    for i in range(24): strank('tak',(s*slump(82,84.5),slump(-3,-1),slump(-30,38)),slump(3,10),slump(.22,.45))
n=0
while n<120:
    k=rng.integers(5); cx,cz=((-60,24),(-20,-6),(22,22),(58,2),(38,-24))[k]; h=Y.ra((cx+rng.normal(0,8),40,cz+rng.normal(0,7)),(0,-1,0),90)
    if h is not None: spor('tak',h,(0,1,0),slump(3.4,6.2))
    n+=1
for x,z,l in((-70,30,15),(9,34,13),(66,26,17),(40,-20,14)): h=Y.ra((x,40,z),(0,-1,0),90); ormbunke('tak',h-A([0,.6,0]),7,l)
for i in range(34): lov('tak',Y,slump(-78,78),slump(-36,40))
# ---------- disken: det växer nerifrån, högst i hörnen. Namnet på skylten ska gå att läsa ----------
rng=np.random.default_rng(12); L=[]; hojd=lambda x:19+34*sm(30,58,x)+30*sm(-46,-64,x)+17*math.exp(-((x+16)/8)**2)+6*math.sin(x*.13)+4*math.sin(x*.31+1)
for i in range(330):
    x=slump(-71,71); H_=float(hojd(x)); y=2+H_*rng.random()**1.1; r=slump(2.4,5.6)*(1-.42*y/max(H_,1)); L.append(ell((x,y,30.2),(r,r*slump(.8,1.1),r*slump(.42,.62)+1.4*(1-y/40)),11,8))
for i in range(46): x=-73+i*3.25; r=slump(3.2,6.2); L.append(ell((x,1.2,31.5+slump(0,3)),(r,r*.7,r*.9),11,7))                                                   # foten mot marken
for s in(-1,1):
    for i in range(34): z=slump(-29,30); y=1+rng.random()**1.6*(30 if s>0 else 20); r=slump(2.4,5.2); L.append(ell((s*70.4,y,z),(r*.5,r,r),10,7))
for x,y,r in((63,60,4),(50,55,3.2),(24,47,3),(12,40,3.6),(-30,44,3),(-38,52,2.4),(-4,50,2.2),(36,60,2.4),(-52,58,3),(68,66,3)): L.append(ell((x,y,30.3),(r,r*1.25,r*.5),11,8))                                         # öar som har klättrat högre
Y2=matta('disk',L,1.5,4600,(0,.5,.8),.85,blad=10500,stor=.9)
L=[]                                                                                  # längs skivans framkant
for a,b,n in((-76,-40,24),(26,76,32),(-14,10,14)):
    for i in range(n): r=slump(1.8,3.9); L.append(ell((slump(a,b),78+slump(-.6,.6),35.6+slump(-3.5,.6)),(r,r*.62,r*.8),10,7))
matta('disk',L,1.2,900,ludd=.7,blad=1500,stor=.75)
for a,b,n in((-75,-42,46),(28,75,60),(-13,9,24)):
    for i in range(n): strank('disk',(slump(a,b),77,slump(35.6,36.8)),slump(4,11) if i%3 else slump(11,24),slump(.2,.42))
for i in range(40): x=slump(-68,70); h=Y2.ra((x,float(hojd(x))*slump(.5,.95),60),(0,0,-1),60); h is not None and h[2]>29.5 and spor('disk',h,(0,.9,.5),slump(2.4,4.4))
for x,z,l in((-60,35,15),(30,35,12),(66,35,17)): ormbunke('disk',(x,3,z),7,l)
# ---------- snåret runt luckan: en stor örnbräken, en buske och en tuva högt gräs. Skogen.js ställer ut många av varje ----------
rng=np.random.default_rng(5); ormbunke('orm',(0,0,0),8,44); ormbunke('orm',(7,0,5),6,31); ormbunke('orm',(-8,0,3),5,26)
def blad_(d,p,v,l,c):
    v=enh(v); s=enh(np.cross(v,[slump(-.3,.3),1,slump(-.3,.3)])); n=np.cross(s,v); n=n if n[1]>0 else -n; P=A([p,p+v*l*.35+s*l*.30,p+v*l*.75+s*l*.22,p+v*l-n*l*.15,p+v*l*.75-s*l*.22,p+v*l*.35-s*l*.30,p+v*l*.5-n*l*.07]); F=[[6,i,(i+1)%6] for i in range(6)]
    if np.cross(P[0]-P[6],P[1]-P[6])@n<0: F=[q[::-1] for q in F]
    stycke(d,P,A(F),np.clip(c*A([.8,1,1.1,1.25,1.1,1,.7])[:,None],0,1),.3)
for i in range(17):                                                                   # busken: grenar åt alla håll, blad längs dem, några vissna
    a=i*2.4; r=slump(10,27); h=slump(20,46); K=kurva([(0,0,0,.9),(math.cos(a)*r*.35,h*.5,math.sin(a)*r*.35,.65),(math.cos(a)*r*.8,h*.88,math.sin(a)*r*.8,.4),(math.cos(a)*r*1.2,h*slump(.8,1.05),math.sin(a)*r*1.2,.12)],8); stycke('ris',*ror(K,0,4,runda=(0,0)),A([.22,.15,.09]),.3)
    for j in range(13): u=slump(1.8,7); k=int(u); p=K[k][:3]+(K[min(k+1,7)][:3]-K[k][:3])*(u-k); blad_('ris',p,A([math.cos(a),.25,math.sin(a)])+rng.normal(0,.75,3),slump(4,7.5),(A([.17,.27,.09]) if rng.random()<.85 else A([.45,.33,.12]))*slump(.75,1.35))
for i in range(46):                                                                   # gräset: långa strån som viker sig
    a=slump(0,6.28); r=rng.random()**.6*9; l=slump(24,52); b=slump(.15,.75)*l*.6; w=slump(.5,.95); c=A([.34,.36,.14]) if i%3 else A([.50,.45,.22]); c=c*slump(.7,1.2); d_=A([math.cos(a),0,math.sin(a)]); s=A([-math.sin(a),0,math.cos(a)]); o=d_*r; K=[o+d_*b*u*u+A([0,l*(u-.28*u**3),0]) for u in(0,.3,.6,.85,1)]; P=[];F=[]
    for j,q in enumerate(K): P+=[q-s*w*(1-j/4.05),q+s*w*(1-j/4.05)]
    for j in range(4): m=j*2; F+=[[m,m+1,m+3],[m,m+3,m+2]]
    stycke('gras',A(P),A(F),mix(c*.45,c*1.25,np.repeat(np.linspace(0,1,5),2)),.3)
# rankan: klättrar runt en stolpe, 104 hög, med blad och några som hänger fritt
rng=np.random.default_rng(9)
for s in range(3):
    K=[(math.cos(s*2.1+y*.085*(1 if s<2 else -1))*(3.1+.5*math.sin(y*.3)),y,math.sin(s*2.1+y*.085*(1 if s<2 else -1))*(3.1+.5*math.cos(y*.27)),.62*(1-y/150)) for y in np.linspace(0,104-s*19,16)]; C=kurva(K,44); stycke('ranka',*ror(C,0,4,runda=(0,0)),A([.20,.15,.09]),.3)
    for i in range(64-s*9): p=C[int(rng.integers(1,44))][:3]; ut=enh(A([p[0],0,p[2]])+rng.normal(0,1.6,3)*A([1,0,1])); blad_('ranka',p,ut+A([0,slump(-.9,.35),0]),slump(4.2,8.5),(A([.13,.22,.085]) if rng.random()<.86 else A([.42,.22,.09]))*slump(.75,1.4))
for i in range(5):
    a=slump(0,6.28); y=slump(50,100); l=slump(14,34); K=kurva([(math.cos(a)*3,y,math.sin(a)*3,.34),(math.cos(a)*9,y-l*.3,math.sin(a)*9,.28),(math.cos(a)*10,y-l,math.sin(a)*10,.1)],7); stycke('ranka',*ror(K,0,4,runda=(0,0)),A([.22,.18,.09]),.3)
    for j in range(8): p=K[int(rng.integers(1,7))][:3]; blad_('ranka',p,A([slump(-1,1),-.7,slump(-1,1)]),slump(3.5,6.5),A([.15,.25,.09])*slump(.8,1.35))
def uppstall(satt): satt('tak','tak',(0,176,-2),vr=(.12,0,0)); satt('disk','disk',(0,0,0)); satt('tak_l','tak_l',(0,176,-2),vr=(.12,0,0)); satt('disk_l','disk_l',(0,0,0)); satt('ranka','ranka',(-20,0,80)); satt('orm','orm',(-50,0,70)); satt('ris','ris',(20,0,80)); satt('gras','gras',(75,0,80))
BILDER={'snar':((12,20,76),250,.3,60,38),'hel':((0,110,0),430,.45,30,30),'tak':((20,180,20),190,.5,60,30),'disk':((20,40,30),210,.35,25,30)}
