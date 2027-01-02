# Inredningen i Styggens stuga: spisen i stenen, bordet med grytan och gästboken, byrån, stolen, bänken med fårskinnet, pallen, trasmattan och det som hänger på långväggen. Här finns också timmerboden (bod), och det slut A ställer ut på gården: brevlådan, klockan, köksbordet, gärsgården och grenarna. Och vattentunnan, som alltid finns.
# Läses in av bygg.py (behöver ingen grundform). Används av styggen.js (STUDEL). Måtten är stugans egna (STIG.lok): x åt höger, z ut från framsidan, golvet på y 1,7. Ytorna man sitter på och bordsskivan får aldrig flyttas i höjd.
exec(compile(open(f'{HAR}/delat.py',encoding='utf-8').read(),f'{HAR}/delat.py','exec'))
rng=np.random.default_rng(1906)
br=lambda P,f,s=0.:np.sin(P[:,0]*f+s)*np.sin(P[:,1]*f*1.17+1.3+s*2)*np.sin(P[:,2]*f*.93+.7-s)
def brus(P,f,s=0.): return br(P,f,s)+.6*br(P@A([[.8,.36,-.48],[-.6,.48,-.64],[0,.8,.6]]),f*1.9,s+2)
def vr(x=0,y=0,z=0):
    c,s=math.cos,math.sin; return A([[c(y),0,s(y)],[0,1,0],[-s(y),0,c(y)]])@A([[1,0,0],[0,c(x),-s(x)],[0,s(x),c(x)]])@A([[c(z),-s(z),0],[s(z),c(z),0],[0,0,1]])
def lada(c,s): c,s=A(c),A(s)/2; P=A([[x,y,z] for x in(-1,1) for y in(-1,1) for z in(-1,1)])*s+c; return P,A([[0,1,3],[0,3,2],[4,6,7],[4,7,5],[0,4,5],[0,5,1],[2,3,7],[2,7,6],[0,2,6],[0,6,4],[1,5,7],[1,7,3]])
TRA=A([.46,.30,.19]); MORK=A([.27,.17,.11]); GRA=A([.50,.47,.42]); VIT=A([.74,.71,.63]); JARN=A([.12,.125,.13]); ROST=A([.34,.20,.12])
def brada(d,c,s,farg,rot=(0,0,0),slit=.3,mal=None,tal=1.5,M=None):
    """en hyvlad bräda med rundade, slitna kanter och ådring längs den längsta sidan. mal: färg som har nötts bort på kanterna"""
    s=A(s,float); l=int(np.argmax(s)); o=[i for i in(0,1,2) if i!=l]; a,b=s[o]/2; r=min(a,b)*.42; r=min(r,1.1); sid=[]
    for (x0,y0),(x1,y1) in(((-a+r,b),(a-r,b)),((a,b-r),(a,-b+r)),((a-r,-b),(-a+r,-b)),((-a,-b+r),(-a,b-r))):
        n=max(2,int(math.hypot(x1-x0,y1-y0)/tal)+1); sid+=[(x0+(x1-x0)*i/(n-1),y0+(y1-y0)*i/(n-1)) for i in range(n)]
    S_=A(sid); n=int(np.clip(s[l]/4.6,5,20)); f0=slump(0,50); R=[];K=[];H=[]
    for i,(u,k) in enumerate([(-.5,.0),(-.5,.86)]+[(t,1) for t in np.linspace(-.5+.5/s[l],.5-.5/s[l],n)]+[(.5,.86),(.5,.0)]):
        q=np.zeros((len(S_),3)); q[:,o[0]]=S_[:,0]*k; q[:,o[1]]=S_[:,1]*k; q[:,l]=u*s[l]
        if k==1: q[:,o]*=(1+.05*slit*rng.normal(0,1,(len(S_),1))*min(1,2.5/max(a,b)))+slit*.02*math.sin(u*9+f0)
        R.append(q); K.append(np.full(len(S_),1. if k<1 else 0.)); ho=np.minimum(a-np.abs(S_[:,0]),b-np.abs(S_[:,1])); H.append((np.abs(S_[:,0])>a-r*1.3)&(np.abs(S_[:,1])>b-r*1.3))
    p,f=vand(*varv(R)); K=np.concatenate(K); H=np.concatenate(H); u=p[:,l]/8; v=p[:,o[0]]*1.0+p[:,o[1]]*1.3
    g=.5*np.sin(v*2.3+1.4*np.sin(u*.9+f0)+f0)+.35*np.sin(v*5.1+.8*np.sin(u*1.7+f0*2))+.25*rng.normal(0,1,len(p)); kv=np.exp(-((u-slump(-3,3))/.35)**2-((v-slump(-2,2))/1.3)**2); C=(mal if mal is not None else farg)*(1+.17*g-.5*kv)[:,None]
    nott=np.clip(H*rng.uniform(0,1.1,len(p))+.9*(brus(p+f0,.28)>.62),0,1)
    if mal is not None: C=mix(C,farg*(1+.2*g)[:,None],nott)
    else: C=mix(C,np.clip(farg*1.45,0,1)*np.ones((len(p),1)),.5*H*rng.uniform(0,1,len(p)))
    C=mix(C,farg*.72*(1+.25*np.sin(p[:,o[0]]*3+p[:,o[1]]*3.3))[:,None],K*.8); p=p@vr(*rot).T+A(c)
    if M: p=M(p)
    stycke(d,p,f,np.clip(C,0,1),.3)
def svarv(d,c,prof,farg,n=20,mt=3.3,rot=None,skev=0.,M=None):
    """svarvad form: prof är (radie, höjd) nerifrån och upp"""
    R=[[(r*math.cos(t),y,r*math.sin(t)) for t in np.arange(n)/n*6.2832] for r,y in prof]; p,f=vand(*varv(R)); q=p.copy()
    if skev: p=p+rng.normal(0,skev,p.shape)*A([1,.3,1])
    if rot: p=p@vr(*rot).T
    p=p+A(c); p=M(p) if M else p; stycke(d,p,f,farg(q) if callable(farg) else np.clip(A(farg)*(1+.10*rng.normal(0,1,(len(p),1))),0,1),mt)
def rep(d,K,farg,n=14,s=7,mt=.3,M=None): p,f=ror(K,n,s); stycke(d,M(p) if M else p,f,np.clip(A(farg)*(1+.10*rng.normal(0,1,(len(p),1))),0,1),mt)
def sten(d,c,r,farg,antal=150,mt=.3):
    p,f=ell((0,0,0),(1,1,1),18,12); w=slump(0,9); p=p*(1+.16*brus(p,2.2,w)+.07*brus(p,5,w))[:,None]*A(r); stycke(d,p+A(c),f,lambda P:np.clip(A(farg)*(1+.16*brus(P,.5,w)+.10*rng.normal(0,1,len(P)))[:,None],0,1),mt)
# ---------- spisen: putsad sten med valv, en nisch och en hylla. Fram till x -122 (STIG.mobler) ----------
Zm=-8; L=[lada((-151,62,Zm),(10,124,116)),lada((-136,31,-49),(29,64,34)),lada((-136,31,33),(29,64,34)),lada((-136,70,Zm),(29,18,116)),lada((-136,92,-47),(29,30,38)),lada((-136,92,31),(29,30,38)),lada((-137,115,Zm),(27,20,114))]
for i in range(9):                                                                     # valvet över elden
    t=i/8*math.pi; z=Zm+math.cos(t)*24; y=38+math.sin(t)*20; L.append(ell((-136,y+5,z+math.cos(t)*4.5),(14.5,6.5,6.5),12,8))
for y,z,r in((122,-46,13),(125,-10,12),(121,30,14),(14,-60,11),(10,46,13),(74,-63,9),(66,47,9),(44,-62,8)): L.append(ell((-138,y,z),(15,r,r),14,10))
P,F=voxel(L,1.7,5); N=normaler(P,F); P=P+N*(brus(P,.11)*.9+brus(P,.33,3)*.5+rng.normal(0,.13,len(P)))[:,None]; P,F=glesa(P,F,5200)
def puts(P):
    N=normaler(P,A(F)); n=len(P); c=A([.80,.77,.69])*(1+.07*brus(P,.16,2)+.04*rng.normal(0,1,n))[:,None]; bar=sm(.55,.75,brus(P,.075,5)+.25*brus(P,.4))*(P[:,1]<110); fog=np.abs(np.sin(P[:,1]*.42+np.sin(P[:,2]*.3)*.8))**.4*np.abs(np.sin(P[:,2]*.24+np.floor(P[:,1]/7.5)*1.7))**.4; c=mix(c,A([.43,.42,.39])*(.55+.55*fog)[:,None],bar*.9); c=mix(c,A([.62,.50,.33]),.35*sm(.3,.9,brus(P,.05,8)))
    d=np.hypot((P[:,2]-Zm)/1.0,np.maximum(P[:,1]-44,0)*.72); c=mix(c,A([.09,.075,.065]),.86*sm(38,17,d+6*brus(P,.13))*(P[:,1]>18)*(P[:,1]<112)); inne=(P[:,0]<-126)&(np.abs(P[:,2]-Zm)<25)&(P[:,1]<62); c=mix(c,A([.075,.06,.055]),.93*inne); nis=(P[:,0]<-126)&(np.abs(P[:,2]-Zm)<21)&(P[:,1]>74)&(P[:,1]<110); c=mix(c,A([.16,.13,.11]),.8*nis); c=mix(c,A([.34,.29,.23]),.55*sm(16,2,P[:,1]+5*brus(P,.2)))
    return np.clip(c,0,1)
stycke('spis',P,F,puts(P),.3)
for i in range(9): z=-46+i*9.6; sten('spis',(-116+slump(-1.5,1.5),1.6,z),(7.5+slump(-1,1),2.6,5.4+slump(-.7,.9)),A([.45,.44,.41])*slump(.8,1.15))
for i in range(4): sten('spis',(-134+slump(-3,3),1.2,-24+i*10),(9,1.9,7),A([.13,.11,.10]))
p,f=voxel([lada((-121,76,Zm),(13,4.4,54)),ell((-117,76,-30),(5,2.6,6)),ell((-118,76,12),(5,2.5,7))],.9,4); p,f=glesa(p,f,420); stycke('spis',p+normaler(p,f)*(.35*brus(p,.5))[:,None],f,lambda P:A([.47,.46,.43])*(1+.15*brus(P,.4)+.08*rng.normal(0,1,len(P)))[:,None],.3)
BARK=A([.25,.18,.13]); VED=A([.66,.48,.30])
def klabb(d,a,b,r,brand=0):
    a,b=A(a,float),A(b,float); t=enh(b-a); u=enh(np.cross(t,[.1,1,.2])); w=np.cross(t,u); S_=11; q=slump(0,6); rr=r*(1+.10*rng.normal(0,1,S_)); R=[]
    for s_,k in((0,.0),(0,.93),(.02,1),(.35,1.03),(.7,.98),(.98,1),(1,.93),(1,.0)): R.append([a+(b-a)*s_+(u*math.cos(v)+w*math.sin(v))*rr[j]*k for j,v in enumerate(np.arange(S_)/S_*6.2832)])
    p,f=vand(*varv(R)); k=np.repeat([1,.8,0,0,0,0,.8,1],S_); c=mix(BARK*(1+.25*rng.normal(0,1,(len(p),1))),VED*(1-.10*(np.repeat([0,1,0,0,0,0,1,0],S_)))[:,None],k); c=mix(c,A([.10,.07,.06]),brand*np.clip(.9+.2*rng.normal(0,1,len(p)),0,1)); stycke(d,p,f,np.clip(c,0,1),.3)
klabb('spis',(-136,8,-26),(-131,8,9),4,.85); klabb('spis',(-130,7,-22),(-139,9,12),3.8,.8); klabb('spis',(-139,13,-20),(-129,15,6),3.4,.9)
for i,(z,y,l) in enumerate(((-60,5.6,0),(-51.5,5.4,1),(-43.5,5.2,-1),(-56,12.6,1),(-47.5,12.2,0),(-52,19,.5))): klabb('spis',(-121,y,z),(-107+l,y,z+slump(-.8,.8)),4.2)
# kaffepanna på hyllan, eldgaffel, kvast och skyffel
svarv('spis',(-120,78.4,-22),[(0,0),(6.2,0),(6.4,1),(6.1,5),(4.6,10),(4.3,11),(4.9,11.3),(4.6,12),(1.6,13.4),(1.2,14.6),(1.5,15.4),(0,16)],A([.22,.16,.12]),18); rep('spis',[(-118,82,-27.5,1.2),(-116,86,-31.5,.9),(-115,89.5,-32.6,.8)],A([.22,.16,.12]),8,7,3.3); rep('spis',[(-122,80.5,-16.5,.6),(-122.5,85,-10.8,.7),(-121.5,89,-16.9,.6)],MORK,9,6)
svarv('spis',(-119,78.4,2),[(0,0),(3.1,0),(3.4,1),(3.5,7),(3.8,7.4),(3.3,7.4),(3,2),(0,1.6)],A([.70,.68,.62]),14); rep('spis',[(-119,5+75,5.3,.5),(-119,82.5,7.8,.5),(-119,84.6,5.4,.5)],A([.70,.68,.62]),8,6,3.3)
rep('spis',[(-115,3,31,.75),(-117,26,32,.7),(-120,55,33,.7),(-120,59,35.4,.6),(-120,57,37.4,.5)],JARN*1.3,14,6,3.3); rep('spis',[(-115,8,27.4,.55),(-115,3,30,.7),(-115,8,34.4,.55)],JARN*1.3,8,6,3.3)
rep('spis',[(-113.5,17,42,1.0),(-117,36,43,.95),(-120.5,60,44,.9)],A([.52,.38,.24]),8,7)
for i in range(60):
    a=slump(0,6.28); r=slump(.2,1); rep('spis',[(-113.5+math.cos(a)*r*1.2,18,42+math.sin(a)*r*1.2,.34),(-112.5+math.cos(a)*r*4.4,slump(2,3.5),42+math.sin(a)*r*6,.2)],A([.56,.43,.24])*slump(.7,1.25),2,3)
rep('spis',[(-113.6,16,42-1.9,.5),(-111.4,16,42,.5),(-113.6,16,43.9,.5),(-115.6,16,42,.5),(-113.6,16,40.1,.5)],A([.45,.16,.12]),14,5)
# ---------- bordet: skivan ligger på 62 ----------
for i,x in enumerate((-17.3,-5.8,5.8,17.3)): brada('mob',(85+x,60.35-slump(0,.12),-5+slump(-.5,.5)),(11.3,3.3,94+slump(-.8,.8)),TRA*slump(.88,1.1),slit=.5,tal=1.15)
for z in(-45,35): brada('mob',(85,56.2,z),(36,5,3.4),MORK*1.15)
for x in(-16.5,16.5):
    brada('mob',(85+x,54.5,-5),(2.6,7.6,78),MORK*1.2)
    for z in(-40,40): svarv('mob',(85+x,1.7,-5+z),[(0,0),(2.1,0),(2.3,1.5),(1.8,3),(2.9,5),(2.9,9),(2.1,11),(2.5,20),(3.0,31),(2.3,37),(3.2,39),(3.3,41),(2.5,43),(3.3,45),(3.4,56.8)],lambda P:np.clip(MORK*1.35*(1+.16*np.sin(P[:,0]*3+P[:,1]*.1)+.10*rng.normal(0,1,len(P)))[:,None],0,1),12,.3)
for z in(-45,35): brada('mob',(85,14,z),(31,3.2,2.6),MORK*1.2)
brada('mob',(85,14,-5),(2.8,3.4,80),MORK*1.2)
# grytan på tre ben, med lock, grepe och rostiga ränder
jarn=lambda P:np.clip(mix(JARN*(1+.18*rng.normal(0,1,(len(P),1))),ROST,.55*sm(.35,.95,brus(P,.35,2)))+.05*(P[:,1]>15)[:,None],0,1)
svarv('mob',(87,62,-32),[(0,2.2),(8,2.4),(13.5,4.2),(16.4,8.5),(17,13),(16.2,17.5),(15,19.2),(16.8,20),(17,21.2),(15.6,21.6)],jarn,30); svarv('mob',(87,83.2,-32),[(0,-.4),(16.6,-.4),(17.2,.5),(16,1.4),(13,2.2),(12.4,3),(8,4),(0,4.8)],jarn,30); rep('mob',[(82.5,86.8,-34.2,1),(83.4,90.6,-33.6,1.05),(87,92,-32,1.15),(90.6,90.6,-30.4,1.05),(91.5,86.8,-29.8,1)],JARN*1.2,14,8,3.3)
for s in(-1,1): rep('mob',[(87+s*16,79,-35,1.1),(87+s*20.5,79.5,-34.6,1.1),(87+s*20.5,79.5,-29.4,1.1),(87+s*16,79,-29,1.1)],JARN*1.1,12,7,3.3)
for i in range(3): a=i*2.094+.5; rep('mob',[(87+math.cos(a)*10,66,-32+math.sin(a)*10,1.9),(87+math.cos(a)*12,62.2,-32+math.sin(a)*12,1.3)],JARN,4,7,3.3)
# ljusstaken med handtag och stearin som runnit. Veken slutar på 75
MASS=A([.47,.35,.16]); svarv('mob',(98,62,35),[(0,0),(6.4,0),(7,.6),(7.1,1.7),(6.4,1.5),(5.8,.8),(3,.8),(2.3,1.6),(2.3,4.6),(2.9,5),(2.5,5.4),(0,5.2)],lambda P:np.clip(MASS*(1+.2*rng.normal(0,1,(len(P),1))),0,1),20); rep('mob',[(98+6.6,63.2,35,.55),(98+10.5,64.2,35,.6),(98+11,67,35,.6),(98+7.4,66,35,.5)],MASS,10,6,3.3)
svarv('mob',(98,62,35),[(0,5),(2.05,5),(1.95,8),(2,11),(1.7,12.2),(1.1,11.7),(0,11.5)],A([.86,.80,.65]),12,1,skev=.06)
for a,l in((.4,5.5),(1.9,3.2),(3.3,6.6),(4.9,4.4)): rep('mob',[(98+math.cos(a)*1.9,73.6,35+math.sin(a)*1.9,.45),(98+math.cos(a)*2.3,73.6-l*.6,35+math.sin(a)*2.3,.5),(98+math.cos(a)*2.35,73.6-l,35+math.sin(a)*2.35,.75)],A([.88,.82,.68]),6,6,1)
rep('mob',[(98,73,35,.3),(98.1,75,35,.25)],A([.06,.05,.05]),3,5)
# uppslagen gästbok: sidorna väller ut från ryggen, med rader som bleknat
GB=lambda p:p@vr(0,math.pi/2-.12).T+A([84,62.1,21])
def sidor(s):
    R=[];C=[]; X=np.linspace(0,12.6,15); Z_=np.linspace(-8.8,8.8,34)
    for z in Z_:
        for x in X: R.append((s*x,.9+2.5*math.sin(min(1,x/4.5)*1.57)*(1-.62*(x/12.6)**1.5),z)); rad=abs((z+6.4)%2.9-1.4)<.45 and 1.6<x<(11.2 if int((z+6.4)/2.9)%3 else 7.5) and -6.5<z<7; C.append(A([.20,.20,.27]) if rad and rng.random()<.86 else A([.84,.78,.64])*slump(.93,1.04)*(1-.25*math.exp(-x/1.1)))
    n=len(X); F=[]
    for i in range(len(Z_)-1):
        for j in range(n-1): a=i*n+j; F+=[[a,a+1,a+n+1],[a,a+n+1,a+n]]
    p,f=A(R),A(F); f=f if normaler(p,f)[:,1].mean()>0 else f[:,::-1]; stycke('mob',GB(p),f,A(C),.3); k,g=lada((s*6.3,1.3,0),(12.5,1.2,17.5)); stycke('mob',GB(k),g,A([.72,.66,.52]),.3)
brada('mob',(0,.35,0),(27.5,.8,19.4),A([.20,.27,.23]),M=GB)
for s in(-1,1): sidor(s)
rep('mob',[(0,3.0,-9,.35),(.3,3.2,0,.35),(.2,1.9,10.5,.35),(.8,.4,15,.3)],A([.55,.13,.10]),12,4,M=GB)
rep('mob',[(93.5,62.7,19.5,.45),(99,62.7,22,.5),(103.5,62.7,24,.5)],A([.13,.15,.19]),8,7,3.3); rep('mob',[(93.5,62.7,19.5,.42),(91.6,62.5,18.6,.1)],A([.75,.66,.40]),3,6,3.3)
# emaljmugg, skärbräda med brödkant och kniv
def mugg(d,c,farg,kant,r=3.5,h=7.4): svarv(d,c,[(0,0),(r*.92,0),(r,.6),(r,h-.5),(r*1.09,h),(r*.95,h-.1),(r*.9,1.4),(0,1.2)],lambda P:np.where((P[:,1:2]>h-.7),A(kant),A(farg)*(1+.05*rng.normal(0,1,(len(P),1)))),16); rep(d,[(c[0]+r*.95,c[1]+h*.8,c[2],.5),(c[0]+r*1.9,c[1]+h*.72,c[2],.5),(c[0]+r*1.8,c[1]+h*.3,c[2],.5),(c[0]+r*.95,c[1]+h*.22,c[2],.5)],kant,10,6,3.3)
mugg('mob',(103,62,6),(.76,.74,.66),(.14,.19,.33)); brada('mob',(98,62.7,-9),(13,1.3,18),A([.58,.42,.27]),(0,.22,0)); p,f=voxel([ell((98,65.2,-11.5),(4.6,2.7,5)),ell((98,65.6,-14),(3.6,2.3,3))],.6,4); p,f=glesa(p,f,260); stycke('mob',p,f,lambda P:mix(A([.50,.29,.13]),A([.80,.64,.42]),sm(-7.8,-6.6,P[:,2]))*(1+.13*rng.normal(0,1,len(P)))[:,None],.3)
rep('mob',[(93.5,63.9,-2.6,.7),(96.5,63.9,-3.3,.65)],MORK,4,6); p,f=lada((100,63.8,-4.2),(7.5,.25,1.3)); stycke('mob',p,f,A([.60,.62,.62]),3.3)
# ---------- byrån: svart färg nött till brunt. Framsidan är mot rummet (-z), man ser ryggen, sidan och locket ----------
SV=A([.13,.12,.12]); BR=A([.45,.31,.17])
for x in(-15.4,15.4):
    for z in(79.6,96.6): brada('mob',(-23+x,32,z),(3.2,61,3.2),BR,mal=SV)
for i in range(4): brada('mob',(-23-10.9+i*7.3,34,97.1),(7.1,50,1.3),BR*.9,mal=SV*1.6)
for s in(-1,1):
    for y in(9.5,34,58.5): brada('mob',(-23+s*15.6,y,88),(2,5.5,15),BR,mal=SV)
    for y,h in((21.8,19),(46.3,19)): brada('mob',(-23+s*14.9,y,88),(1.2,h,14.5),BR,mal=SV*1.35)
for i,y in enumerate((12,26.3,40.6,54.9)):
    brada('mob',(-23,y,79.2-(1.7 if i==2 else 0)),(28,12.6,2),BR,mal=SV)
    for s in(-1,1): svarv('mob',(-23+s*8,y,77.9-(1.7 if i==2 else 0)),[(0,-1.6),(1.3,-1.5),(1.5,-.8),(.8,0)],MASS,9,rot=(math.pi/2,0,0))
brada('mob',(-23,64.1,88),(38.5,2.8,24),A([.50,.37,.24]),slit=.5)
# duk med spets, träklocka och stekpannan
duk=[];DF=[]
for i in range(15):
    for j in range(24): x=-9+18*i/14; z=-13.2+26.4*j/23; h=.25+.12*math.sin(z*1.3+x) if abs(z)<11.9 else .25-(abs(z)-11.9)*4.2; duk.append((-31+x,65.5+h,88+(z if abs(z)<12.2 else math.copysign(12.2+.2*math.sin(x*2),z))))
for i in range(14):
    for j in range(23): a=i*24+j; DF+=[[a,a+1,a+25],[a,a+25,a+24]]
duk=A(duk); DF=A(DF); DF=DF if normaler(duk,DF)[:,1].mean()>0 else DF[:,::-1]; stycke('mob',duk,np.vstack([DF]),lambda P:mix(A([.74,.70,.61]),A([.48,.17,.15]),(np.abs(np.abs(P[:,2]-88)-9.2)<.7)*.85)*(1+.04*rng.normal(0,1,len(P)))[:,None],.3)
brada('mob',(-31,67,88),(15,2.4,9),A([.36,.22,.13])); brada('mob',(-31,75,88),(12,14,7),A([.42,.26,.15])); p,f=voxel([ell((-31,82,88),(6.4,5,3.6)),lada((-31,80,88),(12.6,2,7.4))],.6,3); p,f=glesa(p,f,260); stycke('mob',p,f,lambda P:A([.42,.26,.15])*(1+.12*rng.normal(0,1,len(P)))[:,None],.3)
for s in(-1,1): svarv('mob',(-31,76.5,88+s*3.6),[(0,.5),(4.3,.5),(4.8,.2),(4.8,-.2)],lambda P:np.where((np.hypot(P[:,0],P[:,2])>4.5)[:,None],MASS,A([.80,.76,.64])),18,3.3,rot=(s*math.pi/2,0,0)); rep('mob',[(-31,76.5,88+s*4.3,.24),(-31+s*1.1,79.3,88+s*4.3,.16)],JARN,3,4); rep('mob',[(-31,76.5,88+s*4.3,.24),(-31-s*2,77.3,88+s*4.3,.2)],JARN,3,4)
svarv('mob',(-13,65.6,86),[(0,0),(6.4,0),(7.4,2.4),(7.8,2.5),(7.1,2.3),(6,.9),(0,.8)],jarn,22); rep('mob',[(-13,67.3,79,.8),(-13.4,68.4,72,.75),(-13.8,69,64,1),(-13.9,68.9,61.5,.9)],JARN*1.15,10,7,3.3)
# ---------- stolen: sitsen på 32,5, ryggen mot fönstret (+z) ----------
ST=lambda p:p@vr(0,math.pi).T+A([40,0,80]); kv=dict(mal=VIT,M=ST)
for i in range(3): brada('mob',(-8.2+i*8.2,31,0),(8,3,24),TRA,**kv)
for a in(-1,1):
    svarv('mob',(a*10.3,1.7,10),[(0,0),(1.3,0),(1.5,3),(1.9,10),(1.5,17),(2.1,19),(1.6,21),(1.9,28)],lambda P:np.clip(mix(VIT,TRA,.7*(rng.random(len(P))<.16))*(1+.06*rng.normal(0,1,(len(P),1))),0,1),10,.3,M=ST); brada('mob',(a*10.5,43,-11),(2.8,83,2.8),TRA,(-.045,0,0),**kv); svarv('mob',(a*10.5,84,-12.9),[(0,0),(1.5,0),(1.1,1),(2.1,2.6),(2,4),(.9,5.2),(0,5.4)],VIT,10,.3,M=ST)
    for y in(13,21): rep('mob',[(a*10.4,y,9,.8),(a*10.6,y,0,1.05),(a*10.4,y,-10,.8)],VIT,7,7,M=ST)
for y in(12,20): rep('mob',[(-9.5,y,10,.8),(0,y,10,1.1),(9.5,y,10,.8)],VIT,7,7,M=ST)
for y,h in((49,6),(61,6.5),(73.5,7.5)): brada('mob',(0,y,-11.4-(y-49)*.05),(19.5,h,1.7),TRA,(-.045,0,0),**kv)
# ---------- bänken under gavelfönstret: ytan på 30,5, med ett fårskinn ----------
for i in(-1,1): brada('mob',(143+i*4.6,29,-6),(9,3,92),TRA*.9,mal=GRA,slit=.5)
for z in(-43,31):
    brada('mob',(143,26.4,z),(17,2.6,4),TRA*.8,mal=GRA)
    for s in(-1,1): brada('mob',(143+s*5.6,13.8,z),(3.4,25,4),TRA*.8,(0,0,s*.12),mal=GRA)
brada('mob',(143,12,-6),(2.4,4,72),TRA*.8,mal=GRA)
SK=[ell((143,31.1,z),(w,1.5,8),14,8) for z,w in((-20,7.5),(-12,10),(-3,10.6),(6,10),(13,7))]+[ell((133.4,26.5,-7),(1.5,5.6,7),12,8),ell((133.4,26,5),(1.4,4.6,5),12,8)]; p,f=voxel(SK,.85,3); n=normaler(p,f); p=p+n*(.5*brus(p,.9)+.35*brus(p,2.1,4)+rng.normal(0,.16,len(p)))[:,None]; p,f=glesa(p,f,1500); stycke('mob',p,f,lambda P:np.clip(mix(A([.60,.54,.43]),A([.88,.84,.74]),np.clip(.5+.45*brus(P,.9)+.15*rng.normal(0,1,len(P)),0,1)),0,1),.3)
# ---------- pallen: 30,5 ----------
PX,PZ=25.,-8.; svarv('mob',(PX,27.6,PZ),[(0,0),(11.5,0),(12.8,.7),(13.2,1.7),(12.7,2.7),(11.5,2.9),(6,2.6),(0,2.5)],lambda P:np.clip(mix(GRA*1.25,TRA,np.clip(.35+.4*np.sin(P[:,0]*1.6+.5*np.sin(P[:,2]*.3)),0,1)*.8)*(1+.07*rng.normal(0,1,(len(P),1))),0,1),26,.3)
for i in range(3): a=i*2.094+.6; rep('mob',[(PX+math.cos(a)*6.5,28,PZ+math.sin(a)*6.5,1.5),(PX+math.cos(a)*9.5,14,PZ+math.sin(a)*9.5,1.9),(PX+math.cos(a)*12,1.9,PZ+math.sin(a)*12,1.3)],TRA,7,9)
# ---------- trasmattan ----------
RA=[A(c) for c in((.42,.15,.13),(.62,.57,.47),(.20,.23,.28),(.55,.40,.20),(.62,.57,.47),(.27,.31,.25),(.36,.13,.12),(.58,.53,.44),(.17,.17,.19))]; nx,nz=74,17; P=[];C=[];F=[]; bred=rng.integers(1,5,60); band=np.concatenate([[i]*b for i,b in enumerate(bred)])[:nx]
for i in range(nx):
    for j in range(nz): x=-98+104*i/(nx-1); z=-31+46*j/(nz-1); P.append((x+.5*math.sin(j*.9),2.25+.35*((i+j)%2)+.25*math.sin(x*.09)*math.sin(z*.13)-(.55 if j in(0,nz-1) else 0),z+.8*math.sin(x*.07))); C.append(RA[band[i]%9]*slump(.8,1.2))
for i in range(nx-1):
    for j in range(nz-1): a=i*nz+j; F+=[[a,a+1,a+nz+1],[a,a+nz+1,a+nz]]
P=A(P)@vr(0,.05).T;F=A(F); F=F if normaler(P,F)[:,1].mean()>0 else F[:,::-1]; stycke('matta',P,F,np.clip(A(C),0,1),.3)
for i in range(34):
    for e in(0,nx-1): q=P[e*nz+int(i/34*nz)]+A([0,0,(i/34*nz%1)*2.8]); s=-1 if e==0 else 1; rep('matta',[(*q,.3),(*(q+A([s*2.2,-.3,slump(-.5,.5)])),.26),(*(q+A([s*4.4,-.35,slump(-1,1)])),.12)],A([.66,.61,.50])*slump(.8,1.1),3,3)
# ---------- långväggen (z -98): hylla, pinnar med rock och hatt, tavla, lykta, torkade örter ----------
V=-97.5
brada('vagg',(97,106,V+5.5),(66,2.4,11),TRA); [brada('vagg',(97+s*24,100.5,V+4.6),(2.2,9.5,8.5),TRA*.85) for s in(-1,1)]; brada('vagg',(97,96.5,V+1.2),(60,3.6,1.8),TRA*.9)
GL=lambda c:(lambda P:np.clip(A(c)*(1+.10*rng.normal(0,1,(len(P),1))),0,1))
def burk(x,r,h,c,lock): svarv('vagg',(x,107.2,V+5.5),[(0,0),(r,0),(r*1.03,1),(r,h*.78),(r*.72,h*.9),(r*.72,h)],lambda P:mix(GL(c)(P),A([.62,.66,.60]),.5*(P[:,1]>h*.62)),14); svarv('vagg',(x,107.2+h,V+5.5),[(0,0),(r*.8,0),(r*.8,1.5),(0,1.7)],lock,12)
burk(70,3.7,11.5,(.48,.22,.10),A([.52,.50,.45])); burk(79,3.3,9.5,(.30,.34,.16),A([.52,.50,.45])); burk(87,3.8,12.5,(.58,.42,.20),A([.45,.16,.12])); mugg('vagg',(96,107.2,V+5.6),(.45,.16,.13),(.12,.12,.12),3.2,6.6); mugg('vagg',(105,107.2,V+5),(.76,.74,.66),(.14,.19,.33),3.2,6.6)
svarv('vagg',(118,107.2,V+5.4),[(0,0),(4.9,0),(5.3,1),(5.1,8),(3.4,10.5),(2,11.5),(2,13.6),(2.5,14),(2.3,14.8),(0,14.8)],lambda P:mix(GL((.47,.42,.33))(P),A([.20,.25,.36]),.75*((np.abs(P[:,1]-5.4)<.8))),18)
for i,x in enumerate((76,85,94,103,112)): rep('vagg',[(x,97,V+2,.35),(x,96.4,V+4.4,.35),(x,97.6,V+5,.3)],JARN*1.3,6,5,3.3)
svarv('vagg',(76,83.5,V+4.2),[(0,0),(1.6,-.2),(2.3,1),(2.3,3)],MASS,9,rot=(0,0,.05)); rep('vagg',[(76,86.5,V+4.2,.5),(76,92,V+4.4,.45),(76,97,V+4.4,.4)],MASS*.9,5,5,3.3)
rep('vagg',[(94,80,V+4.2,1.5),(94,82.5,V+4.2,1.3),(94,86,V+4.3,.5),(94,97,V+4.4,.45)],A([.60,.44,.28]),8,6)
for x0,n_ in((106,26),(112,20)):
    for i in range(n_): a=slump(-.34,.34); l=slump(13,19); k=[(x0+slump(-.5,.5),96.4,V+4.4,.24),(x0+a*l*.5,96-l*.55,V+4.4+slump(-1,1.4),.2),(x0+a*l,96-l,V+4.4+slump(-1.4,2),.12)]; rep('vagg',k,A([.36,.34,.17])*slump(.7,1.3),4,3); q=A(k[2][:3]); pp,ff=ell(q,(slump(.5,1),slump(.9,1.7),.6),6,5); stycke('vagg',pp,ff,(A([.44,.38,.52]) if x0==106 else A([.66,.52,.20]))*slump(.7,1.2),.3)
# tavlan: en liten målning av stugan i ramen
for (cx,cy,s) in((30,122,(27,2.6,2.4)),(30,102.4,(27,2.6,2.4)),(17.8,112.2,(2.6,18,2.4)),(42.2,112.2,(2.6,18,2.4))): brada('vagg',(cx,cy,V+2),s,MASS*.9,slit=.2)
P=[];C=[];F=[]; nx,ny=34,24
for j in range(ny):
    for i in range(nx):
        x,y=i/(nx-1),j/(ny-1); c=mix(A([.60,.58,.47]),A([.36,.43,.47]),y); g=.36+.05*math.sin(x*9); t=.55+.16*abs(math.sin(x*21))*abs(math.sin(x*7+1))
        if y<t: c=A([.13,.19,.14])*(1+.3*math.sin(x*60))
        if y<g: c=mix(A([.37,.34,.17]),A([.24,.25,.13]),.5+.5*math.sin(x*14+y*30))
        if .33<x<.64 and .24<y<.46: c=A([.33,.17,.12])
        if .29<x<.68 and .46<=y<.46+.17*(1-abs(x-.485)/.2): c=A([.30,.26,.24])
        if .5<x<.56 and .3<y<.4: c=A([.88,.66,.25])
        P.append((18.5+23*x,103+18.5*y,V+1.5)); C.append(c*slump(.92,1.08))
for j in range(ny-1):
    for i in range(nx-1): a=j*nx+i; F+=[[a,a+1,a+nx+1],[a,a+nx+1,a+nx]]
stycke('vagg',A(P),A(F),np.clip(A(C),0,1),.3)
# pinnarna med den gamla rocken och hatten
brada('vagg',(-45,124,V+1.3),(74,6,2.2),TRA*.95)
for x in(-76,-60.5,-45,-29.5,-14): rep('vagg',[(x,123.6,V+2,1.1),(x,124.6,V+6,.9),(x,126.2,V+8,1.2)],TRA*1.15,6,7)
RO=A([.20,.23,.20]); K=[ell((-60,110,V+6),(9,8,4.2)),ell((-60,94,V+6.2),(9.2,16,4.4)),ell((-60,76,V+6.4),(11.5,20,4.8)),ell((-60,62,V+6.4),(13,16,5)),vand(*ror([(-63.6,118.4,V+5,1.5),(-62.5,119.6,V+8,1.6),(-59.5,116.5,V+9.6,1.5)],8,8)),vand(*ror([(-56.4,118.4,V+5,1.5),(-57.5,119.6,V+8,1.6),(-60.5,116.5,V+9.6,1.5)],8,8)),vand(*ror([(-66,114,V+6,3.9),(-72,106,V+6,3.6),(-75.6,93,V+6.4,3.3),(-76,82,V+7,3.4)],14,10)),vand(*ror([(-54,114,V+6,3.9),(-48,106,V+6,3.6),(-44.4,93,V+6.4,3.3),(-44,82,V+7,3.4)],14,10))]
p,f=voxel(K,.8,4); n=normaler(p,f); u=np.zeros(len(p))
for a,b in(((-62,112),(-65,68)),((-56,110),(-53,67)),((-60,98),(-60,66)),((-67,96),(-68,70)),((-71,104),(-73,82)),((-49,104),(-47,82))): u+=veck(p,[(a[0],a[1],V+11),((a[0]+b[0])/2+slump(-1,1),(a[1]+b[1])/2,V+12),(b[0],b[1],V+12)],1.1,1.0)
p=p+n*u[:,None]; p,f=snitt(p,f,(0,62,0),(0,1,0)); p=A(p); p[:,2]=np.maximum(p[:,2],V+.6); p,f=glesa(p,f,2000)
def rock(P): c=RO*(1+.10*brus(P,.3)+.06*rng.normal(0,1,len(P)))[:,None]; c=mix(c,RO*.35,.9*(np.abs(P[:,0]+59.2)<.35)*(P[:,2]>V+7)*(P[:,1]<112)); return np.clip(mix(c,A([.36,.28,.18]),.8*sm(.9,1.2,brus(P,.19,6))),0,1)
stycke('vagg',p,f,rock(p),.3); Y=Yta(p,f)
for y in(104,95,86,77): h=Y.ra((-57.6,y,60),(0,0,-1),200); knapp('vagg',h,(0,0,1),.95,A([.44,.34,.20]))
svarv('vagg',(-29.5,120,V+7.5),[(0,1),(5.4,.9),(9.4,-.4),(9.8,.1),(6,1.6),(5.5,2.1),(5.3,6),(4.4,8.6),(2.4,9.2),(0,8.6)],lambda P:np.clip(np.where(((P[:,1]>1.8)&(P[:,1]<3.4)&(np.hypot(P[:,0],P[:,2])>4.8))[:,None],A([.10,.09,.08]),A([.31,.24,.17]))*(1+.10*rng.normal(0,1,(len(P),1))),0,1),24,.3,rot=(.95,0,.15))
# lyktan
rep('vagg',[(-14,125.6,V+8,.35),(-17.5,121,V+8,.35),(-17.4,115,V+8,.35)],JARN*1.4,8,5,3.3); rep('vagg',[(-14,125.6,V+8,.35),(-10.5,121,V+8,.35),(-10.6,115,V+8,.35)],JARN*1.4,8,5,3.3); svarv('vagg',(-14,98,V+8),[(0,0),(4.3,0),(4.5,1),(4.2,3.4),(2.6,4.4)],lambda P:mix(GL((.45,.14,.11))(P),ROST,.5*sm(.3,.8,brus(P,.6))),14); svarv('vagg',(-14,102.4,V+8),[(2.6,0),(3.7,3),(3.5,7),(2.5,10)],A([.46,.50,.45]),14); svarv('vagg',(-14,112.4,V+8),[(2.9,0),(3.3,1),(1.9,3.4),(2.3,4.2),(1,5.6),(0,5.8)],lambda P:mix(GL((.45,.14,.11))(P),ROST,.5*sm(.3,.8,brus(P,.6))),14)
for s in(-1,1): rep('vagg',[(-14+s*4.2,99.5,V+8,.4),(-14+s*4.6,107,V+8,.4),(-14+s*3.2,113.6,V+8,.4)],JARN*1.4,6,5,3.3)
# hästskon över rocken
rep('vagg',[(-3.5,136,V+1.4,1),(-5,142,V+1.4,1.2),(0,147.5,V+1.4,1.3),(5,142,V+1.4,1.2),(3.5,136,V+1.4,1)],ROST*1.1,18,7,3.3)
# ---------- den stängda boken på bordet, kring sitt eget 0 ----------
p,f=voxel([lada((0,.45,0),(15,.9,20.4)),lada((0,4.5,0),(15,.9,20.4)),vand(*ror([(-7.2,2.45,-10.2,2.5),(-7.2,2.45,10.2,2.5)],0,12,runda=(0,0)))],.42,2); p,f=glesa(p,f,520); stycke('bok',p,f,lambda P:np.clip(mix(A([.36,.15,.11])*(1+.09*rng.normal(0,1,(len(P),1))),A([.52,.30,.19]),.7*sm(6.2,7.4,np.abs(P[:,0]))*sm(8,10,np.abs(P[:,2]))),0,1),.3)
R=[]
for y in np.linspace(.9,4.1,9): R.append([(x+(.12 if i%2 else 0),y,z) for i,(x,z) in enumerate([(-6.5,-9.6),(6.9-.1*math.sin(y*9),-9.6),(6.9-.1*math.sin(y*9),9.6),(-6.5,9.6)])])
p,f=vand(*varv(R)); stycke('bok',p,f,np.repeat(A([[.80,.73,.58],[.68,.61,.47]])[np.arange(9)%2],4,axis=0),.3)
for z,w in((-3.4,8.4),(.4,6.2)): q,g=lada((0.6,5.05,z),(w,.16,1.5)); stycke('bok',q,g,A([.74,.58,.27]),3.3)
for z in(-7,7): rep('bok',[(-9.6,1.4,z,.35),(-9.9,2.5,z,.4),(-9.6,3.6,z,.35)],A([.62,.47,.20]),6,5,3.3)
# ---------- timmerboden vid gården: det man ser genom öppningarna på gaveln. Bodens egna mått (STIG.bod, skogstig.js): gaveln på x 115, rummet x 54..112, z -70..70 ----------
rng=np.random.default_rng(77); GB_=A([.42,.35,.28])
for i in range(12): brada('bod',(56,52,-66+i*12),(2.2,104,11.7),GB_*slump(.75,1.1),slit=.4,tal=3.8)
for s in(-1,1):
    for i in range(9): brada('bod',(85,6+i*11.7,s*69),(60,11.4,2),GB_*slump(.7,1.05),tal=4)
for i in range(12): brada('bod',(84,1.2,-66+i*12),(60,2,11.6),GB_*slump(.6,.85),tal=4.2)
for z in(4,-19,27): brada('bod',(100,52,z),(22,104,2.4) if z!=4 else (2.4,104,44),GB_*.7,tal=4.2)
def ved(x0,x1,y,z,r,sort,v):
    """ett vedträ med ändträet mot öppningen: runt, kluvet på mitten eller i fyra"""
    n=14; t=np.arange(n)/n*6.2832; q=np.c_[np.cos(t),np.sin(t)]*(1+.06*rng.normal(0,1,(n,1)))
    if sort: q[:,1]=np.maximum(q[:,1],-.05+.05*rng.normal(0,1,n)); q[:,1]-=.42
    if sort==2: q[:,0]=np.maximum(q[:,0],-.08+.04*rng.normal(0,1,n)); q[:,0]-=.38; q*=1.25
    klyv=(q[:,1]<-.3) if sort else np.zeros(n,bool); klyv=klyv|((q[:,0]<-.35) if sort==2 else False); c,s=math.cos(v),math.sin(v); q=q@A([[c,s],[-s,c]])*r; m=q.mean(0); R=[];C=[]; tr=VED*slump(.82,1.18); dx=slump(-1.6,1.6)
    for x,k,f in((x0,1,0),((x0+x1)/2,1.02,0),(x1-.5,1,0),(x1,.95,.78),(x1+.1,.8,1.05),(x1+.12,.62,.84),(x1+.14,.42,1.06),(x1+.14,.22,.82),(x1+.14,0,.7)):
        p=m+(q-m)*k; R.append(np.c_[np.full(n,x+dx),p[:,1]+y,p[:,0]+z]); C.append((np.where(klyv[:,None],tr*.86,BARK*1.25)*(1+.22*rng.normal(0,1,(n,1)))) if not f else tr*f*(1+.07*rng.normal(0,1,(n,1))))
    p,f=varv(R); nn=normaler(p,f); f=f if nn[-n:,0].mean()>0 else f[:,::-1]; stycke('bod',p,f,np.clip(np.vstack(C),0,1),.3)
def trave(z0,z1,y1,x1):
    y=7.; i=0
    while y<y1:
        z=z0+(4.6 if i%2 else 0)+slump(0,1.2)
        while z<z1: r=slump(4.3,5.5); ved(x1-34,x1,y+slump(-.5,.5),z,r,int(rng.choice([0,1,1,2])),slump(-.5,.5)+(math.pi if rng.random()<.3 else 0)); z+=r*1.98
        y+=8.3; i+=1
trave(34,66,80,106); trave(-64,-24,38,104)
for s in(33,67): brada('bod',(99,47,s),(3.4,94,3.4),GB_*.95)
# ovanför låga traven: en bräda på knektar med plank, en såg och en yxa i huggkubben
for s in(-62,-27): brada('bod',(88,55,s),(44,3.6,3.2),GB_)
for i in range(3):
    for j in range(3-(i==2)): brada('bod',(86+slump(-2,3),58.6+i*3.5,-56+j*12.4+i*1.5+slump(-1,1)),(48+slump(-3,4),3.1,11.4),A([.62,.50,.36])*slump(.8,1.12),tal=2.)
brada('bod',(103,44,30),(2.4,86,9),A([.60,.47,.33]),(0,.1,.10)); brada('bod',(106,40,37),(2.4,78,8),A([.48,.38,.28]),(0,-.1,.13))
rep('bod',[(60,92,-60,1.2),(60,95,-45,1.2),(60,92,-30,1.2)],TRA*1.2,10,7); p,f=lada((60,82,-45),(.5,7,31)); stycke('bod',p,f,A([.50,.50,.49]),3.3); rep('bod',[(60,92,-60,1),(60,79,-60.5,1)],TRA*1.2,4,6); rep('bod',[(60,92,-30,1),(60,79,-29.5,1)],TRA*1.2,4,6)
svarv('bod',(122,1,-46),[(0,0),(9.5,0),(9,3),(8.4,12),(8.6,18),(7.6,18.6),(4,18.7),(0,18.8)],lambda P:np.where((P[:,1]>18.3)[:,None],VED*(1+.16*np.sin(np.hypot(P[:,0],P[:,2])*3))[:,None],BARK*1.3*(1+.22*rng.normal(0,1,(len(P),1)))),18,.3)
rep('bod',[(121,21,-46,.85),(126,31,-42,.8),(132,41,-37,.9)],A([.60,.45,.29]),8,7); p,f=ror([(117.5,18.6,-48.5,1.1),(121,21.8,-46,2.1),(122.6,23.3,-44.9,1.9)],6,8,.35,(.6,0,-.8)); stycke('bod',p,f,A([.48,.49,.50]),3.3)
for i in range(26): a=slump(0,6.28); q=slump(9,20); sten('bod',(122+math.cos(a)*q*.7,1.6,-46+math.sin(a)*q),(slump(.8,1.9),.4,slump(.5,1)),VED*slump(.8,1.2),14)
# brädor som täcker springan under taket, som lutar
for s in(-1,1): brada('bod',(2,107.5,s*74),(232,10.5,3),GB_*.8,(0,0,.032),tal=4.2)
brada('bod',(116.5,109.5,0),(3,13.5,150),GB_*.9,tal=4)
# ---------- slut A på gården: brevlådan mitt i skogen (AL2) och klockan från vagnen (AL5). Används av slutgfx.js ----------
rng=np.random.default_rng(404); GUL=A([.80,.56,.13])
def plat(c,s,rot=(0,0,0),M=None,farg=GUL):
    """gul plåt: lacken har flagnat vid kanterna och rostat"""
    s=A(s,float); o=int(np.argmin(s)); a,b=[i for i in(0,1,2) if i!=o]; n,m=max(3,int(s[a]/1.3)),max(3,int(s[b]/1.3)); w=slump(0,20)
    for sid in(-1,1):
        P=np.zeros(((n+1)*(m+1),3)); u,v=np.meshgrid(np.linspace(-.5,.5,n+1),np.linspace(-.5,.5,m+1),indexing='ij'); P[:,a]=u.ravel()*s[a]; P[:,b]=v.ravel()*s[b]; P[:,o]=sid*s[o]/2+.22*brus(P+w,.22)*(1-(2*np.abs(u.ravel()))**4)*(1-(2*np.abs(v.ravel()))**4)
        F=A([t for i in range(n) for j in range(m) for t in((i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1),(i*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1))]); F=F if normaler(P,F)[:,o].mean()*sid>0 else F[:,::-1]
        k=np.minimum(s[a]/2-np.abs(P[:,a]),s[b]/2-np.abs(P[:,b])); r=np.clip(sm(1.6,0,k+1.1*brus(P+w,.5))*.9+sm(.75,1.05,brus(P+w,.33))+.35*sm(.5,1,brus(P*A([1,.25,1])+w,.6)),0,1); c=mix(farg*(1+.05*brus(P+w,.3)+.04*rng.normal(0,1,len(P)))[:,None],ROST*(1+.25*rng.normal(0,1,(len(P),1))),r*.85); q=P@vr(*rot).T+CE[0]; q=M(q) if M else q; stycke('post',q,F,np.clip(c,0,1),3.3)
CE=[None]
def pl(c,s,rot=(0,0,0),M=None,farg=GUL): CE[0]=A(c,float); plat(c,s,rot,M,farg); k=vr(*rot); o=int(np.argmin(s)); a,b=[i for i in(0,1,2) if i!=o]; H=[]; [H.append(CE[0]+k@A([(x*s[a]/2 if i==a else y*s[b]/2 if i==b else 0) for i in range(3)])) for x,y in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))]; [rep('post',[(*H[i],s[o]*.62),(*H[i+1],s[o]*.62)],mix(farg,ROST,.45),5,6,3.3,M) for i in range(4)]
# stolpen: grå, sprucken, med en sten mot foten
brada('post',(0,26,-2),(7.6,54,7.6),GRA*.95,(.02,0,.03),slit=.9,tal=1.2)
brada('post',(0,50.2,0),(24,2.6,17),TRA*.9)
# lådan: 34 bred, 28 hög, 24 djup, med öppningen fram (y 66-75)
pl((0,51.6,0),(33,1.1,23)); pl((-16.6,64,0),(1.1,25,23)); pl((16.6,64,0),(1.1,25,23)); pl((0,64,-11.8),(33,25,1.1)); pl((0,58.4,11.8),(33,13.6,1.1)); pl((-14.9,70.6,11.8),(3.4,11,1.1)); pl((14.9,70.6,11.8),(3.4,11,1.1)); p,f=lada((0,64,1),(31,1,19)); stycke('post',p,f,A([.05,.04,.035]),.3)
# välvt lock med droppkant, gångjärn och ett hänglås som ingen har nyckel till
t=np.linspace(-1,1,19); L_=[]
for x in np.linspace(-19.5,19.5,24):
    L_.append([(x,77.2+4.6*math.cos(v*1.25)+.25*math.sin(x*.7+v*3),v*14.6) for v in t]+[(x,76+4.6*math.cos(v*1.25),v*14.2) for v in t[::-1]])
p,f=varv(L_); f=vand(p,f)[1]; w=3.3; stycke('post',p,f,np.clip(mix(GUL*(1+.05*rng.normal(0,1,(len(p),1))),ROST*(1+.2*rng.normal(0,1,(len(p),1))),.9*np.clip(sm(1.8,0,np.minimum(19.5-np.abs(p[:,0]),14.6-np.abs(p[:,2]))+1.1*brus(p,.5))+sm(.6,1,brus(p,.3,2)),0,1)),0,1),3.3)
for s in(-1,1): g_=[[(s*19.4,77+4.5*math.cos(v*1.25),v*14.4) for v in t],[(s*19.4,76.2,v*14.4) for v in t]]; P=A(g_[0]+g_[1]); n=len(t); F=A([q for i in range(n-1) for q in((i,i+1,i+n+1),(i,i+n+1,i+n))]); F=F if normaler(P,F)[:,0].mean()*s>0 else F[:,::-1]; stycke('post',P,F,GUL*.8,3.3)
for s in(-1,1): rep('post',[(s*11-3,77.4,-13.6,1),(s*11+3,77.4,-13.6,1)],ROST,4,8,3.3)
# luckan har fallit ner på sina gångjärn, mot klykan
LU=lambda p:p@vr(-1.02,0,0).T+A([0,65.2,12.6]); pl((0,-5.4,.2),(27.5,10.6,1),(0,0,0),LU); [rep('post',[(s*9-2.4,0,0,.8),(s*9+2.4,0,0,.8)],ROST,4,8,3.3,LU) for s in(-1,1)]; rep('post',[(-3,-8.6,-1,.5),(-3,-8.9,-2.4,.55),(3,-8.9,-2.4,.55),(3,-8.6,-1,.5)],MASS,9,7,3.3,LU)
# flaggan på sidan, och posthornet i mässing
rep('post',[(18.2,60,-4,.6),(18.4,74,-4,.55),(18.6,86,-4.4,.5)],ROST,7,6,3.3); brada('post',(18.8,83,-.6),(.8,7,8),A([.55,.14,.11]),(0,0,.04)); svarv('post',(17.6,60,-4),[(0,-.8),(1.7,-.8),(1.7,.8),(0,.8)],MASS,10,rot=(0,0,math.pi/2))
rep('post',[(-7.5,60.5,12.8,.35),(-4,60.6,13,.42),(0,58.2,13.1,.5),(3.4,55.9,13,.5),(5.6,58.2,13,.55),(3.6,60.9,13,.6),(-.5,58.8,13.3,.75),(-4.2,56.3,13.2,1.1),(-7.2,55,13,1.8)],MASS*1.15,30,7,3.3)
def brev(c,rot,w=14,h=9.6,sort=0,boj=.8,d='post',tat=.9):
    """ett kuvert med flik, frimärke, stämpel, fönster och text. Platt i xy, framsidan mot +z"""
    s0=slump(0,9); PAP=[A([.90,.87,.80]),A([.80,.74,.61]),A([.66,.52,.36]),A([.89,.80,.74])][int(rng.integers(4)) if sort!=1 else 0]*slump(.92,1.04); R_=vr(*rot)
    for sid in(1,-1):
        ta=tat if sid>0 else 1.5; nx,ny=int(w/ta),int(h/ta); x,y=np.meshgrid(np.linspace(-.5,.5,nx+1)*w,np.linspace(-.5,.5,ny+1)*h,indexing='ij'); x,y=x.ravel(),y.ravel(); z=boj*(np.sin(x*.16+s0)+.5*np.sin(y*.3+x*.1+s0))
        F=A([t for i in range(nx) for j in range(ny) for t in((i*(ny+1)+j,(i+1)*(ny+1)+j,(i+1)*(ny+1)+j+1),(i*(ny+1)+j,(i+1)*(ny+1)+j+1,i*(ny+1)+j+1))])
        c_=PAP*(1+.025*rng.normal(0,1,(len(x),1)))-.10*np.maximum(sm(.8,0,w/2-np.abs(x)),sm(.8,0,h/2-np.abs(y)))[:,None]
        if sid>0:
            rad=lambda x0,x1,y0,st,nr:(x>x0)&(x<x1-((np.round((y-y0)/st)*3.1)%3))&(np.abs((y-y0)/st-np.round((y-y0)/st))<.30)&(y<y0+.3)&(y>y0-st*(nr-.6))
            c_=mix(c_,A([.16,.18,.30]),.8*rad(-.5,w*.38,-h*.02,1.5,3)); fm=(np.abs(x-w*.38)<1.35)&(np.abs(y-h*.31)<1.6); c_=mix(c_,A([[.62,.18,.14],[.20,.38,.52],[.30,.45,.24]][int(rng.integers(3))]),.95*fm); st=np.abs(np.hypot(x-w*.24,y-h*.27)-1.7); c_=mix(c_,A([.20,.20,.22]),.6*(st<.33))
            if sort==1: c_=mix(c_,A([.66,.08,.06]),.95*((np.abs(y-h*.34)<1.0)&(x<-w*.02)&(x>-w*.44))); c_=mix(c_,A([.55,.62,.66]),.6*((np.abs(y+h*.14)<2.0)&(x>-w*.42)&(x<-w*.06)))
        else: fl=np.abs(y-h*.5+np.maximum(0,(w*.5-np.abs(x)))*h*.62/(w*.5)); c_=mix(c_,PAP*.55,.8*(fl<.36))
        p=np.c_[x,y,z+sid*.16]@R_.T+A(c); stycke(d,p,F if sid>0 else F[:,::-1],np.clip(c_,0,1),.3)
# breven som har kört fast i öppningen: på högkant, tätt, åt alla håll
for i in range(13): x=-11.4+i*1.9; brev((x+slump(-.3,.3),71.6+slump(-1.2,1.8),12.6+slump(-1,3.2)),(slump(-.25,.18),math.pi/2+slump(-.30,.30),slump(-.16,.22)),slump(12,15),slump(8.2,9.8),int(rng.random()<.4),.35,tat=.7)
for i in range(5): brev((slump(-8,8),66.6+i*.55,18.5+slump(-1.5,2.5)),(-math.pi/2+.35+slump(-.12,.12),slump(-.1,.1),slump(-.6,.6)),sort=int(i%2==0),boj=.5)
rep('post',[(-13.6,72,9,1.9),(-12.8,72.4,19,1.95),(-12.2,71.6,25.5,1.9)],A([.72,.69,.62]),7,10); rep('post',[(-14.6,72.2,17,.25),(-12.8,74.4,17,.25),(-11,72.4,17,.25),(-12.8,70.4,17,.25),(-14.6,72.2,17,.25)],A([.55,.14,.11]),12,4)
for i in range(6): a=slump(0,6.28); brev((math.cos(a)*9,23.6+i*.3,3+math.sin(a)*8),(-math.pi/2+slump(-.08,.08),slump(-.08,.08),slump(0,6.28)),sort=i%2,boj=.3)
# högen på marken, två buntar med snöre
for i in range(30): a=slump(0,6.28); q=6+46*math.sqrt(rng.random()); brev((math.cos(a)*q,1.3+i*.09+.8*rng.random()+4*max(0,1-q/22),28+math.sin(a)*q*.62),(-math.pi/2+slump(-.16,.16),slump(-.14,.14),slump(0,6.28)),slump(12,16),slump(8.5,11),int(rng.random()<.45),slump(.3,1.1))
for (x,z,r_) in((25,21,.5),(-20,44,-.9)):
    k=vr(0,r_,0)
    for i in range(6): brev(k@A([slump(-.4,.4),0,slump(-.4,.4)])+A([x,2.2+i*1.05,z]),(-math.pi/2,0,r_+slump(-.05,.05)),14,9.6,int(i==5),.12)
    for ax in(0,1): u=A([7.3,0,0]) if ax==0 else A([0,0,5.1]); rep('post',[(*(k@(u*-1)+A([x,1.6,z])),.28),(*(k@(u*-1)+A([x,8.1,z])),.28),(*(k@u+A([x,8.1,z])),.28),(*(k@u+A([x,1.6,z])),.28)],A([.50,.36,.20]),22,5)
    rep('post',[(x-2,8.6,z-.8,.28),(x,8.5,z,.3),(x+2.2,9.1,z+.8,.28)],A([.50,.36,.20]),6,5)
# --- armen: kring stolpens mitt, klockan hänger på z 29, y 112 ---
SMI=lambda P:np.clip(mix(JARN*1.5*(1+.16*rng.normal(0,1,(len(P),1))),ROST*1.15,.6*sm(.1,.9,brus(P,.45,3))),0,1)
def smid(K,n=14,s=8,platt=1.,upp=None): p,f=ror(K,n,s,platt,upp); stycke('arm',p,f,SMI,3.3)
for y in(101,128):
    smid([(math.cos(a)*6.4,y,math.sin(a)*6.4,1.5) for a in np.linspace(0,6.283,15)],30,8,.45,(0,1,0))
    for s in(-1,1): svarv('arm',(s*6.3,y,5.2),[(0,-2.4),(1.1,-2.4),(1.1,-1.5),(.7,-1.4),(.7,1.6),(1.3,1.7),(1.1,2.5),(0,2.7)],JARN*1.7,6,rot=(0,0,math.pi/2))
brada('arm',(0,114.5,6.7),(5.4,34,1.5),ROST,mal=JARN*1.6)
for y in(108,121): svarv('arm',(0,y,7.6),[(0,0),(1.5,0),(1.3,.9),(0,1.1)],JARN*1.9,7,rot=(math.pi/2,0,0))
smid([(0,126,6.5,1.5),(0,126.3,18,1.35),(0,126,29,1.3),(0,126.6,35,1.15),(0,130,37.6,1),(0,132.3,35,.9),(0,130.6,32.6,.8),(0,129,34.2,.75)],34,8)
smid([(0,101,7,1.3),(0,103,15,1.25),(0,110,21.5,1.2),(0,119,24.5,1.15),(0,125,24.8,1.1)],20,8); smid([(0,113,7.5,.85),(0,114,13,.85),(0,117.4,15.6,.8),(0,120,13,.75),(0,117.8,11,.65),(0,116.6,13,.6)],20,7)
smid([(0,126,29,.95),(0,122.5,29,.9),(1.9,119.5,29,.85),(1.2,116,29,.85),(-1.6,115.4,29,.75)],14,7)
# en bit av vagnen följde med: röd bräda, avbruten, med spikarna kvar
brada('arm',(-7.5,139,6.4),(34,10,2.2),TRA,(0,0,-.10),slit=.9,mal=A([.45,.13,.10]),tal=1.1); brada('arm',(-5,149.4,6.5),(27,8.6,2.1),TRA,(0,0,-.06),slit=.9,mal=A([.45,.13,.10]),tal=1.1)
for (x,y) in((-4,139),(4,138),(-3,149.4),(4.5,149)): svarv('arm',(x,y,7.5),[(0,0),(.9,0),(.7,.5),(0,.6)],JARN*1.8,7,rot=(math.pi/2,0,0))
for (x,y,l) in((-24.5,142,5),(-24.8,139.5,3.4),(8.9,150.6,4),(8.7,148,2.6)): s=-1 if x<0 else 1; rep('arm',[(x,y,6.4,.9),(x+s*l,y+slump(-.6,.6),6.5,.12)],TRA*1.5,3,5)
# --- klockan, upphängd i 0 ---
BRO=A([.66,.46,.17]); ERG=A([.24,.40,.33])
def brons(P): h=np.abs(P[:,1]+24)%4; return np.clip(mix(BRO*(1+.07*rng.normal(0,1,(len(P),1))+.10*np.sin(P[:,1]*2.3)[:,None]),ERG,.62*sm(.35,.95,brus(P,.55,1)+.25*(np.abs(P[:,1]+18.7)<.6))),0,1)
def kl(K,n,s,farg,mt=3.3): p,f=ror(K,n,s); stycke('klocka',p,f,farg,mt)
kl([(math.cos(a)*2.5,-.5+math.sin(a)*2.9,0,.8) for a in np.linspace(-1.57,4.71,14)],26,8,brons); svarv('klocka',(0,0,0),[(2.4,-3.2),(2.9,-3.6),(2.7,-4.6),(3.6,-5.2),(5.9,-6.4),(6.9,-8.2),(7.2,-9.6),(7.7,-9.9),(7.7,-10.6),(7.2,-10.9),(7.5,-14),(8.1,-17.6),(8.7,-18.1),(8.7,-19),(8.5,-19.4),(9.6,-22),(11.3,-24),(11.9,-24.6),(11.7,-25.5),(10.6,-25.5),(9.4,-23.6),(8,-20),(6.9,-14),(6.4,-9),(0,-7.4)],brons,40)
kl([(0,-8,0,.6),(0,-16,.2,.65),(0,-23,.3,.8)],6,7,JARN*1.6); p,f=ell((0,-25,.3),(2.5,2.7,2.5),14,10); stycke('klocka',p,f,JARN*1.9,3.3)
SNO=A([.56,.16,.12]); kl([(0,-27,.3,.5),(.5,-33,.6,.55),(-.4,-40,.2,.55),(.2,-46,.5,.55)],14,7,lambda P:np.clip(SNO*(1+.3*np.sin(P[:,1]*4.2+P[:,0]*3))[:,None],0,1),.3)
p,f=ell((.2,-46.6,.5),(1.5,1.7,1.5),12,8); stycke('klocka',p,f,lambda P:SNO*(1+.22*np.sin(P[:,1]*5+P[:,0]*4))[:,None],.3)
for i in range(16): a=i*.393; kl([(.2+math.cos(a)*.6,-47.5,.5+math.sin(a)*.6,.3),(.2+math.cos(a)*1.5,-50.5,.5+math.sin(a)*1.5,.28),(.2+math.cos(a)*1.9+slump(-.4,.4),-53-slump(0,1.4),.5+math.sin(a)*1.9,.12)],4,4,SNO*slump(.75,1.2),.3)
# ---------- köksbordet mitt på gården (AL1): kring sitt eget mitt. Skivan på 58. Affischen ligger på (-4, 0) och ritas i slutgfx.js ----------
rng=np.random.default_rng(560); BJ=A([.68,.49,.29]); ROD=A([.56,.15,.13]); KRA=A([.84,.80,.70])
def rutn(d,nx,ny,f,farg,mt=.3,baksida=True):
    P=[];C=[]
    for i in range(nx):
        for j in range(ny): p=f(i/(nx-1),j/(ny-1)); P.append(p); C.append(farg(i/(nx-1),j/(ny-1)))
    F=A([t for i in range(nx-1) for j in range(ny-1) for t in((i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1),(i*ny+j,(i+1)*ny+j+1,i*ny+j+1))]); P=A(P); F=F if normaler(P,F)[:,1].mean()>0 else F[:,::-1]; stycke(d,P,F,np.clip(A(C),0,1),mt)
    if baksida: stycke(d,P-A([0,.18,0]),F[:,::-1],np.clip(A(C)*.6,0,1),mt)
# en bit av köksgolvet följde med: korkmatta i rutor, riven i kanten och uppvikt i hörnen
def golv(u,v):
    x,z=(u-.5)*178,(v-.5)*132+6; k=max(abs(u-.5)*2,abs(v-.5)*2); x+=(2.6*math.sin(z*.31)+1.4*math.sin(z*.83))*(abs(u-.5)*2)**6; z+=(2.2*math.sin(x*.27)+1.3*math.sin(x*.71))*(abs(v-.5)*2)**6; h=max(0,abs(u-.5)*2+abs(v-.5)*2-1.62); return(x,.7+.25*math.sin(x*.11)*math.sin(z*.13)+h*h*90*(1 if u>.5 or v>.5 else .35),z)
def golvf(u,v):
    x,z=(u-.5)*178,(v-.5)*132; r=(int((x+900)//14.8)+int((z+900)//14.6))%2; c=A([.70,.64,.50]) if r else A([.30,.36,.32]); fog=min((x+900)%14.8,(z+900)%14.6)<.9; s=.10*math.sin(x*.05+2)*math.sin(z*.07); c=c*(1+s+slump(-.05,.05)); c=c*.6 if fog else c; q=brus(A([[x,0,z]]),.06)[0]; return c*(1-.45*max(0,min(1,(q-.5)*2))) if q>.5 else c
rutn('kok',90,68,golv,golvf,baksida=False)
# bordet
for i in range(5): brada('kok',(0,56.3,-22.4+i*11.2),(93,2.6,11.1),BJ*slump(.93,1.06),tal=1.9)
for s in(-1,1): brada('kok',(0,51.6,s*23.5),(80,7,2.2),KRA,mal=KRA,tal=2); brada('kok',(s*40,51.6,0),(2.2,7,45),KRA,mal=KRA,tal=2)
for a in(-1,1):
    for b in(-1,1): svarv('kok',(a*40,1,b*23.4),[(0,0),(1.9,0),(2.1,2),(1.8,4),(2.5,6),(2.9,20),(3.2,34),(2.6,37),(3.5,39.5),(3.5,42),(2.8,43.5),(3.5,45),(3.6,54)],lambda P:np.clip(mix(KRA*(1+.06*rng.normal(0,1,(len(P),1))),BJ*.8,.8*sm(.6,.95,brus(P,.4,a+b*2))),0,1),14,.3)
# vaxduken: rödrutig, hänger ner över kanterna
def duk_(u,v):
    x,z=(u-.5)*112,(v-.5)*76; ox,oz=max(0,abs(x)-46.8),max(0,abs(z)-28.3); y=57.95; X=min(abs(x),46.8)*np.sign(x); Z=min(abs(z),28.3)*np.sign(z)
    if ox>0 or oz>0: y-=max(ox,oz)*.97+min(ox,oz)*.3; X+=np.sign(x)*(.5+.10*ox+.45*min(ox,oz)+.55*math.sin(z*.35)*min(1,ox/5)); Z+=np.sign(z)*(.5+.10*oz+.45*min(ox,oz)+.6*math.sin(x*.3)*min(1,oz/5))
    return(X,y,Z)
def dukf(u,v):
    x,z=(u-.5)*112,(v-.5)*76; a,b=(x+700)%7.2<3.6,(z+700)%7.2<3.6; c=ROD if a and b else mix(KRA*1.06,ROD,.5) if a or b else KRA*1.06; k=min(56-abs(x),38-abs(z)); c=ROD*.8 if k<1 else c; return A(c)*(1+slump(-.03,.03))*(1-.10*max(0,brus(A([[x,0,z]]),.08)[0]))
rutn('kok',124,86,duk_,dukf,baksida=False)
# stolarna: en utdragen, en har vält
def stol(M):
    k=dict(mal=KRA,M=M)
    p,f=voxel([ell((0,31,0),(13,1.6,12.4),22,8),lada((0,31,0),(19,2.4,19))],.8,4); p[:,1]-=.9*np.exp(-((p[:,0]/7)**2+(p[:,2]/7)**2))*(p[:,1]>31); p,f=glesa(p,f,700); stycke('kok',M(p),f,np.clip(mix(KRA*(1+.05*rng.normal(0,1,(len(p),1))),BJ*.85,np.clip(1.1*np.exp(-((p[:,0]/8)**2+(p[:,2]/8)**2))+.8*sm(.55,.9,brus(p,.35)),0,.85)*(p[:,1]>30)),0,1),.3)
    lac=lambda P:np.clip(mix(KRA*(1+.05*rng.normal(0,1,(len(P),1))),BJ*.8,.8*sm(.6,.95,brus(P,.5))),0,1)
    def pin(K,n=9,s=8): p,f=ror(K,n,s); stycke('kok',M(p),f,lac(p),.3)
    for a in(-1,1):
        pin([(a*8.6,30.5,8,1.6),(a*9.6,16,9,1.9),(a*10.8,1,10.4,1.2)]); pin([(a*8.2,30.5,-8,1.6),(a*9.2,16,-9.4,1.9),(a*10.4,1,-11.4,1.2)]); pin([(a*9.8,13,9.2,.9),(a*9.6,13.4,0,1.2),(a*9.5,13,-9.6,.9)],7); pin([(a*10.6,31.5,-9,1.35),(a*11.4,48,-11.6,1.5),(a*11.8,66,-14.6,1.2)])
    pin([(-9.6,13.2,0,.9),(0,13.2,0,1.2),(9.6,13.2,0,.9)],7)
    for i in range(5): x=-6.8+i*3.4; pin([(x,32,-10,.75),(x*1.06,47,-12,.95),(x*1.1,62,-14.4,.7)],7,7)
    pin([(-13.4,65,-14,1.3),(-7,67.4,-15.6,2.2),(0,68.2,-16,2.5),(7,67.4,-15.6,2.2),(13.4,65,-14,1.3)],16,10)
stol(lambda p:p@vr(0,1.25).T+A([-71,.9,-16])); stol(lambda p:(p@vr(-math.pi/2+.10,0,0).T+A([0,13,0]))@vr(0,-.75).T+A([74,1,44]))
# kaffekoppen på fat, termosen, korvtallriken, flaskorna, limburken med pensel, saxen, nubb och misslyckade annonser
POR=A([.88,.85,.77]); svarv('kok',(31,58.1,-13),[(0,0),(4,0),(4.6,.5),(7.6,1.5),(7.8,1.9),(4.4,1),(0,.8)],lambda P:mix(POR*(1+.03*rng.normal(0,1,(len(P),1))),A([.22,.33,.48]),.8*((np.abs(np.hypot(P[:,0],P[:,2])-7.1)<.45)&(P[:,1]>1))),24); svarv('kok',(31,59,-13),[(0,0),(2.4,0),(2.9,.5),(4.2,3.2),(4.6,5.6),(4.3,5.6),(4,4.6)],lambda P:mix(POR*(1+.03*rng.normal(0,1,(len(P),1))),A([.22,.33,.48]),.8*(np.abs(P[:,1]-5)<.4)),22); svarv('kok',(31,63.4,-13),[(0,.1),(4.1,.1),(4.1,-.3)],lambda P:mix(A([.15,.08,.05]),A([.45,.28,.15]),.7*(np.hypot(P[:,0],P[:,2])>3.5)),22); rep('kok',[(35.1,63.6,-13,.5),(38,63,-13,.5),(37.6,60.6,-13,.5),(34.4,60.4,-13,.5)],POR,10,7,3.3)
svarv('kok',(20,58,-20),[(0,0),(5,0),(5.3,.8),(5.2,13),(5.4,13.4),(5.2,14),(4.2,16.4),(3.6,17),(3.6,18),(4.2,18.2),(4.1,22.6),(3.6,23.4),(0,23.6)],lambda P:np.where((P[:,1]>17.9)[:,None],A([.80,.76,.66]),np.where(((P[:,1]<1.2)|(P[:,1]>13))[:,None],A([.55,.56,.56]),mix(A([.55,.16,.12]),A([.80,.62,.25]),((P[:,1]*1.1+np.arctan2(P[:,2],P[:,0])*1.9)%4<1.2)*.9)))*(1+.04*rng.normal(0,1,(len(P),1))),22); rep('kok',[(25,60,-21,.7),(28.4,62,-21.6,.75),(28.4,68,-21.6,.75),(25,70.4,-21,.7)],JARN*1.4,12,7,3.3)
svarv('kok',(33,58.1,11),[(0,0),(5.4,0),(6,.5),(10,1.7),(10.2,2.2),(6,1.1),(0,.9)],lambda P:POR*(1+.03*rng.normal(0,1,(len(P),1))),28); BRO_=A([.80,.56,.30])
for s in(-1,1): p,f=voxel([vand(*ror([(26.6,60.4,11+s*2.1,1.7),(33,60.6,11+s*2.4,2.1),(38.4,60.4,11+s*2.1,1.8)],10,10))],.5,3); p,f=glesa(p,f,240); stycke('kok',p,f,lambda P:mix(A([.90,.80,.60]),BRO_*(1+.08*rng.normal(0,1,(len(P),1))),sm(60,61.2,P[:,1]+.25*np.abs(P[:,2]-11))),.3)
rep('kok',[(28.6,61.8,11,1.5),(33,62.4,11,1.6),(39.8,62,11,1.5)],A([.58,.22,.13]),12,10,3.3); rep('kok',[(28.6+i*1.1,64.0-.02*i*i*.2,11+.9*math.sin(i*1.7),.42) for i in range(10)],A([.86,.66,.12]),30,6,3.3)
def flaska(x,z,farg,spets): svarv('kok',(x,58,z),[(0,0),(3,0),(3.3,.8),(3.3,10.4),(2.6,12.4),(2,13),(2,14),(1.3,14.4),(.6,18.4),(.3,18.6),(0,18.6)],lambda P:np.where((P[:,1]>12.9)[:,None],spets,mix(farg,A([.92,.88,.76]),.9*((P[:,1]>3.4)&(P[:,1]<8.8)&(P[:,2]>-.6)*(np.abs(P[:,1]-6.1)>.9))))*(1+.03*rng.normal(0,1,(len(P),1))),18)
flaska(40,-4,A([.66,.12,.09]),A([.80,.76,.66])); flaska(42,-13,A([.84,.62,.12]),A([.62,.14,.10]))
svarv('kok',(-33,58,-15),[(0,0),(4.9,0),(5.1,.5),(5,8.4),(5.3,9),(4.8,9),(4.6,7.4)],lambda P:mix(A([.70,.71,.69]),A([.25,.38,.30]),.9*((P[:,1]>1.8)&(P[:,1]<7)))*(1+.05*rng.normal(0,1,(len(P),1))),20); svarv('kok',(-33,65.2,-15),[(0,0),(4.7,0)],A([.84,.80,.68]),18); rep('kok',[(-32,63,-15.6,.6),(-28.8,69,-12.8,.65),(-25.4,75.4,-10,.5)],BJ,8,7); [rep('kok',[(-32.2+slump(-.8,.8),65.6,-15.7+slump(-.5,.5),.25),(-30.6+slump(-1,1),66.8,-14.4+slump(-.6,.6),.2)],A([.45,.34,.22]),2,3) for _ in range(12)]
for s in(-1,1): p,f=lada((-27,58.9,16),(13,.35,1.3)); p=(p-A([-27,0,16]))@vr(0,.5+s*.16).T+A([-27,0,16]); stycke('kok',p,f,A([.62,.64,.65]),3.3); a=.5-s*.16; q=A([-27,58.9,16])+A([-math.cos(a),0,math.sin(a)])*9.4; rep('kok',[(*(q+A([math.cos(t)*2.5,0,math.sin(t)*2])),.5) for t in np.linspace(0,6.28,11)],A([.60,.15,.12]),22,6,3.3)
for i in range(7): svarv('kok',(-20+slump(-5,5),58.1,24+slump(-3,3)),[(0,0),(.9,.1),(.6,.5),(.2,.6),(.1,1.5),(0,1.6)],MASS*1.2,8,rot=(slump(-.3,.3),0,slump(-.3,.3)))
def boll(x,y,z,r): p,f=ell((0,0,0),(r,r*.86,r),16,11); w=slump(0,9); p=p*(1+.20*np.sign(brus(p,1.1/r*3,w))*np.abs(brus(p,1.1/r*3,w))**.5+.08*rng.normal(0,1,len(p)))[:,None]; stycke('kok',p+A([x,y,z]),f,lambda P:np.clip(A([.90,.84,.68])*(1+.10*rng.normal(0,1,(len(P),1))),0,1)*np.where(rng.random((len(P),1))<.08,.45,1),.3)
for x,y,z,r in((-41,60.4,-3,2.5),(-38,60.2,7,2.2),(-52,3,40,3),(-28,3,58,2.8),(12,3.2,52,3.1),(38,2.8,-46,2.7),(-88,3,20,2.8)): boll(x,y,z,r)
# ---------- trasig gärsgård: 170 lång, störar i par med vidjor, slanor som har rasat ----------
rng=np.random.default_rng(31); GAR=A([.44,.40,.34])
def sla(a,b,r,d='gards',n=9):
    a,b=A(a,float),A(b,float); K=[(*(a+(b-a)*t+rng.normal(0,.7,3)*(0<t<1)),r*(1.1-.35*t)) for t in np.linspace(0,1,5)]; w=slump(0,9); p,f=ror(K,n,7,runda=(0,0)); N=normaler(p,f); t=enh(b-a); L=(p-a)@t; u=np.arctan2((p-a)@enh(np.cross(t,[0,1,.1])),(p-a)@enh(np.cross(t,np.cross(t,[0,1,.1])))); p=p+N*(.16*r*np.sin(u*3+w))[:,None]; c=GAR*slump(.8,1.25)*(1+.17*np.sin(u*4+L*.05+w)+.10*rng.normal(0,1,len(p)))[:,None]; c=mix(c,A([.30,.36,.15]),.6*sm(.5,.95,brus(p,.15,w))); c[-2:]=VED*.9; stycke(d,p,f,np.clip(c,0,1),.3)
for i,(x,l) in enumerate(((-72,.10),(-30,-.16),(14,.05),(58,.5))):
    for s in(-1,1): sla((x+slump(-1,1),-2,s*3.6),(x+math.sin(l)*58+slump(-2,2),58*math.cos(l)+slump(-7,5),s*3.1+slump(-1,1)),1.9)
    for y in((16,34) if i<3 else (20,)): X=x+math.sin(l)*y; rep('gards',[(X+math.cos(t)*3.2,y+1.0*t/3+.6*math.sin(t*2),math.sin(t)*6.1,.6) for t in np.linspace(0,11,20)],A([.34,.25,.17]),40,5)
for a,b in(((-96,6,0),(-12,31,1)),((-90,17,-1),(4,44,0)),((-66,3,1),(30,25,-1)),((-24,4,0),(40,33,1)),((-100,27,1),(-26,49,-1)),((14,2.4,12),(96,2.6,26)),((34,2.4,-9),(108,7,-22)),((24,2.4,24),(86,2.2,48)),((40,3,2),(92,18,4)),((-48,2.4,20),(8,2.4,34)),((66,2.3,-14),(104,2.5,10))): sla(a,b,slump(2,2.9),n=13)
for i in range(14): x=slump(-20,90); z=slump(-20,40); a=slump(0,6.28); l=slump(3,9); rep('gards',[(x,1,z,.7),(x+math.cos(a)*l,1.2,z+math.sin(a)*l,.15)],VED*slump(.7,1.1),2,4)
# ---------- nedfallen gren: 60 lång, med kvistar, lav och några barr ----------
def gren_(a,v,l,r,niv):
    K=[(*a,r)]; p=A(a,float); v=enh(v)
    for i in range(4): v=enh(v+rng.normal(0,.22,3)*A([1,.5,1])); p=p+v*l/4; p[1]=max(p[1],r+.2); K.append((*p,r*(1-.2*(i+1))))
    rep('gren',K,mix(A([.25,.19,.14]),A([.47,.50,.42]),.5*rng.random()),9 if niv<2 else 4,6 if niv<2 else 4)
    if niv<2:
        for i in range(5 if niv==0 else 3): q=K[1+int(rng.integers(4))]; gren_(q[:3],v+rng.normal(0,.85,3)*A([1,.45,1]),l*slump(.3,.5),max(.28,q[3]*.6),niv+1)
    else:
        for i in range(5): t=rng.random(); q=A(K[0][:3])*(1-t)+A(K[-1][:3])*t; w=enh(v*.7+rng.normal(0,.7,3)); rep('gren',[(*q,.16),(*(q+w*slump(2,3.4)),.07)],A([.18,.26,.12])*slump(.7,1.5),2,3)
gren_((-28,2.4,0),(1,.05,.1),58,2.2,0)
# ---------- vattentunnan (tunRita i gfx.js): 16 stavar, tre band, vattnet på 45. Insidan är blöt ----------
rng=np.random.default_rng(45); RT=lambda y:17.9+2.3*(1-((y-23)/25)**2); nS=17
for i in range(nS):
    a0=i/nS*6.2832; b=6.2832/nS*.47; topp=47.6+slump(-.7,.6); Y=np.concatenate([[0,.3],np.linspace(3,topp-1,13),[topp-.3,topp]]); w=slump(0,40); fb=A([[.40,.27,.17],[.34,.23,.15],[.46,.32,.20],[.30,.21,.15]][int(rng.integers(4))])*slump(.9,1.15); R=[];C=[]
    for k,y in enumerate(Y):
        r=RT(y); e=.35 if k in(0,len(Y)-1) else 0; ring_=[(a0+b*u*(1-e*.06),r-e-.45*abs(u)**4) for u in np.linspace(-1,1,7)]+[(a0+b*u,r-2.3) for u in np.linspace(1,-1,4)]; ring_=[(a,q+.10*math.sin(a*90+y*.1+w)) for a,q in ring_]
        for j,(a,q) in enumerate(ring_):
            g=1+.15*math.sin(a*110+w+.5*math.sin(y*.12))+.08*math.sin(a*260+y*.05)+slump(-.05,.05); c=fb*g
            if j<7: c=mix(c,A([.19,.15,.12]),.75*max(0,1-y/9)); alg=brus(A([[math.sin(a)*19,y*.35,math.cos(a)*19]]),.28)[0]; c=mix(c,A([.27,.34,.15]),.65*max(0,min(1,(alg-.35)*2))*(1-y/60)); c=mix(c,fb*.55,.6*(math.sin(a*37+1)>.72)*(y>14)); c=mix(c,A([.62,.52,.40]),.5*max(0,(y-45)/3))
            else: c=A([.17,.15,.11])*(.8+.3*rng.random()) if y<46.5 else c*.8
            C.append(c)
        R.append([(math.sin(a)*q,y,math.cos(a)*q) for a,q in ring_])
    for k in(0,len(Y)-1): R[k]=[tuple(A(R[k]).mean(0)*.0+A(p)) for p in R[k]]
    n=len(R[0]); m0,m1=A(R[0]).mean(0),A(R[-1]).mean(0); R=[[tuple(m0)]*n]+R+[[tuple(m1)]*n]; C=C[:n]+C+C[-n:]; p,f=varv(R); q=p-A([math.sin(a0)*(RT(24)-1.2),24,math.cos(a0)*(RT(24)-1.2)]); v=np.einsum('ij,ij->i',q[f[:,0]],np.cross(q[f[:,1]],q[f[:,2]])).sum(); stycke('tunna',p,f if v>0 else f[:,::-1],np.clip(A(C),0,1),.3)
def band(y,h,s0):
    R=[];n=44
    for yy,o in((y-h/2,-.3),(y-h/2,.5),(y-h*.3,.75),(y+h*.3,.75),(y+h/2,.5),(y+h/2,-.3)): R.append([(math.sin(a)*(RT(yy)+o),yy+.25*math.sin(a+s0),math.cos(a)*(RT(yy)+o)) for a in np.arange(n)/n*6.2832])
    p,f=vand(*varv(R)); stycke('tunna',p,f,lambda P:np.clip(mix(A([.27,.28,.29])*(1+.10*rng.normal(0,1,(len(P),1))),ROST*1.25,.75*sm(.0,.8,brus(P,.35,s0))),0,1),3.3)
    for k in(-.09,.09): a=s0+k; svarv('tunna',(math.sin(a)*(RT(y)+.7),y,math.cos(a)*(RT(y)+.7)),[(0,0),(.95,0),(.8,.5),(0,.75)],A([.34,.34,.34]),8,rot=(math.pi/2,0,0),M=(lambda c,a:(lambda p:(p-c)@vr(0,a).T+c))(A([math.sin(a)*(RT(y)+.7),y,math.cos(a)*(RT(y)+.7)]),a))
band(6.5,3.6,.7); band(19,3,2.2); band(38.5,3.6,1.1)
for i in range(11): a=i*.571+slump(-.1,.1); r=slump(3,5.4); sten('tunna',(math.sin(a)*slump(20,23),r*.25,math.cos(a)*slump(20,23)),(r,r*.62,r),A([.36,.37,.34])*slump(.8,1.2),70)
for i in range(70):
    a=slump(0,6.28); r=slump(20,26); l=slump(4,10); u=slump(0,6.28); rep('tunna',[(math.sin(a)*r,0,math.cos(a)*r,.45),(math.sin(a)*r+math.cos(u)*l*.18,l*.6,math.cos(a)*r+math.sin(u)*l*.18,.36),(math.sin(a)*r+math.cos(u)*l*.5,l,math.cos(a)*r+math.sin(u)*l*.5,.08)],A([.24,.33,.13])*slump(.7,1.4),3,3)
# skopan hänger på kanten, bort från där han doppar huvudet
svarv('tunna',(24.6,32,-5),[(0,0),(3.4,0),(3.9,.6),(4.1,5),(4.4,5.3),(3.8,5.2),(3.5,1),(0,.8)],lambda P:mix(A([.55,.57,.57])*(1+.06*rng.normal(0,1,(len(P),1))),ROST,.5*sm(.4,.9,brus(P,.7))),16); rep('tunna',[(21.2,36,-4.6,.5),(20.6,42,-4.4,.5),(19.8,48.6,-4.2,.5),(17.6,50,-3.8,.5),(15.6,48,-3.4,.45)],A([.55,.57,.57]),14,6,3.3)
# löven och barren som flyter: kring vattnets mitt
def flyt(x,z,a,l,c): u=A([math.cos(a),0,math.sin(a)]); w=A([-u[2],0,u[0]]); P=A([A([x,.12,z])+u*l*i+w*l*.42*j+A([0,.22*abs(j)*l*.2,0]) for i,j in((-1,0),(-.5,.75),(.2,.85),(1.1,0),(.2,-.85),(-.5,-.75),(.05,0))]); F=A([[6,i,(i+1)%6] for i in range(6)]); F=F if normaler(P,F)[:,1].mean()>0 else F[:,::-1]; stycke('flyt',P,F,np.clip(A(c)*A([1,1,1,1,1,1,.7])[:,None],0,1),.3)
for i in range(8): a=slump(0,6.28); r=slump(6,15.4); flyt(math.cos(a)*r,math.sin(a)*r,slump(0,6.28),slump(1.2,2.1),[[.72,.54,.14],[.60,.34,.12],[.38,.42,.16]][int(rng.integers(3))])
for i in range(16): a=slump(0,6.28); r=slump(3,16); b=slump(0,6.28); rep('flyt',[(math.cos(a)*r,.1,math.sin(a)*r,.12),(math.cos(a)*r+math.cos(b)*2.2,.12,math.sin(a)*r+math.sin(b)*2.2,.08)],A([.33,.26,.14]),2,3)
def uppstall(satt): [satt(k,k,(0,0,0)) for k in('spis','mob','matta','vagg')]; satt('bod','bod',(600,0,0)); satt('post','post',(900,0,0)); satt('kok','kok',(1400,0,0)); satt('gards','gards',(1700,0,0)); satt('gren','gren',(1700,0,90)); satt('tunna','tunna',(2000,0,0)); satt('flyt','flyt',(2000,45.6,0)); satt('arm','arm',(1100,0,0)); satt('klocka','klocka',(1100,112,29)); satt('bok','bok',(78,62.2,-1),vr=(0,.16,0))
BILDER={'kok':((1400,36,4),330,.5,150,34),'gards':((1706,20,30),330,.3,120,36),'tunna':((2000,26,0),125,.5,62,34),'hel':((10,50,-10),640,.75,330,32),'bord':((85,55,0),210,.8,120,34),'spis':((-130,55,-8),300,1.1,90,30),'post':((900,42,16),230,.55,70,36),'klocka':((1095,112,10),210,.7,20,36),'bod':((715,50,0),300,1.15,60,34),'vagg':((20,105,-95),330,.15,40,30)}
