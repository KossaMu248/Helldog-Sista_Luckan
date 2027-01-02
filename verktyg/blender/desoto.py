# Roffes DeSoto Custom från 1952 med lång hjulbas, utsidan. Läses in av bygg.py (behöver ingen grundform ur spelet).
# Nosen åt -x, marken på 0, en människa är 135 hög. Formen är mätt ur ägarens foton av bilen: lång limousinkupé med tre sidorutor, hel vindruta, hel bakruta, lösa runda bakskärmar. DESM i desoto.js har samma mått.
# kaross och tak färgas med de målade bilderna i desoto.js (rost, lister, dörrspringor), så färgen här är bara skuggan i vecken. krom är allt löst. Insidan är kupe.py.
exec(compile(open(f'{HAR}/former.py',encoding='utf-8').read(),f'{HAR}/former.py','exec'))
VIT=A([1.,1.,1.]); KROM=A([.74,.76,.76]); KROMM=A([.42,.44,.45]); SV=A([.05,.05,.058]); GUMMI=A([.085,.085,.095]); ROST=A([.33,.17,.09]); SKEN=A([.93,.88,.72]); ROD=A([.55,.06,.04]); BARN=A([.75,.42,.12])
HJ=[(-145,25,50),(124,25,53)]; RH=25.
n1=lambda P,f=1.,s=0.:np.sin(P[:,0]*.31*f+np.sin(P[:,2]*.27*f+s)*2.1)*np.sin(P[:,1]*.37*f+P[:,2]*.19*f+s)*.6+np.sin(P[:,0]*.9*f+P[:,1]*1.1*f+s)*np.sin(P[:,2]*.83*f-P[:,1]*.4*f)*.4
kr=lambda P:mix(mix(KROM,KROMM,sm(.3,.9,n1(P,.8,2))*.6),ROST,sm(.34,.72,n1(P,1.6,6))*.85)
def skal(S,n,z0=0,nx=90,m=44):
    """skal genom tvärsnitt: S=[x, underkant, överkant, halva bredden], n hur kantigt snittet är"""
    C=kurva(S,nx); R=[]
    for x,b,t,w in C: a=np.arange(m)/m*2*math.pi; c,s=np.cos(a),np.sin(a); e=2/n; R.append(np.c_[np.full(m,x),(b+t)/2+(t-b)/2*np.sign(s)*np.abs(s)**e,z0+w*np.sign(c)*np.abs(c)**e])
    p,f=varv(R); k=len(R); p=np.vstack([p,[R[0].mean(0)],[R[-1].mean(0)]]); f=np.vstack([f,[[(j+1)%m,j,k*m] for j in range(m)],[[(k-1)*m+j,(k-1)*m+(j+1)%m,k*m+1] for j in range(m)]]); return vand(p,f)
# ---------- karossen: kropp, fyra skärmar, huvens rygg, bagageluckan ----------
KR=[(-200,38,60,30),(-193,26,75,38),(-168,21,82,45),(-120,19,86,50),(-70,18,87,54),(0,17,87,57),(70,18,87,57),(118,20,87.5,56),(146,22,87.5,53),(168,26,84,47),(184,30,77.5,42),(196,34,67,37),(205,40,55,30),(208,45,51,24)]
FS=[(-201,48,73,10),(-193,33,77,16),(-172,24,79,18.5),(-136,23,79.5,19),(-95,23,78.5,16.5),(-50,22,75,11.5),(0,26,67,6)]
BS=[(78,33,50,6),(81,27,61,13),(89,23,68,19),(104,22,70.5,22),(146,22,70.5,22),(176,25,69.5,20.5),(199,30,66,17),(211,36,60,12),(216,44,54,6)]          # bakskärmarna: egna runda former, med en dal in mot luckan
L=[skal(KR,3.1)]
for q in(-1,1): L+=[skal(FS,2.7,q*49),skal(BS,2.35,q*50)]
L+=[skal([(-201,57,70,14),(-194,60,81,23),(-182,62,87.5,27),(-160,66,91,29),(-120,70,93.5,31),(-88,74,93,36),(-66,76,88,36)],2.3),skal([(126,62,88,46),(150,56,91.5,46),(168,48,90,45),(184,42,85,42.5),(196,38,77,39),(205,37,66,34),(210,40,55,26)],2.3)]   # bagaget: högt och runt, faller brant först längst bak
P,F=voxel(L,1.5,5,.5)
for x,y,z in HJ:
    for q in(-1,1): p,f=cyl((x,0,q*60),30 if x<0 else 28.5,48,2,44); P,F=minus(P,F,p*A([1,1. if x<0 else .95,1])+A([0,19 if x<0 else 18,0]),f)       # skärmen täcker däckets överkant
P,F=minus(P,F,*lada((26,84,0),(102,24,46.5),8)); P,F=minus(P,F,*lada((-194,47,0),(15,8,43),6))                       # kupén, och gapet där gallret satt
P,F=glesa(P,F,10500)
for c,r,d in(((-168,58,68),12,2.4),((168,57,-68),10,2.2),((34,50,-58),15,1.8),((178,68,64),9,2.),((-30,44,58),13,1.5),((-150,92,-14),12,1.3)):   # bucklor
    N_=normaler(P,F); v=np.linalg.norm(P-Yta(P,F).nara(c)[0],axis=1)/r; P=P-N_*(d*np.exp(-v*v*2)*(v<2))[:,None]
stycke('kaross',P,F,VIT,1.4); Y=Yta(P,F)
# hjulhusen inuti, svarta
for x,y,z in HJ:
    for q in(-1,1): p,f=cyl((x,y+1.5,q*45),28.4 if x<0 else 27,20,2,30); stycke('svart',p,f[:,::-1],SV*.5,.2)
B_=lambda d,*a,f=kr,mt=3.3,r=1.:stycke(d,*lada(*a,r),f,mt)
K=lambda g,f=kr,mt=3.3,d='krom':stycke(d,*g,f,mt)
def kring(pk,r,f=kr,n=30,s=8,platt=1.,lyft=.3,mt=3.3,Y_=None,d='krom'):
    """list som följer karossen"""
    Q=[]
    for q in kurva(A(pk,float),n): p,nn=(Y_ or Y).nara(q); Q.append((*(p+nn*lyft),r))
    K(ror(Q,0,s,platt),f,mt,d)
# ---------- taket: eget skal med riktiga hål för rutorna ----------
TS=[(-92,58,86,46),(-78,54,99,50),(-58,52,119,51.5),(-32,52,128.5,52),(8,52,132,52),(62,52,132.5,52),(92,53,130,51.5),(114,54,124,50.5),(132,55,114,49),(145,57,102.5,47),(153,60,92.5,44.5),(157,64,85,42)]         # utåtböjt hela vägen ner till listen
H,G=skal(TS,3.7,0,120,60); H,G=voxel([(H,G)],1.3,3); inn=[(a+(3.4 if a<0 else -3),b-14,c-2.8,w-2.8) for a,b,c,w in TS]; H,G=minus(H,G,*skal(inn,3.7,0,100,50))
def prisma(pol,z0,z1,axel='z'):
    """ett hål med mjuka hörn, rakt genom"""
    q=A(pol,float); R=[]; c=q.mean(0); M=[]
    for i in range(len(q)):
        a,b,d=q[i-1],q[i],q[(i+1)%len(q)]; u,v=(a-b),(d-b); k=min(6,np.linalg.norm(u)*.4,np.linalg.norm(v)*.4); u,v=u/np.linalg.norm(u)*k+b,v/np.linalg.norm(v)*k+b
        M+=[(1-t)**2*u+2*t*(1-t)*b+t*t*v for t in np.linspace(0,1,6)]
    M=A(M); R=[np.c_[M,np.full(len(M),z)] if axel=='z' else np.c_[np.full(len(M),z),M[:,1],M[:,0]] for z in(z0,z1)]; n=len(M); p,f=varv(R); p=np.vstack([p,[R[0].mean(0)],[R[1].mean(0)]]); f=np.vstack([f,[[(j+1)%n,j,2*n] for j in range(n)],[[n+j,n+(j+1)%n,2*n+1] for j in range(n)]]); return vand(p,f),M
# framrutan är en enda öppning: Roffe ska kunna ta sig ut genom den. Posten mellan ventilationsrutan och glaset är en egen del (vinge) som spelet kan fälla ner
RUT=[[(-67,88),(-51,112),(-46,115.5),(-6,118),(-4,88)],[(3,88),(2,118),(57,118),(60,88)],[(69,88),(68,117),(86,117),(102,112),(114,103),(119.5,93),(117,88)]]; RING=[]
for pol in RUT:
    (p,f),M=prisma(pol,-70,70); H,G=minus(H,G,p,f); RING.append(M)
fram,MF=[],[]
(p,f),M=prisma([(-43,87),(43,87),(39,111),(31,117),(-31,117),(-39,111)],-125,-38,'x'); H,G=minus(H,G,p,f); MF.append(M)          # hel vindruta, hel bakruta
(p,f),M=prisma([(-39,92),(39,92),(36,108),(28,115.5),(-28,115.5),(-36,108)],98,175,'x'); H,G=minus(H,G,p,f); fram.append(M)
H,G=snitt(H,G,(0,77,0),(0,1,0)); H,G=glesa(H,G,5200); stycke('tak',H,G,VIT,2.2); Yt_=Yta(H,G)
# krom runt rutorna, och själva glaset
def glas(M,o,r,f=kr,mt=3.3,d='krom'):
    """M: konturen i (a,y), o(a,y) ger startpunkt och riktning. Lägger kromkant och ett glas som följer taket"""
    Q=[]
    c=M.mean(0)
    for a,y in M:
        h=None
        for k in(1.0,1.02,1.045,1.07,1.1,1.14): 
            b=c+(A([a,y])-c)*k+A([0,0]); s,v=o(*b); h=Yt_.ra(s,v,60)
            if h is not None: break
        if h is not None: Q.append(h-A(v)*.35)
    if len(Q)<6: return
    Q=A(Q); K(ror([(*p,r) for p in np.vstack([Q,Q[:1]])],0,7,runda=(0,0)),f,mt,d); g=Q+A(v)*1.3; m=g.mean(0); R=[m+(g-m)*k for k in(1,.66,.33)]; n=len(Q); p,f=varv(R); p=np.vstack([p,[m]]); f=np.vstack([f,[[2*n+j,2*n+(j+1)%n,3*n] for j in range(n)]]); f=f if (normaler(p,f).mean(0)@A(v))<0 else f[:,::-1]; stycke('glas',p,f,VIT,4)
for M in RING:
    for q in(-1,1): glas(M,lambda a,y,q=q:((a,y,q*62),(0,0,-q)),.9,SV*.8,.6,'svart')
for q in(-1,1):
    e=[Yt_.ra((x,y,q*62),(0,0,-q)) for x,y in((-43,84.5),(-44.5,119.5))]; K(ror([(*(e[0]+(e[1]-e[0])*t+A([0,0,q*1.1*math.sin(t*3.1416)])),1.15) for t in np.linspace(0,1,9)],0,8,runda=(0,0)),kr,3.3,'vinge')
for M in MF: glas(M,lambda a,y:((-112,y,a),(1,0,0)),1.1)
for M in fram: glas(M,lambda a,y:((172,y,a),(-1,0,0)),1.05)
for q in(-1,1):
    kring([(-80,90,q*50),(-62,108,q*49),(-44,118.5,q*47),(-10,125.5,q*45),(50,126,q*45),(90,122,q*46),(112,115,q*46),(130,105,q*46),(142,95,q*45),(150,88,q*44)],.8,Y_=Yt_,n=50); kring([(-58,83.6,q*60),(20,83.6,q*62),(110,83.6,q*60),(138,83,q*58),(152,83,q*54),(160,86,q*44)],1.15,n=60,lyft=.5)   # regnlisten och kromet under rutorna
K(ror([(*(Yt_.ra((178,88.2,z),(-1,0,0))+A([.5,0,0])),1.1) for z in np.linspace(-37,37,24)],0,8))                     # listen går runt under bakrutan
# ---------- lister, handtag ----------
for q in(-1,1):
    kring([(-188,51,q*62),(-145,50,q*72),(-100,49,q*68),(-82,48.6,q*64)],1.25,platt=.7,n=40); kring([(-112,46.4,q*68),(-104,45.4,q*67),(-82,45.4,q*64)],1.9,platt=.6,n=14); kring([(-79,47.6,q*64),(-26,47,q*62)],1.15,platt=.7,n=24); kring([(81,45.6,q*64),(96,45.6,q*74),(140,45.6,q*76),(180,45.8,q*72),(208,46,q*58)],1.3,platt=.7,n=44)
    K(ror([(*(Y.ra((x,28.,q*120),(0,0,-q))+A([0,0,q*.3])),1.0) for x in np.linspace(-106,84,48)],0,8,.7))                       # listen längs tröskeln: samma höjd hela vägen
    for x in(-15,6):
        p,nn=Y.nara((x,75,q*62)); K(ror([(*(p+A([-5.4,0,0])+nn*1.8),.9),(*(p+A([-2,.3,0])+nn*2.6),1.3),(*(p+A([3,.3,0])+nn*2.6),1.3),(*(p+A([6,0,0])+nn*1.3),1.5)],9,9)); K(ell(p+A([6.4,0,0])+nn*.6,(2.2,2.2,1.4),12,8))
p,nn=Y.nara((188,57,70)); K(ell(p,(4.6,4.6,1.),18,8),VIT*.11,1.6); K(ror([(*(p+A([math.cos(a)*4.7,math.sin(a)*4.7,.5])),.4) for a in np.linspace(0,6.2832,25)],0,6,runda=(0,0)))                                    # tanklocket
# ---------- nosen: gapet är tomt, tänderna är borta ----------
B_('svart',(-180.4,47,0),(1.2,8.4,43),f=SV*.45,mt=.2)
K(ror([(-199,39,-24,1.5),(-201.5,38.8,-36,1.7),(-203.4,41,-47,1.8),(-204,49,-52,1.8),(-204,56,-45,1.9),(-203.4,57.4,-20,2.1),(-205,57.8,0,2.2),(-203.4,57.4,20,2.1),(-204,56,45,1.9),(-204,49,52,1.8),(-203.4,41,47,1.8),(-201.5,38.8,36,1.7),(-199,39,24,1.5)],90,10))
# strålkastarna: djup krompanna, räfflat glas
for q in(-1,1):
    K(ror([(-196,68,q*51,11.),(-202,68,q*51,11.4),(-205,68,q*51,10.8),(-205.8,68,q*51,9.8)],0,30,runda=(0,0))); K(ell((-205.2,68,q*51),(3.,9.4,9.4),30,14),lambda P:SKEN*(.80+.16*np.sign(np.sin(P[:,2]*2.1)))[:,None],4,'lykta'); K(ror([(-205.4,68+math.cos(a)*10.,q*51+math.sin(a)*10.,.9) for a in np.linspace(0,6.2832,37)],0,8,runda=(0,0)))
    # bakljusen: krompinne med rött glas
    K(ror([(205,64,q*50,2.6),(211,63,q*50,3.8),(214.6,55,q*50,5.4),(214.6,43,q*50,5.2),(211,37,q*50,3)],22,16,.8)); K(ell((217.2,54.5,q*50),(3.,7.4,4.2),18,12),lambda P:ROD*(.85+.3*np.sign(np.sin(P[:,1]*1.9)))[:,None],4,'brom'); K(ell((217.2,43.6,q*50),(2.6,4.,4.3),14,9),SKEN,3.5)
# ---------- stötfångarna: dubbelvälvd plåt som går runt hörnen, med horn ----------
def fangare(x,s,y):
    bredd=1.05 if s>0 else 1; bana=A([1,1,bredd])*kurva([(x-s*32,y,-70),(x-s*18,y,-69),(x-s*5,y,-57),(x+s*1,y,-30),(x+s*3.5,y,0),(x+s*1,y,30),(x-s*5,y,57),(x-s*18,y,69),(x-s*32,y,70)],64); T=np.gradient(bana,axis=0); R=[]
    for c,t in zip(bana,T):
        u=enh(np.cross(t,(0,1,0)))*(1 if s*1>0 else 1); u=u if (u@A([s,0,0])+ (u@A([0,0,np.sign(c[2])]))*.9)>0 else -u
        R.append([c+u*a+A([0,b,0]) for a,b in((-2.2,7.),(1.4,7.4),(3.4,5.2),(3.,1.8),(2.2,0),(3.2,-1.8),(3.4,-5),(1.2,-7),(-2.2,-6.6),(-1.2,0))])
    p,f=vand(*varv(R)); K((p,f))
    for z in(-27,27): K(ror([(x+s*3,y-9,z,2.6),(x+s*6.6,y-5,z,3.3),(x+s*7.6,y+3,z,3.7),(x+s*6.4,y+9,z,3.4),(x+s*3.,y+12.6,z,2.1)],16,14,1.1,(0,0,1)))
    for z in(-30,30): stycke('svart',*ror([(x-s*2,y-2,z,2),(x-s*22,y-3,z,2)],3,8),SV*1.3,.5)
fangare(-210,-1,28); fangare(219,1,26)
# ---------- huven: luftintaget, listen och mannen som letade efter guld ----------
yo=lambda x,z=0:Y.ra((x,140,z),(0,-1,0))[1]
K(ror([(x,yo(x)+.3,0,.6) for x in np.linspace(-146,-90,24)],0,8)); hy=yo(-160)
stycke('huvsk',*glesa(*voxel([ell((-148,yo(-148)-.4,0),(17,5.4,15),22,14),ell((-130,yo(-130)-.6,0),(20,3.,10),20,12)],1.1,5),700),VIT,1.4)
K(ror([(-163+abs(math.sin(a))*0+(math.cos(a)>0)*0,hy+2.2+math.sin(a)*3.,math.cos(a)*14.5,1.15) for a in np.linspace(0,6.2832,41)],0,8,runda=(0,0))); stycke('svart',*ell((-162,hy+2.2,0),(1.2,2.8,14),20,10),SV*.4,.2)
for z in range(-10,11,4): K(ror([(-163.4,hy-.2,z,.5),(-163.4,hy+4.6,z,.5)],2,6))
K(ror([(-163,hy+5.4,0,1.5),(-150,yo(-150)+5.8,0,1.3),(-134,yo(-134)+2.6,0,.5)],12,8,.7,(0,1,0)))                     # fenan på skopan
em=Y.ra((-260,73.6,0),(1,0,0)); K(ror([(em[0]-.4,em[1]+.8,-8.5,.5),(em[0]-1,em[1],-4,1.5),(em[0]-1.3,em[1]-.3,0,2.1),(em[0]-1,em[1],4,1.5),(em[0]-.4,em[1]+.8,8.5,.5)],18,8)); K(ell((em[0]-1.2,em[1]+2.3,0),(.9,1.7,1.5),10,8))   # märket mellan namnet och remsan
for q in(-1,1):                                                        # springan runt huven, huvgångjärn, torkare
    Q=[(x,140,q*w) for x,w in((-196,24),(-182,30),(-150,33),(-120,35),(-92,38))]; kring([Y.ra(a,(0,-1,0)) for a in Q],.42,SV*.7,40,5,1,-.05,.3)
    p0=A([-90,yo(-90,q*13)+1,q*13]); K(ell(p0,(2.,1.8,2.),12,8)); K(ror([(*p0,.7),(-86,95.5,q*20,.55),(-82,99,q*26,.5)],8,6),KROMM); stycke('svart',*ror([(-87.5,94,q*9,.5),(-85,96,q*22,.55),(-83,97,q*34,.5)],8,5),SV,.5)
# ytorna för den gula remsan på huven och namnet över gapet: bilderna läggs på i spelet (DESOG). De följer plåten
def dekal(d,X,Z,ra,ut):
    P=A([ra(x,z)+ut for x in X for z in Z]); a=len(Z); F=A([t for i in range(len(X)-1) for j in range(a-1) for k in [i*a+j] for t in([k,k+1,k+a+1],[k,k+a+1,k+a])]); n=normaler(P,F).mean(0); stycke(d,P,F if n@ut>0 else F[:,::-1],VIT,1.4)
dekal('gul',np.linspace(-5.5,5.5,9),np.linspace(-29,29,25),lambda t,z:Y.ra((-240+t*.7071,134+t*.7071-abs(z/29)**2*3,z),(.7071,-.7071,0)),A([-.4,.4,0]))
dekal('namn',np.linspace(60.6,68.6,7),np.linspace(-29,29,25),lambda y,z:Y.ra((-260,y,z),(1,0,0)),A([-.7,.3,0]))
# barr och löv som samlats i fåran mellan huven och vänster skärm, och under vindrutan
BARR=A([.30,.17,.08])
for i in range(95):
    if i<62: x,z=slump(-158,-84),39+slump(-4,4)
    else: x,z=slump(-92,-86),slump(-36,40)
    a=slump(0,3.14); l=slump(1.6,3.6); g=Y.ra((x,140,z),(0,-1,0))
    if g is None: continue
    u=A([math.cos(a)*l,slump(-.1,.5),math.sin(a)*l]); stycke('svart',*ror([(*(g+A([0,.5,0])-u),.26),(*(g+A([0,.6,0])+u),.2)],2,4),BARR*slump(.7,1.6),.3)
for x,z in((-120,40),(-104,37),(-96,42),(-140,38),(-90,18),(-89,-20)):
    g=Y.ra((x,140,z),(0,-1,0)); stycke('svart',*ell(g+A([0,.7,0]),(slump(1.6,2.6),.3,slump(1.,1.8)),9,5),A([.42,.20,.07])*slump(.8,1.3),.3)
B_('svart',(205,31,0),(7,8,46),f=lambda P:mix(SV,ROST*.8,sm(.1,.7,n1(P,1.,4))),mt=.4,r=3)                       # plåten mellan luckan och stötfångaren
# den rostiga dragbalken under bakre stötfångaren, med två krokar
bf=lambda P:mix(SV*1.3,mix(ROST,A([.52,.30,.16]),sm(-.2,.6,n1(P,2.2,3))),sm(-.25,.15,n1(P,1.3,8)))
B_('svart',(222.5,17.6,0),(1.6,2.6,41),f=bf,mt=.9,r=.5)
for z in(-31,31): stycke('svart',*ror([(219,17,z,1.8),(222.6,12.5,z,1.8),(222.6,8.6,z,1.5)],8,8),bf,.9)
# spegeln på förardörren
p,nn=Y.nara((-66,84,54)); K(ror([(*p,1.3),(-66,86,61,.9),(-67,91,64,.9)],8,8)); K(ell((-68,93.4,65),(4.,6.2,6.2),20,12)); K(ell((-64.6,93.4,65),(.9,5.,5.),18,8),A([.25,.31,.36]),4)
# ---------- bagageluckan, registreringsskylten, avgasröret, kroken ----------
lu=lambda y,z=0:Y.ra((280,y,z),(-1,0,0))
e=lu(66); K(ror([(e[0]+.6,64.4,-19,.7),(e[0]+1.8,65,-10,1.7),(e[0]+2.4,65.2,0,2.2),(e[0]+1.8,65,10,1.7),(e[0]+.6,64.4,19,.7)],20,9)); K(ror([(e[0]-.4,68.6,-12,.8),(e[0]-.2,69.6,0,1.2),(e[0]-.4,68.6,12,.8)],14,8)); K(ell((e[0]-.2,72,0),(1.2,2.2,1.2),10,8))
for z in(-14,14): h=lu(57.5,z); K(ror([(h[0]-1,57.5,z,1.6),(h[0]+3.4,57.5,z,1.4),(h[0]+4,57.5,z,2.1),(h[0]+5.6,57.5,z,1.9)],8,10))
sk=max(lu(54)[0],lu(48)[0]); B_('krom',(sk+.3,48,0),(1,7.4,18.4),r=.8)
for q in(-1,1): Q=[(x,140,q*w) for x,w in((158,38),(176,37),(196,33))]; kring([Y.ra(a,(0,-1,0)) for a in Q],.4,SV*.7,26,5,1,-.05,.3)
K(ror([(150,15,-34,2.4),(190,15,-35,2.4),(214,13,-36,2.7)],10,14),ROST,1); stycke('svart',*ell((214.6,12.9,-36),(.9,2.2,2.2),12,7),SV*.3,.2); B_('svart',(0,17.5,0),(150,3,36),f=SV*.9,mt=.3,r=2)
K(ror([(196,20,0,2.6),(218,17,0,2.4),(226,18,0,2)],6,10),KROMM); K(ell((227,21.6,0),(3.6,3.6,3.6),14,10))
for q in(-1,1):                                                        # stänklappar
    for x in(-112,155): B_('svart',(x,17,q*54),(.7,9,9),f=SV*1.1,mt=.3,r=.4)
# ---------- hjulen: navet i nollan, utsidan åt +z ----------
def hjul(d,vit):
    W=7.6; pr=[(14.6,-W*.86),(18,-W),(22,-W*1.02),(24.2,-W*.8),(25,-W*.5),(25.1,0),(25,W*.5),(24.2,W*.8),(22,W*1.02),(18,W*1.0),(14.6,W*.86)]; R=[]
    for i in range(72): a=i/72*6.2832; R.append([(math.cos(a)*(r-(.55 if abs(z)<W*.6 and i%2 and r>24.6 else 0)),math.sin(a)*(r-(.55 if abs(z)<W*.6 and i%2 and r>24.6 else 0)),z) for r,z in pr])
    R=A(R+R[:1]); k,n=R.shape[:2]; p=R.reshape(-1,3); f=A([t for i in range(k-1) for j in range(n-1) for a in [i*n+j] for t in([a,a+1,a+n+1],[a,a+n+1,a+n])]); f=f if (normaler(p,f)[5]@p[5])>0 else f[:,::-1]; stycke(d,p,f,lambda P:GUMMI*(1+.3*n1(P,.8))[:,None],.5)
    def skiva(pr,farg,mt,n=48):
        R=[[(math.cos(a)*r,math.sin(a)*r,z) for a in np.arange(n)/n*6.2832] for r,z in pr]; p,f=varv(R); nn=normaler(p,f)[n//2]; f=f if nn[2]>=-1e-3 else f[:,::-1]; stycke(d,p,f,farg,mt)
    if vit: skiva([(22.6,W*.98),(21,W*1.1),(17.4,W*1.09),(16,W*.98)],lambda P:mix(A([.80,.77,.68]),A([.42,.36,.28]),sm(.2,.9,n1(P,1.1,3))*.8),.6)
    else: [skiva([(r+.5,W*1.0),(r,W*1.09),(r-.5,W*1.0)],GUMMI*1.5,.5) for r in(21.4,18.6)]
    skiva([(15.6,W*.95),(14.8,W*1.02),(13.6,W*.72),(12.4,W*.34),(10,W*.28),(8.4,W*.58),(6.4,W*.66),(0.01,W*.66)],lambda P:mix(A([.20,.115,.075]),ROST*.7,sm(.1,.7,n1(P,1.2,1))),1.1); skiva([(15.5,W*1.0),(14.9,W*1.1),(14.1,W*1.0)],kr,3.3)
    if 1:
        for i in range(5): a=i*1.2566; stycke(d,*cyl((math.cos(a)*5.4,math.sin(a)*5.4,W*.8),1.25,2.4,2,6),KROMM,2)
        skiva([(3.4,W*.66),(3.2,W*1.0),(2.4,W*1.12),(.01,W*1.14)],ROST*.9,1)
    for i in range(10): a=i*.6283+.3; stycke(d,*ell((math.cos(a)*11.2,math.sin(a)*11.2,W*.34),(1.05,1.05,.5),8,5),SV*.4,.2)
hjul('hjulf',False); hjul('hjulb',True)
def uppstall(satt):
    for d in DEL:
        if d.startswith('hjul'): continue
        satt(d,d,(0,0,0))
    for (x,y,z),d in zip(HJ,('hjulf','hjulb')):
        satt(d,d+'v',(x,y,50)); satt(d,d+'h',(x,y,-50),vr=(0,math.pi,0))
    for n in('gul','namn'): bpy.data.objects[n].data.materials.clear(); m=bpy.data.materials.new(n); m.use_nodes=True; [x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0].inputs['Base Color'].default_value=(.62,.35,.02,1) if n=='gul' else (.012,.012,.015,1); bpy.data.objects[n].data.materials.append(m)
    for n,c in(('kaross',(.02,.021,.027,1)),('tak',(.02,.021,.027,1)),('huvsk',(.02,.021,.027,1)),('glas',(.25,.34,.36,1))):
        o=bpy.data.objects[n]; m=bpy.data.materials.new(n); m.use_nodes=True; b=[x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0]; b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=.22; b.inputs['Alpha'].default_value=.3 if n=='glas' else 1; o.data.materials.clear(); o.data.materials.append(m)
        if n=='kaross' and os.path.exists(f'{MAPP}/lack.png'):                # samma målning som i spelet (DESLACK i desotolack.js)
            p,f=A(FARDIG['kaross'][0]),A(FARDIG['kaross'][1]); t=p[f]; k=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); k/=np.maximum(np.linalg.norm(k,axis=1,keepdims=True),1e-9)
            M=t.mean(1); z=np.where(k[:,1]>.74,2,np.where(abs(k[:,0])>.62,np.where(k[:,0]<0,3,4),np.where((abs(M[:,2])<46)&((M[:,0]>130)|(M[:,0]<-100)),2,np.where(M[:,2]>0,0,1))))[:,None]; X,Y_,Z=t[:,:,0],t[:,:,1],t[:,:,2]
            a=np.select([z==0,z==1,z==2,z==3,z==4],[X+218,218-X,X+218,Z+75,Z+235]); b2=np.select([z==0,z==1,z==2,z>2],[154-Y_,308-Y_,383+Z,566-Y_]); uv=o.data.uv_layers.new(name='lack'); uv.data.foreach_set('uv',np.stack([a/436,1-b2/568],-1).astype(np.float32).ravel())
            T=m.node_tree.nodes.new('ShaderNodeTexImage'); T.image=bpy.data.images.load(os.path.abspath(f'{MAPP}/lack.png'),check_existing=False); m.node_tree.links.new(T.outputs[0],b.inputs['Base Color'])
BILDER={'hel':((0,58,0),760,-.62,150,36),'sida':((0,62,0),900,0,40,28),'nos':((-170,56,0),300,-1.15,60,36),'bak':((120,60,0),520,.95,130,36),'fram':((-150,62,0),620,-1.5708,70,36),'akter':((150,62,0),620,1.5708,70,36)}
