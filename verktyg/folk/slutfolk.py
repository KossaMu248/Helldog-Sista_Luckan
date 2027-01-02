# Huvudena till folket i slut A (src/slutfolk.js): landsfolket (b...) och kyrkfolket (s...). Läses av huvud.py strax före loopen och lägger sina rader i HV.
def fiskarhatt(h,y=5.2):
    """mjuk tyghatt med stickat brätte som hänger"""
    n=40; az=-pi+2*pi*np.arange(n)/n; rad=lambda yy,ut,b=0:[p+A([0,b*(1+.25*math.sin(3*a+1)),0]) for p,a in zip(ring_h(h,yy,ut,n),az)]
    stycke(h.d,*vand(*varv([rad(y+.6,.2),rad(y+.2,.8),rad(y-.3,2.6,-.5),rad(y-1.,4.6,-1.1),rad(y-.7,4.9,-1.),rad(y+.3,2.9,-.3),rad(y+1.1,1.15)])),'hc*.86',0)
    R=[rad(y+.5,.6),rad(y+.9,1.15),rad(y+3.6,1.),rad(y+6.4,.5),rad(y+7.1,-.5)]; m=A(R[-1]).mean(0); R+=[[m*(1-k)+p*k+A([0,d_,0]) for p in R[-1]] for k,d_ in((.5,.4),(.04,.5))]; stycke(h.d,*vand(*varv(R)),'hc',0)
    for yy in(1.6,2.3): q=rad(y+yy,1.22); stycke(h.d,*ror([(*p,.16) for p in q+[q[0]]],0,4,runda=(0,0)),'hc*.55',0)
    for i,(a,c) in enumerate(((.5,'#c43a2a'),(.72,'#e0c24a'),(.95,'#4a7a8a'))): p=h.Y.ra(A([0,y+2,-1.5])+A([math.sin(a),0,math.cos(a)])*40,-A([math.sin(a),0,math.cos(a)]),40); u=A([math.sin(a),0,math.cos(a)]); stycke(h.d,*ror([(*(p+u*1.4),.5),(*(p+u*2.2+A([.3,1.1,0])),.42),(*(p+u*1.9+A([.7,2.4,0])),.05)],5,5),c,0)   # drag som sitter fast i bandet
def damhatt(h,y=6.2,bratt=3.4,kulle=5.2,lut=.9,band='p2_',n=40):
    """damhatt: rundad kulle, brätte som går upp bak, sidenband"""
    az=-pi+2*pi*np.arange(n)/n; rad=lambda yy,ut,b=0,v=0:[p+A([0,-b*math.cos(a)+v*math.cos(2*a),0]) for p,a in zip(ring_h(h,yy,ut,n),az)]
    stycke(h.d,*vand(*varv([rad(y+.3,.1),rad(y-.2,.7),rad(y-.2,bratt*.6,lut*.4),rad(y+.1,bratt,lut,-.3),rad(y+.5,bratt+.2,lut,-.3),rad(y+.5,bratt*.6,lut*.4),rad(y+.9,.9)])),'hc',0)
    R=[rad(y+.5,.5),rad(y+1,1.1),rad(y+kulle*.5,1.2),rad(y+kulle*.85,.5),rad(y+kulle*1.1,-.9)]; m=A(R[-1]).mean(0); R+=[[m*(1-k)+p*k+A([0,d_,0]) for p in R[-1]] for k,d_ in((.55,.7),(.04,1.))]; stycke(h.d,*vand(*varv(R)),'hc',0)
    stycke(h.d,*vand(*varv([rad(y+.7,.6),rad(y+.8,1.4),rad(y+2.4,1.5),rad(y+2.5,.6)])),band,0)
def pa_hatt(h,az,y,ut):
    u=A([math.sin(az),0,math.cos(az)]); p=h.Y.ra(A([0,y if y<8.5 else 8.5,-1.5])+u*40,-u,40); q=p+u*ut; q[1]=y; return q,u
def blomma(h,c,u,r,a,mitt='#e0b84a',blad=6):
    """tygblomma med två varv kronblad"""
    s=np.cross(u,[0,1,0]); s/=np.linalg.norm(s); t=np.cross(s,u)
    for lag,k in((0,1.),(1,.62)):
        for i in range(blad):
            v=(i+.5*lag)/blad*2*pi; d_=s*math.cos(v)+t*math.sin(v); stycke(h.d,*ror([(*(c+u*(.3+lag*.5)+d_*r*.2*k),r*.22),(*(c+u*(.7+lag*.6)+d_*r*.65*k),r*.42*k),(*(c+u*(.5+lag*.7)+d_*r*1.05*k),r*.12)],4,5,.4,tuple(u),(0,0)),a,0,s=1.-.2*(i%2)+.12*lag)
    stycke(h.d,*ell(c+u*1.3,(r*.24,)*3,7,5),mitt,0)
def fjader(h,c,rikt,l,a):
    d_=A(rikt,float); d_/=np.linalg.norm(d_); K=[(*c,.3),(*(c+d_*l*.4+A([0,.3,-.4])),1.05),(*(c+d_*l*.8+A([0,.2,-1.6])),.8),(*(c+d_*l+A([0,-.4,-2.6])),.05)]; stycke(h.d,*ror(K,9,6,.18,(1,0,.2),(0,0)),a,0); stycke(h.d,*ror([(x+.05,y,z,.12) for x,y,z,_ in K],9,4,runda=(0,0)),a+'*.5',0)
def huckle(h,prick=None):
    """huckle: sjalett över håret, knuten under hakan, snibb i nacken"""
    K=[(0,7.4),(30,6.6),(55,3.2),(75,-2.6),(95,-5.4),(130,-8.),(180,-9.)]; p,f=h.kalott(K,1.15,'hc',s=1.,mt=0,topp=.7,n=46,m=10,kant=9,form=lambda az,t:.28*math.sin(az*7+t*5)*t); L=h.K
    h.flodeK=0
    for q in(-1,1):
        C=[]
        for az,y in((20,7.1),(48,4.6),(66,.4),(78,-3.6)): a=math.radians(q*az); e=h.el(a,y); C.append((*(h.yta(a,e)+h.rikt(a,e)*.95),.62))
        C+=[(q*6.6*h.w,-8.6,3.8,.85),(q*3.6,-11.6,6.6,.9),(q*.6,-12.9,8.,.7)]; stycke(h.d,*ror(C,16,6,.8),'hc*1.08',0)
        stycke(h.d,*ror([(q*.4,-12.9,8.,.6),(q*2.3,-14.3,9.4,1.25),(q*3.9,-16.8,9.8,1.5),(q*4.6,-19.,9.3,.1)],7,6,.32,(0,.4,1)),'hc*.92',0)
    stycke(h.d,*ell((0,-12.7,8.5),(1.5,1.2,1.1),9,6),'hc*1.1',0); stycke(h.d,*ror([(0,-6,-9.6,4.6),(0,-10.5,-10.8,3.6),(0,-15.6,-10.6,.1)],6,7,.22,(0,.1,-1),(0,0)),'hc*.9',0)
    h.K=h.Y; h.flode([(math.radians(a),h.el(math.radians(a),7.3)) for a in(-26,-16,-6,6,16,26)],lambda p:A([p[0]*.25+.1,-.35,.5]),2.6,.8,.05,.35,ljus=.4,steg=4); r=h.rng
    for i in range(prick or 0):
        az=r.uniform(-pi,pi); e=r.uniform(.15,1.35); d_=h.rikt(az,e); q=L.ra(MITT+d_*40,-d_,40)
        if q is not None and h.yta(az,e)[1]>(6 if abs(az)<.7 else 0): s=np.cross(d_,[0,1,.1]); s/=np.linalg.norm(s); t=np.cross(d_,s); R=[q+d_*.1+(s*math.cos(v)+t*math.sin(v))*.62 for v in np.arange(6)/6*2*pi]; stycke(h.d,A([*R,q+d_*.22]),A([[i_,(i_+1)%6,6] for i_ in range(6)]),'#f0e6d2',0)
def lockar_under(h,y,ljus=.3,n=60,r0=2.1):
    """lockar som bara syns nedanför hatten"""
    h.kalott(SIDH,1.1,m=6,s=.42); r=h.rng
    for q in(-1,1):
        for i in range(n//2):
            az=q*math.radians(58+122*((i*.618)%1)); yy=y-1.-(i%5)*1.75-(0 if abs(az)>1.9 else 0); yy=max(yy,-7.2 if abs(az)>2 else 0 if 1.3<abs(az)<1.75 else -4.); e=h.el(az,yy); d_=h.rikt(az,e); p=h.yta(az,e)+d_*.8; a=np.cross(d_,[0,1,.1]); a/=np.linalg.norm(a); b=np.cross(d_,a); v0=r.uniform(0,6.28); R_=r0*r.uniform(.7,1.05); Q=[(*(p+(a*math.cos(v0+u*5)+b*math.sin(v0+u*5))*R_*(1-.45*u)+d_*(.1+1.2*u)),.8*(1-.35*u)) for u in np.linspace(0,1,6)]; C=kurva(Q,6); g,f=ror(C,0,5,.85,runda=(0,0)); stycke(h.d,g,f,'hair',2.4,s=h.ton(ljus))
def flatband(h,K,b,n=16,a='hair'):
    """en fläta längs en kurva på huvudet: tre parter om varandra"""
    C=kurva(K,n); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)
    for i in range(n):
        u=C[i]-MITT; u/=np.linalg.norm(u); v=np.cross(T[i],u); s=1 if i%2 else -1; l=np.linalg.norm(C[-1]-C[0])*0+b*1.25
        h.lock([(*(C[i]-T[i]*l+v*s*b*.75),b*.3),(*(C[i]+u*b*.35+v*s*b*.1),b*.55),(*(C[i]+T[i]*l-v*s*b*.75),b*.3)],a,h.ton(.3),.75,n=5,upp=tuple(u))
def turban(h):
    """tygvarv runt håret och en knut fram"""
    h.kalott([(0,6.9),(40,6.2),(65,3.4),(85,3.2),(110,1),(140,-3.6),(180,-5)],2.6,'hc',s=.8,mt=0,topp=2.6,n=44,m=9,kant=6); Y=h.K
    for i,(y,lut,r) in enumerate(((7.2,.0,1.3),(8.6,1.4,1.3),(9.4,-1.5,1.35),(11.,.6,1.3),(12.6,-.8,1.2))):
        C=[]
        for v in np.linspace(0,2*pi,25): u=A([math.sin(v),0,math.cos(v)]); yy=y+lut*math.sin(v)+(-math.cos(v)*.2-2.6*max(0,-math.cos(v)))*(1-i*.16); q=Y.ra(A([0,min(yy,14),-1.5])+u*40,-u,40); C.append((*((q if q is not None else A([0,yy,-1.5])+u*5)+u*.15),r))
        C[-1]=C[0]; stycke(h.d,*ror(C,0,7,.55,A([[math.sin(v),.25,math.cos(v)] for v in np.linspace(0,2*pi,25)]),(0,0)),('hc','p1_','hc*.82')[i%3],0)
    for q in(-1,1): stycke(h.d,*ror([(q*.3,9.2,11.6,1.),(q*2.8,11.6,12.3,1.9),(q*4.4,13.6,10.9,1.5),(q*2.2,13.2,10.6,.6)],8,7,.6),'hc*1.1',0)
    stycke(h.d,*ell((0,9.4,12.2),(1.8,1.5,1.3),10,7),'p1_',0)
def krona_(h):
    """uppsatt fläta som en krona över huvudet"""
    knut(h,(0,1.5,-12.),3.2,ljus=.3); K=[]
    for v in np.linspace(-1.75,1.75,13): u=A([math.sin(v),math.cos(v)*.98,.16*math.cos(v)]); u/=np.linalg.norm(u); q=h.K.ra(MITT+u*40,-u,40); q=q if q is not None else h.Y.ra(MITT+u*40,-u,40); K.append((*(q+u*.9),))
    flatband(h,K,1.5,26)
def svans_bak(h,y=4.6,l=17,n=12):
    """svansen som går ut genom gluggen bak på kepsen"""
    for i in range(n): v=i*2.4; u=(i/n)**.5*1.9; h.lock([(math.cos(v)*.5,y+math.sin(v)*.4,-10.6,.6),(math.cos(v)*u,y+.2+math.sin(v)*u*.6,-13.8,1.2),(math.cos(v)*u*1.25,y-l*.45,-14.2+math.sin(v)*u*.8,1.35),(math.cos(v)*u*.8,y-l*h.rng.uniform(.85,1.1),-12.2+math.sin(v)*u*.6,.1)],'hair',h.ton(.3),.65,n=7,upp=(0,0,-1))
    stycke(h.d,*ror([(math.cos(v)*1.2,y+math.sin(v)*1.1,-11.9,.45) for v in np.linspace(0,2*pi,11)],0,5,runda=(0,0)),'#7a2f3a',0)
# ---------- landsfolket ----------
def bAlvar(h): under_mossa(h,.4,3.8); keps(h,5.7); h.helskagg(4.6); h.mustasch('yvig','g0')
def bKnut(h): under_mossa(h,.3,3.6); hatt(h,6.3)
def bStig(h): under_mossa(h,.2,4.2); luva(h,5.2); h.mustasch('hangande')
def bRolf(h): sida(h,-1,VIK,1.1,.3); h.mustasch('vanlig')
def bJim(h): under_mossa(h,.35,5.); keps(h,5.4,1)
def bFolke(h): krans(h,.5,3.8); h.helskagg(6.2); h.mustasch('yvig','g1')
def bGustaf(h): under_mossa(h,.5,2.8); keps_platt(h,5.6); h.mustasch('hangande')
def bTage(h): under_mossa(h,.2,3.4); fiskarhatt(h)
def bMats(h): lockigt(h,KORT,.3,64,2.4,2.2,1.4); h.helskagg(3.6); h.mustasch('vanlig','g0')
def bAdam(h): lockigt(h,KORT,.12,80,1.5,1.5,.8,6,4); h.mustasch('vanlig')
def bKarin(h): huckle(h,26)
def bUlla(h):
    knut(h,(0,12.6,-7.4),3.8,ljus=.2); C=[]                                                # bredt band knutet framtill
    for v in np.linspace(0,2*pi,27): u=A([math.sin(v),0,math.cos(v)]); y=8.2-3.4*(1-math.cos(v))/2*1.9; q=h.K.ra(A([0,min(y,8.5),-1.5])+u*40,-u,40); q=q if q is not None else A([0,y,-1.5])+u*10; C.append((q[0]+u[0]*.35,y,q[2]+u[2]*.35,1.75))
    C[-1]=C[0]; stycke(h.d,*ror(C,0,7,.35,A([[math.sin(v),.2,math.cos(v)] for v in np.linspace(0,2*pi,27)]),(0,0)),'hc',0); z=C[0][2]
    for q in(-1,1): stycke(h.d,*ror([(0,8.4,z+.5,.7),(q*2.2,10.2,z+.7,1.2),(q*3.4,12.2,z-.2,.15)],6,6,.45),'hc*1.1',0)
    stycke(h.d,*ell((0,8.3,z+.7),(1.2,1.1,.9),8,6),'hc*.9',0)
def bFrida(h): under_mossa(h,.3,4.4); keps(h,5.4); svans_bak(h)
def bMy(h): sida_kort(h,KORT,.3); h.flode(fro(h,-60,60,16,.9,.05),lambda p:A([.8,-.05,.25]),7.5,1.15,.35,1.4,ljus=.35,steg=6); h.flode(fro(h,-180,180,18,.45,.06),lambda p:A([.5,-.4,-.6]),6,1.15,.3,.8,ljus=.3,steg=5)
def bStina(h): hangande(h,-9.2,.0,.18,0,.35,1,11)
def bHanna(h): hastsvans(h,(0,13.4,-6.8),((1.4,17.4,-11.),(3.,9.5,-15.4),(2.4,.5,-14.6)),15,.16,0,'#c9a14a')
def bLova(h): sida_kort(h,TANT,.3); knut_topp(h,(1.2,14.2,-3.2),3.6)
def bBirgit(h): lockigt(h,TANT,.35,62,2.6,2.7,1.6)
# ---------- kyrkfolket ----------
def sAgda(h):
    lockar_under(h,4.6,.45); damhatt(h,6.4,3.,5.4,.9,'p2_')
    for i,(az,r,a) in enumerate(((.95,2.3,'#d8b6cf'),(1.35,1.9,'#f0e6f0'),(.62,1.6,'#a884b8'))): c,u=pa_hatt(h,az,8.4+.3*i,1.6); blomma(h,c,u,r,a)
def sRut(h):
    """liten rund hatt på sned och ett flor över pannan"""
    knut(h,(0,1.2,-12.2),3.4,ljus=.4); R=[]; n=30; c=A([1.2,13.1,-.6])
    for y,r in((-1.6,6.6),(-1.5,7.2),(1.6,7.4),(2.1,7.1),(2.3,5.),(2.4,.2)): R.append([c+A([math.sin(v)*r,y+math.sin(v)*-r*.14+math.cos(v)*-r*.12,math.cos(v)*r]) for v in np.arange(n)/n*2*pi])
    stycke(h.d,*vand(*varv(R)),'hc*1.25',0); stycke(h.d,*ror([(*(p*1.),.28) for p in R[2]+[R[2][0]]],0,5,runda=(0,0)),'hc*1.9',0)
    for az in np.linspace(-1.15,1.15,11):                                                   # flor: glest nät ner till ögonbrynen
        u=A([math.sin(az),0,math.cos(az)]); q=h.Y.ra(A([0,4.4,-1.5])+u*40,-u,40)+u*1.2
        for s in(-1,1): u2=A([math.sin(az+s*.23),0,math.cos(az+s*.23)]); stycke(h.d,*ror([(*(c+A([0,-1,0])+u*7.1),.11),(*((c+u2*7.4+q)/2+u*.9+A([0,.4,0])),.11),(*(h.Y.ra(A([0,4.,-1.5])+u2*40,-u2,40)+u2*1.3),.11)],5,3,runda=(0,0)),'#101014',0)
    C=[(*(h.Y.ra(A([0,4.,-1.5])+u*40,-u,40)+u*1.3),.15) for u in(A([math.sin(a),0,math.cos(a)]) for a in np.linspace(-1.4,1.4,17))]; stycke(h.d,*ror(C,0,4),'#101014',0); blomma(h,c+A([5.6,.6,4.6]),A([.75,.25,.6]),2.2,'#2c2a34','#e8e0cc')
def sElin(h): hangande(h,-20.5,.6,.4,.55,0,0,12); [blomma(h,*pa_hatt(h,a,y,1.9),1.3,c) for a,y,c in((1.25,6.6,'#f4eee0'),(1.5,4.9,'#e8c8c0'),(1.05,8.1,'#f4eee0'))]
def sMargit(h): lockar_under(h,4.8,.3); damhatt(h,6.2,5.8,5.6,1.5,'p2_'); c,u=pa_hatt(h,1.2,8.2,1.8); fjader(h,c,(.55,1.,-.5),12.5,'#e8c66a'); fjader(h,c,(.3,.8,-.9),10.5,'#c98a3a'); stycke(h.d,*ell(c+u*.5,(1.1,1.1,1.1),9,6),'#e8dcc0',3)
def sSara(h): krona_(h)
def sAmina(h): turban(h)
def sGunvor(h): knut(h,(0,13.4,-4.8),5.4,ljus=.4)
def sIngrid(h): huckle(h,38)
def sAlgot(h): krans(h,.5,3.2); h.mustasch('vaxad')
def sTorsten(h): bakat(h,VIK,1.,.4); h.mustasch('yvig')
def sEskil(h): sida(h,1,KORT,.7,.3)
def sBernt(h): lockigt(h,VIK,.25,60,2.1,1.9,1.); h.mustasch('hangande')
def sHugo(h): krans(h,.5,4.2); h.helskagg(7.); h.mustasch('yvig','g1')
def sJonas(h): kort(h,KORT,(.4,.3,.8),1.2,.3,.05,1.2,5.8); h.hakskagg(); h.mustasch('vanlig','g0')
def sOlof(h): snagg(h,VIK,.4,.5); h.mustasch('vanlig')
_o=lambda **k:k
for n,f,ora,o in(
 ('bAlvar',bAlvar,_o(st=1.12,ut=1.4,br=1.1,hj=1.05,lob=1.6,fri=.6,kant=1.1,y=-.3),_o(hals=.94,kak=1.04,nackvalk=.8,nasa=(.6,1.4,.2),gam=1,kind=.7,panna=.5)),
 ('bKnut',bKnut,_o(st=1.02,ut=1.7,br=.92,hj=1.1,lob=.8,fri=.9,kant=.9),_o(hals=.74,kak=.9,nasa=(1.,1.,.4),gam=1,insjunken=.7,adam=1.6,kind=.8)),
 ('bStig',bStig,_o(st=.96,ut=.8,br=1.1,hj=.96,lob=1.1,fri=.3,kant=1.2),_o(hals=.88,kak=1.02,nasa=(.3,1.25,.35),haka=.7,kakvinkel=.6)),
 ('bRolf',bRolf,_o(st=1.04,ut=1.2,br=1.05,lob=1.3,fri=.7),_o(hals=.9,kak=1.03,nackvalk=.6,nasa=(.2,1.35,-.1),kind=.8,haka=.3)),
 ('bJim',bJim,_o(st=.96,ut=2.,br=.94,hj=.98,lob=.5,fri=.2,kant=.85,knol=.7),_o(hals=.72,kak=.89,nasa=(.3,1.,-.1),adam=1.4,haka=.2)),
 ('bFolke',bFolke,_o(st=1.18,ut=1.1,br=1.05,hj=1.12,lob=2.,fri=1,kant=1.1,y=-.5),_o(hals=.92,kak=1.02,nasa=(.5,1.5,.1),gam=1,kind=1.,panna=.5,rakad=.12)),
 ('bGustaf',bGustaf,_o(st=1.2,ut=1.6,br=.96,hj=1.14,lob=2.1,fri=.8,y=-.6),_o(hals=.78,kak=.94,nasa=(1.1,1.2,.45),gam=1,insjunken=.9,panna=.6,kind=.6)),
 ('bTage',bTage,_o(st=.9,ut=.7,br=1.16,hj=.9,lob=1.4,fri=.2,kant=1.3),_o(hals=1.02,kak=1.08,nackvalk=1.1,nasa=(0,1.45,-.1),kind=1.,haka=.2)),
 ('bMats',bMats,_o(st=1.,ut=1.,br=1.,lob=.9,fri=.5),_o(hals=.84,kak=.98,nasa=(.4,1.1,.15),kind=.6,haka=.5)),
 ('bAdam',bAdam,_o(st=.92,ut=.9,br=.92,hj=1.,lob=.8,fri=.8,kant=.9,lut=.24),_o(hals=.8,kak=.96,nasa=(.4,1.3,.05),haka=.6,kakvinkel=.5)),
 ('bKarin',bKarin,None,_o(hals=.8,kak=.98,nasa=(.3,1.2,0),gam=1,kind=1.,haka=.2)),
 ('bUlla',bUlla,_o(st=.9,ut=.9,br=.9,lob=1.2,fri=1,kant=.85),_o(hals=.72,kak=.93,nasa=(.3,1.,.1),kind=.8,ring='#c9a14a')),
 ('bFrida',bFrida,_o(st=.86,ut=1.4,br=.88,lob=.7,fri=.6,kant=.8),_o(hals=.68,kak=.88,nasa=(-.1,.9,-.1),kind=.8,haka=.3)),
 ('bMy',bMy,_o(st=.88,ut=1.1,br=.94,lob=.6,fri=.1,kant=.9),_o(hals=.7,kak=.93,nasa=(.2,.95,.1),kind=.7,haka=.5,kakvinkel=.4,ring='#b9bcc2')),
 ('bStina',bStina,_o(st=.84,ut=.5,br=.9,lob=1.,fri=.5),_o(hals=.72,kak=.96,nasa=(.1,1.1,0),kind=.7)),
 ('bHanna',bHanna,_o(st=.84,ut=.8,br=.9,lob=1.,fri=.9,kant=.9,lut=.25),_o(hals=.68,kak=.91,nasa=(.1,1.2,-.05),kind=.9,ring='#c9a14a')),
 ('bLova',bLova,_o(st=.88,ut=1.5,br=.86,hj=1.04,lob=.6,fri=.4,kant=.85,spets=.4),_o(hals=.68,kak=.89,nasa=(.3,.9,-.1),kind=.7,haka=.1,ring='#a8763a')),
 ('bBirgit',bBirgit,_o(st=1.,ut=1.,br=.94,lob=1.9,fri=1,kant=.85,y=-.4),_o(hals=.8,kak=1.,nasa=(.3,1.2,.05),gam=1,kind=.9,ring='#e8e0cc')),
 ('sAgda',sAgda,_o(st=1.02,ut=1.2,br=.88,hj=1.08,lob=2.1,fri=1,kant=.75,y=-.5),_o(hals=.7,kak=.93,nasa=(.6,1.05,.15),gam=1,insjunken=.6,kind=.6,ring='#e8e0cc')),
 ('sRut',sRut,_o(st=.98,ut=.9,br=.82,hj=1.1,lob=1.6,fri=1,kant=.75),_o(hals=.66,kak=.88,nasa=(.9,.9,.35),gam=1,insjunken=1.,kind=.9,ring='#e8e0cc')),
 ('sElin',sElin,_o(st=.8,ut=.6,br=.86,lob=.7,fri=.5,kant=.8),_o(hals=.64,kak=.86,nasa=(0,.8,-.1),kind=.9,haka=.2)),
 ('sMargit',sMargit,_o(st=.94,ut=.8,br=.98,lob=1.7,fri=.8),_o(hals=.84,kak=1.02,nasa=(.2,1.25,0),gam=1,kind=1.,ring='#c9a14a')),
 ('sSara',sSara,_o(st=.82,ut=.9,br=.86,hj=1.02,lob=.8,fri=.8,kant=.8),_o(hals=.66,kak=.88,nasa=(.2,.85,.1),kind=.8,ring='#e8e0cc')),
 ('sAmina',sAmina,_o(st=.86,ut=.7,br=.9,lob=1.3,fri=1,kant=.9),_o(hals=.68,kak=.93,nasa=(0,1.3,-.1),kind=1.,ring='#e8b94a')),
 ('sGunvor',sGunvor,_o(st=.92,ut=.8,br=.92,lob=1.5,fri=1,kant=.85),_o(hals=.76,kak=.97,nasa=(.2,1.,0),gam=.5,kind=.9,ring='#e8e0cc')),
 ('sIngrid',sIngrid,None,_o(hals=.74,kak=.95,nasa=(.4,1.,.1),gam=1,kind=.8)),
 ('sAlgot',sAlgot,_o(st=1.18,ut=1.8,br=.96,hj=1.14,lob=2.1,fri=1,y=-.7),_o(hals=.74,kak=.92,nasa=(.9,1.15,.3),gam=1,insjunken=.9,adam=1.5,rakad=.12)),
 ('sTorsten',sTorsten,_o(st=1.04,ut=.7,br=1.14,hj=.98,lob=1.7,fri=.3,kant=1.15),_o(hals=1.02,kak=1.07,nackvalk=1.2,nasa=(.4,1.35,.15),gam=.8,kind=.8,haka=.3)),
 ('sEskil',sEskil,_o(st=1.02,ut=2.3,br=.96,hj=.98,lob=.5,fri=.3,kant=.8),_o(hals=.68,kak=.88,nasa=(0,.95,-.1),adam=.7,haka=.1)),
 ('sBernt',sBernt,_o(st=1.,ut=1.1,br=1.08,lob=1.3,fri=.7,kant=1.1),_o(hals=.9,kak=1.02,nackvalk=.6,nasa=(.5,1.3,.3),kind=.7,haka=.6)),
 ('sHugo',sHugo,_o(st=1.14,ut=1.2,br=1.08,hj=1.08,lob=1.9,fri=.7,y=-.4),_o(hals=.92,kak=1.02,nasa=(.6,1.4,.15),gam=1,kind=.9,panna=.6)),
 ('sJonas',sJonas,_o(st=.96,ut=1.3,br=.98,hj=1.02,lob=.7,fri=.5),_o(hals=.82,kak=.96,nasa=(.5,1.,.25),haka=.4,kind=.5)),
 ('sOlof',sOlof,_o(st=.94,ut=.8,br=1.04,lob=1.1,fri=.6,kant=1.1),_o(hals=.88,kak=1.01,nasa=(.3,1.4,0),haka=.5,kind=.6,gam=.5))):
    HV[n]=(f,dict(ora=ora or dict(st=.7,ut=.1,br=.8),hudp=1000,orap=210,**({} if ora else dict(dolda=1)),**o))
# färgerna p1_ och p2_ i huvudena är figurens egna (p1, p2 i slutfolk.js)
