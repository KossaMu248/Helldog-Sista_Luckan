# Flaskorna Roffe dricker ur, och handen som håller om dem. Läses in av bygg.py (behöver ingen grundform ur spelet).
# Samma märken och samma silhuett som på hyllan (FO och ETIK i src/pubinre.js). Varje flaska: g glaset, v det som är i, b blänken, k kapsylen. Botten på 0, y uppåt, i spelets mått.
# grepp är Roffes hand runt en cylinder med radien GR. Tummen åt -x som alla händer, flaskans hals åt samma håll som tummen. Lappen läggs på i src/flaskor.js: höjd och radie i FLMATT där måste vara samma som lapp här.
src=open(f'{HAR}/roffe.py',encoding='utf-8').read(); exec(src[src.index('NAG=mix('):src.index('def hand(d,lage)')])
PI=math.pi; GR=3.62
def rund(p,n=3):
    """rundar hörnen (Chaikin) utan att flytta ändarna"""
    p=A(p,float)
    for _ in range(n):
        q=[p[0]]
        for a,b in zip(p[:-1],p[1:]): q+=[a*.78+b*.22,a*.22+b*.78]
        p=A(q+[p[-1]])
    return p
def svarv(p,n=40,skruv=None):
    P=[];F=[]
    for r,y in p:
        for j in range(n): a=j/n*2*PI; rr=r*(skruv(a,y) if skruv else 1); P.append([math.sin(a)*rr,y,math.cos(a)*rr])
    for i in range(len(p)-1):
        for j in range(n): a=i*n+j;b=i*n+(j+1)%n; F+=[[a,b,b+n],[a,b+n,a+n]]
    return vand(A(P),A(F))
# namn: höjd, profil (radie, höjd) i andelar, lappens band, kapsyl (färg, form), fasett
FL={
 'obeslutsam':(27,[(0,.03),(.11,.03),(.135,0),(.165,0),(.18,.025),(.18,.68),(.165,.755),(.085,.825),(.062,.86),(.062,.945),(.078,.948),(.078,.985),(.05,1)],(.18,.60),'#b3362a','skruv',None),
 'droppen':(31,[(0,.02),(.1,.02),(.125,0),(.14,.02),(.145,.05),(.145,.5),(.13,.58),(.062,.73),(.052,.92),(.066,.925),(.066,.975),(.045,1)],(.13,.44),'#c9a23a','kapsyl',None),
 'skaret':(31,[(0,.07),(.06,.055),(.12,.01),(.145,0),(.155,.02),(.155,.56),(.14,.645),(.06,.76),(.047,.82),(.047,.95),(.06,.953),(.06,.985),(.042,1)],(.15,.47),'#20343c','folie',None),
 'moln':(24,[(0,.03),(.14,.03),(.175,0),(.2,.0),(.212,.03),(.212,.56),(.19,.65),(.085,.72),(.062,.75),(.062,.91),(.086,.915),(.086,.975),(.05,1)],(.13,.50),'#3a2c52','kork',6),
 'bjorn':(27,[(0,.03),(.12,.03),(.15,0),(.17,.01),(.18,.04),(.178,.2),(.172,.4),(.178,.58),(.17,.68),(.1,.8),(.064,.85),(.064,.93),(.084,.935),(.084,.98),(.05,1)],(.19,.56),'#2a1a10','kork',None),
 'johan':(28,[(0,.03),(.12,.03),(.15,0),(.168,.0),(.172,.02),(.172,.60),(.166,.64),(.12,.68),(.07,.72),(.056,.78),(.056,.93),(.072,.935),(.072,.985),(.045,1)],(.14,.54),'#8c2f26','folie',8)}
# en riktig flaska på 75 cl är 30 cm hög och 7,5 bred: den ska rymmas i en hand. Alla kroppar har samma radie KR, halsen är två femtedelar av den
KR={'moln':3.72}
def smal(pr,H_,n_): R=KR.get(n_,3.5)/H_; mx=max(a for a,_ in pr); h=.09; return [(a*.8 if a<=h else h*.8+(a-h)/(mx-h)*(R-h*.8),b) for a,b in pr]
for n_,(H_,pr,lapp,kf,form,kant) in FL.items():
    pr=smal(pr,H_,n_)
    p=rund(pr,2)*H_; r_=max(a for a,_ in pr)*H_
    fas=(lambda a,y,k=kant,h=H_,l=lapp: 1+(.035*(abs(math.cos(a*k/2))**3) if y>h*.03 and (y>l[1]*h+.6 and y<h*.7 or y<l[0]*h-.5) else 0)) if kant else None
    P,F=svarv(p,32,fas); stycke('g_'+n_,P,F,hx('#9fb4b0'),3.3)
    # det som är i: innanför glaset, upp i halsen
    q=[(max(0,a-.62) if a>1.4 else a*.55,max(.95,b)) for a,b in p if b<H_*.965]; q=[(0,q[0][1])]+q+[(0,q[-1][1]+.01)]; P,F=svarv(q,18); stycke('v_'+n_,P,F,hx('#c8a050'),3.3)
    # blänken: en bred och en smal remsa längs glaset, och en båge på axeln
    yy=np.linspace(lapp[1]*H_+.5,H_*.93,16); R_=lambda y:np.interp(y,p[:,1][len(p)//6:],p[:,0][len(p)//6:])
    for v,b,y0,y1 in((-.95,.17,.045,.93),(-.62,.06,.05,.9),(2.3,.10,.05,.9)):
        G=[];ys=np.linspace(y0*H_,y1*H_,30)
        for i,y in enumerate(ys):
            s=min(1,min(i,29-i)/2.5)**.5; rr=float(np.interp(y,p[len(p)//5:,1],p[len(p)//5:,0]))+.07
            for u in(-1,0,1): a=v+u*b*s*(1 if rr>2.2 else .9*2.2/rr*.55); G.append([math.sin(a)*rr,y,math.cos(a)*rr])
        G=A(G); F_=A([[i*3+j,i*3+j+1,i*3+j+4] for i in range(29) for j in(0,1)]+[[i*3+j,i*3+j+4,i*3+j+3] for i in range(29) for j in(0,1)])
        if (normaler(G,F_)*G*A([1,0,1])).sum()<0: F_=F_[:,::-1]
        stycke('b_'+n_,G,F_,A([.95,.98,1.]),3.3)
    # kapsylen
    rl=float(np.interp(H_*.96,p[-12:,1],p[-12:,0]))if 0 else max(a for a,b in pr if b>.93)*H_; K_=hx(kf)
    if form=='skruv': P,F=svarv(rund([(0,H_*1.035),(rl*.95,H_*1.035),(rl*1.14,H_*1.02),(rl*1.14,H_*.94),(rl*.9,H_*.935)],1),40,lambda a,y:1+.035*(round(a*20/PI)%2)); stycke('k_'+n_,P,F,K_,3.3)
    elif form=='kapsyl': P,F=svarv(rund([(0,H_*1.02),(rl*.9,H_*1.018),(rl*1.1,H_*1.0),(rl*1.28,H_*.972),(rl*1.0,H_*.97)],1),42,lambda a,y:1+(.06*math.cos(a*21) if y<H_*1.0 else 0)); stycke('k_'+n_,P,F,K_,3.3)
    elif form=='kork':
        P,F=svarv(rund([(0,H_*1.085),(rl*.72,H_*1.08),(rl*.82,H_*1.06),(rl*.74,H_*.97),(0,H_*.97)],2),24); stycke('k_'+n_,P,F,lambda P:mix(hx('#b98a58'),hx('#7a5230'),sm(.2,.8,np.sin(P[:,0]*7+P[:,1]*5)*np.sin(P[:,2]*8)*.5+.5)),.3)
    else: P,F=svarv(rund([(0,H_*1.012),(rl*.9,H_*1.012),(rl*1.1,H_*1.0),(rl*1.1,H_*.95),(rl*.92,H_*.94),(rl*.94,H_*.86),(rl*.8,H_*.855)],1),30); stycke('k_'+n_,P,F,K_,3.3)
# ================= HANDEN RUNT FLASKAN =================
yc=-4.75; zc=1.4+GR
def pa(a,r,x,ut=0): R=GR+r*.93+ut; return (x,yc-R*math.sin(a),zc-R*math.cos(a),r)
X=[-2.9,-.97,.97,2.8]
B_=[ell((0,-3.2,0),(3.85,3.6,1.75),18,12),ror([(0,3.2,-.1,2.9),(0,.6,0,2.9),(0,-2.2,0,3.0)],5,14),ell((-2.3,-2.7,1.1),(1.65,2.5,1.25)),ell((2.2,-3.0,1.0),(1.3,2.6,1.1)),ror([(-1.6,-1.4,.4,1.3),(-3.2,-2.7,1.5,1.15)],4,10)]
for i,x in enumerate(X): B_.append(ell((x*.97,-5.9,-.1),(1.1,1.5,1.15),12,8))
p,f=voxel(B_,.24,4)
# handflatan följer flaskan
d=np.hypot(p[:,1]-yc,p[:,2]-zc); inne=d<GR+.05; s=(GR+.05)/np.maximum(d,1e-6); p[inne,1]=yc+(p[inne,1]-yc)*s[inne]; p[inne,2]=zc+(p[inne,2]-zc)*s[inne]
n=normaler(p,f); dd=np.zeros(len(p))
for x in X: dd+=bula(p,(x*.97,-5.7,-1.4),(.75,.8,.8),.24)
p=p+n*dd[:,None]; p,f=glesa(p,f,620)
def fa_(P):
    h=np.broadcast_to(HUD,(len(P),3)).copy()
    for x in X: h=mix(h,HUD*A([.97,.72,.66]),.45*sm(1.25,.3,np.linalg.norm((P-A([x*.97,-6.1,-1.1]))/A([.8,.9,1]),axis=1)))
    return h
stycke('grepp',p,f,fa_,1)
for i,x in enumerate(X):
    # knubbiga som gästernas knytnävar: korta, tjocka och tätt ihop. De håller om sidan och når aldrig längre än halva flaskan
    r=[1.16,1.2,1.16,1.06][i]; slut=[1.28,1.36,1.32,1.14][i]
    K=[(x*.96,-4.4,-.3,r*1.0),(x*.98,-5.7,-.3,r*1.08)]+[pa(slut*u,r*(1.06-.05*j),x,ut) for j,(u,ut) in enumerate(((.36,.15),(.6,.12),(.81,.05),(1,-.02)))]
    finger('grepp',K,(0,math.sin(slut)*-1,math.cos(slut)*-1),10,10)
# tummen: går emot från andra hållet, snett uppåt längs halsen
pt=lambda a,x,r: (x,yc+(GR+r*.9)*math.sin(a),zc-(GR+r*.9)*math.cos(a),r)
K=[(-1.3,-2.2,.3,1.45),(-2.7,-1.7,.9,1.42),pt(.78,-4.2,1.3),pt(.86,-5.5,1.22),pt(.92,-6.7,1.08)]
finger('grepp',K,(0,math.sin(.9),-math.cos(.9)),10,9)
# ================= HANDEN OM GRILLTÅNGEN OCH STEKSPADEN =================
# Uppifrån: handflatan över skaftet, tummen längs ena skänkeln, fyra fingrar över den andra. Trycket kommer mitt på, mellan leden och klon.
# Skaftet går genom (0,-4.6,zc) åt hållet AX (mot klon). Samma tal står i src/grillhand.js (TAG). w är halva bredden, t halva tjockleken. Samma fingerlängd som på 'ha' i roffe.py
AX=A([-.82,-.57,0]); BX=A([.57,-.82,0])
def taghand(namn,w,t):
    top=1.35; zc=top+t; X=[-2.75,-.92,.92,2.65]; PU=lambda s_,u,z:(AX[0]*s_+BX[0]*u,-4.6+AX[1]*s_+BX[1]*u,z)
    B_=[ell((0,-3.3,-.15),(3.75,3.6,1.6),18,12),ror([(0,3.0,-.1,2.9),(0,.6,0,2.9),(0,-2.2,-.05,2.9)],5,14),ell((-2.2,-2.6,.7),(1.6,2.3,1.2)),ell((2.1,-3.1,.5),(1.3,2.5,1.1))]
    for x in X: B_.append(ell((x*.97,-5.7,-.2),(1.04,1.5,1.1),12,8))
    p,f=voxel(B_,.24,4)
    # skaftet trycker in handflatan
    q=p-A([0,-4.6,0]); u=q@BX; inne=(np.abs(u)<w+.1)&(p[:,2]>top); p[inne,2]=top
    n=normaler(p,f); dd=np.zeros(len(p))
    for x in X: dd+=bula(p,(x*.97,-5.8,-1.25),(.7,.75,.8),.1)
    for x in(-1.8,0,1.8): dd+=veck(p,[(x,-3.4,-1.5),(x,-5.2,-1.5),(x,-6.6,-1.05)],.34,.25,.1)
    p=p+n*dd[:,None]; p,f=glesa(p,f,520)
    def fa_(P):
        h=np.broadcast_to(HUD,(len(P),3)).copy()
        for x in X: h=mix(h,HUD*A([.97,.72,.66]),.45*sm(1.25,.3,np.linalg.norm((P-A([x*.97,-5.95,-1.15]))/A([.8,.9,1]),axis=1)))
        return h
    stycke(namn,p,f,fa_,1)
    for i,x in enumerate(X):
        r=[1.12,1.16,1.12,1.02][i]; L=[5.9,6.3,6.0,5.1][i]; ux=.57*x; yk=-4.6-(w+.1-ux)/.82
        V=[(x*.97,-5.8,-.3)]
        if yk<-6.6: V.append((x,(yk-5.8)/2,-.45))
        y1=min(yk,-6.6); V+=[(x,y1-.35,.15),(x+.1,y1-1.25,top+.5),(x+.12,y1-1.3,top+t*1.1+.6),(x+.1,y1-.5,top+2*t+1.0),(x,y1+1.1,top+2*t+1.15),(x,y1+2.6,top+2*t+1.0)]
        V=A(V); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(V,axis=0),axis=1))]; L=min(L,l[-1])
        K=[(x*.96,-4.3,-.3,r*.98)]+[(*[np.interp(v,l,V[:,j]) for j in range(3)],r*(1.07-.17*v/L)) for v in np.linspace(0,L,6)]
        e=A(K[-1][:3])-A(K[-2][:3]); nag=np.cross(A([1,0,0]),e); nag=nag if nag@(A(K[-1][:3])-A([x,yk+1.5,zc]))>0 else -nag
        finger(namn,K,tuple(nag/np.linalg.norm(nag)),10,12)
    ut=w+.72
    K=[(-1.3,-2.0,.4,1.35),(*PU(.3,-ut+.1,.9),1.4),(*PU(1.8,-ut-.2,zc-.3),1.28),(*PU(3.2,-ut-.15,zc),1.18),(*PU(4.5,-ut-.05,zc),1.04)]
    finger(namn,K,tuple(-BX),10,11)
taghand('tag_t',2.45,1.15); taghand('tag_s',1.05,.72)
def uppstall(satt):
    for i,n_ in enumerate(FL):
        for k in 'gbk': satt(k+'_'+n_,k+'_'+n_,(i*14-35,0,0))
    satt('tag_t','tagt',(-5,20,30),(1.5,1.5,1.5),(.9,0,0)); satt('tag_s','tags',(25,20,30),(1.5,1.5,1.5),(.9,0,0))
    satt('grepp','hand',(-35,20,26),(1.5,1.5,1.5)); satt('grepp','hand2',(0,24,26),(1.5,1.5,1.5),(0,0,PI))
BILDER={'hel':((0,14,0),300,.25,30,20),'hand':((-35,13,34),90,.9,10,26),'tagg':((10,13,34),120,.3,30,30),'hand2':((-35,13,34),90,-.6,40,26)}
