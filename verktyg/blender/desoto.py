# Roffes DeSoto Custom från 1952 med lång hjulbas, utsidan. Läses in av bygg.py (behöver ingen grundform ur spelet).
# Nosen åt -x, marken på 0, en människa är 135 hög. Den riktiga bilen är 3,4 gånger så lång som den är hög: behåll det. DESM i desoto.js har samma mått.
# kaross och tak färgas med de målade bilderna i desoto.js (rost, lister, dörrspringor), så färgen här är bara skuggan i vecken. krom är allt löst. Insidan är kupe.py.
exec(compile(open(f'{HAR}/former.py',encoding='utf-8').read(),f'{HAR}/former.py','exec'))
VIT=A([1.,1.,1.]); KROM=A([.74,.76,.76]); KROMM=A([.42,.44,.45]); SV=A([.05,.05,.058]); GUMMI=A([.085,.085,.095]); ROST=A([.33,.17,.09]); SKEN=A([.93,.88,.72]); ROD=A([.55,.06,.04]); BARN=A([.75,.42,.12])
HJ=[(-138,25,50),(112,25,50)]; RH=25.
n1=lambda P,f=1.,s=0.:np.sin(P[:,0]*.31*f+np.sin(P[:,2]*.27*f+s)*2.1)*np.sin(P[:,1]*.37*f+P[:,2]*.19*f+s)*.6+np.sin(P[:,0]*.9*f+P[:,1]*1.1*f+s)*np.sin(P[:,2]*.83*f-P[:,1]*.4*f)*.4
kr=lambda P:mix(mix(KROM,KROMM,sm(.3,.9,n1(P,.8,2))*.6),ROST,sm(.62,.9,n1(P,1.6,6))*.7)
def skal(S,n,z0=0,nx=90,m=44):
    """skal genom tvärsnitt: S=[x, underkant, överkant, halva bredden], n hur kantigt snittet är"""
    C=kurva(S,nx); R=[]
    for x,b,t,w in C: a=np.arange(m)/m*2*math.pi; c,s=np.cos(a),np.sin(a); e=2/n; R.append(np.c_[np.full(m,x),(b+t)/2+(t-b)/2*np.sign(s)*np.abs(s)**e,z0+w*np.sign(c)*np.abs(c)**e])
    p,f=varv(R); k=len(R); p=np.vstack([p,[R[0].mean(0)],[R[-1].mean(0)]]); f=np.vstack([f,[[(j+1)%m,j,k*m] for j in range(m)],[[(k-1)*m+j,(k-1)*m+(j+1)%m,k*m+1] for j in range(m)]]); return vand(p,f)
# ---------- karossen: kropp, fyra skärmar, huvens rygg, bagageluckan ----------
KR=[(-198,36,58,32),(-190,26,70,40),(-165,21,80,46),(-120,19,85.5,50),(-64,18,87,54),(0,17,86,57),(70,18,86,57),(118,20,84,54),(160,24,78,47),(190,31,68,38),(200,38,58,30)]
FS=[(-203,39,60,9),(-196,28,70,15),(-172,23,76.5,18),(-136,22,77,18.5),(-90,22,73,16),(-40,21,64,11.5),(10,24,54,6)]
BS=[(48,30,54,4),(70,24,69,11),(98,22,76.5,16.5),(130,23,76,17),(164,27,71,14),(190,33,65,10),(203,42,58,6)]
L=[skal(KR,3.1)]
for q in(-1,1): L+=[skal(FS,2.7,q*46),skal(BS,2.7,q*46)]
L+=[skal([(-196,58,66,10),(-170,62,84,20),(-120,70,90.5,25),(-70,72,91.5,30),(-50,74,88,33)],2.2),skal([(120,70,86,40),(140,66,86.5,40),(172,60,80,35),(194,52,68,26)],2.4)]
P,F=voxel(L,1.5,9,.5)
for x,y,z in HJ:
    for q in(-1,1): P,F=minus(P,F,*cyl((x,y+1.5,q*58),29 if x<0 else 27.5,44,2,40))
P,F=minus(P,F,*lada((28,84,0),(88,24,46.5),8)); P,F=minus(P,F,*lada((-197,47,0),(9,7.6,33),5))                       # kupén, och gapet där gallret satt
P,F=glesa(P,F,10500); stycke('kaross',P,F,VIT,1.4); Y=Yta(P,F)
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
TS=[(-63,58,86,50),(-46,54,104,51),(-26,52,121,51),(0,52,128,51),(36,52,129.5,51),(76,52,127.5,50.5),(104,54,118,48),(124,58,102,44),(140,64,87,37)]
H,G=skal(TS,3.0,0,110,60); H,G=voxel([(H,G)],1.3,3); inn=[(a+(3.4 if a<0 else -3),b-14,c-2.8,w-2.8) for a,b,c,w in TS]; H,G=minus(H,G,*skal(inn,3.0,0,90,50))
def prisma(pol,z0,z1,axel='z'):
    """ett hål med mjuka hörn, rakt genom"""
    q=A(pol,float); R=[]; c=q.mean(0); M=[]
    for i in range(len(q)):
        a,b,d=q[i-1],q[i],q[(i+1)%len(q)]; u,v=(a-b),(d-b); k=min(6,np.linalg.norm(u)*.4,np.linalg.norm(v)*.4); u,v=u/np.linalg.norm(u)*k+b,v/np.linalg.norm(v)*k+b
        M+=[(1-t)**2*u+2*t*(1-t)*b+t*t*v for t in np.linspace(0,1,6)]
    M=A(M); R=[np.c_[M,np.full(len(M),z)] if axel=='z' else np.c_[np.full(len(M),z),M[:,1],M[:,0]] for z in(z0,z1)]; n=len(M); p,f=varv(R); p=np.vstack([p,[R[0].mean(0)],[R[1].mean(0)]]); f=np.vstack([f,[[(j+1)%n,j,2*n] for j in range(n)],[[n+j,n+(j+1)%n,2*n+1] for j in range(n)]]); return vand(p,f),M
RUT=[[(-43,88),(-26,113),(-19,117),(-16,88)],[(-12.5,88),(-15,118),(6,120.5),(7,88)],[(14,88),(13,121),(60,121),(63,88)],[(70,88),(67,120),(88,115),(106,96),(108,88)]]; RING=[]
for pol in RUT:
    (p,f),M=prisma(pol,-70,70); H,G=minus(H,G,p,f); RING.append(M)
fram,MF=[],[]
for q in(-1,1):
    (p,f),M=prisma([(q*1.8,85.5),(q*40,86),(q*36,113),(q*30,117),(q*1.8,118.5)],-90,-16,'x'); H,G=minus(H,G,p,f); MF.append(M)
    (p,f),M=prisma([(q*1.6,91),(q*31,91),(q*29,110),(q*22,115),(q*1.6,116.5)],96,150,'x'); H,G=minus(H,G,p,f); fram.append(M)
H,G=snitt(H,G,(0,77,0),(0,1,0)); H,G=glesa(H,G,5200); stycke('tak',H,G,VIT,2.2); Yt_=Yta(H,G)
# krom runt rutorna, och själva glaset
def glas(M,o,r):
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
    Q=A(Q); K(ror([(*p,r) for p in np.vstack([Q,Q[:1]])],0,7,runda=(0,0))); g=Q+A(v)*1.3; m=g.mean(0); R=[m+(g-m)*k for k in(1,.66,.33)]; n=len(Q); p,f=varv(R); p=np.vstack([p,[m]]); f=np.vstack([f,[[2*n+j,2*n+(j+1)%n,3*n] for j in range(n)]]); f=f if (normaler(p,f).mean(0)@A(v))<0 else f[:,::-1]; stycke('glas',p,f,VIT,4)
for M in RING:
    for q in(-1,1): glas(M,lambda a,y,q=q:((a,y,q*62),(0,0,-q)),.85)
for M in MF: glas(M,lambda a,y:((-100,y,a),(1,0,0)),1.1)
for M in fram: glas(M,lambda a,y:((165,y,a),(-1,0,0)),.95)
for q in(-1,1):
    kring([(-60,88,q*50),(-44,104,q*49),(-26,118,q*46),(0,125.5,q*43),(40,127,q*43),(80,124,q*42),(108,112,q*42),(130,92,q*40)],.8,Y_=Yt_,n=46); kring([(-52,86.6,q*52),(20,86.6,q*54),(110,86.6,q*50),(136,84,q*42)],.9,n=40)   # regnlisten och kromet under rutorna
K(ror([(-66,84.6,0,1.2),(-47,101,0,1.1),(-31,119.5,0,1.1)],10,8))                                                       # mittstolpen i vindrutan
# ---------- lister, handtag ----------
for q in(-1,1):
    kring([(-190,55,q*62),(-140,54.6,q*68),(-60,54,q*64),(-26,53.6,q*62)],1.25,platt=.7,n=44); kring([(62,54,q*62),(110,54,q*68),(160,54,q*64),(194,54,q*54)],1.25,platt=.7,n=40); kring([(-96,25.6,q*60),(0,23.6,q*60),(64,23.8,q*60)],1.0,platt=.7)
    for x in(-2,18):
        p,nn=Y.nara((x,72.5,q*62)); K(ror([(*(p+A([-5.4,0,0])+nn*1.8),.9),(*(p+A([-2,.3,0])+nn*2.6),1.3),(*(p+A([3,.3,0])+nn*2.6),1.3),(*(p+A([6,0,0])+nn*1.3),1.5)],9,9)); K(ell(p+A([6.4,0,0])+nn*.6,(2.2,2.2,1.4),12,8))
    p,nn=Y.nara((-126,72,q*66)); K(ror([(*(p+A([-12,0,0])+nn*.5),.5),(*(p+A([0,1,0])+nn*.7),.9),(*(p+A([13,1.4,0])+nn*.5),.5)],12,7,.6),A([.66,.50,.24]),2.6)
p,nn=Y.nara((140,70,66)); K(ell(p,(4.6,4.6,1.),18,8),VIT*.11,1.6); K(ror([(*(p+A([math.cos(a)*4.7,math.sin(a)*4.7,.5])),.4) for a in np.linspace(0,6.2832,25)],0,6,runda=(0,0)))                                    # tanklocket
# ---------- nosen: gapet, läppen, kylaren, tre tänder kvar av nio ----------
B_('svart',(-187.6,47,0),(1.2,8,33),f=SV*.8,mt=.3)
for z in np.arange(-31,32,2.1): stycke('svart',*ror([(-189.4,40,z,.42),(-189.4,54,z,.42)],2,4),A([.20,.15,.10]),.6)
for y in np.arange(41.5,54,2.4): stycke('svart',*ror([(-190,y,-32,.32),(-190,y,32,.32)],2,4),A([.25,.20,.14]),.8)
stycke('svart',*ror([(-191,36.5,-34,1.6),(-192.5,36.5,0,1.6),(-191,36.5,34,1.6)],10,8),ROST*.7,.6)
K(ror([(-196,56.4,-37,1.7),(-202.5,56.6,-20,2.1),(-204,56.8,0,2.2),(-202.5,56.6,20,2.1),(-196,56.4,37,1.7)],30,10)); K(ror([(-196,55,-38,1.7),(-200,46,-40,1.7),(-200,38.5,-34,1.8),(-203,36.4,0,2.),(-200,38.5,34,1.8),(-200,46,40,1.7),(-196,55,38,1.7)],50,10))
for z,l in((-26.5,1),(-19,1),(23,.55)): K(ror([(-201.5,55.5,z,1.3),(-205,51,z,2.5),(-205.6,46,z,2.7),(-204.4,46-7*l,z,1.9 if l==1 else .5)],12,12,.8,(1,0,0)))
for z in(-11,-3.6,3.6,11,18.6,27): K(ell((-201.6,55,z),(1.,1.4,1.1),8,6),ROST,.6)                                       # skruvhålen efter de andra
# strålkastarna: djup krompanna, räfflat glas
for q in(-1,1):
    K(ror([(-188,58,q*50,12.6),(-199,58,q*50,12.4),(-204,58,q*50,11.6),(-205.5,58,q*50,10.4)],0,30,runda=(0,0))); K(ell((-203.6,58,q*50),(3.4,9.9,9.9),30,14),lambda P:SKEN*(.80+.16*np.sign(np.sin(P[:,2]*2.1)))[:,None],4,'lykta'); K(ror([(-205.4,58+math.cos(a)*10.6,q*50+math.sin(a)*10.6,.9) for a in np.linspace(0,6.2832,37)],0,8,runda=(0,0)))
    K(ror([(-199,41.5,q*50.5,4.6),(-203.6,41.5,q*50.5,4.3),(-205,41.5,q*50.5,3.6)],0,20)); K(ell((-205,41.5,q*50.5),(1.8,3.5,3.5),16,9),BARN,3)
    # bakljusen: krompinne med rött glas
    K(ror([(178,68,q*49,4.6),(192,66,q*48,6.2),(199,58,q*47.5,6.6),(200,47,q*47.5,5),(198,42,q*47.5,3)],22,16,.8)); K(ell((203,58.5,q*47.6),(3.4,8.4,4.7),18,12),lambda P:ROD*(.85+.3*np.sign(np.sin(P[:,1]*1.9)))[:,None],4,'brom'); K(ell((205.6,58.5,q*47.6),(1.3,2.1,2.1),10,7))
# ---------- stötfångarna: dubbelvälvd plåt som går runt hörnen, med horn ----------
def fangare(x,s,y):
    bana=kurva([(x-s*46,y,-64),(x-s*20,y,-63),(x-s*5,y,-52),(x+s*1,y,-30),(x+s*3.5,y,0),(x+s*1,y,30),(x-s*5,y,52),(x-s*20,y,63),(x-s*46,y,64)],64); T=np.gradient(bana,axis=0); R=[]
    for c,t in zip(bana,T):
        u=enh(np.cross(t,(0,1,0)))*(1 if s*1>0 else 1); u=u if (u@A([s,0,0])+ (u@A([0,0,np.sign(c[2])]))*.9)>0 else -u
        R.append([c+u*a+A([0,b,0]) for a,b in((-2.2,7.),(1.4,7.4),(3.4,5.2),(3.,1.8),(2.2,0),(3.2,-1.8),(3.4,-5),(1.2,-7),(-2.2,-6.6),(-1.2,0))])
    p,f=vand(*varv(R)); K((p,f))
    for z in(-27,27): K(ror([(x+s*3,y-9,z,2.6),(x+s*7.6,y-5,z,3.9),(x+s*8.8,y+5,z,4.3),(x+s*7.4,y+14,z,3.9),(x+s*3.6,y+19,z,2.4)],16,14,1.1,(0,0,1)))
    for z in(-30,30): stycke('svart',*ror([(x-s*2,y-2,z,2),(x-s*22,y-3,z,2)],3,8),SV*1.3,.5)
fangare(-208,-1,28); fangare(207,1,30)
# ---------- huven: luftintaget, listen och mannen som letade efter guld ----------
yo=lambda x,z=0:Y.ra((x,140,z),(0,-1,0))[1]
K(ror([(x,yo(x)+.4,0,.8) for x in np.linspace(-186,-68,40)],0,8)); stycke('huvsk',*glesa(*voxel([ell((-132,yo(-132)+1,0),(19,6.6,13),22,14),ell((-118,yo(-118),0),(20,4.4,11),20,12)],1.1,5),700),VIT,1.4); K(ror([(-150.4,yo(-150)+1.2,-9.4,.9),(-151,yo(-150)+5.6,-6,.9),(-151.4,yo(-150)+6.6,0,.9),(-151,yo(-150)+5.6,6,.9),(-150.4,yo(-150)+1.2,9.4,.9)],22,8)); stycke('svart',*ell((-149.6,yo(-149)+3.2,0),(1.6,3.,8),18,10),SV*.4,.2)
yf=yo(-186)-.6; K(ror([(-176,yo(-176)+.2,0,1.2),(-186,yf+1.2,0,2.4),(-195,yf+2.6,0,1.5)],10,10)); K(ell((-196,yf+5.2,0),(3.,3.2,2.3),16,10)); K(ell((-194.6,yf+7.6,0),(3.4,1.8,2.6),14,8)); K(ror([(-194,yf+9,0,.5),(-188,yf+9,0,1.1),(-181,yf+6,0,.4)],9,8,.5,(0,0,1)))
for q in(-1,1): K(ror([(-192,yf+2.6,q*1.4,1.1),(-184,yf+3.,q*6,1.5),(-173,yf+3.4,q*10,.4)],12,8,.34,(0,1,0)))                       # vingarna
for q in(-1,1):                                                        # springan runt huven, huvgångjärn, torkare
    Q=[(x,140,q*w) for x,w in((-194,16),(-180,24),(-150,29),(-110,31.5),(-74,34))]; kring([Y.ra(a,(0,-1,0)) for a in Q],.42,SV*.7,40,5,1,-.05,.3)
    p0=A([-60,86.4,q*13]); K(ell(p0,(2.,1.8,2.),12,8)); K(ror([(*p0,.7),(-57,92,q*20,.55),(-54.4,94.5,q*26,.5)],8,6),KROMM); stycke('svart',*ror([(-58.6,89.4,q*13,.5),(-53.4,95.6,q*27,.55),(-51.4,97.6,q*37,.5)],8,5),SV,.5)
# spegeln på förardörren, antennen, sökarljuset
p,nn=Y.nara((-44,86,54)); K(ror([(*p,1.3),(-44,92,59,.9),(-45,96,62,.9)],8,8)); K(ell((-46,97.4,63),(2.6,5.8,6.4),20,12)); K(ell((-43.9,97.4,63),(.9,4.9,5.5),18,8),A([.25,.31,.36]),4)
p,nn=Y.nara((-70,82,-54)); K(ell(p,(2,1.4,2),10,7)); K(ror([(*p,.55),(-66,104,-55.5,.4),(-60,132,-57,.28)],10,5))
# ---------- bagageluckan, registreringsskylten, avgasröret, kroken ----------
K(ror([(176,79.5,0,.9),(188,73,0,1.5),(195,66,0,1.9),(197,61,0,1.4)],12,9)); K(ror([(197,60.5,-9,1),(200,60,0,1.6),(197,60.5,9,1)],10,9)); B_('krom',(201,48,0),(1,7.4,18.4),r=.8)
for q in(-1,1): Q=[(x,140,q*w) for x,w in((132,33),(160,31),(184,24))]; kring([Y.ra(a,(0,-1,0)) for a in Q],.4,SV*.7,26,5,1,-.05,.3)
K(ror([(150,15,-34,2.4),(190,15,-35,2.4),(214,13,-36,2.7)],10,14),ROST,1); stycke('svart',*ell((214.6,12.9,-36),(.9,2.2,2.2),12,7),SV*.3,.2); B_('svart',(0,17.5,0),(150,3,36),f=SV*.9,mt=.3,r=2)
K(ror([(196,20,0,2.6),(214,19,0,2.4),(219,20,0,2)],6,10),KROMM); K(ell((221,23.6,0),(3.6,3.6,3.6),14,10))
for q in(-1,1):                                                        # stänklappar
    for x in(-106,143): B_('svart',(x,15,q*52),(.7,9,9),f=SV*1.1,mt=.3,r=.4)
# ---------- hjulen: navet i nollan, utsidan åt +z ----------
def hjul(d,vit):
    W=7.6; pr=[(14.6,-W*.86),(18,-W),(22,-W*1.02),(24.2,-W*.8),(25,-W*.5),(25.1,0),(25,W*.5),(24.2,W*.8),(22,W*1.02),(18,W*1.0),(14.6,W*.86)]; R=[]
    for i in range(72): a=i/72*6.2832; R.append([(math.cos(a)*(r-(.55 if abs(z)<W*.6 and i%2 and r>24.6 else 0)),math.sin(a)*(r-(.55 if abs(z)<W*.6 and i%2 and r>24.6 else 0)),z) for r,z in pr])
    R=A(R+R[:1]); k,n=R.shape[:2]; p=R.reshape(-1,3); f=A([t for i in range(k-1) for j in range(n-1) for a in [i*n+j] for t in([a,a+1,a+n+1],[a,a+n+1,a+n])]); f=f if (normaler(p,f)[5]@p[5])>0 else f[:,::-1]; stycke(d,p,f,lambda P:GUMMI*(1+.3*n1(P,.8))[:,None],.5)
    def skiva(pr,farg,mt,n=48):
        R=[[(math.cos(a)*r,math.sin(a)*r,z) for a in np.arange(n)/n*6.2832] for r,z in pr]; p,f=varv(R); nn=normaler(p,f)[n//2]; f=f if nn[2]>=-1e-3 else f[:,::-1]; stycke(d,p,f,farg,mt)
    if vit: skiva([(22.6,W*.98),(21,W*1.1),(17.4,W*1.09),(16,W*.98)],lambda P:mix(A([.80,.77,.68]),A([.42,.36,.28]),sm(.2,.9,n1(P,1.1,3))*.8),.6)
    else: [skiva([(r+.5,W*1.0),(r,W*1.09),(r-.5,W*1.0)],GUMMI*1.5,.5) for r in(21.4,18.6)]
    skiva([(15.6,W*.95),(14.8,W*1.02),(13.6,W*.72),(12.4,W*.34),(10,W*.28),(8.4,W*.58),(6.4,W*.66),(0.01,W*.66)],lambda P:mix(A([.34,.11,.07]),ROST*.8,sm(.1,.7,n1(P,1.2,1))),1.1); skiva([(15.5,W*1.0),(14.9,W*1.1),(14.1,W*1.0)],kr,3.3)
    if vit: skiva([(9.6,W*.66),(9.4,W*.86),(8,W*1.06),(5,W*1.24),(2.2,W*1.3),(.01,W*1.32)],kr,3.3); skiva([(3.,W*1.3),(2.6,W*1.38),(.01,W*1.42)],A([.45,.08,.06]),3)
    else:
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
    for n,c in(('kaross',(.02,.021,.027,1)),('tak',(.02,.021,.027,1)),('huvsk',(.02,.021,.027,1)),('glas',(.25,.34,.36,1))):
        o=bpy.data.objects[n]; m=bpy.data.materials.new(n); m.use_nodes=True; b=[x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0]; b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=.22; b.inputs['Alpha'].default_value=.3 if n=='glas' else 1; o.data.materials.clear(); o.data.materials.append(m)
BILDER={'hel':((0,58,0),760,-.62,150,36),'sida':((0,62,0),900,0,40,28),'nos':((-170,56,0),300,-1.15,60,36),'bak':((120,60,0),520,.95,130,36)}
