# Gamla Bettan (BETDEL): den avsågade pumphagelbössan efter ägarens bild. Ingen kolv, bara ett pistolgrepp. Läses in av bygg.py.
# Vapnets egna mått, samma som i GEV (gfx.js): +z mot mynningen, y upp. Pipan ligger på y 2.7 och slutar på z 50.3, magasinsröret på y -1.5. Greppets axel går genom GEVH åt GEVA, pumpen glider längs z.
# stal och tra får en målad bild i spelet (BETTAN_ i slutgfx.js), färgen här är bara skuggor. ovr har färgen här.
VIT=A([1.,1.,1.]); MASS=A([.74,.55,.22]); LJUS=A([.74,.76,.76]); MORK=A([.07,.07,.075]); BOKST=A([.80,.82,.82]); STAL=A([.52,.55,.57])
def omr(K,n):
    """jämnt fördelade punkter runt en sluten linje"""
    K=A(list(K)+[K[0]],float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(K,axis=0),axis=1))]; t=np.arange(n)/n*d[-1]; t=np.sort(np.r_[t,d[:-1]]); t=t[np.r_[True,np.diff(t)>1e-3]]
    return np.c_[np.interp(t,d,K[:,0]),np.interp(t,d,K[:,1])]
def skivan(d,K,halv,kant,farg,n=60):
    """en tjock skiva ur en sidoprofil (z, y) med fasad kant. Sidorna är egna ytor, så att kanten syns"""
    K=omr(K,n); c=K.mean(0); T=np.roll(K,-1,0)-np.roll(K,1,0); N=np.c_[T[:,1],-T[:,0]]; N/=np.linalg.norm(N,axis=1,keepdims=True)
    if ((K-c)*N).sum()<0: N=-N
    c=(K.min(0)+K.max(0))/2; I=c+(K-c)*(1-kant/np.maximum((K.max(0)-K.min(0))/2,.2)); r=lambda x,Q:[(x,y,z) for z,y in Q]
    for a,b in(((-halv,I),(-halv+kant,K)),((-halv+kant,K),(halv-kant,K)),((halv-kant,K),(halv,I))): 
        p,f=varv([r(*a),r(*b)]); q=normaler(p,f); m=p-A([p[:,0].mean()*0,c[1],c[0]])
        if (q*m).sum()<0: f=f[:,::-1]
        stycke(d,p,f,farg,3.3)
    for s in(-1,1):
        p=A(r(s*halv,I)+[(s*halv,c[1],c[0])]); m=len(I); f=A([[j,(j+1)%m,m] for j in range(m)])
        if normaler(p,f)[:,0].mean()*s<0: f=f[:,::-1]
        stycke(d,p,f,farg,3.3)
def lang(d,y,K,farg,s=26,x=0):
    """svarvat längs pipan: K är (z, radie). Varje skarp avsats är en egen ring"""
    for (z0,r0),(z1,r1) in zip(K[:-1],K[1:]):
        R=[[(x+math.cos(v)*q,y+math.sin(v)*q,z) for v in np.arange(s)/s*2*math.pi] for z,q in((z0,max(r0,.01)),(z1,max(r1,.01)))]
        p,f=varv(R); n=normaler(p,f); m=np.c_[p[:,0]-x,p[:,1]-y,np.zeros(len(p))] if abs(z1-z0)>1e-6 else np.tile([0,0,1. if r1<r0 else -1.],(len(p),1))
        if (n*m).sum()<0: f=f[:,::-1]
        stycke(d,p,f,farg,3.3)
# ---------- lådan ----------
LA_=[(-2.0,-1.9),(-2.6,1.2),(-1.9,3.3),(-.2,4.5),(13.6,4.5),(14.9,3.9),(14.9,-2.5),(-1.2,-2.5)]
skivan('stal',LA_,2.35,.42,lambda P:VIT*(1-.38*sm(1.,-2.6,P[:,1]))[:,None])
skivan('ovr',[(8.6,1.5),(8.6,3.5),(13.4,3.5),(13.4,1.5)],2.44,.06,MORK,8)          # utkastet: bara på högra sidan i verkligheten, men han hålls från båda hållen i bild
DEL['ovr']=[q for q in DEL['ovr'] if q[0][:,0].mean()>1]
lang('ovr',2.9,[(-1.2,.01)]*2,MORK) if 0 else None
# nitarna av mässing längs bakkanten, och tre skruvar
for z,y in((-2.45,1.3),(-2.25,2.3),(-1.75,3.3),(-.95,3.95),(.1,4.45),(1.4,4.6),(2.8,4.6)):
    for k in(-1,1): stycke('ovr',*ell((k*1.75,y,z),(.42,.34,.34),8,6),MASS,3.3)
for z,y in((1.2,-1.5),(12.9,-1.6)):
    for k in(-1,1): stycke('ovr',*ell((k*2.36,y,z),(.16,.52,.52),10,6),LJUS*.8,3.3)
# skenan ovanpå
for i in range(6): skivan('stal',[(4.2+i*1.5,4.4),(4.2+i*1.5,4.95),(5.1+i*1.5,4.95),(5.1+i*1.5,4.4)],.8,.08,VIT*.7,4)
# ---------- namnet, upphöjda bokstäver på båda sidor ----------
fo=bpy.data.fonts.load('C:/Windows/Fonts/georgiab.ttf') if os.path.exists('C:/Windows/Fonts/georgiab.ttf') else None
def ordet(ut,tj,farg):
    cu=bpy.data.curves.new('t','FONT'); cu.body='Bettan'; cu.size=4.7; cu.align_x='CENTER'; cu.extrude=tj; cu.resolution_u=2; cu.offset=ut
    if fo: cu.font=fo
    o=bpy.data.objects.new('t',cu); bpy.context.scene.collection.objects.link(o); dg=bpy.context.evaluated_depsgraph_get(); p,f=nat(o,False); bpy.data.objects.remove(o)
    u,w,v=p[:,0],p[:,1],-p[:,2]
    for k in(-1,1): q,g=vand(np.c_[k*(2.35+w),v-.95,-k*u*1.0+(6.3 if k<0 else 5.3)],f); stycke('ovr',q,g,farg,3.3)
ordet(.11,.07,MORK*1.6); ordet(0,.2,BOKST)
# ---------- pipan, magasinsröret, ringarna ----------
lang('stal',2.7,[(14.6,1.32),(24,1.3),(34,1.28),(49.2,1.24)],VIT); lang('stal',-1.5,[(14.6,1.22),(28,1.22),(41,1.22)],VIT*.92)
lang('ovr',2.7,[(30.2,1.3),(30.2,1.66),(30.5,1.74),(33.3,1.74),(33.6,1.66),(33.6,1.3)],LJUS); lang('ovr',2.7,[(48.0,1.2),(48.0,1.58),(48.3,1.66),(50.0,1.66),(50.3,1.55),(50.3,.95)],LJUS); lang('ovr',2.7,[(50.28,.97),(50.28,.01)],MORK*.4)
lang('ovr',-1.5,[(39.8,1.2),(39.8,1.48),(40.1,1.56),(42.0,1.56),(42.4,1.3),(42.4,.01)],LJUS*.95)
skivan('stal',[(37.2,-1.2),(37.2,2.4),(38.6,2.4),(38.6,-1.2)],.62,.12,VIT*.8,8)
skivan('ovr',[(48.5,4.1),(48.8,4.9),(49.4,4.9),(49.7,4.1)],.3,.06,STAL*.6,4); stycke('ovr',*ell((0,5.25,49.1),(.56,.56,.56),12,8),MASS*1.1,3.3)
# ---------- varbygeln och avtryckaren ----------
p,f=ror([(0,-2.3,.6,.40),(0,-4.6,1.0,.40),(0,-6.2,2.4,.40),(0,-6.8,4.4,.40),(0,-6.0,6.5,.40),(0,-4.2,7.7,.40),(0,-2.3,8.0,.42)],26,8,upp=(1,0,0)); p[:,0]*=1.7; stycke('ovr',p,f,STAL,3.3)
p,f=ror([(0,-2.2,3.3,.44),(0,-3.4,3.6,.42),(0,-4.6,3.3,.38),(0,-5.5,3.8,.28)],10,8); p[:,0]*=1.5; stycke('ovr',p,f,LJUS*.9,3.3)
# ---------- pistolgreppet: snidat trä, välvt för handen, bredare nertill ----------
K=A([(3.0,-2.5,1.35,1.5),(1.0,-2.5,1.75,2.3),(-2.0,-2.1,1.85,2.6),(-5.0,-2.15,1.8,2.25),(-8.1,-3.2,1.95,2.25),(-11.5,-4.5,1.9,2.2),(-14.5,-5.8,2.0,2.45),(-17.0,-7.1,2.25,3.0),(-17.9,-7.6,2.1,2.8)],float)
C=kurva(K,30); R=[]
for i,(y,z,a,b) in enumerate(C):
    t=C[min(i+1,29)][:2]-C[max(i-1,0)][:2]; t/=np.linalg.norm(t); n_=A([-t[1],t[0]]) # tvärs axeln, framåt
    R.append([(math.sin(v)*a*(1-.06*math.cos(2*v)),y+n_[0]*math.cos(v)*b,z+n_[1]*math.cos(v)*b) for v in np.arange(18)/18*2*math.pi])
p,f=varv(R); e=len(p); p=np.vstack([p,[A(R[0]).mean(0)],[A(R[-1]).mean(0)]]); f=np.vstack([f,[[(j+1)%18,j,e] for j in range(18)],[[29*18+j,29*18+(j+1)%18,e+1] for j in range(18)]]); p,f=vand(p,f)
stycke('tra',p,f,lambda P:VIT*(1-.35*sm(-15,-18,P[:,1]))[:,None],.3)
for y,z in((-13.2,-5.2),(-1.0,-2.2)):
    for k in(-1,1): stycke('ovr',*ell((k*1.9,y,z),(.22,.5,.5),10,6),MASS,3.3)
# ---------- pumpgreppet: räfflat trä ----------
L=[(15.4,1.3),(15.4,2.05),(15.8,2.4)]
for i in range(9): z=16.6+i*1.9; L+=[(z,2.5),(z+.95,2.5),(z+1.15,2.2),(z+1.65,2.2)]
L+=[(33.6,2.5),(34.2,2.3),(34.2,1.25)]
lang('pump',-1.5,L,VIT); 
for i in range(9): z=16.6+i*1.9; lang('pump',-1.5,[(z+1.12,2.24),(z+1.68,2.24)],VIT*.42)
def uppstall(satt):
    for i,d in enumerate(('stal','tra','ovr','pump')): satt(d,d,(0,0,0),vr=(0,-math.pi/2,0)); satt(d,d+'2',(0,-34,0),vr=(0,math.pi/2,0))
BILDER={'hel':((0,-16,0),190,.35,20,25)}
