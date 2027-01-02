# Bergen och dalarna bakom skogen längs vägarna i slut A (FJADEL, FJALL() i landsvag.js): tre massiv med åsar, raviner och branter. Mörk mossa där det är flackt, berg där det är brant, skog nere vid foten.
# Läses in av bygg.py (behöver ingen grundform). Måtten är tiondelar av världens: 640 breda, 300 djupa, upp till 150 höga. Foten ligger på z 0, bergen reser sig bakåt mot -z, och båda ändarna går ner till marken så att massiven kan överlappa med en dal emellan.
exec(compile(open(f'{HAR}/delat.py',encoding='utf-8').read(),f'{HAR}/delat.py','exec'))
BR,DJ=640.,300.; NX,NZ=150,70
def rut_(s):
    q=np.random.default_rng(s).random((64,64))
    def f(x,y):
        i=np.floor(x).astype(int); j=np.floor(y).astype(int); u=x-i; v=y-j; u=u*u*(3-2*u); v=v*v*(3-2*v); g=lambda a,b:q[a%64,b%64]
        return (g(i,j)*(1-u)+g(i+1,j)*u)*(1-v)+(g(i,j+1)*(1-u)+g(i+1,j+1)*u)*v
    return f
def massiv(namn,s,hojd,toppar,antal=3600):
    x=np.linspace(-BR/2,BR/2,NX); z=np.linspace(0,-DJ,NZ); X_,Z_=np.meshgrid(x,z,indexing='ij'); n=rut_(s); m=rut_(s+7)
    # vridna koordinater: åsarna slingrar sig
    wx=X_+38*(m(X_/90+3,Z_/90)-.5)*2; wz=Z_+38*(m(X_/90+20,Z_/90+9)-.5)*2
    h=np.zeros_like(X_); a=1.; f=1/118.; lutx=np.zeros_like(X_); lutz=np.zeros_like(X_); vikt=np.ones_like(X_)
    for o in range(6):
        r=1-np.abs(2*n(wx*f+o*11.3,wz*f+o*5.7)-1); r=r*r*vikt; gx,gz=np.gradient(r*a,x[1]-x[0],z[1]-z[0]); lutx+=gx; lutz+=gz
        h+=a*r/(1+(lutx**2+lutz**2)*900); vikt=np.clip(r*1.9,0,1); a*=.5; f*=2.07
    h/=h.max()
    # stora topparna: [x, z, bredd, höjd]
    G=np.zeros_like(h)
    for px,pz,pb,ph in toppar: G=np.maximum(G,ph*np.exp(-(((X_-px)/pb)**2+((Z_-pz)/(pb*.8))**2)))
    fot=sm(0,-95,Z_); kant=sm(-BR/2,-BR/2+120,X_)*sm(BR/2,BR/2-120,X_); bak=1-.5*sm(-210,-DJ,Z_)
    H_=hojd*(.26*h+.74*G*(.5+.62*h))*fot*kant*bak+3.5*n(X_/22,Z_/22)*fot*kant-3*(1-fot*kant)
    for _ in range(3): Q=np.pad(H_,1,mode='edge'); H_=.4*H_+.15*(Q[:-2,1:-1]+Q[2:,1:-1]+Q[1:-1,:-2]+Q[1:-1,2:])   # inga nålar på kammarna
    P=np.stack([X_,H_,Z_],-1).reshape(-1,3); F_=[]
    for i in range(NX-1):
        for j in range(NZ-1): q=i*NZ+j; F_+=[[q,q+NZ,q+1],[q+1,q+NZ,q+NZ+1]]
    F_=A(F_); P,F_=glesa(P,F_,antal)
    if normaler(P,F_)[:,1].mean()<0: F_=F_[:,::-1]
    def fa(P):
        N=normaler(P,F_); b=N[:,1]; y=P[:,1]/hojd; br=n(P[:,0]/9,P[:,2]/9+P[:,1]/9)-.5; lag=np.sin(P[:,1]*.62+4*n(P[:,0]/40,P[:,2]/40))
        BERG=A([.235,.235,.265]); MORK=A([.12,.125,.15]); MOSS=A([.150,.235,.115]); LJUSM=A([.27,.34,.15]); SKOG=A([.065,.125,.085]); LAV=A([.36,.35,.31])
        c=mix(MORK,BERG,np.clip(.5+.35*lag+br,0,1)); c=mix(c,LAV,.35*sm(.72,1.,y+br*.3))
        moss=sm(.50,.74,b+br*.30)*(1-.45*sm(.75,1.05,y)); c=mix(c,mix(MOSS,LJUSM,np.clip(.35+br*1.3,0,1)),moss); return mix(c,SKOG,.85*sm(.30,.10,y+br*.16)*sm(.34,.55,b))
    stycke(namn,P,F_,fa,.3)
massiv('m0',11,150,[(-120,-150,105,1.),(70,-185,120,.82),(205,-130,70,.5),(-235,-120,60,.42)])
massiv('m1',29,118,[(-190,-140,85,.72),(-20,-200,130,.9),(150,-150,95,1.)])
massiv('m2',47,172,[(20,-175,115,1.),(-165,-165,100,.6),(185,-190,90,.66)])
def uppstall(satt):
    for i,k in enumerate(('m0','m1','m2')): satt(k,k,(0,0,-i*330),vr=(0,0,0))
BILDER={'fram':((0,40,-60),760,.25,12,60),'hel':((0,20,-300),1250,.5,25,50)}
