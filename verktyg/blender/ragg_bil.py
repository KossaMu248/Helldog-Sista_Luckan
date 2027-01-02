"""Raggarnas bil, fin och bakad som raggarna själva. Steg 2 av 3 (raggarpack.py gör spelets fil av atl_bil.*):
   blender -b -P verktyg/blender/ragg_bil.py -- <mapp>
   Nosen åt -x, marken på 0, en människa är 135 hög. kaross är allt som sitter fast, hjul är ett hjul med navet i nollan och utsidan åt +z.
   Glas, skyltar, sken och de som åker läggs på i src/raggare.js. HJ här ska vara samma som RAGM.HJ där."""
import sys, os
_h=os.path.dirname(os.path.abspath(__file__)); _a=sys.argv[sys.argv.index('--')+1:]; sys.argv=['x','--','raggarbil',_a[0]]
_s=open(_h+'/bygg.py',encoding='utf-8').read(); __file__=_h+'/bygg.py'; exec(compile(_s[:_s.index('\nB=json.load')],'bygg','exec'))
exec(compile(open(_h+'/atlas.py',encoding='utf-8').read(),'atlas','exec'))
import time; T0=time.time(); n='bil'; rng=np.random.default_rng(58)
TURK=A([.17,.50,.49]); KRAM=A([.86,.80,.65]); ROD=A([.56,.13,.10]); SVART=A([.075,.08,.09]); KROM=A([.74,.77,.78]); GUMMI=A([.085,.085,.095]); ROST=A([.36,.18,.09]); SITS=A([.62,.11,.11]); GRA=A([.36,.35,.34]); HJ=[(-128,23,58),(122,23,57)]; RH=30.
ip=lambda x,*T:np.interp(x,*zip(*T))
def K(p,f,c=KROM,mt=3.3,antal=None,d='kaross'):
    p=A(p,float); f=A(f); c=c(p) if callable(c) else np.broadcast_to(A(c),(len(p),3)).copy(); hel(n,d,p,f,c,mt,antal or min(len(p),int(14+len(p)**.6)))
def box(c,h,r=1.5,cell=None,k=4):
    """låda med riktiga runda kanter och plana sidor"""
    c,h=A(c,float),A(h,float); r=min(r,*(h*.98)); ax=[]
    for a in h: m=max(2,int(2*(a-r)/cell)+1) if cell else 2; e=a-r+r*np.tan(np.linspace(0,1,k+1)[1:]*math.pi/4); ax.append(np.r_[-e[::-1],np.linspace(-(a-r),a-r,m),e])
    P=[];F=[];o=0
    for i in range(3):
        u,v=(i+1)%3,(i+2)%3; U,V=np.meshgrid(ax[u],ax[v],indexing='ij'); a,b=U.shape; I=np.arange(a*b).reshape(a,b); q0,q1,q2,q3=I[:-1,:-1].ravel(),I[1:,:-1].ravel(),I[1:,1:].ravel(),I[:-1,1:].ravel()
        for s in(-1,1): p=np.zeros((a*b,3)); p[:,i]=s*h[i]; p[:,u]=U.ravel(); p[:,v]=V.ravel(); t=np.vstack([np.c_[q0,q1,q2],np.c_[q0,q2,q3]]); P.append(p); F.append((t if s>0 else t[:,::-1])+o); o+=a*b
    P=np.vstack(P);F=np.vstack(F); _,i,iv=np.unique(np.round(P*200).astype(int),axis=0,return_index=True,return_inverse=True); P=P[i]; F=iv.ravel()[F]; q=np.clip(P,-(h-r),h-r); d=P-q; P=q+r*d/np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-9); return P+c,F
def lathe(prof,axel=2,c=(0,0,0),m=40):
    R=[]
    for r,z in prof:
        ri=[]
        for a in np.arange(m)/m*6.2832: v=[0,0,0]; v[axel]=z; v[(axel+1)%3]=math.cos(a)*r; v[(axel+2)%3]=math.sin(a)*r; ri.append(A(c)+A(v))
        R.append(ri)
    p,f=varv(R); q,g=vand(p-A(c),f); return q+A(c),g
cyl=lambda c,r,d,axel=2,m=32,b=.5:lathe([(.02,-d/2),(r-b,-d/2),(r-b*.3,-d/2+b*.3),(r,-d/2+b),(r,d/2-b),(r-b*.3,d/2-b*.3),(r-b,d/2),(.02,d/2)],axel,c,m)
def vrid(p,c,v,i=0,j=1): q=A(p)-A(c); r=q.copy(); r[:,i]=q[:,i]*math.cos(v)-q[:,j]*math.sin(v); r[:,j]=q[:,i]*math.sin(v)+q[:,j]*math.cos(v); return r+A(c)
# ================= karossen =================
def ring_(x):
    """tvärsnittet vid x: halva, sedan speglat"""
    W=ip(x,(-206,62),(-190,67),(-150,70),(0,71.5),(120,70.5),(206,65)); yb=ip(x,(-206,33),(-185,25),(-150,23),(150,23),(190,27),(206,33)); S=ip(x,(-206,68),(-180,73),(-60,75),(100,74),(206,71)); C=ip(x,(-206,67),(-190,73),(-150,79),(-56,80),(100,78),(170,76),(206,70)); f=31*max(0,(x-10)/196)**1.4; v=5.5*float(sm(-120,-200,A(x)))
    h=[(0,yb),(.3*W,yb),(.6*W,yb),(.88*W,yb+.3),(.97*W,yb+4),(.994*W,yb+12),(W,44),(.992*W,54),(.978*W+.02*f,62+.25*f),(.968*W+.09*f,S-3+v+.8*f),(.94*W+.085*f,S+1.2+v+f),(.90*W+.05*f,S-.4+v*.8+.78*f),(.845*W,S+.6+v*.3+.16*f),(.74*W,S+1.5),(.55*W,C-1.4),(.3*W,C-.3),(0,C)]
    q=kurva([(z,y,0) for z,y in h],NR)[:,:2]; q[0,0]=q[-1,0]=0; return A([(x,y,z) for z,y in q]+[(x,y,-z) for z,y in q[-2:0:-1]])
NR=170; xs=np.linspace(-206,206,520); R=[ring_(x) for x in xs]
def andar(r,s):
    """änden: rund kant, sedan rakt"""
    m=A([r[0,0],(r[:,1].max()+r[:,1].min())/2-2,0]); U=[]
    for a in np.linspace(0,1,8)[1:]*math.pi/2: q=(r-m)*A([1,1-.16*(1-math.cos(a)),1-.07*(1-math.cos(a))])+m; q[:,0]+=s*6*math.sin(a); U.append(q)
    for t in np.linspace(1,0,60)[1:]: q=(U[6]-m)*A([1,max(t,.002),1])+m; q[:,0]=U[6][:,0]; U.append(q)
    return U
R=andar(R[0],-1)[::-1]+R+andar(R[-1],1); P,F=varv(R); P,F=vand(P,F); F=A(F)
rkt=lambda x,z,x0,x1,zz,r:(lambda a,b:np.hypot(np.maximum(a,0),np.maximum(b,0))+np.minimum(np.maximum(a,b),0)-r)(np.abs(x-(x0+x1)/2)-(x1-x0)/2+r,np.abs(z)-zz+r)
KUP=(-50,108,53,16); kup=lambda P:np.where(P[:,1]>58,rkt(P[:,0],P[:,2],*KUP),99)
def hjh(P): return np.min([np.where((np.abs(P[:,2])>40)&(P[:,1]<62),np.hypot(P[:,0]-x,P[:,1]-y-1.5)-RH,99) for x,y,z in HJ],0)
m=(kup(P)<0)|(hjh(P)<0); P0=P.copy(); F=F[~m[F].all(1)]                                       # kupén och hjulhusen: ytorna bort, kanten dras till den rätta linjen
u=np.where(m)[0]; i=u[np.isin(u,F)]; e=.05
for _ in range(3):
    for fn,ax in((kup,(0,2)),(hjh,(0,1))):
        d=fn(P[i]); q=d<0; g=np.zeros((len(i),3))
        for a in ax: dd=np.zeros(3); dd[a]=e; g[:,a]=(fn(P[i]+dd)-fn(P[i]-dd))/(2*e)
        g=np.clip(g,-1,1); P[i[q]]-=g[q]*d[q][:,None]
u=np.unique(F); ix=np.full(len(P),-1); ix[u]=np.arange(len(u)); P,F=P[u],ix[F]; N=normaler(P,F); x,y,z=P.T; sid=np.abs(N[:,2])>.55; upp=N[:,1]>.5
Y=Yta(P,F); br=lambda s,k=0:brus(P,s,k)
H=np.zeros(len(P)); C=np.tile(TURK,(len(P),1))*(1+.05*br(.05,1))[:,None]
# sidans svep: en kupad yta i kräm som växer bakåt, med kromlister längs kanterna
fy=lambda x:np.interp(x,[-70,0,206],[57,57.5,61]); fo=lambda x:np.interp(x,[-70,30,206],[57,66,84]); mi=np.minimum(y-fy(x),fo(x)-y); cove=sm(0,.5,mi)*(x>-70)*(np.abs(z)>50)*sm(.25,.4,np.abs(N[:,2])); H-=1.5*sm(0,4,mi)*(x>-70)*(np.abs(z)>50); C=mix(C,KRAM*(1+.04*br(.08,2))[:,None],cove)
dorr=sid&(x>-44)&(x<40)&(y>28); C=mix(C,ROD*(1+.07*br(.3,3)+.03*br(1.4,4))[:,None],1.*(dorr&(z>0)))                     # höger dörr är från en annan bil, målad med pensel
sk=(x<-46)&(z<-44)&~(upp&(np.abs(z)<54)); C=mix(C,SVART*1.5*(1+.12*br(.2,5))[:,None],1.*sk)                              # vänster framskärm: bara grundfärg
gr=sm(.1,.16,br(.045,6)-.18+.004*(x-60))*(x>50)*(z>0)*sid*(1-cove); C=mix(C,GRA*(1+.1*br(.5,7))[:,None],gr)
ny=br(.018,8); C=mix(C,C*1.25+.05,.35*upp*sm(.1,.5,ny))                                     # solblekt uppåt
# springor: dörrar, huv, baklucka
def springa(d,b=.42): 
    global H,C; s=sm(b+.3,b*.5,d); H=H-1.1*s; C=mix(C,SVART*.45,.95*s)
inn=lambda v,a,b:np.where((v>a)&(v<b),0,9.)
for x0 in(-44,40): springa(np.abs(x-x0-np.where(x0>0,3*sm(40,66,y),0))+inn(y,29,90)+9*(~sid&(np.abs(z)<60)))
springa(np.abs(y-29)+inn(x,-44,40)+9*(np.abs(z)<50)); springa(np.abs(rkt(x,z,-197,-60,50,9))+9*(N[:,1]<.3)); springa(np.abs(rkt(x,z,122,201,46,9))+9*(N[:,1]<.3))
H+=.9*np.exp(-(z/3.)**2)*upp*(x<-60)+.8*np.exp(-((np.abs(z)-22)/2.6)**2)*upp*(x<-60)*(x>-198)+.6*np.exp(-((np.abs(z)-17)/2.2)**2)*upp*(x>124)*(x<200)    # pressade åsar
for c_,r,hh in(((-176,55,-70),(11,8,9),-2.4),((92,40,71),(13,7,9),-2.1),((170,45,-69),(9,8,9),-1.8),((-90,78,26),(12,9,9),-1.0),((5,42,-72),(14,5,9),-1.4)): H+=bula(P,c_,r,hh)*(1+.25*br(.35,9))      # bucklor
# rost: blåsor och hål nertill, runt hjulen och i springorna
ned=sm(44,25,y)+.9*sm(6,0,hjh(P))+.25*sm(3,0,np.abs(x+44)+inn(y,26,50)); q=br(.16,10)*.6+br(.5,11)*.4+ned*.62-.52; ro=sm(.0,.16,q); bl=sm(-.12,.0,q); H+=(.35*br(1.3,12)*ro+.28*bl*(1-ro)-.28*ro); C=mix(C,mix(ROST*1.5,ROST*.55,.5+.5*br(.9,13)),ro); C=mix(C,C*A([.9,.72,.55]),.6*bl*(1-ro))
ri=sm(.56,.64,brus(P*A([.25,1.6,1.6]),.9,14))*sid*(y<60); C=mix(C,C*1.5+.1,.45*ri*(1-ro)); H-=.1*ri                     # repor längs sidan
sm_=sm(38,23,y)*(.55+.45*br(.12,15)); C=mix(C,A([.23,.18,.13]),.55*sm_); C=mix(C,SVART*.8,1.*(N[:,1]<-.6)*(y<40))         # vägsmuts
fr=x<-211.5; C=mix(C,SVART*.5,1.*(fr&(np.abs(z)<30)&(y>40)&(y<66)))
kv=np.zeros(len(P)); P=P+N*H[:,None]; K(P,F,C,.3,5200); Yk=Yta(P,F)
for x0,y0,z0 in HJ:                                                                        # hjulhusen inuti
    for s in(-1,1):
        a=np.linspace(-.35,math.pi+.35,40); zz=np.linspace(38,69,10); p=A([(x0+math.cos(t)*RH,y0+1.5+math.sin(t)*RH,s*zv) for zv in zz for t in a]); g=A([t for i in range(9) for j in range(39) for k in [i*40+j] for t in((k,k+1,k+41),(k,k+41,k+40))]); g=g if (normaler(p,g)[20]@A([0,-1,0]))>0 else g[:,::-1]; K(p,g,lambda q:mix(SVART*.55,ROST*.5,sm(.1,.5,brus(q,.2,3))),.3,90)
        t,g=lathe([(.1,0),(RH,0)],2,(x0,y0+1.5,s*38),30); g=g if normaler(t,g)[0][2]*s>0 else g[:,::-1]; K(t,g,SVART*.45,.3)
        L=[(x0+math.cos(t)*(RH+.5),y0+1.5+math.sin(t)*(RH+.5)) for t in np.linspace(-.12,math.pi+.12,26)]; Q=[]
        for a_,b_ in L: w=Y.ra((a_,b_+.6,s*120),(0,0,-s)); Q.append((a_,b_,(w[2] if w is not None else s*70)+s*.3,1.15))
        K(*ror(Q,60,8),antal=230)                                                          # kromkant
def list_(pk,r,c=KROM,n_=40,platt=1.,lyft=.35,mt=3.3,s=8,antal=None):
    Q=[]
    for q in kurva(A(pk,float),n_): p,nn=Y.nara(q); Q.append((*(p+nn*lyft),r))
    K(*ror(Q,0,s,platt),c,mt,antal)
for s in(-1,1):
    X=np.linspace(-69,203,14); list_([(a,float(fy(a)),s*74) for a in np.r_[-196,-150,-100,X]],1.25,n_=90,antal=330); list_([(a,float(fo(a)),s*74) for a in X],1.05,n_=70,antal=260)
    list_([(a,27.5,s*72) for a in np.linspace(-95,90,8)],1.5,n_=40,antal=150)               # tröskellisten
    for a in(-8,0,8): K(*box((-176+a*1.1,64.5,s*68.8),(2.6,.8,1.4),.6))                       # tre kromade gälar
    K(*ror([(20,62.2,s*71.5,.9),(20,62.4,s*74.,1.1),(27,62.6,s*74.6,1.25),(33,62.4,s*74.,1.1),(33,62.2,s*71.5,.9)],16,10)); K(*cyl((36.5,58.4,s*71.6),1.4,1.6,2,16,.3))
    # avgasröret längs tröskeln, med hål i värmeskölden
    p,f=ror([(-92,20,s*60,3.4),(-84,17.5,s*68,3.6),(0,17,s*70,3.7),(78,17,s*70,3.7),(88,16.4,s*73,3.9)],70,16); K(p,f,lambda q:mix(KROM*.95,A([.50,.36,.55]),.5*sm(-20,-85,q[:,0])+.25*brus(q,.2,4)),3.3,420)
    for i in range(9): K(*box((-60+i*14,18.4,s*73.4),(4.2,.9,.55),.5),SVART*.6,.3)
    # lyktorna fram: två på varje sida under ett bryn
    for zz,r in((52.5,8.4),(34.5,7.8)):
        K(*lathe([(r+2.4,-1),(r+2.6,1.5),(r+1.6,3.6),(r+.4,3.2),(r-.2,1.2)],0,(-210.5,56,s*zz),36)[0:2] if 0 else (lambda q:(A([-421,0,0])*1+q[0]*A([-1,1,1]),q[1][:,::-1]))(lathe([(r+2.6,-3),(r+2.7,1.5),(r+1.7,3.7),(r+.5,3.3),(r-.2,1.)],0,(-210.5,56,s*zz),36)),antal=170)
        p,f=ell((-211.,56,s*zz),(3.6,r,r),40,24); K(p,f,lambda q:mix(A([.90,.86,.70]),A([.60,.62,.60]),.5*sm(-.2,.6,np.sin(q[:,2]*2.6))*sm(-.4,.4,np.sin(q[:,1]*.9))),.3,120)
    p,f=box((-207,67.5,s*43.5),(7,1.5,20.5),1.4); K(vrid(p,(-207,67.5,0),-.12),f)
    # stötfångarens horn, blinkers och baklyktorna i fenorna
    K(*ror([(-214,37,s*24,8.6),(-222,37.6,s*24,7.8),(-230,38.2,s*24,4.8),(-234.5,38.5,s*24,1.2)],24,20),antal=170); K(*ell((-235,38.5,s*24),(2.4,2.6,2.6),14,10),A([.10,.09,.10]),.3); K(*box((-214.5,37.5,s*52),(2.5,2.4,6),1.5),A([.86,.50,.12]),.3)
    for yy,r,l in((90,6.3,15),(77.5,5.2,11)): p,f=ror([(192,yy,s*67.6,r*.7),(203,yy,s*67.6,r),(211,yy,s*67.6,r*1.06),(213,yy,s*67.6,r*.95)],30,20); K(p,f,antal=150); p,f=ror([(212,yy,s*67.6,r*.86),(212+l*.5,yy,s*67.6,r*.62),(212+l,yy,s*67.6,.3)],20,18); K(p,f,lambda q:mix(A([.70,.05,.05]),A([.95,.25,.14]),.5+.5*np.sin(q[:,0]*2.2)),.3,110)
    K(*box((212.5,58,s*52),(2.,4.6,8.5),1.8)); K(*box((214.2,58,s*52),(1.2,3.3,7.2),1.1),A([.80,.78,.70]),.3)
    K(*box((-36,80.5,s*57.5),(1.3,3.2,1.3),1.)); p,f=ell((-37,86,s*59.5),(2.6,4.2,5.6),24,16); K(p,f,antal=90); K(*ell((-35.3,86,s*59.5),(1.4,3.5,4.9),20,12),A([.45,.55,.60]),3.3,60)        # backspegeln
# stötfångarna
for s,x0 in((-1,-215),(1,216)):
    L=[(x0-s*34,36,-74,4.8),(x0-s*14,36,-73,6.2),(x0-s*2,35.6,-60,6.9),(x0+s*3,35.2,-30,7.),(x0+s*4,35,0,7.),(x0+s*3,35.2,30,7.),(x0-s*2,35.6,60,6.9),(x0-s*14,36,73,6.2),(x0-s*34,36,74,4.8)]
    p,f=ror(L,120,20,.62,(1,0,0)); N_=normaler(p,f); h_=bula(p,(x0+s*6,35,-38 if s>0 else 44),(20,7,9),-2.6); p=p+N_*h_[:,None]; K(p,f,lambda q:mix(mix(KROM,KROM*.8,.5+.5*brus(q,.1,5)),ROST*1.2,.8*sm(.35,.6,brus(q,.5,6)+sm(33,28,q[:,1])*.3)),3.3,520)
for s in(-1,1): K(*ror([(217.5,26,s*30,3.),(221.5,36,s*30,3.8),(218.5,47,s*30,2.6)],14,14),antal=110)
# grillen: tänder i krom, två är borta
K(*box((-210.6,53,0),(2.,13.2,25),2.5),SVART*.45,.3)
for i,zz in enumerate(np.linspace(-20,20,9)):
    if i in(5,): continue
    p,f=ror([(-211.5,43,zz,1.6),(-216,47,zz*1.02,2.1),(-217.2,53,zz*1.02,2.2),(-216,59,zz*1.02,2.1),(-211.5,63.5,zz,1.6)],24,12); p=vrid(p,(-214,43,zz),.16,1,2) if i==7 else p; K(p,f,antal=80)
for yy,r in((66.2,1.9),(40.4,1.9)): K(*ror([(-212,yy,-27,r),(-214.6,yy,0,r),(-212,yy,27,r)],24,12),antal=110)
K(*ror([(-214.5,53,-25,.8),(-216,53,0,.8),(-214.5,53,25,.8)],14,8))
p,f=voxel([ror([(-204,76,0,1.2),(-192,80.5,0,2.),(-176,81.2,0,1.5),(-166,80.6,0,.5)],20,14),ror([(-190,80.6,-8,.4),(-194,80.8,-3.6,1.),(-198,80,0,1.6),(-194,80.8,3.6,1.),(-190,80.6,8,.4)],20,10,.5)],.35,3); K(p,f,antal=260)                # en fågel på huven
# ================= motorn sticker upp ur huven =================
mx=-112; K(*box((mx,79.6,0),(27,1.6,18),1.4),SVART*.55,.3); K(*ror([(mx-27,80.9,-15,.8),(mx-27,80.9,15,.8)],2,6)); K(*ror([(mx+27,80.9,-15,.8),(mx+27,80.9,15,.8)],2,6))
for s in(-1,1): p,f=box((mx,83,s*13),(21,3.4,4.2),2.2,.8); h_=.35*np.sin(p[:,0]*1.7)*(p[:,1]>85); p[:,1]+=h_; K(p,f,A([.66,.14,.10]),3.3,170); [K(*cyl((mx+a,86.6,s*13),.8,1.2,1,10,.2)) for a in(-12,0,12)]
p,f=box((mx,89,0),(19,5.6,9.6),3.,.55); h_=.55*np.sign(np.sin(p[:,2]*2.1))*np.abs(np.sin(p[:,2]*2.1))**.5*sm(18.5,17,np.abs(p[:,0]-mx))*(np.abs(p[:,2])<9); p[:,1]+=h_*np.sign(p[:,1]-89)*(np.abs(p[:,1]-89)>5); K(p,f,lambda q:KROM*(.86+.14*sm(-.3,.3,np.sin(q[:,2]*2.1)))[:,None],3.3,420)              # kompressorn
K(*box((mx-20,89,0),(1.6,6.4,10.4),1.3)); 
for yy,r in((90,5.4),(79.5,3.6)): p,f=lathe([(.1,-2.6),(r,-2.6),(r+.5,-2),(r-.3,-1.6),(r-.3,1.6),(r+.5,2),(r,2.6),(r*.6,2.6),(r*.5,1.6),(.1,1.6)],0,(mx-24.5,yy,0),30); K(p*1.,f,antal=130)
K(*ror([(mx-24.5,95.6,0,.0+1.),(mx-24.5,92,5.5,1.),(mx-24.5,80,4.,1.),(mx-24.5,76,0,1.),(mx-24.5,80,-4.,1.),(mx-24.5,92,-5.5,1.),(mx-24.5,95.6,0,1.)],50,8,2.,(1,0,0)),SVART,.3,170)
for a in(-7,8): K(*box((mx+a,96,0),(5.4,2.2,7),1.2)); [K(*cyl((mx+a,98.4,s*3.4),2.5,3,1,18,.4),KROM*.8) for s in(-1,1)]
p,f=box((mx,103.5,0),(13,4.6,10.4),3.2,1.); q=(p[:,0]-(mx-13))/26; p[:,1]=99+(p[:,1]-99)*(1.05-.35*q**1.5); p[:,2]*=1.06-.2*q; K(p,f,lambda q:mix(KROM,KROM*.9,.5+.5*brus(q,.3,2)),3.3,260); K(*box((mx-12.4,103.6,0),(1.2,3.5,9.4),1.1),SVART*.4,.3)           # luftintaget, med tre röda spjäll
for zz in(-6,0,6): p,f=cyl((mx-13.8,103.6,zz),2.7,.5,0,22,.15); K(vrid(p,(mx-13.8,103.6,zz),.35),f,A([.78,.10,.08]),3.3)
for i in range(4):
    for s in(-1,1): a=mx-15+i*10; K(*ror([(a,86,s*15,.45),(a+1,89.5,s*13,.45),(a+2,88,s*10.5,.45)],10,6),A([.80,.16,.10]) if i%2 else A([.85,.65,.12]),.3)
# ================= rutan: ram i krom =================
RB,RT=(-57,79.5,57),(-35,110,47); 
for s in(-1,1): K(*ror([(-57,77,s*57.5,2.),(-47,93.5,s*53.5,1.6),(-35,110,s*47,1.5)],22,12),antal=110); K(*ror([(-37.,80,s*57,.8),(-33,95,s*54,.8),(-34.5,109,s*47.5,.8)],14,8)); 
K(*ror([(-35,110,-47,1.5),(-37.6,111.4,-24,1.5),(-38.4,111.8,0,1.5),(-37.6,111.4,24,1.5),(-35,110,47,1.5)],40,12),antal=150); K(*ror([(-57,78.4,-57,1.3),(-61.5,80.6,-28,1.3),(-63,81,0,1.3),(-61.5,80.6,28,1.3),(-57,78.4,57,1.3)],40,10),antal=130)
for s in(-1,1): K(*ror([(-60,82.4,s*22,.5),(-55,88.5,s*12,.4),(-53,91,s*2,.35)],10,6),SVART,.3); K(*cyl((-61,82,s*22),1.5,1.8,1,14,.4))
K(*ror([(-38,110,0,.6),(-34,105.5,0,.6)],4,6)); p,f=box((-33,104,0),(1.1,2.9,8.6),1.); K(p,f); K(*box((-31.9,104,0),(.4,2.3,8),.35),A([.42,.50,.55]))
for i,(zz,yy,v) in enumerate(((1.,94,.35),(5.6,91.4,-.5))):                                 # luddiga tärningar
    K(*ror([(-32.5,101.5,2,.2),(-32.4,yy+3,zz,.2)],3,5),KRAM,.3); p,f=box((-32.5,yy,zz),(3.1,3.1,3.1),1.1,.35); N_=normaler(p,f); p=p+N_*(.14*brus(p,2.6,i))[:,None]; q=(p-A([-32.5,yy,zz])); pr=np.full(len(p),9.)
    for a in range(3):
        for s in(-1,1):
            for d1,d2 in(((-1.3,-1.3),(1.3,1.3),(0,0)) if a%2==0 else((-1.3,1.3),(1.3,-1.3),(-1.3,-1.3),(1.3,1.3))): t=np.zeros(3); t[a]=s*3.1; t[(a+1)%3]=d1; t[(a+2)%3]=d2; pr=np.minimum(pr,np.linalg.norm(q-t,axis=1))
    K(vrid(p,(-32.5,yy,zz),v,0,2),f,mix(A([.90,.86,.78])*(1+.06*brus(p,1.5,i+3))[:,None],SVART,sm(.75,.55,pr)),.3,150)
# ================= kupén =================
def krets(ins,y,m=180):
    """ringen runt kupén, ins innanför kanten"""
    x0,x1,zz,r=KUP; x0+=ins;x1-=ins;zz-=ins;r=max(r-ins,2); L=[]
    for cx,cz,a0 in((x1-r,zz-r,0),(x0+r,zz-r,1),(x0+r,-zz+r,2),(x1-r,-zz+r,3)): L+=[(cx+r*math.cos(a),cz+r*math.sin(a)) for a in np.linspace(a0,a0+1,10)*math.pi/2]
    L=A(L+[L[0]]); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]; s=np.arange(m)/m*t[-1]; return np.c_[np.interp(s,t,L[:,0]),np.full(m,y) if np.ndim(y)==0 else y,np.interp(s,t,L[:,1])]
K0=krets(-.6,0); yr=A([ (lambda w:w[1] if w is not None else 77)(Yk.ra((a,200,b),(0,-1,0))) for a,_,b in K0]); rim=krets(0,yr)
p,f=ror([(*q,1.5) for q in np.vstack([rim,rim[:1]])],0,10,runda=(0,0)); K(p,f,antal=420)
R=[krets(.4,yr-.5)]+[krets(1.2+2.4*t,yr*(1-t)+33*t,180) for t in np.linspace(.03,1,70)]; p,f=varv(R); f=A(f); g=p[f[:,0]]; nn=normaler(p,f); f=f if (nn*(A([29,0,0])-p)*A([1,0,1])).sum()>0 else f[:,::-1]; N_=normaler(p,f); s_=np.where(np.abs(N_[:,2])>.7,p[:,0],p[:,2]); v_=np.abs(np.sin(s_*math.pi/5.2))**.5; zon=sm(44,46,p[:,1])*sm(72,70,p[:,1]); p=p+N_*(1.1*v_*zon)[:,None]; c=mix(SITS*.95,KRAM,1.*(zon>.5)); c=c*(.62+.38*np.where(zon>.5,v_,1))[:,None]; c=mix(c,KROM,sm(.7,.3,np.abs(p[:,1]-45))+sm(.7,.3,np.abs(p[:,1]-71))); K(p,f,c,.3,620)
K(*box((29,33,0),(76,1.2,49.5),1.,1.2),lambda q:SVART*(1.3+.5*brus(q,1.2,3)+.3*np.sin(q[:,0]*3))[:,None],.3,60); K(*box((6,38,0),(66,4,7),3.5,1.5),lambda q:SVART*(1.6+.3*brus(q,1.2,3))[:,None],.3,90)
def soffa(x0,topp,zz=48.,vin=.17):
    """en bänk med knappade, runda valkar: röda med krämvita i mitten"""
    for kind in(0,1):
        if kind==0: p,f=box((x0-16,46.5,0),(17,7,zz),5.5,.8); ut=A([0,1,0]); led=(p[:,0]-(x0-16))/17
        else: H2=(topp-47)/2; p,f=box((x0+2.5,47+H2,0),(5.6,H2,zz),5.,.8); led=(p[:,1]-47-H2)/H2
        N_=normaler(p,f); v_=np.abs(np.sin(p[:,2]*math.pi/5.4))**.55; syn=(N_[:,1]>.2)|(N_[:,0]<-.3); inre=sm(.80,.74,np.abs(led))*(np.abs(p[:,2])<zz-4)*syn; p2=p+N_*(1.25*v_*inre+.10*brus(p,.5,4))[:,None]; c=mix(SITS*(1+.08*brus(p,.4,5))[:,None],KRAM*(1+.05*brus(p,.4,6))[:,None],inre*(np.abs(p[:,2])<27.2)); c=c*(1-.42*inre*(1-v_))[:,None]; k_=sm(.05,.02,np.abs(np.abs(led)-.78))*syn; c=mix(c,KRAM,k_); c=mix(c,A([.25,.17,.11]),.55*sm(.35,.6,brus(p,.11,int(x0))))
        if kind: p2=vrid(p2,(x0,47,0),-vin)
        K(p2,f,c,.3,620 if kind else 520)
    for s in(-1,1): K(*box((x0+1,41,s*(zz+.2)),(9,3,1),.9))
soffa(22,88,44); soffa(90,90,45)
p,f=box((-44,72,0),(8,7.2,50),5,1.2); K(p,f,lambda q:mix(TURK*.9,KRAM,sm(-.4,.4,q[:,1]-74.5))*(1+.05*brus(q,.4,2))[:,None],.3,200); K(*ror([(-35.6,74.5,-49,.7),(-35.6,74.5,49,.7)],3,8))
for zz,r in((30,5),(18,5),(24,2.6),(10,2.6)): p,f=cyl((-35.8,70,zz),r,1.6,0,30,.5); K(p,f); p,f=cyl((-34.8,70,zz),r*.84,.5,0,30,.1); a=np.arctan2(p[:,1]-70,p[:,2]-zz); rr=np.hypot(p[:,1]-70,p[:,2]-zz)/r; K(*cyl((-34.7,70,zz),r*.84,.5,0,30,.1),SVART,.3); K(*box((-34.35,70+r*.25,zz+r*.15),(.15,r*.42,.28),.14),A([.95,.45,.10]),.3)
K(*box((-35.8,70,-8),(1.2,3.6,9),1.)); [K(*cyl((-34.2,70,-8+s*7),1.3,1.6,0,14,.3),KRAM,.3) for s in(-1,1)]; K(*box((-34.6,71,-8),(.3,1.3,4.6),.25),A([.95,.80,.45]),.3); K(*box((-35.9,69.5,-32),(1,4,12),.9),TURK*.85,.3); K(*box((-34.8,72,-32),(.6,.6,3),.5))
ra=A([-20,76,24]); v=.5
def ratt(a,r,d=0): return ra+A([-math.sin(v)*-1*math.cos(a)*-r-d*math.cos(v),math.cos(a)*r*math.cos(v)-d*math.sin(v)*1,math.sin(a)*r])
K(*ror([(*ratt(a,11.5),.95) for a in np.linspace(0,6.2832,49)],0,10,runda=(0,0)),KRAM,.3,190); K(*ror([(*ratt(a,8.5,1.5),.35) for a in np.linspace(0,6.2832,33)],0,6,runda=(0,0)))
for a in(math.pi/2,-math.pi/2,math.pi): K(*ror([(*ratt(a,1.5,1.2),.9),(*ratt(a,11.3),.6)],5,8))
K(*ror([(*ratt(0,0,1),2.6),(*ratt(0,0,4),2.),(-40,66,24,1.8)],10,12),TURK*.8,.3); K(*ell(ratt(0,0,-.4),(1.6,2.6,2.6),16,10),A([.75,.12,.10]),3.3); K(*ror([(2,42,2,1.),(-3,56,1,.8),(-2,66,0,.7)],10,8)); K(*ell((-2,68,0),(2.6,2.6,2.6),16,12),A([.93,.90,.82]),.3)                                      # spaken har en biljardboll... den är vit
# den nedfällda suffletten
p,f=voxel([ror([(114,80,-50,4.6),(117,84,-28,6.6),(118,85,0,7),(117,84,28,6.6),(114,80,50,4.6)],40,20),ror([(124,79,-47,3.6),(127,82.6,0,5.6),(124,79,47,3.6)],40,18),ror([(112,78,-52,3.4),(110,82,-30,4),(109.6,83,0,4.4),(110,82,30,4),(112,78,52,3.4)],40,16)],.7,3); N_=normaler(p,f); h_=.9*np.sin(p[:,0]*.8+np.sin(p[:,2]*.13)*3)*np.abs(np.cos(p[:,2]*.1))+.5*brus(p,.25,2); p=p+N_*h_[:,None]; p,f=fin(p,f,1); K(p,f,lambda q:A([.165,.15,.145])*(1+.25*brus(q,.3,3)+.12*np.sin(q[:,2]*7)*np.sin(q[:,0]*7))[:,None],.3,560)
for zz in(-30,0,30): K(*ror([(106,79,zz,1.),(112,90.,zz,1.1),(120,92,zz,1.1),(131,83,zz,1.)],20,8,.35,(0,0,1)),A([.35,.20,.11]),.3,60)
# ================= bakluckan: en back folköl, antenn med rävsvans =================
K(*box((158,81.6,-10),(15,6.4,20),1.4,1.),lambda q:mix(A([.66,.16,.10]),A([.90,.82,.60]),1.*((np.abs(q[:,1]-81.6)<2.9)&(np.abs(q[:,2]+10)<11)|(np.abs(q[:,1]-81.6)<2.9)&(np.abs(q[:,0]-158)<8)))*(1+.07*brus(q,.5,2))[:,None],.3,120)
for i in range(4):
    for j in range(5):
        if (i,j)==(1,3): continue
        a=(147.2+i*7.2,-26+j*8.); k_=i*5+j; p,f=lathe([(.1,84),(2.9,84),(3.,90),(2.6,91.6),(2.5,91.8),(.1,91.4)],1,(a[0],0,a[1]),16); K(p,f,A([.80,.82,.82]) if k_%3 else A([.20,.42,.24]),3.3)
for a in(150,166): K(*ror([(a,76,-37,.7),(a,91,-31.5,.7),(a,93,-10,.7),(a,91,11.5,.7),(a,76,17,.7)],40,8),lambda q:A([.72,.60,.36])*(.8+.2*np.sin((q[:,1]+q[:,2])*4))[:,None],.3,120)
K(*ell((134,77,52),(2.8,2.,2.8),18,12)); K(*ror([(134,77,52,.65),(138,110,53,.5),(150,143,54,.35)],20,8)); 
p,f=voxel([ror([(150,142,54,1.2),(158,139,54.6,3.4),(168,130,55.6,5.4),(174,117,56.4,6.),(176,104,56.8,4.8),(175.6,93,56.8,.5)],40,20)],.5,2); p,f=fin(p,f,1); N_=normaler(p,f); t=avst(p,kurva([(150,142,54),(168,130,55.6),(174,117,56.4),(175.6,93,56.8)],30))[1]; st=brus(p*A([1,.45,1]),1.1,5)*.6+brus(p*A([1,.5,1]),2.3,6)*.4; p=p+N_*(1.1*st)[:,None]; K(p,f,mix(mix(A([.72,.36,.11]),A([.42,.19,.07]),.5-.5*st),A([.93,.88,.77]),sm(.76,.86,t+.05*st)),.3,420)
for s in(-1,1): K(*ror([(170,17,s*34,3.4),(200,16,s*34,3.6),(214,14.6,s*34,3.9)],20,16),lambda q:mix(KROM,SVART,sm(208,215,q[:,0])*.7),3.3,110); K(*cyl((214.6,14.5,s*34),3.1,.6,0,18,.1),SVART*.3,.3)
# ================= hjulet: däck med vit sida, röd fälg, kromad kapsel =================
def hj(prof,c,mt,antal,m=120,f_=None): p,f=lathe(prof,2,(0,0,0),m); N_=normaler(p,f); p=p+N_*f_(p)[:,None] if f_ else p; K(p,f,c,mt,antal,'hjul')
pr=[(12.5,-8)]+[(a,-8.-.6*math.sin((a-12.5)/8*3.14)) for a in np.linspace(13,20,10)]+[(21.6,-7.4),(22.6,-6)]+[(23.,b) for b in np.linspace(-5.2,5.2,34)]+[(22.6,6),(21.6,7.4)]+[(a,8.+.7*math.sin((a-12.5)/8*3.14)) for a in np.linspace(20.6,12.5,40)]
def monst(p):
    r=np.hypot(p[:,0],p[:,1]); a=np.arctan2(p[:,0],p[:,1]); m=r>22.2; return np.where(m,-.55*sm(.35,.1,np.abs((p[:,2]+5.2)%2.6-1.3-.35*np.sin(a*60))),0)-.2*sm(.25,.1,np.abs(r-19.4))*(p[:,2]>6)-.2*sm(.25,.1,np.abs(r-14.4))*(p[:,2]>6)
hj(pr,lambda p:(lambda r:mix(mix(GUMMI*(1+.15*brus(p,.4,2))[:,None],A([.88,.85,.77])*(1+.05*brus(p,.3,3))[:,None],sm(14.3,14.6,r)*sm(19.5,19.2,r)*(p[:,2]>6)),A([.30,.24,.17]),.35*sm(0,.5,brus(p,.25,4))*sm(13,22,r)))(np.hypot(p[:,0],p[:,1])),.3,330,160,monst)
hj([(12.9,8.1),(12.4,8.6),(11.6,8.),(11.,6.2),(10.2,5.8),(9.4,6.2)],ROD*1.15,3.3,110,60)
hj([(10.2,6.4),(10.3,7.6),(9.6,8.5)]+[(a,8.3+2.6*(1-(a/9)**2)) for a in np.linspace(9,.1,26)],lambda p:mix(KROM,A([.62,.10,.09]),sm(3.2,3.,np.hypot(p[:,0],p[:,1]))),3.3,150,72,lambda p:.28*np.sin(np.arctan2(p[:,0],p[:,1])*18)*sm(3.5,5,np.hypot(p[:,0],p[:,1]))*sm(9,8,np.hypot(p[:,0],p[:,1])))
hj([(12.5,-8),(.1,-7)],SVART*.6,.3,40,30)
print('byggd',round(time.time()-T0),{d:(len(x),sum(len(q[0]) for q in x)) for d,x in ATL[n].items()},flush=True)
# ================= förhandsbild =================
if os.environ.get('VISA'):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=14; sc.cycles.use_denoising=False; sc.render.resolution_x,sc.render.resolution_y=1000,560; sc.view_settings.view_transform='Standard'; O=[]
    try: q=bpy.context.preferences.addons['cycles'].preferences; q.compute_device_type='OPTIX'; q.get_devices(); [setattr(x_,'use',True) for x_ in q.devices]; sc.cycles.device='GPU'
    except Exception: pass
    def mat_(kr):
        mv=bpy.data.materials.new('visa'); mv.use_nodes=True; t=mv.node_tree; c=t.nodes.new('ShaderNodeVertexColor'); c.layer_name='c'; g=t.nodes.new('ShaderNodeGamma'); g.inputs[1].default_value=2.2; t.links.new(c.outputs[0],g.inputs[0]); bs=[q for q in t.nodes if q.type=='BSDF_PRINCIPLED'][0]; t.links.new(g.outputs[0],bs.inputs['Base Color']); bs.inputs['Roughness'].default_value=.22 if kr else .45; bs.inputs['Metallic'].default_value=.9*kr; return mv
    M_=(mat_(0),mat_(1))
    for d,st in ATL[n].items():
        for p,f,c,mt,_ in st:
            for off,s in(((0,0,0),1),) if d=='kaross' else [((x0,y0,q*z0),q) for x0,y0,z0 in HJ for q in(-1,1)]: o=_nat(A(p)*A([s,1,s])+A(off,float),f,c); o.data.materials.append(M_[int(mt[0]>3)]); O.append(o)
    wd=sc.world=sc.world or bpy.data.worlds.new('w'); wd.use_nodes=True; b_=wd.node_tree.nodes['Background'].inputs; b_[0].default_value=(.42,.47,.56,1); b_[1].default_value=.7
    l=bpy.data.objects.new('sol',bpy.data.lights.new('sol','SUN')); l.data.energy=3.; l.rotation_euler=(.8,.25,.5); sc.collection.objects.link(l); k=bpy.data.objects.new('k',bpy.data.cameras.new('k')); k.data.clip_end=5000; k.data.lens=60; sc.collection.objects.link(k); sc.camera=k
    for i,(v_,h_,r_) in enumerate(((-.75,150,760),(.95,190,760),(0,60,820),(2.5,210,760))): m_=Vector((0,0,56)); k.location=m_+Vector((math.sin(v_)*r_,-math.cos(v_)*r_,h_)); k.rotation_euler=(m_-k.location).to_track_quat('-Z','Y').to_euler(); l.rotation_euler=(.8,.15,v_-.6); sc.render.filepath=f'{MAPP}/../steg_bil_{i}.png'; bpy.ops.render.render(write_still=True)
    bpy.data.libraries.write(f'{MAPP}/../visa_bil_.blend',set(O),fake_user=True); os.replace(f'{MAPP}/../visa_bil_.blend',f'{MAPP}/../visa_bil.blend')
    for o in O: q=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(q)
    bpy.data.objects.remove(l); bpy.data.objects.remove(k); print('visad',round(time.time()-T0),flush=True)
if os.environ.get('BARA_VISA'): sys.exit(0)
R=baka(n,int(os.environ.get('ATL',2048)),MAPP)
json.dump({'del':{d:[{'p':np.round(p,3).tolist(),'f':A(f).tolist(),'uv':u.tolist(),'mt':float(m)} for p,f,u,m in L] for d,L in R.items()}},open(f'{MAPP}/atl_{n}.json','w')); print('KLAR',n,{d:sum(len(x_[0]) for x_ in L) for d,L in R.items()})
