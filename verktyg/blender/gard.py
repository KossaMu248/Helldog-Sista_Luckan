# Gården efter ägarens foton: traktorn (trak, en Fordson Major med snökedjor), hästsläpet (slap), den rostiga containern (cont) och fårhuset (sida, gavel, tak, inne, lucka, blad*, grind, pall).
# Läses in av bygg.py (behöver ingen grundform). Används av farhus.js (GARDEL). Traktorn: nosen åt +x, marken på y 0. Huset: kring sin egen mitt, taket stiger längs +x (x -125 är den låga sidan mot vägen, x 125 gaveln mot hagen, z 150 den prydda sidan).
# Måtten måste stämma med GARD.bod och GARD.traktor i skogen.js: hinder och gångytor räknas därifrån.
_s=open(f'{HAR}/stuga.py',encoding='utf-8').read(); exec(compile(_s[:_s.index('# ---------- spisen')],f'{HAR}/stuga.py','exec'))
rng=np.random.default_rng(1952)
if os.environ.get('BARA'):                                                              # bara några delar (se ut.py)
    _st,_ba=stycke,os.environ['BARA'].split(',')
    def stycke(d,*a): return _st(d,*a) if d in _ba else None
FALU=A([.60,.21,.155]); SVART=A([.105,.115,.125]); BLA=A([.215,.36,.49]); BRUN=A([.40,.265,.215]); ROSTL=A([.50,.27,.15]); GUMMI=A([.085,.09,.10]); KRAM=A([.80,.70,.44]); GUL=A([.84,.61,.12]); MOSSA=A([.20,.27,.12])
def ark(d,f,nx,ny,farg,mt=.3,tj=0.):
    """en plåt: f(u,v) ger punkten, farg(P) färgen. tj: tjocklek, annars ritas den från båda håll"""
    P=A([f(i/(nx-1),j/(ny-1)) for i in range(nx) for j in range(ny)],float); F=A([t for i in range(nx-1) for j in range(ny-1) for t in((i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1),(i*ny+j,(i+1)*ny+j+1,i*ny+j+1))]); N=normaler(P,F)
    if (N*(P-P.mean(0))).sum()<0: F=F[:,::-1]; N=-N
    C=farg(P) if callable(farg) else np.clip(A(farg)*(1+.08*rng.normal(0,1,(len(P),1))),0,1); stycke(d,P,F,np.clip(C,0,1),mt)
    if tj: stycke(d,P-N*tj,F[:,::-1],np.clip(C*.55,0,1),mt)
def plat(a=BLA,b=BRUN,g=.1,s=0.,topp=0.,rinn=.35):
    """gammal lack: a är färgen, b rosten som ätit sig in. g: hur mycket färg som är kvar. topp: höjden där det är mest rost"""
    def f(P):
        n=len(P); k=brus(P,.085,s)+.5*brus(P,.23,s+3)+.28*brus(P,.6,s+5); k=k-g+(.9*sm(topp-14,topp+4,P[:,1]) if topp else 0); r=rinn*np.sin(P[:,0]*1.9+np.sin(P[:,2])*.7)*np.sin(P[:,1]*.21+P[:,0]*.3)
        c=mix(a*(1+.10*brus(P,.5,s)+.05*rng.normal(0,1,n))[:,None],b*(1+.20*brus(P,.35,s+1)+.10*rng.normal(0,1,n))[:,None],sm(-.10,.12,k+r)); c=mix(c,a*1.45,.7*(np.abs(k+r)<.05)); return np.clip(mix(c,A([.13,.10,.09]),.5*sm(.9,1.5,brus(P,.19,s+8)+.3*brus(P,.7))),0,1)
    return f
def hjulring(d,c,prof,farg,n=40,mt=.3,vrid=1):
    """svarvat kring z: prof är (radie, z)"""
    R=[[(r*math.cos(t),r*math.sin(t),z*vrid) for t in np.arange(n)/n*6.2832] for r,z in prof]; p,f=vand(*varv(R)); f=f if vrid>0 else A(f)[:,::-1]; q=p.copy(); stycke(d,p+A(c),f,np.clip(farg(q) if callable(farg) else A(farg)*(1+.09*rng.normal(0,1,(len(p),1))),0,1),mt)
def bult(d,c,r,h,farg,vrid=1,mt=3.3): hjulring(d,c,[(0,h),(r*.75,h),(r,h*.7),(r,0)],farg,6,mt,vrid)
def cyl(d,a,b,r,farg,s=12,mt=.3,r2=None):
    a,b=A(a,float),A(b,float); t=enh(b-a); u=enh(np.cross(t,[.13,1,.21])); w=np.cross(t,u); r2=r if r2 is None else r2; R=[[a+(b-a)*k+(u*math.cos(v)+w*math.sin(v))*q for v in np.arange(s)/s*6.2832] for k,q in((0,0),(0,r*.9),(.03,r),(.5,(r+r2)/2),(.97,r2),(1,r2*.9),(1,0))]; p,f=vand(*varv(R)); stycke(d,p,f,np.clip(farg(p) if callable(farg) else A(farg)*(1+.10*rng.normal(0,1,(len(p),1))),0,1),mt)
def lank(d,c,t,n,r=2.5,tj=.62,farg=A([.36,.27,.22])):
    """en kedjelänk i c, längs t, med ytans normal n"""
    t,n=enh(t),enh(n); b=np.cross(t,n); K=[(*(A(c)+t*math.cos(a)*r*1.35+b*math.sin(a)*r*.72),tj) for a in np.linspace(0,6.2832,9)]; p,f=ror(K,9,4); stycke(d,p,f,np.clip(farg*(1+.22*rng.normal(0,1,(len(p),1))),0,1),3.3)
# ---------- TRAKTORN ----------
T='trak'; lack=plat(g=-.12,topp=101); lackS=plat(g=.25,s=4)
def huvprof(v,x):                                                                         # tvärs över huven: lodrät sida, rund axel, nästan platt ovansida
    a=v*2-1; s=abs(a); k=1 if a>0 else -1
    if s<.5: z=s/.5*12.5; y=103.4-.9*(s/.5)**2
    elif s<.76: w=(s-.5)/.26*math.pi/2; z=12.5+5.6*math.sin(w); y=102.5-6.5*(1-math.cos(w))
    else: z=18.1; y=96-(s-.76)/.24*23.5
    return y-.035*max(0,40-x)*0,z*k*(1-.02*max(0,(x-80)/24))
ark(T,lambda u,v:(2+u*84,huvprof(v,2+u*84)[0],huvprof(v,2+u*84)[1]),48,44,lack,1.2,1.)
def nos(u,v):                                                                             # nosen: egen plåt, rundad framåt och neddragen på sidorna
    x=86.6+u*32; y,z=huvprof(v,x); k=max(0,(u-.55)/.45); y=y-(y-46)*.0-k**2.6*9*(1 if y>90 else .25); z=z*(1+.03-k**3*.16); s=abs(v*2-1); y=y if s<.76 else 96-(s-.76)/.24*53-k**2.6*3; return x-k**2*2*(1-min(1,s*1.2)),y,z
ark(T,nos,24,48,plat(g=.0,s=7,topp=100),1.2,1.)
for s in(-1,1):
    rep(T,[(4,93.5,s*18.6,.55),(60,93.2,s*18.7,.55),(98,92.8,s*18.8,.55),(104,90,s*18.9,.5),(105.5,80,s*18.9,.5),(105.5,50,s*18.8,.5)],A([.70,.69,.64]),26,5,3.3); rep(T,[(86.4,102,s*12,.35),(86.4,97,s*18.3,.35),(86.4,73,s*18.5,.35)],A([.10,.08,.07]),10,4)
    for x in(28,46,64,78): hjulring(T,(x,88,s*18.3),[(0,.7),(.8,.6),(1,0)],A([.2,.16,.13]),6,3.3,s)
    hjulring(T,(82,91,s*18.3),[(0,2.2),(1,2),(1.2,0)],BLA*1.3,7,1.2,s); brada(T,(99,77,s*19.6),(5,10,2.4),A([.20,.21,.22]),tal=2)
    for i in range(4): brada(T,(99,74+i*2.3,s*21),(5.6,.9,.8),A([.33,.34,.34]),tal=2)
# kylaren med galler
ark(T,lambda u,v:(116.6,46+u*46,(v-.5)*33),16,12,A([.08,.08,.085]))
for i in range(10): rep(T,[(117.8,48,-13.5+i*3,.5),(118.4,70,-13.5+i*3,.5),(117.2,91,-13.5+i*3,.5)],A([.74,.72,.64]),6,4,3.3)
brada(T,(118,70,0),(1.6,45,3.4),A([.70,.69,.63]),tal=2); ell_=ell((119,86,0),(1.5,4.5,3.6),12,8); stycke(T,*ell_,A([.62,.13,.10]),1.2)
# motorn: block, topp, ventilkåpa, pumpar, slangar
MOT=plat(a=A([.13,.20,.27]),b=A([.17,.14,.13]),g=.1,s=2); 
def motl(c,s,t=3): p,f=voxel([lada(c,s)],1.5,t); p,f=glesa(p,f,max(160,int(s[0]*s[1]/4))); stycke(T,p+normaler(p,f)*(.25*brus(p,.4))[:,None],f,MOT(p),.3)
motl((56,54,0),(70,26,22)); motl((56,73,0),(64,10,17)); motl((20,55,0),(20,34,27)); motl((91,56,0),(10,28,24)); motl((-20,52,0),(62,30,25)); motl((-58,53,0),(32,34,31)); motl((50,39,0),(58,9,15))
cyl(T,(-62,52,-28),(-62,52,28),9.5,MOT,16)
for s in(-1,1):
    brada(T,(52,41,s*16.5),(126,8.5,4),BLA*.8,mal=BLA*.95,slit=.7,tal=2)
    for x in(-2,20,62,84,96): hjulring(T,(x,41+(x%7-3)*.3,s*18.6),[(0,1.5),(1.4,1.4),(1.6,0)],ROST*1.2,6,3.3,s)
    for i in range(5): cyl(T,(34+i*9.5,62,s*11),(34+i*9.5,62,s*14.5),1.6,A([.22,.21,.20]),7); cyl(T,(36+i*9.5,66,s*12),(36+i*9.5,76,s*9),.9,A([.35,.30,.25]),6)
    cyl(T,(68,58,s*11),(68,58,s*17),5,A([.19,.20,.21]),12); cyl(T,(80,62,s*12),(80,62,s*16),4,A([.24,.22,.20]),12); cyl(T,(80,66,s*13),(80,79,s*13),2.2,A([.10,.11,.12]),9); rep(T,[(80,50,s*15,2.1),(81,45,s*16,2.2),(80,40,s*15,1.9)],A([.14,.14,.15]),12,7)
    for i in range(6): hjulring(T,(80,44+i*1.8,s*15.6),[(2.5,-.5),(2.7,0),(2.5,.5)],A([.08,.08,.09]),9,.3)
    svarv(T,(18,51,s*18.5),[(0,0),(2.6,.3),(3.3,2),(3.3,8),(2.6,10),(3.7,10.4),(3.7,13),(1.4,14),(1.4,17),(0,17.4)],A([.62,.60,.50]),12); rep(T,[(20,56,s*20,1.15),(34,49,s*21,1.15),(52,47,s*20.5,1.15),(70,51,s*18,1.1)],A([.76,.44,.40]),20,7); rep(T,[(18,68,s*18.5,.8),(22,77,s*18,.8),(40,79,s*16,.9),(56,76,s*16,.9),(74,74,s*14,.9)],A([.20,.30,.27]),20,6); rep(T,[(8,60,s*17,.8),(16,72,s*19,.7),(13,80,s*17,.7)],A([.45,.38,.30]),10,6)
    rep(T,[(90,76,s*16,.35),(97,68,s*20,.35),(90,58,s*19,.35),(84,67,s*18,.35),(92,75,s*17,.35)],A([.80,.79,.74]),18,4); brada(T,(18,34,s*17),(8,22,8),A([.24,.19,.16]),slit=.8,tal=2.5); brada(T,(6,45,s*22),(7,6,4),A([.16,.50,.62]),tal=2)
    for i in range(9): a=slump(0,6); K=[(6+math.cos(a+t)*slump(5,8),62+math.sin(a+t)*slump(3.5,6.5),s*(20.5+slump(-1.2,1.2)),.42) for t in np.linspace(0,5.4,7)]; rep(T,K,A([.11,.11,.12]),16,4)
    brada(T,(-22,33,s*27),(30,2,15),ROST*1.1,slit=.9,tal=2.5); rep(T,[(-12,36,s*24,1),(-9,52,s*25,1),(-16,60,s*24,1)],ROST*1.2,10,6)
# tanken bakom huven, instrumentbrädan, ratten, spakarna, den rivna röda duken
p,f=voxel([ell((-8,88,0),(15,14,17.5),20,14),lada((2,86,0),(10,28,34))],1.3,5); p,f=glesa(p,f,1000); stycke(T,p,f,plat(g=.35,s=9)(p),1.2); hjulring(T,(0,0,0),[(0,0)],BLA,3) if 0 else None
ark(T,lambda u,v:(-18.5-4*math.sin(u*3.1),80+u*22,(v-.5)*(26-8*u)),9,11,plat(a=BLA*1.25,g=.4,s=12),1.2,.8)
RA=vr(0,0,.62); M=lambda P:P@RA.T+A([-25,103,0]); K=[(math.cos(a)*12.5,0,math.sin(a)*12.5,1.25) for a in np.linspace(0,6.2832,25)]; rep(T,K,A([.62,.60,.54]),40,7,3.3,M=M); svarv(T,(0,0,0),[(0,-1.5),(2.6,-1),(2.6,1),(0,1.6)],A([.15,.15,.16]),10,M=M)
for a in(.4,2.5,4.6): rep(T,[(0,0,0,.7),(math.cos(a)*12,0,math.sin(a)*12,.6)],A([.45,.43,.40]),4,5,3.3,M=M)
cyl(T,(-10,88,0),(-25,103,0),1.5,A([.14,.14,.15]),9)
for z,x,y in((8,-27,91),(-7,-30,88),(4,-33,80)): rep(T,[(-20,62,z,.9),(-22,76,z,.8),(x,y,z,.7)],A([.20,.18,.17]),9,6); p_=ell((x,y+1,z),(2,2.1,2),9,6); stycke(T,*p_,GUMMI,3.3)
for i in range(16):
    s=1 if i%2 else -1; x=4+slump(-3,6); y=99-slump(0,20); z=s*(16.5+slump(0,2)); K=lambda u,v,x=x,y=y,z=z,a=slump(-.5,.5),l=slump(7,15),b=slump(3,7):(x+(u-.5)*b*(1-v*.5)+a*v*6,y-v*l,z+s*(1.5+math.sin(u*5+v*4)*1.3+v*1.5)); ark(T,K,4,5,A([.55,.13,.12])*slump(.6,1.15))
ark(T,lambda u,v:(-4+u*12,101.5+math.sin(v*9)*.9+1.4*math.sin(u*3),(v-.5)*35),6,16,A([.56,.14,.13]))
# sitsen och skärmarna
svarv(T,(-36,62,0),[(0,0),(2.6,0),(2.4,20),(0,20)],ROST,9); ark(T,lambda u,v:(-42+math.cos(v*6.28)*15*u-(2 if 0 else 0),83+u*u*6+max(0,-math.cos(v*6.28)-.2)*u**3*9,math.sin(v*6.28)*15*u),9,24,plat(a=A([.33,.27,.25]),b=ROST,g=0,s=3),1.2,.7)
for s in(-1,1):
    SK=plat(a=A([.17,.21,.25]),b=A([.24,.17,.14]),g=.3,s=s); ark(T,lambda u,v:(-62-math.cos(.18+u*2.35)*57.5*-1 if 0 else -62+math.cos(.32+u*2.3)*57,52+math.sin(.32+u*2.3)*57+.5*math.sin(u*20),s*(23+v*21)),30,8,SK,1.2,.8)
    ark(T,lambda u,v:(-62+math.cos(.32+u*2.3)*(57-v*32),52+math.sin(.32+u*2.3)*(57-v*32),s*23),26,8,SK,.3)
    rep(T,[(-62+math.cos(.32+t*2.3)*57.6,52+math.sin(.32+t*2.3)*57.6,s*44,.9) for t in np.linspace(0,1,12)],A([.12,.12,.13]),26,5)
# hytten: rostiga rör, buckligt plåttak, rutans ram
ROR=lambda q:plat(a=A([.26,.40,.53]),b=A([.40,.23,.18]),g=.05,s=q,rinn=.6)
def rorf(K,q,n=40): p,f=ror(K,n,9); stycke(T,p,f,ROR(q)(p),1.2)
for s in(-1,1): rorf([(-93,50,s*29,2.5),(-93,90,s*29,2.5),(-92,140,s*29,2.5),(-89,157,s*28.6,2.5),(-80,164,s*28,2.5),(-50,166,s*28,2.5),(-26,164.5,s*28,2.5),(-19,157,s*27.6,2.5),(-9,126,s*27,2.5),(2,92,s*25,2.5),(12,56,s*22,2.6),(15,36,s*20,2.6)],s*2,54); ark(T,lambda u,v:(8+u*7-(v*12),40+v*52,s*(23.5-v*-1.5+.6*math.sin(v*9))),4,14,ROR(5),1.2,.7)
for x,y in((-90,160),(-58,166),(-20,160)): rorf([(x,y,-28,2.2),(x,y+1.5,0,2.2),(x,y,28,2.2)],x,12)
TAK=plat(a=A([.56,.60,.60]),b=A([.37,.25,.20]),g=.42,s=6)
ark(T,lambda u,v:(-99+u*83,167.5+3.6*math.sin(v*3.14)+1.1*math.sin(u*7+v*5)*math.sin(v*8)-5.5*max(0,(abs(v-.5)-.43)/.07)**2-4*max(0,(.05-u)/.05)+1.3*math.sin(v*17)*(u<.06),(v-.5)*68),34,40,TAK,1.2,1.)
for a,b in(((3,104,-24),(3,104,24)),((-17,158,-25),(-17,158,25)),((3,104,-24),(-17,158,-25)),((3,104,24),(-17,158,25))): cyl(T,a,b,2,A([.09,.10,.11]),8)
cyl(T,(-12,151,26),(-16,160,27),1.1,A([.60,.58,.52]),7)
# avgasröret med burken på, luftintaget
svarv(T,(62,100,7),[(0,0),(3,0),(2.9,14),(3.2,15),(6.2,19),(6.3,45),(5.6,46),(2.8,54),(2.7,62),(2.7,66),(5.9,66),(6.1,66.6),(6,82),(6.2,82.6),(5.4,82.6),(0,82.2)],lambda P:np.where((P[:,1]>66)[:,None],np.where(((P[:,1]>69)&(P[:,1]<79))[:,None],np.where((np.abs(P[:,1]-76)<1.4)[:,None]&(np.sin(np.arctan2(P[:,2],P[:,0])*9)>0)[:,None],A([.86,.87,.87]),A([.14,.32,.62])),A([.84,.85,.84])),np.where((P[:,1]>46)[:,None]&(P[:,1]<56)[:,None],A([.66,.68,.69]),A([.36,.33,.31]))*(1+.14*brus(P,.5))[:,None]),22)
svarv(T,(33,100,-6),[(0,0),(3.4,0),(3.2,10),(3.6,10.6),(6.7,11.4),(7,13),(5.8,16.6),(3.2,18.8),(0,19.4)],lambda P:mix(ROST*1.25,A([.25,.24,.22]),.5*sm(.1,.7,brus(P,.5))),18)
svarv(T,(18,102,0),[(0,0),(3.4,0),(3.4,2.4),(0,2.8)],ROST,12)
# lyktorna, framaxeln, draget
for s in(-1,1): cyl(T,(112,48,s*18),(117,48,s*19.5),4.4,A([.74,.73,.67]),12); p_=ell((118,48,s*19.7),(1.4,3.9,3.9),12,7); stycke(T,*p_,A([.88,.88,.82]),3.3); cyl(T,(88,34,s*6),(88,34,s*26),3,A([.28,.20,.16]),9); cyl(T,(88,34,s*17),(88,46,s*16),2.6,A([.24,.20,.18]),9); rep(T,[(84,40,s*17,1.2),(50,37,s*15,1.2),(18,44,s*16,1.2)],ROST,10,6)
brada(T,(88,40,0),(13,10,34),BLA*.6,slit=.8,tal=3)
# hjulen, ett eget stycke: spelet klarar högst 65536 punkter i varje
T='hjul'
for s in(-1,1):
    c=(-62,52,s*38); dk=lambda P:np.clip(GUMMI*(1+.18*brus(P,.3)+.10*rng.normal(0,1,len(P)))[:,None]+A([.10,.08,.055])*.55*sm(.45,.95,brus(P,.16,2))[:,None],0,1)
    hjulring(T,c,[(35,-11),(37,-12.6),(44,-13.4),(48.4,-11.5),(49.6,-6),(50,0),(49.6,6),(48.4,11.5),(44,13.4),(37,12.6),(35,11)],dk,56,.3,s)
    for i in range(22):                                                                   # däckets klackar, snedställda som på fotot
        for h in(-1,1):
            a=(i+(.5 if h>0 else 0))/22*6.2832; RI=[]
            for t,b,r0,r1 in((0,2.1,49,52.6),(.35,2.0,49,52.7),(.75,2.1,48,52.2),(1,2.3,45,49.6),(1.12,2.1,41.5,45.4)):
                z=h*min(13.6,.6+t*12.9); av=a-t*.20; RI.append([(r*math.cos(av+q/50),r*math.sin(av+q/50),z*1.02) for r,q in((r0,-b*1.15),(r1,-b*.8),(r1,b*.8),(r0,b*1.15))])
            p,f=vand(*varv(RI)); stycke(T,p*A([1,1,s])+A(c),f if s>0 else f[:,::-1],dk(p)*1.12,.3)
    FK=lambda P:np.clip(mix(KRAM*(1+.06*rng.normal(0,1,(len(P),1))),ROSTL*.75,(.92*sm(.12,.55,brus(P,.19,s)+.45*brus(P,.5,2)+.5*sm(29,20,np.hypot(P[:,0],P[:,1]))))),0,1)
    hjulring(T,c,[(37.2,12.2),(37.6,10.5),(35.4,9),(34.2,2),(33,-4),(31.5,-6)],FK,52,.3,s); hjulring(T,c,[(29.5,3.4),(28.6,4.2),(26.5,4.3),(24.5,4.4),(22.2,4.5),(20,4.6),(18.5,6.2),(16.2,6.35),(13.8,6.5),(11.5,6.6)],FK,64,.3,s); hjulring(T,c,[(12,6.4),(11.6,9),(10,9.8),(4.4,10)],lambda P:ROST*1.35*(1+.2*brus(P,.6)+.1*rng.normal(0,1,len(P)))[:,None],26,.3,s); hjulring(T,c,[(0,13),(3.9,12.8),(4.2,9.5)],A([.80,.79,.73]),18,3.3,s); brada(T,(c[0],52,s*(38+13)),(6,1,.8),A([.35,.34,.32]),rot=(0,0,.5),tal=2)
    hjulring(T,c,[(34,-5.8),(20,-7),(0,-7)],A([.15,.11,.09]),30,.3,s)
    for i in range(8): a=i*.785+.2; bult(T,(c[0]+math.cos(a)*7.4,52+math.sin(a)*7.4,s*(38+9.8)),1.35,1.9,ROSTL*.8,s)
    for i in range(6):
        a=i*1.047+.3; v=vr(0,0,a); MM=lambda P,v=v:P@v.T+A(c); brada(T,(31,0,s*4.5),(7.5,6.4,5),KRAM*.75,mal=ROSTL*.8,slit=1,tal=2,M=MM); hjulring(T,(c[0]+math.cos(a)*29.6,52+math.sin(a)*29.6,s*45),[(0,2.4),(1.5,2.2),(1.7,0)],ROST,6,3.3,s)
    # kedjorna: 13 tvärs över slitbanan och en runt var sida
    for i in range(13):
        a=i/13*6.2832+.1
        for j in range(11): q=(j-5)/5; z=q*14.6; r=54.6 if abs(q)<.85 else 52.4; b=a+.022*math.sin(j*1.3+i)+q*.03; e=A([math.cos(b),math.sin(b),0]); g=A([0,0,1.]) if abs(q)<.85 else enh(A([0,0,1.])-e*q); lank(T,A(c)+e*r+A([0,0,z]),g,e if j%2 else np.cross(g,e),1.75,.66)
        for j in range(3): b=a+.02*math.sin(j+i); e=A([math.cos(b),math.sin(b),0]); lank(T,A(c)+e*(49.6-j*3.1)+A([0,0,s*15.1]),e,A([0,0,1.]) if j%2 else np.cross(e,[0,0,1.]),1.75,.62)
    for i in range(78): a=i/78*6.2832; w=(a*13/6.2832-.2)%1; r=41.4-2.2*math.sin(w*3.14); e=A([math.cos(a),math.sin(a),0]); t=A([-math.sin(a),math.cos(a),0]); lank(T,A(c)+e*r+A([0,0,s*15.3]),t,A([0,0,1.]) if i%2 else e,1.62,.6)
    # framhjulet: slätt däck med räfflor, gul fälg med fyra avlånga hål
    v=(88,34,s*28); hjulring(T,v,[(22,-6.2),(24,-7.6),(29,-8.2),(32.6,-6.4),(33.5,-4.6),(33,-4.1),(33.8,-3.4),(34,-1.2),(33.4,-.8),(33.4,.8),(34,1.2),(33.8,3.4),(33,4.1),(33.5,4.6),(32.6,6.4),(29,8.2),(24,7.6),(22,6.2)],dk,52,.3,s)
    GF=lambda P:np.clip(mix(GUL*(1+.07*rng.normal(0,1,(len(P),1))),ROSTL*.55,.85*sm(.38,.8,brus(P,.3,s*3)+.4*brus(P,.8))),0,1); hjulring(T,v,[(23.8,7.6),(24,6.4),(22.6,5.6),(21.6,3)],GF,44,1.2,s)
    nr,na=17,144; P=[]; 
    for i in range(nr):
        r=6.5+i*15.3/(nr-1)
        for j in range(na): a=j/na*6.2832; P.append((r*math.cos(a),r*math.sin(a),s*(3.2+2.6*math.exp(-((r-8)/5)**2)+1.0*math.exp(-((r-15)/3)**2))))
    P=A(P); hal=[(math.hypot((math.hypot(x,y)-14.6)/3.3,((math.atan2(y,x)-.785)%1.5708-.7854)*14.6/5.0)<1) for x,y,_ in P]; F=[]
    for i in range(nr-1):
        for j in range(na):
            k=[i*na+j,(i+1)*na+j,(i+1)*na+(j+1)%na,i*na+(j+1)%na]
            if sum(hal[q] for q in k)>=3: continue
            F+=[[k[0],k[1],k[2]],[k[0],k[2],k[3]]]
    F=A(F); F=F if s>0 else F[:,::-1]; stycke(T,P+A(v),F,GF(P),1.2); stycke(T,P+A(v)-A([0,0,s*1.2]),F[:,::-1],GF(P)*.5,.3); hjulring(T,v,[(21,-4),(8,-5),(0,-5)],A([.10,.075,.06]),24,.3,s)
    hjulring(T,v,[(0,13),(2.6,12.9),(3.2,11.5),(3.3,9.6),(4.2,9.2),(4.6,5)],lambda P:np.where((P[:,2]*s>9.8)[:,None],GUL*.9,A([.33,.24,.18]))*(1+.12*rng.normal(0,1,(len(P),1))),18,1.2,s)
T='trak'
# schaktbladet bak: rött, skavt, på två armar
BLAD=plat(a=A([.70,.25,.16]),b=A([.30,.20,.17]),g=.12,s=11,rinn=.6); ark(T,lambda u,v:(-117+7.5*math.cos(v*2.4-.5)-(u-.5)*16,4+v*33,(u-.5)*104),44,14,BLAD,1.2,1.4)
brada(T,(-110,35,0),(5,4,60),BLA*.7,slit=.8,tal=2.5,rot=(0,.15,0))
for s in(-1,1): rep(T,[(-68,44,s*11,1.9),(-90,38,s*14,1.9),(-110,24,s*15,1.9)],ROST*1.1,12,7)
rep(T,[(-70,66,0,1.5),(-92,54,0,1.5),(-110,36,0,1.5)],A([.24,.28,.32]),10,7)
# ---------- FÅRHUSET: kring sin mitt ----------
GRAV=A([.47,.235,.18]); VITM=A([.80,.80,.76]); hv=lambda x:138+76*(x+125)/250; LUT=math.atan2(76,250)
def panel(d,c,s,n=1,rot=(0,0,0),slit=.45,mal=FALU,tal=3.2,M=None): brada(d,c,s,GRAV,rot=rot,slit=slit,mal=mal*slump(.86,1.12)*A([1,slump(.93,1.06),slump(.93,1.05)]),tal=tal,M=M)
# den låga sidan mot vägen: liggande brädor, dörröppning z -122 till -66
for i in range(9):
    y=17+i*13.6
    for a,b in(((-149,-124),(-64,149)) if y<118 else ((-149,149),)):
        L=[(a,b)] if b-a<160 else [(a,a+(b-a)*(.35+.3*(i%3)/2)),(a+(b-a)*(.35+.3*(i%3)/2),b)]
        for u,v in L: panel('sida',(-126,y,(u+v)/2),(2.6,13.4,v-u-.3))
for z in(-124,-64): panel('sida',(-127.4,64,z),(3.4,116,4.4),mal=FALU*.7)
panel('sida',(-127.4,124,-94),(3.4,5,66),mal=FALU*.7)
# den prydda sidan, främre halvan: breda släta brädor
for i in range(9): panel('sida',(-62.5,17+i*13.6,151),(125,13.4,2.6))
# bakre halvan: fasspont i omlott upp till vindskivan
panel('sida',(62.5,18,149.5),(125,15,2.4),mal=FALU*.9)
for i in range(17):
    y=30+i*10.7; x=max(0,(y+7-138)/76*250-125)
    if x>112: break
    panel('sida',((x+123)/2,y,149+.2),(123-x,11.6,1.9),rot=(-.14,0,0))
panel('sida',(121,hv(121)/2+4,151.5),(8,hv(121)-10,3.4)); panel('sida',(62.5,hv(62)-9,151),(131,5,2.6),rot=(0,0,LUT),mal=FALU*.95)
brada('sida',(-125.5,73,150.5),(3.4,128,3.4),A([.13,.10,.10]),tal=2.5); brada('sida',(1,92,152),(3,150,2.4),FALU*.55,tal=3)
brada('sida',(-50,156.5,150),(118,5,4.5),A([.50,.48,.43]),rot=(0,0,LUT*.82),tal=2.5)
# grunden: betong med mossa, och lösa stenar
def grund(d,c,s):
    p,f=voxel([lada(c,s)],2.4,3); p,f=glesa(p,f,int(max(s)*3.2)); stycke(d,p+normaler(p,f)*(.6*brus(p,.25)+.3*brus(p,.6))[:,None],f,lambda P:np.clip(mix(A([.46,.47,.44])*(1+.12*brus(P,.3)+.07*rng.normal(0,1,len(P)))[:,None],MOSSA*.72,.9*sm(.1,.7,brus(P,.12,3)+.35*brus(P,.5)-.02*(P[:,1]-3))),0,1),.3)
grund('sida',(-127,5,0),(5,11,300)); grund('sida',(-62,5,151),(126,11,5)); grund('sida',(63,6,150),(126,13,6))
for i in range(46):
    a=i%2; u=slump(-148,148) if a else slump(-124,124)
    if a and -128<u<-60: continue
    sten('sida',(-131,1.2,u) if a else (u,1.2,156),(slump(2.5,5),slump(1.2,2.6),slump(4,11)) if a else (slump(4,11),slump(1.2,2.6),slump(2.5,5)),MOSSA*slump(.62,.95),60)
# det som hänger på den låga sidan: hästskor, klockan med sin kedja
def sko(z,y,s=1.,r=0.,d='sida'):
    K=[(-129.2,y+math.sin(a+r)*9*s,z+math.cos(a+r)*7*s*(1-.12*max(0,-math.sin(a))),1.35*s) for a in np.linspace(-1.05,4.19,16)]; p,f=ror(K,28,8); p[:,0]=-129.2+(p[:,0]+129.2)*.6; stycke(d,p,f,lambda P:mix(JARN*1.7,ROST*1.2,.8*sm(.1,.6,brus(P,.7))),3.3)
    for a in(-.4,.3,1,2.1,2.8,3.5): q=ell((-130.3,y+math.sin(a+r)*9*s,z+math.cos(a+r)*7*s),(.5,.6,.6),6,4); stycke(d,*q,JARN,3.3)
sko(8,102,1.15); brada('sida',(-129,102,17),(1.6,22,2.6),JARN*1.5,tal=1.5); brada('sida',(-130,104,11),(1.6,2.4,16),JARN*1.5,tal=1.5)
svarv('sida',(-134,91,7),[(0,10.6),(1.6,10.4),(2.9,8.4),(3.5,4.4),(4.6,1),(5.3,0),(4.7,-.1),(3,4),(0,8)],lambda P:mix(A([.66,.62,.50]),A([.34,.29,.19]),.6*sm(.2,.8,brus(P,.6))),22,3.3); q=ell((-134,89.5,7),(1.4,1.5,1.4),9,6); stycke('sida',*q,ROST,3.3)
for i in range(13): lank('sida',(-134,86.5-i*2.5,7+.3*math.sin(i)),(0,1,0),(1,0,0) if i%2 else (0,0,1),1.05,.32,JARN*2.2)
sko(86,115,1.0,.1); sko(86,103,.8,3.24)
for i in range(4): lank('sida',(-130,95-i*2.6,86),(0,1,0),(1,0,0) if i%2 else (0,0,1),1.3,.4,JARN*1.6)
# lampan över dörren
svarv('sida',(-138,127,-94),[(7.4,0),(7,.6),(3.4,4.4),(2.4,8),(0,8.4),(0,7.4),(2,7),(6.4,0)],A([.15,.16,.17]),18,3.3); rep('sida',[(-138,135,-94,.9),(-136,139,-94,.9),(-127,138,-94,.9)],A([.15,.16,.17]),9,6,3.3)
# korrugerad plåt som lutar mot väggen vid dörren
ark('sida',lambda u,v:(-130-9*(1-v)+1.3*math.sin(u*9*3.1416)*.9,1+v*112,-151+u*28),46,16,lambda P:np.clip(mix(A([.22,.26,.30])*(1+.14*brus(P,.3)+.05*rng.normal(0,1,len(P)))[:,None],A([.28,.34,.16]),.85*sm(62,10,P[:,1]+14*brus(P,.2))),0,1),1.2,.7)
# granriset med rosetterna
def ris(c):
    c=A(c,float); BAR=[A([.24,.35,.16]),A([.33,.44,.22]),A([.18,.27,.14]),A([.40,.47,.26])]
    for i in range(20):
        t=i/19; a=c+A([slump(-2,2),31-t*12,0]); l=18+t*30; v=slump(-1,1)*(.25+.62*t); b=a+A([math.sin(v)*l,-math.cos(v)*l,slump(1,6)]); n=int(l*1.15)
        rep('sida',[(*a,.7),(*((a+b)/2+A([0,1,1.5])),.55),(*b,.25)],A([.34,.24,.15]),5,4)
        for j in range(n):
            s=(j+.5)/n; p=a+(b-a)*s+A([0,1.2*math.sin(s*3.1),1.5*math.sin(s*3.1)]); k=1 if j%2 else -1; d_=enh(b-a); n_=enh(np.cross(d_,[0,0,1])); e=p+(n_*k*slump(.6,1)+d_*.9+A([0,0,slump(-.2,.7)]))*slump(3.2,4.6); rep('sida',[(*p,.5),(*e,.12)],BAR[int(rng.integers(4))]*slump(.8,1.2),2,3)
    for x,y in((-2,-8),(8,-2)):
        for k in(-1,1):
            ark('sida',lambda u,v,k=k:(c[0]+x+k*(1+u*7.5),c[1]+y+(v-.5)*(2.5+u*6)+u*1.5,c[2]+8.6+1.7*math.sin(u*3.14)),6,5,A([.78,.08,.19]),1.2); ark('sida',lambda u,v,k=k:(c[0]+x+k*(.6+u*3)+(v-.5)*3,c[1]+y-1-u*9,c[2]+8.2+.5*math.sin(u*4)),6,3,A([.70,.07,.17]),1.2)
        q=ell((c[0]+x,c[1]+y,c[2]+9),(1.8,2,1.5),9,6); stycke('sida',*q,A([.60,.05,.14]),1.2)
ris((-62,86,154))
# kopparhästen i sin ovala ram
def hast(c):
    c=A(c,float); oval=lambda a,k=1.:(c[0]+math.cos(a)*11.5*k,c[1]+math.sin(a)*14.5*k)
    p,f=ell((0,0,0),(10.8,13.8,1.1),26,8); stycke('sida',p+c,f,A([.11,.085,.07]),1.2); rep('sida',[(*oval(a),c[2]+.6,1.25) for a in np.linspace(0,6.2832,29)],A([.13,.10,.08]),44,7,3.3)
    for i in range(30): a=i/30*6.2832; q=ell((*oval(a,1.06),c[2]+1),(.8,.8,.8),6,4); stycke('sida',*q,A([.17,.13,.10]),3.3)
    D=[ell((0,.5,0),(5,2.9,1.5),14,9),ell((4.2,4,0),(1.7,3.4,1.1),10,8),ell((6.2,6.6,0),(2.3,1.2,.9),10,7),ell((-4.6,1,0),(2,2.4,1.3),10,8)]+[vand(*ror(K,8,6)) for K in([(3.6,-1,0,1),(4.6,-4.4,0,.7),(3.6,-7.4,0,.6)],[(2.4,-1,0,1),(1.6,-5,0,.7),(2.2,-8,0,.6)],[(-4,-.5,0,1.2),(-5.6,-4.6,0,.75),(-4.6,-8,0,.6)],[(-3,-.5,0,1.1),(-2.6,-5,0,.7),(-3.6,-8,0,.6)],[(-6,2.4,0,.7),(-8,.5,0,.9),(-8.2,-4,0,.5)])]
    p,f=voxel(D,.45,3); p,f=glesa(p,f,420); stycke('sida',p*A([1,1,.9])+c+A([0,0,1.2]),f,lambda P:A([.82,.43,.17])*(1+.16*brus(P,.5)+.08*rng.normal(0,1,len(P)))[:,None],3.3)
    rep('sida',[(c[0]-3,c[1]+14,c[2]+.5,.35),(c[0],c[1]+25,c[2],.35),(c[0]+3,c[1]+14,c[2]+.5,.35)],A([.30,.24,.18]),9,4,3.3)
hast((-27,107,153.6))
# röret, eukalyptusen, skyffeln, hackan, öglan, grimman, den lilla gubben, spännbandet och beslaget
cyl('sida',(-7.5,133,155),(-5,44,155.5),1.9,lambda P:mix(A([.58,.54,.50]),ROST*1.1,.8*sm(.1,.7,brus(P,.3))),10,3.3)
rep('sida',[(12,hv(12)-16,154,.4),(9,148,155,.4),(12,126,155,.35),(10,106,155,.3)],A([.30,.32,.26]),16,4)
for i in range(22): a=i*2.1; p_,f_=ell((0,0,0),(4.3,4.3,.35),14,5); p_=p_@vr(slump(-.5,.5),slump(-.6,.6),0).T; stycke('sida',p_+A([10.5+math.sin(a)*6.2,hv(10)-20-i*2.75,155.5+i%3*.9]),f_,A([.34,.47,.40])*slump(.82,1.2),1.2)
cyl('sida',(70,112,154),(68,22,160),1.35,A([.78,.80,.80]),10,3.3); rep('sida',[(70,111,154,1.3),(65.5,117,154,1.3),(66,123,154,1.3),(75,123,154,1.3),(75,117,154,1.3),(70,111,154,1.3)],GUMMI*1.3,20,7); cyl('sida',(69.4,88,155),(69,76,156),2.1,A([.76,.12,.17]),10)
ark('sida',lambda u,v:(56+u*23,1.5+v*23,166-v*7+2.4*abs(u-.5)**2*4),12,12,lambda P:np.where((P[:,1]<5)[:,None],A([.62,.65,.67]),A([.13,.15,.17]))*(1+.1*rng.normal(0,1,(len(P),1))),1.2,.8)
cyl('sida',(83,108,153.5),(101,5,166),1.5,A([.40,.36,.33]),10); brada('sida',(101.5,4,166),(15,5,2),A([.60,.18,.12]),rot=(.3,0,.2),tal=1.6); rep('sida',[(36,74,151.5,.5),(33.5,71,153,.5),(36,67,153.5,.5),(38.5,71,153,.5),(36,74,151.5,.5)],A([.62,.64,.63]),12,6,3.3)
rep('sida',[(-123,58,154,.9),(-121,50,155,.8),(-120,40,156,.9),(-123,33,156,.9),(-118,26,157,.9),(-112,31,156,.8),(-117,37,156,.8)],A([.14,.14,.15]),24,6); rep('sida',[(-122,60,154,1.1),(-119.5,46,155,1.1)],A([.72,.12,.17]),6,6)
for i,(x,y) in enumerate(((-120,31),(-114,27),(-110,33),(-117,40))): q,g=ror([(x+math.cos(a)*4.2,y+math.sin(a)*4.8,156.5+(i%2)*1.2,.75) for a in np.linspace(0,6.2832,12)],16,5); stycke('sida',q,g,JARN*1.5,3.3)
for i,(x,y,r_) in enumerate(((-106,4,6.4),(-99,4,6),(-103,10,6.2),(-98,11,5),(-102,17,5.8),(-103,23,4.4),(-99,22,3.6))): sten('sida',(x,y,161),(r_,r_*.8,r_*.9),A([.17,.11,.095]),110,3.3)
brada('sida',(106,70,154),(5,36,2),GUMMI*1.2,rot=(0,0,-.16),tal=1.6); rep('sida',[(118,126,155,.9),(117,118,156,.9),(121,116,157,.9),(123,120,157,.8)],A([.34,.25,.19]),10,6,3.3); ark('sida',lambda u,v:(115.5+u*3.2,76+v*41,156+.4*math.sin(v*8)),3,14,A([.62,.66,.34]),.3)
# ---------- gaveln mot hagen: stående brädor med locklist, porten z -68 till 68, 150 hög ----------
for i in range(25):
    z=-144+i*12; ned=150 if -70<z<70 else 10; top=211
    panel('gavel',(126,(ned+top)/2,z),(2.2,top-ned,11.8),tal=3.4)
    if i: z2=z-6; n2=150 if -70<z2<70 else 10; panel('gavel',(128,(n2+top)/2,z2),(1.9,top-n2-1,4.6),tal=2.6)
for s in(-1,1): panel('gavel',(128.6,76,s*70),(5,148,8),mal=FALU*.95); panel('gavel',(127.5,108,s*149),(4,202,5))
panel('gavel',(128.8,153,0),(4.4,7,150),mal=FALU*.8)
brada('gavel',(126,75,0),(7.6,148,7.6),A([.56,.43,.30]),slit=.8,tal=2); brada('gavel',(131,48,4),(2.8,94,6.4),A([.66,.52,.37]),slit=.7,rot=(.02,0,0),tal=2); brada('gavel',(131.4,130,-3),(2.2,34,5),A([.44,.33,.22]),tal=2)
for z in(-82,82): brada('gavel',(147,198,z),(50,5,5),A([.66,.62,.54]),rot=(0,0,.62),tal=2)
grund('gavel',(127,5,-110),(6,11,80)); grund('gavel',(127,5,110),(6,11,80)); sten('gavel',(134,5,146),(8,6,7),A([.52,.50,.45])); sten('gavel',(136,3,134),(7,4.4,8),A([.56,.53,.47]))
# baksidan, samma fasspont som den prydda
for i in range(18):
    y=17+i*10.7; x=max(-125,(y+6-138)/76*250-125)
    if x<112: panel('gavel',((x+124)/2,y,-151),(124-x,11.4,1.9),rot=(.14,0,0),tal=3.8)
# insidan: rödbruna plywoodskivor, mörka och nötta längst ner, med skarvar
def plyc(P):
    u=P[:,2] if np.ptp(P[:,0])<1 else P[:,0]; y=P[:,1]; c=A([.50,.27,.17])*(1+.13*brus(P*A([.3,1,.3]),.16)+.05*rng.normal(0,1,len(P)))[:,None]; c=mix(c,A([.20,.105,.07]),.8*sm(34,4,y+12*brus(P,.1))); return np.clip(c,0,1)
for a,b,y0,y1 in((-148,-68,4,207),(68,148,4,207),(-68,68,150,207)): ark('gavel',lambda u,v:(123.2,y0+v*(y1-y0),a+u*(b-a)),max(10,int((b-a)/5)),max(10,int((y1-y0)/6)),plyc)
ark('gavel',lambda u,v:(-123+u*246,4+v*(hv(-123+u*246)-5),-148.6),50,32,plyc)
for z in(-148,-108,-69,69,108,148): brada('gavel',(121.6,100,z),(2.4,200,3.4),A([.36,.22,.15]),tal=3)
for x in(-64,0,62): brada('gavel',(x,hv(x)/2,-147.4),(3.4,hv(x)-6,2),A([.36,.22,.15]),tal=3)
for y in(64,124): brada('gavel',(0,y,-147.6),(244,2.6,1.6),A([.30,.18,.12]),tal=3.4); [brada('gavel',(122,y,s*108),(1.6,2.6,78),A([.30,.18,.12]),tal=3) for s in(-1,1)]
# höhäckarna hänger på baksidan och fälls med den
TR=A([.10,.10,.11])
for x in(-91,-37):
    for y,w,d_ in((74,46,20),(60,43,17),(47,40,13)): rep('gavel',[(x-w/2,y,-148,.9),(x-w/2,y,-147+d_,.9),(x+w/2,y,-147+d_,.9),(x+w/2,y,-148,.9)],TR,20,6,3.3)
    for i in range(12): u=i/11-.5; rep('gavel',[(x+u*45,74,-127,.6),(x+u*42,60,-130,.6),(x+u*39,47,-134,.6),(x+u*38,46,-148,.6)],TR,8,5,3.3)
    for i in range(90): a=slump(0,6.28); c_=A([x+slump(-18,18),slump(52,72),-139+slump(-6,6)]); rep('gavel',[(*c_,.35),(*(c_+A([math.cos(a)*8,slump(-3,4),math.sin(a)*5])),.25)],A([.70,.60,.34])*slump(.65,1.2),2,3)
# ---------- taket: korrugerad tegelröd plåt, mossan i tjocka kuddar uppåt ----------
mosk=lambda P:(P[:,0]+145)/316*1.2-.10+.33*brus(P*A([1,0,1]),.03,3)+.2*brus(P*A([1,0,1]),.085,9)
def takc(P):
    c=mix(A([.78,.47,.30])*(1+.13*brus(P,.16)+.08*rng.normal(0,1,len(P)))[:,None],A([.50,.25,.14]),.6*sm(.2,.9,brus(P,.07,6))); w=np.sin((P[:,2]+165)/330*33*6.2832); c=c*(1+.20*w)[:,None]; return np.clip(mix(c,A([.22,.22,.12]),.75*sm(.0,.35,mosk(P)-.15*w)),0,1)
def takf(u,v):
    x=-145+u*316; z=(v-.5)*330; return x,hv(x)+8+2.1*math.sin(v*33*6.2832)+.5*math.sin(u*9+v*4),z
ark('tak',takf,22,265,takc,.3,.8)
def mossf(u,v):
    x=-143+u*310; z=(v-.5)*326; P=A([[x,0,z]]); k=float(mosk(P)[0]); h=sm(.24,.5,A([k]))[0]; b=brus(P,.11,1)[0]+.6*brus(P,.3,4)[0]; return x,hv(x)+8-3.4+h*(6.4+1.5*b),z
def mossc(P): k=brus(P,.09,2)+.5*brus(P,.3,7); return np.clip(mix(A([.115,.165,.085])*(1+.10*rng.normal(0,1,len(P)))[:,None],A([.20,.265,.12]),sm(-.4,.7,k))*(1-.45*sm(.9,1.4,k))[:,None],0,1)
ark('tak',mossf,92,98,mossc,.3)
for i in range(60):
    x,z=slump(-100,165),slump(-158,158)
    if mosk(A([[x,0,z]]))[0]>.35: a=slump(0,6.28); rep('tak',[(x,hv(x)+13,z,.3),(x+math.cos(a)*6,hv(x+math.cos(a)*6)+12.6,z+math.sin(a)*6,.25)],A([.30,.20,.12]),3,4)
# vindskivorna: vita, flagnade, två brädor i höjd
for z in(-165,165):
    for o,h,b in((6,12,3.4),(-5,13,2.6)): x0,x1=(-2,172) ; xm=(x0+x1)/2; brada('tak',(xm-math.sin(LUT)*o,hv(xm)+math.cos(LUT)*o,z+(1.3 if o>0 else 0)*np.sign(z)),((x1-x0)/math.cos(LUT)+2,h,b),A([.46,.42,.37]),rot=(0,0,LUT),mal=VITM,slit=.5,tal=2.6)
    brada('tak',(-72,hv(-72)+1,z-3*np.sign(z)),(150,7,3),A([.47,.44,.39]),rot=(0,0,LUT),tal=2.6)
for o,h,b in((5,12,3.6),(-7,13,2.8)):
    for a,c_ in((-167,-6),(-6,167)): brada('tak',(173+(1.2 if o>0 else 0),hv(171)+o,(a+c_)/2),(b,h,c_-a-.5),A([.46,.42,.37]),mal=VITM,slit=.9,tal=2.6)
for z in(-120,-40,40,120): brada('tak',(150,hv(150)-3,z),(50,6,4),A([.55,.46,.36]),rot=(0,0,LUT),tal=2.6)
brada('tak',(148,hv(148)-6,4),(3,4,46),A([.80,.72,.58]),tal=1.8); rep('tak',[(146,190,-2,1),(141,184,-4,1),(131,178,-8,.9),(128.6,172,-22,.8)],GUMMI,12,6); cyl('tak',(146,162,2),(146,172,2),4.6,A([.42,.35,.18]),14,3.3); cyl('tak',(146,172,2),(146,180,2),1.4,A([.3,.27,.2]),8)
# ---------- inne: höhäckarna, nätväggen, hon, hinken, säckarna ----------
TR=A([.10,.10,.11])
for s in(-1,1): brada('inne',(81+s*39,58,100),(6,116,6),A([.48,.35,.23]),slit=.6,tal=2)
for y in(16,114): brada('inne',(81,y,100),(78,6,5),A([.54,.41,.28]),tal=2)
brada('inne',(81,30,103),(78,22,3),A([.43,.31,.20]),tal=2.4)
for i in range(1,11): rep('inne',[(42+i*7.1,40,99,.4),(42+i*7.1,112,99,.4)],A([.56,.58,.57]),2,4,3.3)
for i in range(10): rep('inne',[(44,42+i*7.2,99,.4),(118,42+i*7.2,99,.4)],A([.56,.58,.57]),2,4,3.3)
svarv('inne',(-33,0,122),[(0,0),(9,0),(9.4,1),(10.4,20),(11,20.6),(10.6,21.4),(9.8,21),(9.2,14),(0,13.6)],A([.17,.34,.60]),22,1.2)
p,f=voxel([lada((-81,11,120),(62,22,28))],1.3,4); i_=(np.abs(p[:,0]+81)<27)&(np.abs(p[:,2]-120)<10.5)&(p[:,1]>19); p[i_,1]-=9; p,f=glesa(p,f,900); stycke('inne',p,f,lambda P:mix(A([.50,.55,.57])*(1+.12*brus(P,.3))[:,None],MOSSA*.6,.4*sm(.3,.9,brus(P,.2))),1.2)
for x,y,z,c_ in((93,16,126,A([.78,.73,.61])),(63,16,124,A([.73,.68,.56])),(79,43,126,A([.49,.45,.41]))):
    p,f=voxel([ell((x,y,z),(15,16,13.5),18,14),ell((x,y+19,z),(4.6,6,4.6),12,9)],1.2,4); p,f=glesa(p,f,700); stycke('inne',p+normaler(p,f)*(.9*brus(p,.3)+.5*brus(p,.7))[:,None],f,lambda P:c_*(1+.12*brus(P,.4)+.05*rng.normal(0,1,len(P)))[:,None],.3); rep('inne',[(x+math.cos(a)*4.7,y+17,z+math.sin(a)*4.7,.7) for a in np.linspace(0,6.2832,12)],A([.50,.36,.20]),16,5)
# lilla dörren: gångjärnet i z 0, bladet åt +z, utsidan mot -x
for i,(a,b) in enumerate(((0,18),(18,37),(37,54))): panel('lucka',(0,60,(a+b)/2),(3.4,119,b-a-.4),slit=.9,mal=A([.50,.20,.17]))
panel('lucka',(-2.4,65,27),(1.6,56,20),mal=A([.52,.18,.14])); brada('lucka',(-2.4,8,27),(1.8,15,53),A([.36,.25,.19]),mal=A([.40,.19,.16]),slit=1,tal=2.4)
for y in(106,26): brada('lucka',(-2.9,y,10),(1,3.2,21),A([.58,.47,.37]),tal=1.5); q=ell((-3.3,y,2),(1.2,2.4,1.5),8,6); stycke('lucka',*q,ROST,3.3)
brada('lucka',(-3.2,68,50),(2.4,7,5),A([.16,.38,.66]),tal=1.5); brada('lucka',(-3.2,64,50),(2,2.4,8),A([.60,.60,.58]),tal=1.5)
# portbladen: undre och övre halvan för vänster sida, kring sin mitt. Den andra sidan speglas i spelet. Gångjärnen åt +z
for d,hh in(('bl0',72),('bl1',66)):
    for i in range(6): brada(d,(-.4,0,-28+i*11.2),(2.2,hh-2,11),A([.20,.19,.18]),mal=SVART*slump(.85,1.15),slit=.5,tal=2.6)
    for s in(-1,1):
        brada(d,(1.6,s*(hh/2-3),0),(2.4,6,67),A([.33,.30,.27]),mal=SVART*1.35,slit=.8,tal=2); brada(d,(1.6,0,s*31),(2.4,hh-11,5),A([.33,.30,.27]),mal=SVART*1.35,slit=.8,tal=2)
        for k in(-1,1): brada(d,(3,s*(hh/2-3),k*31),(.5,4,4),A([.66,.67,.66]),tal=2)
    brada(d,(1.9,0,0),(2.2,5.4,math.hypot(56,hh-12)),A([.40,.34,.28]),mal=SVART*1.5,slit=1,rot=(math.atan2(hh-12,56),0,0),tal=2)
    for y in(-hh*.3,hh*.3): brada(d,(2.6,y,34),(2.2,5,5),A([.66,.67,.65]),tal=2)
brada('bl0',(9,-12,-8),(2.2,66,7),A([.50,.42,.32]),rot=(-.5,0,-.2),slit=.8,tal=2)
# grinden i stängslet, och lastpallarna
GR=A([.36,.28,.20])
for y in(17,64): brada('grind',(0,y,0),(78,8,3.4),GR*slump(.9,1.15),slit=.6,tal=2)
for i in range(7): brada('grind',(-33+i*11,40,2.8),(6,55,2.2),GR*slump(.8,1.2),slit=.5,tal=2)
brada('grind',(0,40,-2.8),(84,5.6,2),GR*.95,rot=(0,0,.55),tal=2)
for s in(-1,1): brada('grind',(s*36,64 if s<0 else 22,2.2),(9,3,1),A([.62,.62,.60]),tal=2)
for i in range(6): brada('pall',(0,6+i*11,0),(144,8 if i in(0,3,5) else 7,2.4),[A([.60,.38,.20]),A([.47,.44,.22]),A([.52,.33,.19]),A([.63,.38,.19]),A([.44,.42,.21]),A([.65,.41,.22])][i],slit=.6,rot=(0,0,slump(-.005,.005)),tal=2)
for i in range(5): brada('pall',(-69+i*34.5,32,-3.4),(6,63,4.4),A([.42,.28,.17])*slump(.85,1.15),slit=.5,tal=2)
brada('pall',(0,62.5,-3.4),(144,2.4,9),A([.55,.37,.22]),tal=2); brada('pall',(0,34,-6.8),(144,7,2),A([.46,.31,.19]),tal=2.4); brada('pall',(0,10,-6.8),(144,7,2),A([.42,.30,.19]),tal=2.4)
# ---------- HÄSTSLÄPET (BEKO Trailer): längs x, draget åt -x ----------
def slapc(P):
    n=len(P); c=VITM*1.03*(1+.03*brus(P,.1)+.02*rng.normal(0,1,n))[:,None]; y=P[:,1]; sid=(np.abs(P[:,2])>24)|(P[:,0]<-62)
    for a,b,k in((58.5,61,A([.35,.66,.84])),(53.5,58,A([.14,.42,.70])),(48.5,51.5,A([.10,.20,.42]))): c=np.where(((y>a)&(y<b)&sid)[:,None],k*np.ones((n,3)),c)
    c=mix(c,A([.46,.47,.34]),.65*sm(.3,1.1,brus(P*A([1,.25,1]),.13,4)+.03*np.maximum(0,y-92)+.02*np.maximum(0,34-y))); return np.clip(mix(c,A([.38,.36,.28]),.55*sm(30,20,y+3*brus(P,.3))),0,1)
def slapf(u,v):
    a=v*6.2832; n=5.5; q=lambda t:np.sign(t)*abs(t)**(2/n); x=-66+u*132; nos_=max(0,(.14-u)/.14); bak=max(0,(u-.985)/.015); k=1-.16*nos_**2.2-.03*bak; top=1+.055*min(1,max(0,(u-.12)/.05))*min(1,max(0,(.97-u)/.03)); y=q(math.sin(a)); z=q(math.cos(a)); return x-3*nos_**2,62+41*y*(top if y>0 else 1)*(1-.06*nos_**2),30*z*k
ark('slap',slapf,54,100,slapc,1.2)
for u,nx_ in((0,-1),(1,1)):
    K=A([slapf(u,v) for v in np.linspace(0,1,49)[:-1]]); R=[K*A([1,1,1])*1.]; m=K.mean(0); R+=[m+(K-m)*.66+A([nx_*(2.2 if nx_<0 else .3),0,0]),m+(K-m)*.3+A([nx_*(3 if nx_<0 else .3),0,0]),m+(K-m)*.01+A([nx_*(3.2 if nx_<0 else .3),0,0])]; P,F=varv(R); F=A(F); F=F if (normaler(P,F)[:,0].mean()*nx_)>0 else F[:,::-1]; stycke('slap',P,F,slapc(P),1.2)
ALU=A([.66,.68,.67])
for s in(-1,1):                                                                        # de blå ränderna, lite utanför plåten så att kanterna blir raka
    for a,b,k in((57.5,61,A([.38,.67,.84])),(52,57.5,A([.15,.42,.69])),(47.5,50,A([.11,.20,.41]))): ark('slap',lambda u,v:(-60+u*124,a+(b-a)*v,s*(30.45-.16*30*max(0,(.10-u)/.14)**2.2)),40,3,lambda P:np.clip(k*(1+.03*rng.normal(0,1,(len(P),1)))*(1-.25*sm(.5,1.1,brus(P,.15)))[:,None],0,1),1.2)
for s in(-1,1):
    for y in(24,46,100): rep('slap',[(-54,y,s*30.3,.8),(65,y,s*30.3,.8)],ALU,10,5,3.3)
    for x in(-52,8,65): rep('slap',[(x,24,s*30.3,.7),(x,99,s*30.2,.7)],ALU,8,5,3.3)
    ark('slap',lambda u,v:(-43+u*26,74+v*15,s*30.9),8,5,A([.07,.09,.11]),3.3); rep('slap',[(-43,74,s*31,.9),(-17,74,s*31,.9),(-17,89,s*31,.9),(-43,89,s*31,.9),(-43,74,s*31,.9)],GUMMI,24,5)
    for x in(-16,16):
        hjulring('slap',(x,14,s*27),[(8,-4.4),(12.4,-5),(14,-3.4),(14,3.4),(12.4,5),(8,4.6)],GUMMI*1.2,26,.3,s); hjulring('slap',(x,14,s*27),[(8.2,4.4),(7.6,2.6),(4.4,3),(3.6,4.6),(0,4.8)],lambda P:mix(ALU*1.05,ROST,.5*sm(.2,.8,brus(P,.6))),22,3.3,s)
        for i in range(5): a=i*1.257; bult('slap',(x+math.cos(a)*5.4,14+math.sin(a)*5.4,s*(27+2.9)),.7,1,ALU*.7,s)
    ark('slap',lambda u,v:(-35+u*70,16+15*min(1,math.sin(u*3.1416)*2.6),s*(23+v*11)),26,4,A([.72,.73,.70]),1.2,.8); ark('slap',lambda u,v:(-35+u*70,(16+15*min(1,math.sin(u*3.1416)*2.6))*(1-v*.14),s*34),26,3,A([.68,.69,.66]),1.2,.8)
    brada('slap',(66.6,30,s*22),(2,7,11),A([.66,.07,.06]),tal=1.6); brada('slap',(66.8,30,s*15),(2,7,3),A([.85,.50,.12]),tal=1.6); rep('slap',[(-64,20,s*20,1.7),(-96,20,s*3,1.7)],A([.52,.54,.54]),8,7,3.3)
for y in(40,70,96): rep('slap',[(67,y,-25,.6),(67,y,25,.6)],ALU,8,5,3.3)
brada('slap',(0,19,0),(128,5,52),A([.22,.23,.24]),tal=4); cyl('slap',(-92,20,0),(-112,21,0),2.5,A([.50,.52,.52]),10,3.3); brada('slap',(-112,22,0),(11,6,6),A([.60,.14,.10]),tal=1.6); cyl('slap',(-90,4,8),(-90,38,8),1.7,ALU,9,3.3); rep('slap',[(-90,38,8,.8),(-90,40,8,.8),(-83,40,8,.8),(-83,44,8,.8)],ALU,10,5,3.3); hjulring('slap',(-90,4.4,8),[(0,-2.2),(3.4,-2.2),(4.4,-1.4),(4.4,1.4),(3.4,2.2),(0,2.2)],GUMMI,16)
# ---------- CONTAINERN med höet: x längs, z 0 till 64 ----------
def contc(P):
    n=len(P); c=A([.36,.36,.24])*(1+.12*brus(P,.12)+.06*rng.normal(0,1,n))[:,None]; c=mix(c,A([.47,.49,.34]),.7*sm(-.1,.8,brus(P*A([1,.3,1]),.16,5))); return np.clip(mix(c,A([.34,.17,.11])*(1+.2*brus(P,.4))[:,None],sm(34,16,P[:,1]+11*brus(P*A([1,.4,1]),.11,2)+5*brus(P,.4))),0,1)
def prof_(y): return 62+30*y/40 if y<40 else 92-14*(y-40)/32
for z,s in((0,-1),(64,1)): ark('cont',lambda u,v:((u*2-1)*prof_(v*72),v*72,z+s*(.5*math.sin(u*17)*math.sin(v*3.1))),50,20,contc,.3,1.5)
for s in(-1,1): ark('cont',lambda u,v:(s*prof_(v*72),v*72,u*64),18,20,contc,.3,1.5)
ark('cont',lambda u,v:((u*2-1)*62,1,v*64),10,6,A([.22,.12,.09]),.3)
for z in(-1.6,65.6):
    for x in(-62,-21,21,62): brada('cont',(x,36,z),(4.6,71,3.4),A([.34,.20,.13]),mal=A([.38,.38,.26]),slit=1,tal=2.2)
    brada('cont',(0,72,z),(158,5,5),A([.38,.24,.15]),mal=A([.43,.44,.31]),slit=1,tal=2.2); brada('cont',(0,3,z),(124,5,4),A([.34,.18,.11]),tal=2.4)
for s in(-1,1): brada('cont',(s*78,72,32),(5,5,66),A([.38,.24,.15]),mal=A([.43,.44,.31]),slit=1,tal=2.2); cyl('cont',(s*88,44,-5),(s*88,44,1),3,A([.26,.17,.13]),12,3.3); cyl('cont',(s*88,44,63),(s*88,44,69),3,A([.26,.17,.13]),12,3.3)
HO=lambda P:np.clip(mix(A([.52,.43,.24]),A([.33,.26,.14]),sm(-.4,.7,brus(P,.16)+.4*brus(P,.6)))*(1+.14*rng.normal(0,1,(len(P),1))),0,1)
p,f=voxel([ell((-24,66,32),(44,36,27),22,14),ell((28,64,31),(40,26,27),22,14),ell((0,62,32),(66,18,30),22,12),ell((-58,64,40),(18,15,20),14,10)],2.2,5); N=normaler(p,f); p=p+N*(1.6*brus(p,.12)+1.1*brus(p,.35)+rng.normal(0,.35,len(p)))[:,None]; p,f=glesa(p,f,2600); stycke('cont',p,f,HO(p),.3); N=normaler(p,f)
for i in range(900):
    k=int(rng.integers(len(p)))
    if p[k,1]<66: continue
    a=slump(0,6.28); d_=A([math.cos(a),slump(-.5,.35),math.sin(a)])*slump(5,11); rep('cont',[(*(p[k]-d_*.3),.3),(*(p[k]+N[k]*1.4),.34),(*(p[k]+d_*.7+N[k]*slump(.4,2)),.2)],A([.68,.57,.33])*slump(.6,1.2),3,3)
for i in range(70): x=-66+slump(-9,14); z=66+slump(0,3); l=slump(12,34); rep('cont',[(x,74,z-6,.35),(x+slump(-2,2),73,z,.35),(x+slump(-5,5),73-l,z+slump(-1,2),.2)],A([.56,.46,.26])*slump(.6,1.2),4,3)
def uppstall(satt_):
    satt=lambda d,*a,**k: satt_(d,*a,**k) if d in FARDIG else None
    satt('trak','trak',(0,0,0)); satt('hjul','hjul',(0,0,0));
    for k in('sida','gavel','tak','inne'): satt(k,k,(800,0,0))
    satt('lucka','lucka',(674,0,-121)); satt('bl0','bl0',(932,39,102)); satt('bl1','bl1',(932,112,102)); satt('grind','grind',(1000,0,190)); satt('pall','pall',(1020,0,-190)); satt('slap','slap',(1500,0,0)); satt('cont','cont',(1900,0,-32))
BILDER={'hel':((15,78,0),470,.12,40,34),'hus1':((790,80,20),760,-.75,110,34),'hus2':((820,90,0),760,.95,130,34),'prydd':((770,80,150),420,-.15,30,34),'slap':((1490,60,0),400,.4,70,34),'cont':((1900,50,0),400,.35,110,34),'spel':((800,70,0),1000,.62,700,30)}
