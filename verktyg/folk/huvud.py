# Huvudena: ett per figur med bl:"namn" i data.js. Ansiktet målas som förut av malaAnsikte(), så näsa, ögon och mun måste sitta kvar där de är.
# Håret byggs av en kalott (botten, med ren hårlinje) och lockar som följer en riktning över skallen. Nytt huvud: en rad i HV.
MITT=A([0,2.5,-1.5])
class Huvud:
    def __init__(h,namn,o):
        sp=h.sp=BAS['sp'][namn]; h.d='hv_'+namn; h.o=o; w=sp.get('w',1); h.w=1.08 if w>1.08 else .94 if w<.9 else 1; h.rng=np.random.default_rng(int(sp.get('v',9)))
        for k in('skin','hair','hc','must'):
            if sp.get(k): FARG[k]=hx(sp[k])
        FARG.setdefault('hc',hx('#333333')); FARG.setdefault('must',FARG['hair'])
        for i,c in enumerate((sp.get('goat') or sp.get('skagg') or ['#888888','#aaaaaa'])): FARG[f'g{i}']=hx(c)
        h.hud(); h.oron()
    # ---------- hud ----------
    def hud(h):
        o,w,d_=h.o,h.w,BAS['huvud'][h.d[3:]]; P,F=A(d_['p'],float).reshape(-1,3),A(d_['i']).reshape(-1,3)
        nl,nb,puk=o.get('nasa',(0,1,0))                                                       # längd, bredd, puckel
        fyll=[ell((k*8.55*w,-.3,-1),(1.75,3.9,3.1),20,12) for k in(-1,1)]; ogon=[ell((k*3.3*w,.9,7.55),(1.75,1.45,1.75)) for k in(-1,1)]
        nasa=[ror([(0,2.4,8.8,.75*nb),(0,.5,10.+puk,.92*nb),(0,-1.4,10.9+nl,1.2*nb)],8,12),ell((0,-1.85,10.75+nl),(1.5*nb,1.25,1.35))]+[ell((k*1.35*nb,-2.3,10.),(.95*nb,.8,1.15)) for k in(-1,1)]
        P,F=voxel([(P,F),*fyll,*ogon,*nasa],.42,4); k=np.abs(P[:,0])
        P=mjuka(P,F,20,((k>6.8)&(P[:,2]<4.2)&(P[:,2]>-6.5)&(np.abs(P[:,1])<6))*1.)
        # halsen smalnar av under käken, käken och hakan formas
        y,z=P[:,1],P[:,2]; u=np.clip(sm(-9.6,-14,y)+sm(3.2,-2.5,z)*sm(-3.5,-9,y),0,1); s_=1-(1-o.get('hals',.84))*u; P[:,0]*=s_; P[:,2]=-1.2+(P[:,2]+1.2)*s_
        kj=1-(1-o.get('kak',1.))*sm(-1,-8,y)*(1-u); P[:,0]*=kj
        N=normaler(P,F); e=np.zeros(len(P)); gam=o.get('gam',0)
        for q in(-1,1):
            e+=bula(P,(q*3.7,3.7,8.3),(2.9,.95,2.5),o.get('panna',.4))+bula(P,(q*5.9*w,-1.4,6.1),(2,1.6,2.6),o.get('kind',.4))+bula(P,(q*6.2*w,-7.4,3.4),(2.,2.2,3),o.get('kakvinkel',.3))
            e+=veck(P,[(q*2.4,-2.3,10),(q*3.8,-3.9,9),(q*4.8,-6.4,8)],.45,.3+.3*gam)+veck(P,[(q*7.4,-4.5,1.5),(q*7.5,-8,2.5),(q*6.2,-11.2,4.5)],.7,.45)+bula(P,(q*1.5*nb,-3.,10.1),(.5,.45,.8),-.45)+bula(P,(q*6.4*w,-4.4,5.6),(1.5,2.4,2),-.5*o.get('insjunken',0))
            e+=.35*gam*np.exp(-((P[:,0]-q*(2.1+.14*(y+17)))/.8)**2)*sm(-10.5,-13,y)*sm(0,3,z)                # senorna på halsen
        e+=bula(P,(0,2.7,9.6),(.8,1,1.5),-.25)+bula(P,(0,-10.4,7.2),(2.4,1.9,2.2),o.get('haka',.3))+(bula(P,(0,-10.3,8.6),(.5,1.2,1),-.5) if o.get('klyfta') else 0)
        if not h.sp['fem']: e+=bula(P,(0,-14.2,3.4),(1.1,1.5,1.5),.5*o.get('adam',1))
        nv=o.get('nackvalk',0)
        if nv: e+=nv*sm(-1.5,-6,z)*(.9*np.exp(-((y+5.2+.03*P[:,0]**2)/1.5)**2)+1.1*np.exp(-((y+9.3+.03*P[:,0]**2)/1.6)**2)-.8*np.exp(-((y+7.2+.03*P[:,0]**2)/.55)**2))
        for i,yy in enumerate((6.1,7.5)): e+=veck(P,[(-4.3,yy-.35,9),(-1.5,yy+.25,9.6),(1.8,yy-.05,9.6),(4.4,yy-.5,9)],.32,.25*gam)
        P=mjuka(P+N*e[:,None],F,1); P,F=glesa(P,F,o.get('hudp',1500),np.clip(.1+sm(3,7,P[:,2])*sm(-13,-9,P[:,1])*.7,0,1)); h.Y=Yta(P,F)
        rk=o.get('rakad',0); k=np.abs(P[:,0])/w; t=rk*sm(2.6,-.4,P[:,2]+np.maximum(0,P[:,1]-5)*.5)*sm(9.6,7,P[:,1])*sm(-5.5,-1.5,P[:,1]+np.maximum(0,-P[:,2]-2)*.35) if rk else 0
        stycke(h.d,P,F,'skin',1,'hair',t)
    def oron(h):
        """inga två har samma öron. ora: st storlek, ut hur långt ut överkanten står, br bredd, hj höjd, lob örsnibbens storlek, fri (1 hängande snibb, 0 fastvuxen), spets uppåt, kant hur tjock den vikta kanten är,
        vik (1 kanten rullad in, 0 slät), lut bakåt, y läge i höjd, knol (den lilla knölen på kanten), blomkal (ett öra som fått stryk: 1 höger, -1 vänster)"""
        O=dict(st=1.,ut=1.,br=1.,hj=1.,lob=1.,fri=.6,spets=0.,kant=1.,vik=1.,lut=.2,y=0.,knol=0.,blomkal=0); O.update(h.o.get('ora',{})); B_=h.Y.ra((20,-.3,-1.6),(-1,0,0))[0]-.35; r=h.rng
        for q in(-1,1) if not h.o.get('dolda') else():
            st,br,hj=O['st']*r.uniform(.97,1.03),O['br'],O['hj']; lut=O['lut']+r.uniform(-.04,.04); ut=O['ut']*r.uniform(.85,1.15); bk=O['blomkal']==q; lo,fr,sp,ka=O['lob'],O['fri'],O['spets'],O['kant']
            def L(u,v,n): C,S=math.cos(lut),math.sin(lut); u,v=u*br,v*hj; u,v=(u*C+v*S)*st,(-u*S+v*C)*st; return A([q*(B_+n+.2*ut*max(u+.8,0)),v-.35+O['y'],-.9-u])
            kn=O['knol']; hel=[(-.5,.1,.1,.38),(-1.25,1.1,.3,.46*ka),(-1.2,2.5+.1*sp,.45,.54*ka),(-.1+.5*sp,3.5+.95*sp,.55,.6*ka),(1.4,3.2-.15*sp,.6,.6*ka),(2.25+.3*kn,1.9,.55-.2*kn,(.58+.22*kn)*ka),(2.2,.2,.45,.54*ka),(1.5,-1.4,.35,.5),(.55,-2.4-.5*lo*fr,.3,.5+.26*lo),(-.6,-2.5-.75*lo*fr,.2,.42+.36*lo),(-1.2,-2.2+.5*fr,.05,.42+.1*(1-fr))]
            an=[(.9,-1.9,.25,.48),(1.25,-.5,.45,.46),(1.1,.9,.55,.43),(.55,2.1,.5,.4)]; K=lambda X:[(*L(u,v,n),r_*st) for u,v,n,r_ in X]
            sk=.95*O['vik']; L_=[vand(*ror(K(hel),30,8)),vand(*ror(K(an),12,8)),ell(L(-1.2,-.55,.3),(.55,.7,.5)),ell(L(.5,.4,-.35),(.75+.35*(1-sk),3.4*st*hj,2.3*st*br),18,12),ell(L(.3,.2,-1.3),(1.4,2.5*st*hj,1.5*st*br),14,10),ell(L(1.3,1.4,.1),(.45+.35*(1-sk),2.*st*hj,1.*st*br),14,10)]
            if bk: L_+=[ell(L(1.1,1.5,.5),(.7,1.1,.9),10,8),ell(L(1.5,-.1,.5),(.65,.9,.8),10,8),ell(L(.2,2.5,.5),(.6,.7,.9),10,8)]
            p,f=voxel(L_,.24,3)
            p,f=glesa(p,f,h.o.get('orap',330)); H,_=avst(p,kurva(K(hel),40)[:,:3]); G,_=avst(p,kurva(K(an),20)[:,:3]); u=(p[:,0]*q-L(.5,.45,-.35)[0]*q); m=np.linalg.norm((p-L(.5,.45,0))/A([9,3.5,2.5]),axis=1)
            stycke(h.d,p,f,'skin*1,.94,.9',1.2,'skin*.42,.27,.23',(.45 if bk else .85)*sm(.5,1.,H)*sm(.4,.8,G)*sm(1.05,.85,m)*sm(-.1,.35,u))
            
            if h.o.get('ring') and (q>0 or not h.o.get('enring')):
                c=L(-.3,-3.1-.75*lo*fr-.9,.35); g=[(c[0],c[1]+math.cos(a)*1.25,c[2]+math.sin(a)*1.25,.24) for a in np.linspace(0,2*pi,15)]; stycke(h.d,*ror(g,0,5,runda=(0,0)),h.o['ring'],3)
    # ---------- skallens koordinater ----------
    def rikt(h,az,el): return A([math.sin(az)*math.cos(el),math.sin(el),math.cos(az)*math.cos(el)])
    def yta(h,az,el):
        d=h.rikt(az,el); p=h.Y.ra(MITT+d*40,-d,40); return p if p is not None else MITT+d*9
    def el(h,az,y):
        """vilken vinkel uppåt som ger höjden y på ytan"""
        a,b=-1.25,1.5
        for _ in range(13): m=(a+b)/2; a,b=(m,b) if h.yta(az,m)[1]<y else (a,m)
        return (a+b)/2
    def linje(h,nyckel,n):
        """hårlinjen: [(grader, höjd)] från pannan (0) till nacken (180), samma på båda sidor, eller (vänster, höger)"""
        V,H=(nyckel,nyckel) if not isinstance(nyckel,tuple) else nyckel; ut=[]
        for j in range(n): az=-pi+2*pi*j/n; K=H if az>0 else V; ut.append((az,h.el(az,float(np.interp(abs(az)*180/pi,[k[0] for k in K],[k[1] for k in K])))))
        return ut
    def kalott(h,nyckel,tj,a='hair',s=.5,mt=2.4,n=44,m=9,topp=0,form=None,kant=4,rand=0):
        """skalet över skallen ner till hårlinjen. tj: tjocklek, form(az,t): mer eller mindre ut"""
        h.L=h.linje(nyckel,n); R=[]; S=[]
        for i in range(m+2):
            t=min(i/m,1.); rad=[]
            for az,e in h.L:
                el_=pi/2-.02-(pi/2-.02-e)*t**.9; d=h.rikt(az,el_); u=tj*(1-t**kant)**.5+topp*(1-t)**1.5+(form(az,t) if form else 0) if i<=m else -.35; u=max(u,.16) if i<=m else u; rad.append(h.yta(az,el_)+d*u); S.append(s*(1+rand*math.sin(az*n/2*.99+i*.6)))
            R.append(rad)
        p,f=varv(R); p=np.vstack([p,[np.mean(R[0],axis=0)]]); e=len(p)-1; f=np.vstack([f,[[e,(j+1)%n,j] for j in range(n)]]); p,f=vand(p,f,MITT); stycke(h.d,p,f,a,mt,s=S+[s]); h.K=Yta(p,f); return p,f
    def lock(h,Q,a,s,platt=.5,mt=2.4,n=6,sid=5,upp=None):
        """en lock: punkter med radie. Mörkare vid roten"""
        C=kurva(Q,n); up=C[:,:3]-MITT if upp is None else np.tile(A(upp,float),(len(C),1)); p,f=ror(C,0,sid,platt,up,runda=(0,0)); i=np.minimum(np.arange(len(p))//sid,n-1); i[-2]=0; i[-1]=n-1; stycke(h.d,p,f,a,mt,s=s*(.8+.3*i/(n-1)))
    def ton(h,ljus=.16):
        r=h.rng.random(); return h.rng.uniform(.95,1.15) if r<ljus else h.rng.uniform(.4,.62)
    def flode(h,fron,riktn,langd,bredd,ut=.35,lyft=.5,a='hair',ljus=.16,steg=6,platt=.5,yta=None,slut=.2):
        """lockar från punkterna fron ([(az, el)]), som följer riktn(p) över ytan"""
        Y=yta or h.K
        for az,e in fron:
            d=h.rikt(az,e); p=Y.ra(MITT+d*40,-d,40)
            if p is None: continue
            l=langd*h.rng.uniform(.8,1.15); Q=[]; b=bredd*h.rng.uniform(.8,1.2)
            for i in range(steg):
                u=i/(steg-1); c,nn=Y.nara(p); rr=b*(.55+1.1*u if u<.4 else 1.)*(1-max(0,(u-.45)/.55)**1.6*(1-slut)); Q.append((*(c+nn*(ut+lyft*math.sin(pi*min(u*1.15,1.)))),rr))
                v=riktn(c); v=v-nn*(v@nn); v/=np.linalg.norm(v)+1e-9; p=c+v*l/(steg-1)
            h.lock(Q,a,h.ton(ljus),platt)
    def front(h,x,y,ut): z=h.Y.fram(x,y,30); return (z if z is not None else 5.)+ut
    def tofs(h,K,b,a,s,platt=.55,n=6):
        """en tofs i ansiktet. K: x, y, radie, hur långt ut"""
        h.lock([(x,y,h.front(x,y,ut),r*b) for x,y,r,ut in K],a,s,platt,n=n,upp=(0,0,1))
    # ---------- skägg ----------
    def mustasch(h,sort,a='must'):
        r=h.rng
        for q in(-1,1):
            for lag,(n,ut,w) in enumerate(((6,.3,1.),(5,.75,.85))):
                for i in range(n):
                    t=i/(n-1); x0=.3+t*2.; j=r.uniform(-.15,.15); s=r.uniform(.45,.7) if i%2 else r.uniform(.75,1.1); nr=dict(vanlig=(1.75+t*2.1,-5.6-t*1.1),hangande=(2.6+t*2.,-6.-t*3.4),yvig=(2.2+t*2.6,-5.9-t*1.5),vaxad=(2.4+t*3.2,-5.5+t*.9))[sort]
                    h.tofs([(q*x0*.8,-3.8-t*.3+lag*.1,.55,ut),(q*(x0+.9+t*.5),-4.35-t*.25-lag*.15,.8,ut+.35),(q*(x0*.5+nr[0]*.6),-4.9*.5+nr[1]*.5-.15,.66,ut+.3),(q*(nr[0]+j),nr[1],.1,ut+.1)],w*(1.25 if sort=='yvig' else 1.),a,s)
    def hakskagg(h,a0='g0',a1='g1',spets=-13.4,sidor=1):
        r=h.rng
        for q in(-1,1):
            for i in range(4*sidor): t=i/3; x=3.3+t*1.3; h.tofs([(q*(x+.1),-5.2-t*.25,.5,.25),(q*(x+.2),-7.1,.72,.45),(q*(x-.1),-9.1,.66,.5),(q*(x-.8),-11.2,.1,.35)],.85,a0,r.uniform(.5,.75) if i%2 else r.uniform(.8,1.1))
        for lag,(n,y0,y1,ut,b) in enumerate(((8,-8.3,spets,.4,3.7),(7,-8.5,spets+.8,1.,2.9),(4,-8.1,spets+2,1.45,1.6))):
            for i in range(n):
                t=i/(n-1)*2-1; x=t*b; j=r.uniform(-.2,.2); e=y1+abs(t)**1.6*2.2+r.uniform(-.3,.3); h.tofs([(x*.92,y0-.25*abs(t),.5,ut-.25),(x,(y0*2+e)/3,.9,ut+.1),(x*.85+j*.5,(y0+2*e)/3,.75,ut+.3),(x*.5+j,e,.1,ut+.35)],1.,a1 if abs(t)<.7 else a0,(r.uniform(.5,.7) if i%2 else r.uniform(.8,1.05)),.6)
        h.tofs([(0,-7.6,.35,.1),(0,-8.1,.66,.3),(0,-8.8,.2,.55)],1,a1,.7,.6,5)
    def helskagg(h,langd=5.):
        r=h.rng; P=[]
        for q in(-1,1):                                                                      # kinderna och käken, lager nerifrån och upp
            for lag in range(4):
                for i in range(7):
                    az=q*math.radians(28+i*9.5+lag*4); y=-9.8+lag*2.1+abs(i-2)*.25; e=h.el(az,y); P.append((az,e))
        h.flode(P,lambda p:A([-p[0]*.05,-1,.12]),langd*.8,1.15,ut=.15,lyft=.75,a='g0',ljus=.35,yta=h.Y,steg=5)
        for lag,(n,y0,y1,ut,b) in enumerate(((10,-8.2,-15.8,.5,5.2),(9,-8.6,-17.2,1.3,4.4),(7,-8.3,-15.6,2.0,3.2))):
            for i in range(n):
                t=i/(n-1)*2-1; x=t*b; j=r.uniform(-.5,.5); e=y1+abs(t)**1.5*3+r.uniform(-.8,.8); z0=h.front(x*.9,y0,ut-.2); zz=h.front(0,-9.6,ut); h.lock([(x*.9,y0,z0,.6),(x,(y0*2+e)/3,min(zz,z0+1.2),1.25),(x*.9+j*.5,(y0+2*e)/3,zz-.5-abs(t)*1.5,1.05),(x*.65+j,e,zz-1.2-abs(t)*1.5,.12)],'g1' if r.random()<.55 else 'g0',r.uniform(.5,.7) if i%2 else r.uniform(.8,1.08),.62,upp=(0,0,1))
# ---------- frisyrer ----------
KORT=[(0,8.5),(24,8.5),(42,7.9),(56,5.2),(66,2.),(73,-2.2),(80,-1.8),(87,3.1),(100,3.5),(113,.4),(127,-4.4),(150,-6.6),(180,-7.)]
VIK=[(0,8.9),(16,9.5),(32,10.2),(46,8.6),(58,5.2),(66,2.2),(73,-2.),(80,-1.6),(87,3.1),(100,3.5),(113,.4),(127,-4.4),(150,-6.8),(180,-7.4)]   # höga vikar
TANT=[(0,8.3),(25,8.),(45,6.4),(60,3.6),(72,.8),(82,2.4),(90,3.5),(102,3.2),(115,0),(130,-3.6),(155,-5.4),(180,-5.8)]
ut_=lambda *v:lambda p:A(v,float)
def fro(h,az0,az1,n,t,br=.0):
    """startpunkter längs en linje: t 0 vid hjässan, 1 vid hårlinjen"""
    L=[]
    for i in range(n):
        az=math.radians(az0+(az1-az0)*(i+.5)/n)+h.rng.uniform(-.05,.05); j=int(round((az+pi)/(2*pi)*len(h.L)))%len(h.L); e=h.L[j][1]; L.append((az,pi/2-(pi/2-e)*min(.99,t+h.rng.uniform(-br,br))))
    return L
def snagg(h,nyckel=KORT,tj=.45,s=.5):
    """stubbat: tunt och tätt, med en rad korta strån framåt vid hårlinjen"""
    h.kalott(nyckel,tj,s=s,m=8,n=52,kant=8,rand=.16); h.flode(fro(h,-50,50,15,.93,.02),ut_(0,-.25,1),1.7,.62,.1,.25,ljus=.0,steg=4)
    for t,n in((.3,10),(.62,18)): h.flode(fro(h,-180,180,n,t,.08),lambda p:A([p[0]*.1,-.6,.8 if p[2]>-3 else -.1]),2.6,.5,.02,.12,ljus=.3,steg=4)
def bakat(h,nyckel,lang=0,ljus=.16):
    """bakåtkammat"""
    h.kalott(nyckel,.9,topp=.7,m=9)
    f=lambda p:A([p[0]*.04,.35 if p[2]>3 else -.1 if p[2]>-6 else -1.,-1. if p[2]>-8.5 else -.25])
    h.flode(fro(h,-46,46,13,.97,.01),f,9.5,1.15,.25,1.1,ljus=ljus,steg=7,platt=.55); h.flode(fro(h,-60,60,11,.62,.05),f,9.5,1.15,.35,.5,ljus=ljus,steg=7)
    for q in(-1,1): h.flode(fro(h,q*58,q*84,4,.9,.04),lambda p:A([0,-.15,-1.]),7.5,.95,.15,.4,ljus=ljus); h.flode(fro(h,q*70,q*120,4,.66,.05),lambda p:A([0,-.45,-1.]),8,1.05,.25,.4,ljus=ljus); h.flode(fro(h,q*64,q*74,2,.985),ut_(0,-1,.1),3.2,.6,.05,.1,ljus=0,steg=4)
    h.flode(fro(h,95,265,13,.3,.06),lambda p:A([p[0]*.05,-1.,-.9]),9,1.25,.2,.55,ljus=ljus,steg=7); h.flode(fro(h,125,235,11,.72,.06),ut_(0,-1,-.1),7.5+lang,1.1,.3,.5,ljus=ljus)
def sida(h,q=1,nyckel=KORT,volym=1.,ljus=.2,lugg=0):
    """benan på sidan -q, håret kammat över mot q"""
    h.kalott(nyckel,.9,topp=.8*volym,form=lambda az,t:.5*volym*math.exp(-((az-q*.5)/.9)**2)*math.sin(pi*min(t,1))**.5,m=9)
    bx=-q*4.3
    f=lambda p:A([q*1.,-.12-.9*sm(6,9,p[0]*q),(.35-.5*sm(-2,6,p[0]*q)) if p[2]>0 else -.5]) if (p[0]-bx)*q>-.4 else A([-q*.5,-1.,-.35])
    for z,el in((8.,0),(5.4,0),(2.6,0),(-.4,0),(-3.4,0),(-6.4,0)):                         # rader från benan
        for dx in(0,4.6):
            d=A([bx+q*(.3+dx),14-.2*dx,z])-MITT; az=math.atan2(d[0],d[2]); e=math.atan2(d[1],math.hypot(d[0],d[2])); h.flode([(az,e)],f,10.5-dx*.55,1.35,.3,1.2*volym-.06*dx,ljus=ljus,steg=7,platt=.55)
    h.flode(fro(h,-q*10,q*50,8,.95,.01),lambda p:A([q*1.,.5,-.25]),7.5,1.1,.3,1.3*volym,ljus=ljus,steg=6,platt=.6)   # luggen upp och över
    for s in(-1,1): h.flode(fro(h,s*58,s*80,4,.84,.05),lambda p:A([0,-1,-.45]),5,.95,.15,.35,ljus=ljus,steg=5); h.flode(fro(h,s*88,s*125,4,.72,.05),lambda p:A([0,-1,-.55]),5,1.,.2,.35,ljus=ljus,steg=5); h.flode(fro(h,s*64,s*74,2,.985),ut_(0,-1,.1),3.4,.62,.05,.1,ljus=0,steg=4)
    h.flode(fro(h,95,265,13,.34,.07),lambda p:A([p[0]*.06+q*.12,-1.,-.8]),8.5,1.25,.2,.55,ljus=ljus,steg=7); h.flode(fro(h,125,235,10,.66,.06),ut_(0,-1,-.1),6.5,1.1,.25,.45,ljus=ljus)
def knut(h,c=(0,11.2,-9.6),r=4.,nyckel=TANT,ljus=.2,los=1):
    """uppsatt: håret stramt mot knuten, som är snodd"""
    h.kalott(nyckel,.75,topp=.5,m=9); C=A(c,float); f=lambda p:(C-p)/np.linalg.norm(C-p)
    for t,n,l in((.975,22,10.5),(.66,16,8)): h.flode(fro(h,-118,118,n,t,.015),f,l,1.1,.2,.55,ljus=ljus,steg=7)
    h.flode(fro(h,122,238,11,.97,.015),f,11.5,1.2,.2,.6,ljus=ljus,steg=7)
    p,f2=ell(C,(r*.86,r*.84,r*.86),12,8); stycke(h.d,p,f2,'hair',2.4,s=.42); ax=(C-MITT)/np.linalg.norm(C-MITT); a=np.cross(ax,[1,0,0]); a/=np.linalg.norm(a); b=np.cross(ax,a)
    for i in range(9):
        v=i/9*2*pi; Q=[]
        for u in np.linspace(0,1,5): w=v+u*2.1; g=.25+u*1.15; Q.append((*(C+(a*math.cos(w)+b*math.sin(w))*r*.98*math.sin(g)+ax*r*.98*math.cos(g)),r*.3*(1-.45*abs(u*2-1))))
        C_=kurva(Q,6); s=h.ton(ljus); q,g=ror(C_,0,5,.7,C_[:,:3]-C,runda=(0,0)); stycke(h.d,q,g,'hair',2.4,s=s)
    if los:                                                                               # lösa slingor vid öronen
        for q in(-1,1): x=h.Y.ra((20*q,2,3.4),(-q,0,0))[0]; h.lock([(x-q*.3,4.4,3.6,.3),(x+q*.7,1.4,4,.5),(x+q*.5,-2.2,4.4,.42),(x+q*1.1,-5.6,4,.08)],'hair',.75,.5)
# ---------- huvudbonader ----------
def ring_h(h,y,ut,n=40,lut=0):
    """en rad punkter runt huvudet på höjden y, ut från skallen"""
    R=[]
    for j in range(n):
        az=-pi+2*pi*j/n; yy=y+lut*math.cos(az); d=A([math.sin(az),0,math.cos(az)]); p=h.Y.ra(A([0,min(yy,8.5),-1.5])+d*40,-d,40); p=p if p is not None else d*9; q=p+d*ut; q[1]=yy; R.append(q)
    return R
def skarm(h,y,a,mt,bred,fram,ned,tj=.35,s=1.,vin=1.05,d0=.2,bak=0,boj=.9):
    """en mösskärm: välvd, sitter fram"""
    R=[]; n=17
    for u,t_ in((0,1),(.5,1),(.92,1),(1,0),(.92,-1),(.5,-1),(0,-1)):
        rad=[]
        for az in np.linspace(-vin,vin,n):
            d=A([math.sin(az),0,math.cos(az)*(-1 if bak else 1)]); p=h.Y.ra(A([0,y,-1.5])+d*40,-d,40)+d*d0; k=math.cos(az/vin*pi/2)**.6; rad.append(p+A([d[0]*bred*u*k,-ned*u*u-boj*(az/vin)**2*u+tj*t_*.5,fram*u*k*(-1 if bak else 1)]))
        R.append(rad)
    p,f=vand(*varv(R,False)); stycke(h.d,p,f,a,mt,s=[s if i//n<3 else s*.55 for i in range(len(p))])
def luva(h,y=4.2):
    """stickad mössa med uppvikt kant"""
    K=[(0,y+1),(180,y+.4)]; h.kalott(K,1.1,'hc',s=1.,mt=0,topp=1.1,n=48,m=9,kant=12,form=lambda az,t:.35*math.sin(3*az+1)*t*(1-t)*2+.5*(1-t)*(math.cos(az)<0))
    n=34; RR=[ring_h(h,yy,ut,n*3,.3) for yy,ut in((y-.6,.3),(y-.9,1.2),(y-.2,1.85),(y+1.6,2.),(y+3.2,1.9),(y+4.,1.3),(y+3.6,.5))]; R=[];S=[]
    for i,r in enumerate(RR):
        rad=[]
        for j,p in enumerate(r): v=p-A([0,p[1],-1.5]); v/=np.linalg.norm(v); am=.28 if 0<i<6 else 0; rad.append(p+v*am*(1,1,-1)[j%3]); S.append(.6 if j%3==2 and 0<i<6 else 1.05)
        R.append(rad)
    p,f=vand(*varv(R)); stycke(h.d,p,f,'hc',0,s=S)
def keps_platt(h,y=5.8):
    """platt keps (sixpence): kullen hänger fram över skärmen, sömmar och en knapp"""
    w=h.w; p,f=voxel([ell((0,8.7,-1.5),(10.5*w,4.1,11.3),24,14),ell((0,7.9,4.6),(9.6*w,2.7,7.6),24,12),ell((0,6.6,-1.5),(10.1*w,2.2,10.9),24,12)],.6,6); e=veck(p,[(-9,9,2),(-4,11,6.5),(1,10.6,9.5)],.9,.45)+veck(p,[(9,8.6,-3),(6,11.5,-5),(0,12.6,-8)],.9,.45)
    p,f=snitt(p+normaler(p,f)*e[:,None],f,(0,y,0),(0,1,0)); p,f=glesa(p,f,620); Y=Yta(p,f); tw=np.sin(p[:,0]*2.1)*np.sin(p[:,2]*2.1); stycke(h.d,p,f,'hc',0,s=1+.1*np.sign(tw)*(np.abs(tw)>.4))
    for az in np.arange(0,8)/8*2*pi+.39:
        K=[]
        for u in np.linspace(.04,.97,7):
            q=Y.ra((math.sin(az)*10.3*w*u,30,-1.2+math.cos(az)*11*u),(0,-1,0)); 
            if q is not None: K.append((*(q+A([0,.03,0])),.17))
        if len(K)>3: stycke(h.d,*ror(K,0,4,runda=(0,0)),'hc*.5',0)
    q=Y.ra((0,30,-1.2),(0,-1,0)); stycke(h.d,*ell(q+A([0,.15,0]),(.95,.5,.95),10,6),'hc*.8',0); skarm(h,y+.3,'hc*.8',0,1.6,5.4,1.1,.7)
    R=[ring_h(h,yy,ut,36) for yy,ut in((y+.5,.2),(y-.4,.35),(y-.3,1.),(y+.5,1.1))]; p,f=vand(*varv(R)); stycke(h.d,p,f,'hc*.7',0)
def polismossa(h,y=5.):
    """skärmmössa: band, utsvängd kulle som är högst fram, blank skärm och märke"""
    n=44; az=-pi+2*pi*np.arange(n)/n; c=np.cos(az)
    def rad(yy,ut,fr=0): return [p+A([0,fr*max(0,k)**1.5,0]) for p,k in zip(ring_h(h,yy,ut,n),c)]
    stycke(h.d,*vand(*varv([rad(y+.3,.1),rad(y-.3,.55),rad(y,.95),rad(y+2.5,1.),rad(y+2.9,.7)])),'#0e1118',0)
    R=[rad(y+2.5,.7),rad(y+2.9,1.1,.3),rad(y+4.3,2.3,1.2),rad(y+5.5,3.,2.2),rad(y+6.1,2.9,2.6),rad(y+6.5,2.1,2.7)]; top=A(R[-1]); m=top.mean(0)
    for k,dy in((.72,.35),(.38,.5),(.05,.45)): R.append([m*(1-k)+p*k+A([0,dy,0]) for p in top])
    stycke(h.d,*vand(*varv(R)),'hc*1.25',0); q=[(*(p+A([0,0,0])),.24) for p in R[3]]; stycke(h.d,*ror(q+[q[0]],0,5,runda=(0,0)),'hc*.6',0)
    skarm(h,y+.1,'#15171b',3,1.,4.9,2.6,.35,1.,1.,.7)
    z=h.Y.fram(0,y+1.2,30)+1.; stycke(h.d,*ror([(x,y+.55-.05*x*x*.3,h.Y.fram(x,y+1.2,30)+1.15,.3) for x in np.linspace(-6,6,9)],0,5),'#c9a14a',3)          # snodden
    z=float(np.interp(y+6.2,[p[1] for p in(r_[n//2] for r_ in R[:6])],[p[2] for p in(r_[n//2] for r_ in R[:6])]))-1.75; y+=1.2     # märket sitter mot kullen
    stycke(h.d,*ell((0,y+4.6,z+1.9),(1.5,1.7,.5),12,8),'#c9a14a',3); stycke(h.d,*ell((0,y+4.7,z+2.3),(.8,1.,.4),10,6),'#2f5a9a',3)
    for i in range(5): v=(i-2)*.5; stycke(h.d,*ror([(math.sin(v)*1.4,y+4.6+math.cos(v)*1.5,z+1.9,.3),(math.sin(v)*2.1,y+4.6+math.cos(v)*2.5,z+2.,.12)],3,4),'#c9a14a',3)
SIDH=[(0,5.6),(60,5.4),(68,2.),(73,-2.4),(80,-2.),(87,3.1),(100,3.4),(113,.4),(127,-4.4),(150,-6.6),(180,-7.)]   # det som syns under mössan
# ---------- kundernas frisyrer ----------
def kort(h,nyckel=KORT,lugg=(0,-.45,1.),lyft=.7,ljus=.18,spret=0.,topp=.9,l=5.6):
    """kort: från virveln bak på hjässan, framåt uppe och neråt runt om. lugg: åt vilket håll luggen går"""
    h.kalott(nyckel,.75,topp=topp,m=9); V=A([1.2,11.5,-5.5]); r=h.rng; br=lambda p,v:v+r.normal(0,spret,3) if spret else v
    f=lambda p:br(p,(lambda d:d*A([.8,.9,1.])+A([0,-.25,.25]))((p-V)/(np.linalg.norm(p-V)+.5)))
    for t,n in((.18,7),(.42,14),(.68,20)): h.flode(fro(h,-180,180,n,t,.07),f,l,1.15,.2,lyft*.8,ljus=ljus,steg=5)
    h.flode(fro(h,-52,52,12,.86,.03),lambda p:br(p,A(lugg,float)),4.6,1.05,.3,lyft*1.2,ljus=ljus,steg=5,platt=.6)
    for q in(-1,1): h.flode(fro(h,q*58,q*125,7,.86,.05),lambda p:A([0,-1,-.3]),3.6,.9,.1,.3,ljus=ljus,steg=4); h.flode(fro(h,q*64,q*74,2,.985),ut_(0,-1,.1),3.,.6,.05,.1,ljus=0,steg=4)
    h.flode(fro(h,128,232,11,.84,.05),ut_(0,-1,-.1),4.2,1.,.15,.35,ljus=ljus,steg=4)
def rufs(h,nyckel=KORT,ljus=.22):
    """rufsigt: tofsar åt alla håll, som om han sovit på det"""
    h.kalott(nyckel,1.1,topp=1.1,m=9,rand=.1); r=h.rng
    for t,n,l in((.12,6,6.),(.36,13,6.),(.62,18,6.),(.86,22,5.)):
        for az,e in fro(h,-180,180,n,t,.09):
            v=A([r.normal(0,1),r.normal(-.1 if t<.5 else -.7,.5),r.normal(.35 if abs(az)<1 else -.2,.7)]); h.flode([(az,e)],lambda p,v=v:v,l,1.25,.25,r.uniform(.8,2.3),ljus=ljus,steg=5,platt=.6,slut=.1)
    for q in(-1,1): h.flode(fro(h,q*62,q*76,3,.97),ut_(q*.2,-1,.2),4.4,.8,.1,.5,ljus=ljus,steg=4)
def lockigt(h,nyckel=KORT,ljus=.2,n=62,r0=1.9,tj=2.3,topp=1.,ring=8,sid=5):
    """lockar: små spiraler tätt över hela huvudet"""
    h.kalott(nyckel,tj,topp=topp,m=9,kant=3,s=.38,form=lambda az,t:.35*math.sin(az*9+t*11)*(1-t)); r=h.rng; g=pi*(3-5**.5)
    for i in range(n):
        az=(i*g)%(2*pi)-pi; t=.06+.9*((i+.5)/n)**.62; j=int(round((az+pi)/(2*pi)*len(h.L)))%len(h.L); e=pi/2-(pi/2-h.L[j][1])*t; d=h.rikt(az,e); p=h.K.ra(MITT+d*40,-d,40)
        if p is None: continue
        a=np.cross(d,[0,1,.1]); a/=np.linalg.norm(a); b=np.cross(d,a); v0=r.uniform(0,2*pi); R_=r0*r.uniform(.75,1.15); dr=r.choice([-1,1]); Q=[]
        for u in np.linspace(0,1,6): w=v0+dr*u*5.2; k=R_*(1-.45*u); Q.append((*(p+(a*math.cos(w)+b*math.sin(w))*k+d*(.1+1.3*u)),.82*(1-.35*u)))
        C=kurva(Q,ring); q,f=ror(C,0,sid,.85,runda=(0,0)); s=h.ton(ljus); stycke(h.d,q,f,'hair',2.4,s=s)
def hangande(h,langd,bena=1.5,ljus=.22,vag=.0,in_=.0,lugg=0,tat=11):
    """långt eller page: från benan, ut över huvudet och rakt ner. langd: hur långt ner (y)"""
    h.kalott(TANT if langd>-14 else [(0,8.6),(25,8.2),(45,6.),(60,2.),(75,-2.),(95,-4.),(130,-6.),(180,-7.)],1.,topp=.6,m=9); r=h.rng
    for q in(-1,1):
        for lag in(0,1):
            for i in range(tat):
                u=i/(tat-1); az=q*math.radians(38+u*136+lag*5); z0=6.-u*13.; e0=h.el(az,3.5); d=h.rikt(az,e0); k=h.yta(az,e0)+d*(1.5+.5*lag); t0=A([bena,0,z0*.8]); dd=t0+A([0,20,0])-MITT; dd/=np.linalg.norm(dd); T=h.Y.ra(MITT+dd*40,-dd,40); T=(T if T is not None else MITT+dd*9)+dd*(1.15+.35*lag)
                m=(T+k)/2; m=MITT+(m-MITT)/np.linalg.norm(m-MITT)*(np.linalg.norm(m-MITT)+2.); ut=A([math.sin(az),0,math.cos(az)]); en=langd+r.uniform(-1.4,1.4)+(3.5 if u<.12 else 0)+(1.2*lag); R=np.linalg.norm((k-MITT)[[0,2]]); Q=[(*T,.7),(*m,1.25),(*k,1.45)]
                for v in(.35,.7,1.):
                    y=k[1]+(en-k[1])*v; w=math.sin(v*6+i*1.7)*vag; rr=R*(1.02+(.10*v if langd<-14 else .03*v)-in_*v*v*.25)+w; Q.append((MITT[0]+ut[0]*rr,y,MITT[2]+ut[2]*rr+(.3 if u>.6 else 0),(1.5,1.25,.14)[(v>.5)+(v>.9)]))
                C=kurva(Q,9); up=np.array([c[:3]-A([0,min(c[1],2.5),-1.5]) for c in C]); p,f=ror(C,0,5,.55,up,runda=(0,0)); ii=np.minimum(np.arange(len(p))//5,8); s=h.ton(ljus); stycke(h.d,p,f,'hair',2.4,s=s*(.8+.3*ii/8))
    if langd<-14:                                                                         # bakstycket håller ihop
        pass
    if lugg: h.flode(fro(h,-44,44,11,.7,.03),lambda p:A([p[0]*.02,-1.,.6]),6.6,1.15,.35,.8,ljus=ljus,steg=6)
def keps(h,y=5.2,bak=0):
    """keps: mjuk kulle i sex paneler, hög framtill, lång böjd skärm. bak: bak och fram, med håret i gluggen"""
    f=-1 if bak else 1; K=[(0,y),(180,y-.9)]
    h.kalott(K,.95,'hc',s=1.,mt=0,topp=-.25,n=44,m=9,kant=10,form=lambda az,t:(1.25 if f*math.cos(az)>0 else .35)*math.exp(-((az if f>0 else abs(az)-pi)/.8)**2)*math.sin(pi*min(1,t*1.05))**.6+.12*math.cos(az*6)*t); Y=h.K
    for az in(0,pi/3,2*pi/3,pi,-pi/3,-2*pi/3):
        e=h.L[int(round((az+pi)/(2*pi)*44))%44][1]; Q=[]
        for t in np.linspace(.05,.97,7): d=h.rikt(az+.001,pi/2-(pi/2-e)*t); q=Y.ra(MITT+d*40,-d,40); Q.append((*(q-d*.02),.1))
        stycke(h.d,*ror(Q,0,4,runda=(0,0)),'hc*.72',0)
    d=h.rikt(0,pi/2-.02); q=Y.ra(MITT+d*40,-d,40); stycke(h.d,*ell(q+A([0,.05,0]),(.7,.35,.7),10,6),'hc*.7',0)
    skarm(h,y+.15,'hc*.8',0,.5,8.6,1.2,.4,1.,.82,.75,bak,2.)
    yb=y-.9 if not bak else y; zs=-f                                                       # remmen och gluggen på andra sidan skärmen
    Q=[]; 
    for az in np.linspace(-.5,.5,7): d=A([math.sin(az),0,zs*math.cos(az)]); q=h.Y.ra(A([0,yb+.5,-1.5])+d*40,-d,40); Q.append((*(q+d*1.15),.42))
    stycke(h.d,*ror(Q,0,6,.5,[(0,0,zs)]*7),'hc*.6',0)
    if bak: Q=[(x,y+.9+2.1*math.sqrt(max(0,1-(x/2.9)**2)),h.K.ra((x,y+1.2,40),(0,0,-1))[2]+.02,.2) for x in np.linspace(-2.9,2.9,9)]; stycke(h.d,*vand(*platta([(q[0],q[1]) for q in Q]+[(2.9,y+.5),(-2.9,y+.5)],lambda x,y_:(h.K.fram(x,min(y_,y+2.8)) or 9)-.1,.15,.05,1.3),c=(0,y,0)),'hair*.5',2.4); stycke(h.d,*ror(Q,0,5),'hc*.6',0)
def under_mossa(h,ljus=.25,l=3.6,s=.5):
    """håret som syns nedanför en mössa"""
    h.kalott(SIDH,.65,m=6,s=s,rand=.12)
    for q in(-1,1): h.flode(fro(h,q*60,q*125,8,.86,.06),ut_(0,-1,-.3),l,.85,.08,.4,ljus=ljus,steg=4)
    h.flode(fro(h,128,232,11,.84,.06),ut_(0,-1,-.1),l+.3,.9,.08,.4,ljus=ljus,steg=4)
# ---------- kunderna ----------
def meny(h): kort(h,KORT,(.5,.25,1.),.9,.2)
def simon(h): under_mossa(h,.15,3.4); keps(h,5.4,1)
def bengt(h): under_mossa(h,.4,4.6,.55); keps_platt(h); h.mustasch('yvig')
def sture(h): bakat(h,VIK,3.2,.34)
def viktor(h): kort(h,[(0,7.6),(30,7.4),(48,6.2),(60,3.6),(68,1.),(73,-2.6),(80,-2.),(87,3.1),(100,3.5),(113,.4),(127,-4.6),(150,-7.),(180,-7.4)],(-.3,-.9,.55),.22,.3,0.,.3,8.5)
def isab(h): hangande(h,-23,1.8,.3,1.15)
def trev(h): lockigt(h)
def radd(h): hangande(h,-9.5,0,.24,0,1.,1)
def goran(h): under_mossa(h,.3,3.6,.5); luva(h,4.6); h.mustasch('yvig')
def jurist(h): sida(h,-1,VIK,.55,.14)
def fred(h): rufs(h)
def turist(h): under_mossa(h,.35,4.); keps(h,5.9)
# ---------- det som bara folket har ----------
def spets(h,bas,ut,l,b,ljus=.18,s=None,bojd=(0,0,0)):
    """en spets rakt ut från huvudet"""
    d=A(ut,float); d/=np.linalg.norm(d); p=A(bas,float); e=p+d*l+A(bojd,float); m=p+d*l*.5+A(bojd,float)*.2; C=kurva([(*(p-d*.5),b),(*m,b*.8),(*e,.05)],5); q,f=ror(C,0,5,.7,np.tile(np.cross(d,[1,.01,.02]),(5,1)),runda=(0,0)); t=s or h.ton(ljus); stycke(h.d,q,f,'hair',2.4,s=t*(.75+.35*np.minimum(np.arange(len(q))//5,4)/4))
def taggigt(h,nyckel=KORT,l=4.2,ljus=.12,n=34):
    """taggar åt alla håll uppåt, med vax"""
    sida_kort(h,nyckel,ljus); r=h.rng; g=pi*(3-5**.5)
    for i in range(n):
        az=(i*g)%(2*pi)-pi; e=pi/2-1.05*((i+.5)/n)**.6*(1. if abs(az)<1.1 else .82); d=h.rikt(az,e); p=h.K.ra(MITT+d*40,-d,40)
        if p is not None: spets(h,p,d*A([1,1.15,.8])+A([0,.25,.3])+r.normal(0,.13,3),l*r.uniform(.75,1.15),1.35,ljus)
def sida_kort(h,nyckel=KORT,ljus=.15,l=3.2,tj=.7,bak=1):
    """bottnen till flera frisyrer: kalott och korta strån på sidorna och i nacken"""
    h.kalott(nyckel,tj,topp=.4,m=8)
    for q in(-1,1): h.flode(fro(h,q*58,q*125,7,.86,.06),ut_(0,-1,-.3),l,.85,.08,.3,ljus=ljus,steg=4); h.flode(fro(h,q*64,q*74,2,.985),ut_(0,-1,.1),2.8,.55,.05,.1,ljus=0,steg=4)
    if bak: h.flode(fro(h,128,232,10,.84,.06),ut_(0,-1,-.1),l+.4,.95,.08,.35,ljus=ljus,steg=4)
def tuppkam(h):
    """rakade sidor och en kam av höga spetsar från pannan till nacken"""
    h.K=h.Y; r=h.rng
    for i in range(15):
        v=-.72+i*.235; d=A([0,math.cos(v),-math.sin(v)]); p=h.Y.ra(MITT+d*40,-d,40)
        if p is None: continue
        for x in(-.75,0,.75) if i%2 else (-.4,.4): spets(h,p+A([x,0,0]),d+A([x*.07,.0,-.12+r.normal(0,.05)]),(6.6-abs(i-5)*.33)*r.uniform(.85,1.08),1.05,.2)
def krans(h,ljus=.35,l=3.4,topp=0):
    """kal hjässa: håret sitter bara runt om"""
    h.L=h.linje(SIDH,44); h.K=h.Y
    for t,n in((.76,9),(.86,11),(.94,9)):
        for q in(-1,1): h.flode(fro(h,q*60,q*128,n,t,.03),ut_(0,-.9,-.5),l,1.,.05,.45,ljus=ljus,steg=4)
        h.flode(fro(h,128,232,n+1,t-.05,.04),ut_(0,-1,-.1),l+.8,1.05,.08,.45,ljus=ljus,steg=4)
def hastsvans(h,c=(1.2,12.2,-8.4),bana=((7.2,13.2,-13.6),(11.,4,-13.6),(10.2,-9.5,-11.)),n=13,ljus=.22,lugg=0,band='#7a2f3a'):
    """håret stramt bakåt i en tofs, och en svans som svänger ut"""
    h.kalott(TANT,.75,topp=.5,m=9); C=A(c,float); f=lambda p:(C-p)/np.linalg.norm(C-p); r=h.rng
    for t,k,l in((.975,18,10.5),(.68,13,8)): h.flode(fro(h,-118,118,k,t,.015),f,l,1.15,.2,.5,ljus=ljus,steg=6)
    h.flode(fro(h,122,238,10,.97,.015),f,11.5,1.2,.2,.6,ljus=ljus,steg=6)
    B=[A(b,float) for b in bana]; d=B[0]-C; d/=np.linalg.norm(d); a=np.cross(d,[0,0,1.]); a/=np.linalg.norm(a); b=np.cross(d,a)
    for i in range(n):
        v=i*2.4; u=(i/n)**.5*1.9; o=a*math.cos(v)*u+b*math.sin(v)*u; l=r.uniform(.82,1.1); Q=[(*(C+o*.35),.8),(*(B[0]+o*.8),1.35),(*(B[1]+o*1.15),1.4),(*(B[1]+(B[2]-B[1])*l+o*.7),.12)]; C_=kurva(Q,7); q,g=ror(C_,0,5,.65,np.tile(o+A([.01,.02,.9]),(7,1)),runda=(0,0)); stycke(h.d,q,g,'hair',2.4,s=h.ton(ljus)*(.8+.3*np.minimum(np.arange(len(q))//5,6)/6))
    K=[(*(C+d*1.1+(a*math.cos(v)+b*math.sin(v))*1.5),.55) for v in np.linspace(0,2*pi,11)]; stycke(h.d,*ror(K,0,5,runda=(0,0)),band,0)
    if lugg: h.flode(fro(h,-40,40,11,.74,.03),lambda p:A([p[0]*.02+.25,-1.,.6]),6.2,1.1,.3,.8,ljus=ljus,steg=5)
    for q in(-1,1): x=h.Y.ra((20*q,2,3.4),(-q,0,0))[0]; h.lock([(x-q*.3,4.6,3.8,.35),(x+q*.7,1.4,4.2,.55),(x+q*.6,-2.6,4.5,.45),(x+q*.9,-6,4.2,.08)],'hair',.8,.5)
def flator(h):
    """mittbena och två flätor ner framför axlarna"""
    h.kalott(TANT,.8,topp=.4,m=9)
    for q in(-1,1):
        m=A([q*9.6*h.w,-.5,-1.5]); f=lambda p:(m-p)/(np.linalg.norm(m-p)+.1)
        for z in(7.4,4.6,1.8,-1.,-3.8,-6.4): d=A([q*.9,13.5,z])-MITT; h.flode([(math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2])))],f,13,1.25,.25,.5,ljus=.14,steg=7)
        h.flode(fro(h,q*120,q*176,6,.9,.05),f,9,1.15,.2,.4,ljus=.14,steg=5)
        for i in range(11):                                                               # flätan: tre parter som går om varandra
            y=-1.5-i*2.25; x=q*(9.9*h.w+min(i,3)*.25); z=-.6+min(i,4)*.9; b=1.5-.055*i; s=1 if i%2 else -1
            h.lock([(x-s*1.15*b,y+1.5,z-.2,.5*b),(x-s*.2*b,y+.5,z+.75,.95*b),(x+s*.85*b,y-1.3,z+.1,.5*b)],'hair',h.ton(.2),.75,n=5,upp=(0,0,1))
        y=-1.5-11*2.25+1; x=q*(9.9*h.w+.75); stycke(h.d,*ell((x,y,3.),(1.15,.75,1.15),10,6),'#b98a3a',0)
        for i in range(4): h.lock([(x+(i-1.5)*.35,y-.4,3.,.5),(x+(i-1.5)*.6,y-1.8,3.1,.5),(x+(i-1.5)*.8,y-3.4,3.,.06)],'hair',h.ton(.2),.7,n=4,upp=(0,0,1))
def tyg_runt(h,ut,a,oppning,mitt,ned=-13.5,n=44,m=15,veck_=.25,topp=0,rand=.9,bak=0):
    """tyg runt hela huvudet med en oval öppning för ansiktet. ut: avstånd från skallen, oppning: halva bredden och höjden, mitt: höjden för ovalens mitt"""
    R=[]
    for i in range(m+1):
        rad=[]
        for j in range(n):
            az=-pi+2*pi*j/n; e=pi/2-.03-(pi/2+.82)*i/m; d=h.rikt(az,e); p=h.yta(az,e); bq=max(0,-math.cos(az)); rad.append(p+d*(ut+topp*max(0,math.sin(e))**3+bak*bq*max(0,math.sin(e+.5))+veck_*math.sin(az*5+e*6)))
        R.append(rad)
    R=R[:-3]                                                                              # ner över nacken och halsen, så att ingen hud syns bakifrån
    for y,rr in((-8.6,7.6+ut*.5),(-11.6,8.2+ut*.4),(-15.5,9.4)): R.append([A([math.sin(-pi+2*pi*j/n)*rr,y,-.9+math.cos(-pi+2*pi*j/n)*rr]) for j in range(n)])
    p,f=varv(R); p=np.vstack([p,[np.mean(R[0],axis=0)]]); e=len(p)-1; f=np.vstack([f,[[e,(j+1)%n,j] for j in range(n)]]); p,f=vand(p,f,MITT); c=p[f].mean(1); bx,by=oppning
    u=np.hypot(c[:,0]/bx,(c[:,1]-mitt)/by); f=f[~((u<1.02)&(c[:,2]>0))]; Yt=Yta(p,f)
    stycke(h.d,p,f,a,0); h.T=Yt; K=[]
    for v in np.linspace(0,2*pi,35):                                                       # kanten runt ansiktet
        x,y=math.cos(v)*bx,mitt+math.sin(v)*by; z=h.Y.fram(x*.93,y*.97,30); z2=Yt.nara((x*1.04,y*1.02,(z if z is not None else 3)+1))[0]; K.append((x,y,max((z if z is not None else -9)+rand*.55,z2[2]-.2),rand))
    K[-1]=K[0]; K=A(K); K[:,2]=(np.roll(K[:,2],1)+K[:,2]*2+np.roll(K[:,2],-1))/4; K[-1]=K[0]; stycke(h.d,*ror(K,0,7,1.,runda=(0,0)),a+'*.9',0)
def sjal(h):
    """sjal: ansiktet fritt, tyget svept runt halsen i mjuka veck"""
    tyg_runt(h,.95,'hc',(7.3*h.w,9.6),-.6,topp=.5,rand=.8)
    for y,r0,rr,f0,lut in((-12.,8.8,2.2,0.,.4),(-14.8,10.4,2.6,1.3,-.5),(-17.4,11.4,2.5,2.7,.3)):
        K=[(math.sin(v)*(r0+.35*math.sin(3*v+f0)),y+lut*math.cos(v+f0)-.9*max(0,math.cos(v)),-.6+math.cos(v)*(r0+.5)*.92,rr*(1+.12*math.sin(2*v+f0))) for v in np.linspace(0,2*pi,25)]; K[-1]=K[0]; stycke(h.d,*ror(K,0,8,1.,runda=(0,0)),'hc',0,s=.95)
    K=[(-6.5,-12.4,8.,1.6),(-1,-14.8,11.4,2.1),(5.4,-16.2,10.4,2.),(9.8,-15.2,5.,1.3)]; stycke(h.d,*ror(K,10,7,.7),'hc*1.06',0)
def huva(h):
    """huvan uppfälld: djup öppning med skugga, lite toppig bak, luggen syns under"""
    h.flodeK=0; h.kalott(KORT,.5,m=6,topp=0); h.flode(fro(h,-46,46,11,.84,.03),ut_(.15,-.7,.9),4.4,1.1,.2,.7,ljus=.12,steg=5)
    tyg_runt(h,2.3,'hc',(8.6*h.w,11.2),.6,topp=1.2,rand=1.15,veck_=.3,bak=2.2)
    K=[(math.sin(v)*9.4,-12.8-1.4*max(0,math.cos(v)),-1.2+math.cos(v)*8.6,2.5) for v in np.linspace(0,2*pi,25)]; K[-1]=K[0]; stycke(h.d,*ror(K,0,8,1.,runda=(0,0)),'hc*.92',0)
def hatt(h,y=6.2):
    """filthatt: brett brätte som viker sig, band, kulle med vikning"""
    n=40; az=-pi+2*pi*np.arange(n)/n
    def rad(yy,ut,b=0,v=0): return [p+A([0,v*math.cos(2*a)+b*math.cos(a),0]) for p,a in zip(ring_h(h,yy,ut,n),az)]
    stycke(h.d,*vand(*varv([rad(y+.2,.1),rad(y-.25,.6),rad(y-.3,3.2,-.3,-.35),rad(y-.1,5.8,-.7,-1.),rad(y+.35,6.1,-.7,-1.),rad(y+.4,3.2,-.3,-.35),rad(y+.9,.9)])),'hc',0)
    stycke(h.d,*vand(*varv([rad(y+.6,.4),rad(y+.7,1.25),rad(y+2.5,1.2),rad(y+2.7,.5)])),'hc*.45',0)
    R=[rad(y+2.3,.8),rad(y+4.5,.75),rad(y+7.,.45),rad(y+8.6,-.2),rad(y+9.3,-1.4)]; top=A(R[-1]); m=top.mean(0)
    for k,dy in((.62,-.5),(.3,-1.5),(.04,-1.8)): R.append([m*(1-k)+p*k+A([0,dy*(1-.45*abs(math.cos(a))),0]) for p,a in zip(top,az)])
    p,f=vand(*varv(R)); q=np.exp(-((p[:,1]-(y+8))/2.4)**2)*np.exp(-((np.abs(p[:,0])-5)/3)**2)*sm(1,7,p[:,2]); p[:,2]-=q*1.1; p[:,0]-=np.sign(p[:,0])*q*1.2; stycke(h.d,p,f,'hc',0)
# ---------- de namngivna som var kvar ----------
def stefan(h): kort(h,VIK,(0,.5,.9),.8,.14,.1)
def kalle(h): under_mossa(h,.2,4.2); keps(h,5.9)
def lasse(h): krans(h)
def sista(h): kort(h,[(0,8.1),(26,8.),(44,7.),(57,4.6),(66,1.8),(73,-2.4),(80,-2.),(87,3.1),(100,3.5),(113,.4),(127,-4.4),(150,-6.8),(180,-7.2)],(.45,-.85,.6),.3,.16,0.,.3,7.6)
def uffe(h): under_mossa(h,.4,3.6,.55); keps_platt(h,6.1); h.mustasch('vaxad')
def ronny(h): sida(h,1,VIK,1.3,.2); h.mustasch('hangande')
def lena(h): hangande(h,-13.5,-1.2,.34,1.9,.3,0,11)
def bettan(h): lockigt(h,TANT,.22,58,2.5,3.1,1.4)
def arne(h): under_mossa(h,.45,3.,.55); keps_platt(h,5.5); h.mustasch('yvig')
def kada(h): taggigt(h)
def siv(h): knut(h,(0,3.6,-13.2),3.5,ljus=.4)
def polis2(h): knut(h,(0,-1.6,-11.6),3.1,ljus=.18,los=0); polismossa(h)
def skot(h): kort(h,KORT,(0,.15,1.),1.1,.12,.08,.5,4.4)
# ---------- folket på gatan (folkform.js) ----------
def vDun(h): hastsvans(h)
def vLang(h): under_mossa(h,.2,4.,.5); hatt(h)
def vTupp(h): tuppkam(h)
def vAfro(h): lockigt(h,[(0,8.4),(30,7.9),(50,5.4),(66,1.5),(80,-2.4),(110,-5.4),(180,-7.)],.1,104,2.1,5.2,1.2,6,4)
def vSjal(h): sjal(h)
def vBred(h): snagg(h,KORT,.4,.46); h.mustasch('vanlig')
def vTant(h): lockigt(h,TANT,.4,46,2.7,1.6,.8,7)
def vFar(h): under_mossa(h,.45,3.4,.55); keps(h,5.9); h.mustasch('hangande')
def vHuva(h): huva(h)
def vChef(h): krans(h,.15,2.2); h.mustasch('vaxad')
def vKort(h): lockigt(h,KORT,.14,50,2.1,1.7,.8); h.mustasch('yvig')
def vKappa(h): hangande(h,-21,0,.12,.8,0,1,11)
def vGrad(h): under_mossa(h,.2,5.2); luva(h,5.4)
def vTopp(h): sida_kort(h,KORT,.18); knut_topp(h); h.helskagg(); h.mustasch('vanlig','g0')
def vFlat(h): flator(h)
def vHood(h): hastsvans(h,(-1.6,13.,-7.6),((-5.6,16.,-11.6),(-9.8,8.5,-14.),(-10.6,-3.5,-13.)),12,.34,1,'#4b4470')
def knut_topp(h,c=(0,14.6,-4.2),r=3.3):
    C=A(c,float); f=lambda p:(C-p)/np.linalg.norm(C-p)
    for t,n,l in((.94,20,9.5),(.66,12,6)): h.flode(fro(h,-100,100,n,t,.015),f,l,1.1,.2,.5,ljus=.2,steg=6)
    h.flode(fro(h,105,255,11,.7,.02),f,8,1.15,.2,.5,ljus=.2,steg=6); stycke(h.d,*ell(C,(r*.85,r*.85,r*.85),12,8),'hair',2.4,s=.42)
    for i in range(8):
        v=i/8*2*pi; Q=[(*(C+A([math.cos(v+u*2)*math.sin(.3+u*1.2),math.cos(.3+u*1.2),math.sin(v+u*2)*math.sin(.3+u*1.2)])*r),r*.32*(1-.45*abs(u*2-1))) for u in np.linspace(0,1,5)]; C_=kurva(Q,6); q,g=ror(C_,0,5,.7,C_[:,:3]-C,runda=(0,0)); stycke(h.d,q,g,'hair',2.4,s=h.ton(.25))
    stycke(h.d,*ror([(math.cos(v)*2.1,12.3,-4.2+math.sin(v)*2.1,.5) for v in np.linspace(0,2*pi,13)],0,5,runda=(0,0)),'#2b2420',0)
# ---------- figurerna ----------
def borje(h): snagg(h,KORT)
def kent(h): sida(h,1,VIK,.75,.22)
def satan(h): bakat(h,[(0,7.9),(9,8.9),(24,10.3),(40,9.6),(54,6.),(64,2.6),(72,-3.4),(80,-2.6),(87,3.1),(100,3.5),(113,.4),(127,-4.6),(150,-7.2),(180,-7.8)],1.,.26); h.mustasch('vanlig','g0'); h.hakskagg(spets=-14.6)
def prast(h):
    """kal hjässa med en gles krans, några strån kammade över, och prästens vita rundkrage"""
    h.L=h.linje(SIDH,44); h.K=h.Y
    for t,n,l in((.74,9,3.2),(.84,11,3.4),(.93,9,2.6)):
        for q in(-1,1): h.flode(fro(h,q*62,q*128,n,t,.03),ut_(0,-1,-.35),l,.85,.02,.5,ljus=.4,steg=4)
        h.flode(fro(h,128,232,n+2,t-.06,.04),ut_(0,-1,-.1),l+1,.95,.05,.5,ljus=.4,steg=4)
    for i in range(5): h.flode([(math.radians(-52+i*4),.95+.08*i)],ut_(1,.15,-.12*i),13,.34,.04,.12,ljus=.6,steg=8,slut=.5)
    stycke(h.d,*vand(*varv([ring_h(h,y,u,36) for y,u in((-14.6,.5),(-14.6,1.25),(-12.3,1.15),(-12.2,.4))])),'#ece7da',0)
def tand(h):
    """blank bakåtslick med en hårlinje som en pil mitt i pannan, uppåtsvängda bryn och två små tänder som inte får plats"""
    bakat(h,[(0,4.9),(6,6.6),(15,9.2),(26,10.6),(40,9.8),(54,6.2),(64,2.6),(72,-3.6),(80,-2.8),(87,3.1),(100,3.5),(113,.4),(127,-4.6),(150,-7.6),(180,-8.4)],2.4,.2)
    for q in(-1,1):
        h.tofs([(q*1.6,2.9,.36,.3),(q*3.7,4.1,.62,.5),(q*6.1,6.1,.1,.35)],1.,'hair',.42,.6); z=h.front(q*1.5,-6.,.2); stycke(h.d,*ror([(q*1.5,-5.3,z,.55),(q*1.48,-6.6,z+.3,.46),(q*1.4,-8.1,z+.3,.06)],0,7),'#f3eee0',0)
def gubben(h):
    h.kalott(SIDH,.8,m=6,s=.5)
    for q in(-1,1): h.flode(fro(h,q*62,q*84,4,.86,.05),ut_(0,-1,.05),5.4,1.,.1,.6,ljus=.35); h.flode(fro(h,q*98,q*130,5,.74,.05),ut_(0,-1,-.3),7.,1.15,.2,.9,ljus=.35)
    h.flode(fro(h,128,232,10,.76,.05),ut_(0,-1,-.25),8.2,1.25,.3,1.,ljus=.35); luva(h); h.helskagg(); h.mustasch('hangande')
def micke(h): snagg(h,[(0,8.9),(20,9.2),(38,9.3),(52,6.2),(64,2.4),(73,-1.6),(80,-1.2),(87,3.1),(100,3.5),(113,.6),(127,-3.8),(150,-5.6),(180,-6.)],.4,.48); h.mustasch('hangande')
def maggan(h): knut(h,(1.2,12.6,-7.6),3.9,ljus=.24)
def benny(h): sida(h,-1,KORT,1.25,.24)
def grossen(h):
    h.kalott(SIDH,.6,m=6,s=.55,rand=.15)
    for q in(-1,1): h.flode(fro(h,q*60,q*125,8,.86,.06),ut_(0,-1,-.35),3.,.7,.05,.3,ljus=.35,steg=4)
    h.flode(fro(h,128,232,10,.84,.06),ut_(0,-1,-.1),3.2,.75,.05,.3,ljus=.35,steg=4); keps_platt(h); h.mustasch('yvig')
def polis(h):
    h.kalott(SIDH,.6,m=6,s=.5,rand=.15)
    for q in(-1,1): h.flode(fro(h,q*60,q*125,7,.86,.06),ut_(0,-1,-.35),3.2,.75,.05,.3,ljus=.2,steg=4)
    h.flode(fro(h,128,232,9,.84,.06),ut_(0,-1,-.1),3.4,.8,.05,.3,ljus=.2,steg=4); polismossa(h); h.mustasch('vanlig')
def krister(h): bakat(h,KORT,2.4,.22)
def ketch(h): knut(h,(0,12.2,-7.8),4.4,ljus=.34)
HV=dict(borje=(borje,dict(ora=dict(st=.9,ut=.5,br=1.12,hj=.88,lob=1.3,fri=.2,kant=1.15),hals=.9,kak=1.02,nackvalk=.8,nasa=(.2,1.15,0),kind=.5,haka=.4)),
 pant=(None,dict(ora=dict(st=1.02,ut=.7,br=1.1,lob=.9,fri=.3,kant=1.25,blomkal=1),hals=.92,kak=1.04,nackvalk=1.,rakad=.34,nasa=(.3,1.2,.35),panna=.6,gam=1,klyfta=1)),
 kent=(kent,dict(ora=dict(st=1.08,ut=2.5,br=.95,hj=1.06,lob=.5,fri=.3,kant=.8,vik=.5,lut=.08),hals=.74,kak=.9,nasa=(.9,.85,.25),adam=1.8,haka=.1,insjunken=.5)),
 satan=(satan,dict(ora=dict(st=.98,ut=.5,br=.82,hj=1.12,lob=.35,fri=0,spets=1.1,kant=.8,lut=.34),hals=.78,kak=.92,nasa=(.8,.9,.4),kind=.8,insjunken=.9,gam=1,panna=.55,adam=1.2)),
 gubben=(gubben,dict(ora=dict(st=1.14,ut=1.5,br=1.02,hj=1.08,lob=1.9,fri=1,kant=1.05,lut=.16,y=-.5),hals=.8,nasa=(.7,1.15,.3),gam=1,insjunken=.8,kind=.7,panna=.55)),
 prast=(prast,dict(ora=dict(st=1.12,ut=1.5,br=1.05,hj=1.06,lob=1.8,fri=1,kant=1.05,lut=.14,y=-.4),hals=.82,kak=.98,nasa=(.6,1.2,.2),gam=1,insjunken=.5,kind=.8,panna=.5,haka=.3,rakad=.3)),
 tand=(tand,dict(ora=dict(st=1.02,ut=1.5,br=.84,hj=1.18,lob=.3,fri=0,spets=1.7,kant=.8,lut=.3),hals=.74,kak=.88,nasa=(1.1,.82,.75),kind=1.15,insjunken=1.1,panna=.7,adam=1.5,haka=.8,klyfta=1)),
 micke=(micke,dict(ora=dict(st=.9,ut=.6,br=1.18,hj=.9,lob=.8,fri=.1,kant=1.35,blomkal=-1,y=.1),hals=.98,kak=1.06,nackvalk=.9,nasa=(.2,1.2,.45),kakvinkel=.7,panna=.6,haka=.6)),
 maggan=(maggan,dict(ora=dict(st=.84,ut=.7,br=.86,lob=1.1,fri=1,kant=.8,lut=.26),hals=.72,kak=.9,nasa=(.2,.85,0),kind=.6,ring='#c9a14a',gam=.6,haka=.2)),
 benny=(benny,dict(ora=dict(st=1.0,ut=1.9,br=1.1,hj=.98,lob=.7,fri=.8,kant=.85,knol=1,lut=.12),hals=.8,kak=.96,nasa=(.7,1.05,0),haka=.5,klyfta=1)),
 grossen=(grossen,dict(ora=dict(st=1.12,ut=.9,br=1.12,hj=1.,lob=1.7,fri=.5,kant=1.2,y=-.3),hals=.94,kak=1.04,nackvalk=1.,nasa=(.4,1.3,0),kind=.6,gam=.6)),
 polis=(polis,dict(ora=dict(st=.94,ut=1.3,br=.95,hj=.95,lob=.6,fri=.1,kant=1.,vik=.7,lut=.1),hals=.9,kak=1.02,nasa=(.3,1.05,.1),kakvinkel=.6,haka=.6)),
 krister=(krister,dict(ora=dict(st=.9,ut=.6,br=.88,hj=1.04,lob=.9,fri=.9,kant=.9,lut=.3),hals=.78,kak=.94,nasa=(.5,.95,0),haka=.5,klyfta=1)),
 ketch=(ketch,dict(ora=dict(st=1.04,ut=1.1,br=.84,hj=1.1,lob=2.,fri=1,kant=.75,vik=.8,y=-.4),hals=.72,kak=.94,nasa=(.5,.95,.1),gam=1,ring='#d8d0c0',kind=.3)),
 # kunderna (TY)
 meny=(meny,dict(ora=dict(st=1.,ut=1.4,br=1.05,lob=.8,fri=.5,vik=.8,lut=.15),hals=.8,kak=.97,nasa=(.3,1.15,0),haka=.2,panna=.3)),
 simon=(simon,dict(ora=dict(st=.9,ut=.8,br=.95,hj=.94,lob=.9,fri=1,kant=.9,lut=.22),hals=.78,kak=.95,nasa=(.1,1.15,.1),haka=.5,ring='#c9a14a',enring=1)),
 bengt=(bengt,dict(ora=dict(st=1.18,ut=1.3,br=1.,hj=1.1,lob=2.1,fri=.9,kant=1.,y=-.6),hals=.84,nasa=(.9,1.25,.35),gam=1,insjunken=.6,kind=.6,panna=.6)),
 sture=(sture,dict(ora=dict(st=.88,ut=.4,br=.92,hj=1.,lob=.7,fri=.2,kant=1.,lut=.3),hals=.86,kak=1.,nasa=(.3,.9,.1),haka=1.,klyfta=1,kind=.7,kakvinkel=.9)),
 viktor=(viktor,dict(ora=dict(st=1.02,ut=2.1,br=.86,hj=1.05,lob=.4,fri=.2,kant=.8,knol=.6,lut=.05),hals=.72,kak=.88,nasa=(.9,.85,.3),adam=1.9,haka=0,insjunken=.4)),
 isab=(isab,dict(ora=dict(st=.78,ut=.5,br=.85,lob=.8,fri=.7,kant=.8,lut=.26),hals=.66,kak=.86,nasa=(-.1,.8,-.1),kind=.8,haka=.2)),
 trev=(trev,dict(ora=dict(st=.96,ut=1.,br=1.08,hj=.96,lob=1.2,fri=.8,kant=1.05),hals=.82,kak=1.,nasa=(.2,1.3,0),kind=.8,haka=.3)),
 radd=(radd,dict(ora=dict(st=.82,ut=1.2,br=.8,lob=.7,fri=.4,kant=.8),hals=.68,kak=.87,nasa=(.1,.8,0),haka=0,kind=.3)),
 goran=(goran,dict(ora=dict(st=1.08,ut=1.,br=1.2,hj=.98,lob=1.5,fri=.3,kant=1.3,blomkal=-1,y=-.2),hals=.96,kak=1.05,nackvalk=.9,nasa=(.3,1.35,.2),gam=.7,panna=.6,kakvinkel=.5)),
 jurist=(jurist,dict(ora=dict(st=1.,ut=1.1,br=.84,hj=1.14,lob=.5,fri=0,spets=.45,kant=.8,vik=.7,lut=.2),hals=.74,kak=.88,nasa=(1.1,.85,.45),adam=1.5,insjunken=.6,haka=.1)),
 fred=(fred,dict(ora=dict(st=1.06,ut=1.6,br=1.1,hj=1.,lob=1.2,fri=.6,kant=1.15,knol=1,lut=.12),hals=.84,nasa=(.5,1.35,.1),gam=.8,insjunken=.3,kind=.7)),
 turist=(turist,dict(ora=dict(st=.95,ut=1.5,br=1.,hj=.95,lob=1.,fri=.1,kant=.95,vik=.6),hals=.86,kak=1.02,nasa=(.2,1.05,0),haka=.4,kind=.6)),
 # de namngivna som var kvar, och folket på gatan (glesare: de syns mest på håll)
 stefan=(stefan,dict(ora=dict(st=1.02,ut=1.2,br=1.0,lob=0.6,fri=0.1,kant=1.1,lut=0.1),hals=0.84,kak=1.0,nasa=(0.4, 1.1, 0.2),haka=0.4,kind=0.3)),
 kalle=(kalle,dict(ora=dict(st=1.06,ut=1.8,br=1.06,hj=0.94,lob=1.1,fri=0.7,kant=0.9,vik=0.7),hals=0.78,kak=0.93,nasa=(0.2, 1.2, -0.1),haka=0,kind=0.6)),
 lasse=(lasse,dict(ora=dict(st=1.1,ut=1.1,br=0.94,hj=1.1,lob=1.6,fri=0.8,kant=0.95,knol=0.5),hals=0.84,kak=0.96,nasa=(0.8, 1.15, 0.25),gam=1,insjunken=0.6,panna=0.5,rakad=0.16,kind=0.5)),
 sista=(sista,dict(ora=dict(st=0.96,ut=0.9,br=0.9,hj=1.06,lob=0.5,fri=0.3,kant=0.85,lut=0.24),hals=0.76,kak=0.91,nasa=(0.6, 0.95, 0.15),insjunken=0.5,adam=1.4,haka=0.2)),
 uffe=(uffe,dict(ora=dict(st=1.1,ut=1.3,br=1.14,hj=0.98,lob=1.4,fri=0.4,kant=1.2,blomkal=1),hals=0.92,kak=1.04,nackvalk=0.8,nasa=(0.6, 1.45, 0.1),gam=1,kind=0.8)),
 ronny=(ronny,dict(ora=dict(st=0.94,ut=0.7,br=1.02,hj=0.96,lob=1.0,fri=1,kant=1.0,lut=0.26),hals=0.84,kak=0.99,nasa=(0.5, 1.0, 0.35),haka=0.7,klyfta=1,kakvinkel=0.5,kind=0.5)),
 lena=(lena,dict(ora=dict(st=0.84,ut=0.8,br=0.88,lob=1.2,fri=1,kant=0.8,lut=0.2),hals=0.7,kak=0.9,nasa=(0.3, 0.9, 0),gam=0.7,kind=0.6,haka=0.1,ring='#c9a14a')),
 bettan=(bettan,dict(ora=dict(st=0.9,ut=0.7,br=0.96,hj=0.94,lob=1.3,fri=0.6,kant=0.9),hals=0.8,kak=0.98,nasa=(0.1, 1.1, -0.1),kind=0.8,haka=0.1,gam=0.3)),
 arne=(arne,dict(ora=dict(st=1.16,ut=1.5,br=1.04,hj=1.08,lob=1.8,fri=1,kant=1.1,y=-0.4),hals=0.9,kak=1.03,nackvalk=0.9,nasa=(0.7, 1.35, 0.3),gam=0.9,kind=0.7,panna=0.5)),
 kada=(kada,dict(ora=dict(st=0.92,ut=0.9,br=0.98,hj=1.0,lob=0.8,fri=0.5,kant=0.95,lut=0.18),hals=0.78,kak=0.92,nasa=(0.2, 1.0, 0.1),haka=0.5,kind=0.6,ring='#b9bcc2')),
 siv=(siv,dict(ora=dict(st=1.0,ut=1.0,br=0.86,hj=1.06,lob=1.7,fri=1,kant=0.8,y=-0.3),hals=0.72,kak=0.95,nasa=(0.4, 1.05, 0),gam=1,kind=0.5,haka=0.2,ring='#d8d0c0')),
 polis2=(polis2,dict(ora=dict(st=0.82,ut=0.6,br=0.9,hj=0.98,lob=0.5,fri=0.1,kant=0.9,lut=0.24),hals=0.72,kak=0.91,nasa=(0.2, 0.85, 0.05),kind=0.6,haka=0.4)),
 skot=(skot,dict(ora=dict(st=0.94,ut=1.0,br=1.06,hj=0.94,lob=0.9,fri=0.4,kant=1.1,lut=0.14),hals=0.84,kak=1.0,nasa=(0, 1.25, -0.1),haka=0.4,kind=0.6)),
 vDun=(vDun,dict(ora=dict(st=0.82,ut=1.0,br=0.92,lob=0.9,fri=0.7,kant=0.85),hals=0.74,kak=1.0,nasa=(0, 0.95, -0.1),kind=0.9,haka=0.1,hudp=1150,orap=230)),
 vLang=(vLang,dict(ora=dict(st=1.04,ut=1.3,br=0.8,hj=1.18,lob=0.9,fri=0.3,kant=0.85,lut=0.12),hals=0.7,kak=0.86,nasa=(1.1, 0.9, 0.3),insjunken=0.9,adam=1.7,kind=0.7,hudp=1150,orap=230)),
 vTupp=(vTupp,dict(ora=dict(st=0.98,ut=1.9,br=0.96,lob=0.6,fri=0.6,kant=0.95,knol=0.6),hals=0.74,kak=0.9,nasa=(0.4, 0.95, 0.35),rakad=0.42,kind=0.6,haka=0.4,ring='#b9bcc2',hudp=1150,orap=230)),
 vAfro=(vAfro,dict(ora=dict(st=0.84,ut=0.6,br=0.94,lob=1.0,fri=0.9,kant=0.9),hals=0.7,kak=0.94,nasa=(-0.1, 1.25, -0.1),kind=0.8,haka=0.2,ring='#c9a14a',hudp=1150,orap=230)),
 vSjal=(vSjal,dict(dolda=1,ora=dict(st=0.7,ut=0.1,br=0.8),hals=0.7,kak=0.91,nasa=(0.3, 0.9, 0.15),kind=0.6,hudp=1150,orap=230)),
 vBred=(vBred,dict(ora=dict(st=0.84,ut=0.5,br=1.22,hj=0.88,lob=0.9,fri=0.1,kant=1.4,blomkal=1),hals=1.04,kak=1.08,nackvalk=1.1,nasa=(0.1, 1.45, 0),kakvinkel=0.9,haka=0.7,kind=0.5,hudp=1150,orap=230)),
 vTant=(vTant,dict(ora=dict(st=1.02,ut=1.3,br=0.88,hj=1.06,lob=2.1,fri=1,kant=0.7,y=-0.5),hals=0.7,kak=0.95,nasa=(0.5, 1.05, 0.05),gam=1,insjunken=0.4,kind=0.5,ring='#e8e0cc',hudp=1150,orap=230)),
 vFar=(vFar,dict(ora=dict(st=1.2,ut=1.7,br=1.0,hj=1.12,lob=2.0,fri=0.8,kant=1.0,y=-0.6),hals=0.8,kak=0.98,nasa=(0.9, 1.25, 0.2),gam=1,insjunken=0.7,kind=0.5,hudp=1150,orap=230)),
 vHuva=(vHuva,dict(dolda=1,ora=dict(st=0.7,ut=0.1,br=0.8),hals=0.78,kak=0.96,nasa=(0.1, 1.3, 0),kind=0.6,haka=0.4,hudp=1150,orap=230)),
 vChef=(vChef,dict(ora=dict(st=0.98,ut=0.8,br=1.1,hj=0.96,lob=1.5,fri=0.2,kant=1.1),hals=1.0,kak=1.06,nackvalk=1.2,nasa=(0.3, 1.2, 0),rakad=0.2,haka=0.2,kind=0.7,hudp=1150,orap=230)),
 vKort=(vKort,dict(ora=dict(st=1.0,ut=1.4,br=1.16,hj=0.9,lob=1.2,fri=0.7,kant=1.2),hals=0.9,kak=1.03,nasa=(0.5, 1.35, 0.15),kind=0.7,haka=0.4,hudp=1150,orap=230)),
 vKappa=(vKappa,dict(ora=dict(st=0.78,ut=0.4,br=0.84,lob=0.7,fri=0.5,kant=0.8),hals=0.64,kak=0.85,nasa=(0.3, 0.8, 0.1),kind=0.9,insjunken=0.4,haka=0.2,hudp=1150,orap=230)),
 vGrad=(vGrad,dict(ora=dict(st=1.0,ut=2.2,br=0.92,hj=1.0,lob=0.5,fri=0.3,kant=0.8,vik=0.6),hals=0.7,kak=0.87,nasa=(0.3, 0.95, 0),adam=1.5,haka=0.1,hudp=1150,orap=230)),
 vTopp=(vTopp,dict(ora=dict(st=0.96,ut=1.0,br=0.98,hj=1.02,lob=1.1,fri=0.8,kant=1.0,lut=0.22),hals=0.84,nasa=(0.4, 1.05, 0.2),kind=0.6,panna=0.45,ring='#b9bcc2',enring=1,hudp=1150,orap=230)),
 vFlat=(vFlat,dict(ora=dict(st=0.82,ut=0.7,br=0.9,hj=1.04,lob=0.8,fri=0.9,kant=0.9,lut=0.24),hals=0.68,kak=0.92,nasa=(0, 1.15, -0.05),kind=0.8,haka=0.2,hudp=1150,orap=230)),
 vHood=(vHood,dict(ora=dict(st=0.86,ut=1.3,br=0.9,hj=0.94,lob=0.6,fri=0.2,kant=0.85),hals=0.7,kak=0.92,nasa=(-0.2, 0.85, -0.1),kind=0.6,haka=0.1,hudp=1150,orap=230)))
for n,(f,o) in HV.items():
    if VAL.get('figur') and n not in VAL['figur'].split(','): continue
    h=Huvud(n,o)
    if f: f(h)
    print(n,sum(len(q['P']) for q in DEL[h.d]),'punkter',round(time.time()-T0,1),'s',flush=True)
