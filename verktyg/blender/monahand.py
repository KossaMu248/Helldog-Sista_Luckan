# Monas händer (MONHDEL, LANDM i blmodell.js): en egen smal hand i fem lägen, i ett enda skinn från handled till fingertopp, med röda naglar. led är handleden som sitter fast på underarmen och fyller ut böjen.
# Läses in av bygg.py. Samma håll som Roffes hand: handleden i nollan, fingrarna mot -y, handflatan mot +z, tummen åt -x. Spelet gör dem 1,2 gånger större.
ROF=FIG=='roffe'   # Roffes hand i vila: roffe.py kör den här filen och får bara `ha`
if not ROF: exec(compile(open(f'{HAR}/delat.py',encoding='utf-8').read(),f'{HAR}/delat.py','exec'))
h_=lambda s:A([int(s[i:i+2],16)/255 for i in(1,3,5)])
HUDM=h_('#ecbb9f'); NAGR=h_('#9c1018'); SKJ=A([.115,.105,.125]); KROMM=A([.74,.76,.76])
X=[-1.50,-.50,.50,1.44]; Y0=[-4.75,-5.0,-4.9,-4.45]; L_=[4.0,4.5,4.15,3.25]; RR=[.53,.55,.52,.455]
# raggarnas händer (ragghand, RAHDEL): samma bygge, men breda och tjocka med korta fingrar och klippta naglar, och fattet `grepp`: fingrarna krokade över en kant. Färgen är ljus, spelet multiplicerar med hudfärgen
KARL=FIG=='ragghand'; SKAL=A([1.5,1.06,1.5]) if KARL else A([1,1,1]); HLED=(1.45,1.45,1.46,1.5,1.5,1.4) if KARL else (.94,1.0,1.02,1.10,1.25,1.30)
if KARL: HUDM=A([.94,.93,.92]); NAGR=A([1.,.93,.88]); L_=[3.5,3.9,3.6,2.85]; RR=[.56,.58,.55,.49]
# Roffe: en stor bred näve med riktig handflata och korta tjocka fingrar som hänger nästan raka. Ägaren har underkänt både långa smala fingrar och krokiga fingrar utan handflata
if ROF: HUDM=HUD; NAGR=NAG; SKAL=A([1.92,1.12,1.95]); HLED=(1.2,1.2,1.22,1.3,1.42,1.4); L_=[2.45,2.7,2.55,2.05]; RR=[.60,.62,.595,.54]; SPETS=.74
TJ=KARL or ROF
if not ROF: SPETS=.60
def led_(i,v,spre=0.):
    """ett finger: tre leder med vinklarna v (grader, in mot handflatan). Ger banan och riktningen vid toppen"""
    p=A([X[i],Y0[i],.02-.10*(i in(0,3))]); K=[(p[0]*.62,-2.2,.0,.50),(p[0]*.86,-3.6,-.06,.50),(*p,RR[i]*1.04)]; a=0.
    for k,(l,w) in enumerate(zip((.45,.30,.25),v)):
        a+=math.radians(w); d=A([math.sin(math.radians(spre))*math.cos(a),-math.cos(a),math.sin(a)]); l*=L_[i]; r=RR[i]*(1,.93,.84)[k]
        for u in(.34,.68): K.append((*(p+d*l*u),r*(.95 if u<.5 else .96)))
        p=p+d*l; K.append((*p,RR[i]*(.985,.89,SPETS)[k]))
    return K,d
def platt_(pf):
    """handleden är bredare än den är tjock, och går över i handryggen utan kant"""
    p,f=pf; y=p[:,1]; p[:,2]*=(.86-.30*sm(-.4,-2.6,y)) if TJ else .90-.34*sm(-.2,-2.4,y); return p,f
def hand_(namn,B,tum,spr=(-5,-1.5,1.5,5.5),antal=1500):
    L=[platt_(ror([(0,1.2,0,HLED[0]),(0,.5,0,HLED[1]),(0,-.3,0,HLED[2]),(0,-1.1,0,HLED[3]),(0,-1.9,.0,HLED[4]),(0,-2.9,0,HLED[5])],16,18,1.)),
       ell((0,-2.5,.02),(1.52,1.75,.78),18,12),ell((0,-3.7,-.0),(1.90,1.75,.68),18,12),
       ell((-1.0,-2.35,.42),(.82,1.55,.68),14,10),ell((1.12,-2.7,.34),(.66,1.6,.58),14,10)]
    top=[]
    for i in range(4): K,d=led_(i,B[i],spr[i]); C=kurva(K,5); L.append(ror(C,0,14)); top.append((C[-1],d,i))
    C=kurva(tum,6); L.append(ror(C,0,14)); d=C[-1][:3]-C[-4][:3]; top.append((C[-1],d/np.linalg.norm(d),4))
    p,f=voxel(L,.115,5,.5); n=normaler(p,f); dd=np.zeros(len(p))
    # senorna och knogarna: bara en aning, annars ser handen gammal ut
    for i in range(4): dd+=bula(p,(X[i],Y0[i]+.05,-.62),(.34,.42,.42),.055)
    for i in range(3): dd-=bula(p,((X[i]+X[i+1])/2,Y0[i]-.05,-.6),(.16,.5,.4),.05)
    p=p+n*dd[:,None]; p,f=glesa(p,f,antal)
    def fa(P):
        h=np.broadcast_to(HUDM,(len(P),3)).copy()
        for i in range(4): h=mix(h,HUDM*A([1.,.88,.84]),.5*sm(.62,.1,np.linalg.norm(P-A([X[i],Y0[i],-.55]),axis=1)))
        for e,_,_ in top: h=mix(h,HUDM*A([1.,.84,.80]),.6*sm(1.15,.2,np.linalg.norm(P-e[:3],axis=1)))
        return h
    stycke(namn,p*SKAL,f,(lambda P:fa(P/SKAL)) if TJ else fa,1)
    for e,t,i in top:
        r=RR[i] if i<4 else .54; c=e[:3]; bak=A([0,-.0,-1.]) if i<4 else TUMB[namn]
        a=bak-t*(bak@t); a/=np.linalg.norm(a); b=np.cross(t,a); G=[]
        # mandelformad nagel: går en bit utanför fingertoppen
        for s,w,ut in(((-.95,.50,.74),(-.5,.62,.88),(0,.64,.90),(.42,.60,.80),(.68,.42,.62)) if TJ else ((-1.05,.60,.80),(-.35,.68,.88),(.35,.60,.80),(.95,.40,.60),(1.45,.10,.42))):
            for x in(-1,-.5,0,.5,1): G.append(c+t*s*r+a*r*(ut-.34*x*x*w)+b*x*w*r)
        G=A(G); F_=[]
        for k in range(4):
            for j in range(4): q=k*5+j; F_+=[[q,q+1,q+6],[q,q+6,q+5]]
        F_=A(F_)
        if normaler(G,F_).mean(0)@a<0: F_=F_[:,::-1]
        m=len(G); P2=np.vstack([G+a*.07,G-a*.05]); F2=np.vstack([F_,F_[:,::-1]+m]); stycke(namn,P2*SKAL,F2,NAGR,1)
TUMB=dict(ha=A([-.75,0,-.65]),ci=A([-.75,0,-.65]),gr=A([-.6,.75,.1]),kn=A([-.2,-.35,1.]),pe=A([-.2,-.35,1.]),fi=A([-.2,-.35,1.]),grepp=A([-.9,0,-.3]))
OPP=[(-.7,-.9,.35,.62),(-1.35,-2.0,.72,.66),(-1.98,-3.05,.95,.57),(-2.30,-3.85,1.05,.53),(-2.45,-4.6,1.12,.50),(-2.44,-5.25,1.22,.34)]
KNUT=[(-.7,-.9,.40,.62),(-1.45,-2.1,1.0,.66),(-1.75,-3.15,1.75,.56),(-1.25,-4.0,2.40,.53),(-.45,-4.45,2.62,.48),(.15,-4.62,2.62,.34)]
# runt en ratt eller ett skaft: mitten i (y -5.2, z 1.9), där spelet lägger det hon håller i
GRIP=[(-.7,-.9,.40,.62),(-1.35,-2.0,.95,.66),(-1.35,-2.75,1.95,.57),(-1.0,-3.0,2.95,.53),(-.65,-3.45,3.65,.48),(-.45,-4.05,4.05,.33)]
NAV=[78,92,58]
# Roffes tumme är kort och tjock. ci: ciggen mellan pek- och långfingret, de andra två böjda in mot handflatan (gfx.js lägger ciggen där)
TUMR=[(-.7,-.9,.35,.66),(-1.35,-1.9,.74,.71),(-1.86,-2.75,1.0,.64),(-2.06,-3.4,1.16,.61),(-2.1,-3.9,1.32,.57),(-2.02,-4.3,1.5,.42)]
if ROF: hand_('ha',[[16,24,14],[18,26,15],[20,28,16],[23,31,18]],TUMR,(-2.5,-.8,.8,2.8),1300); hand_('ci',[[10,20,14],[14,24,16],[46,62,36],[52,66,38]],TUMR,(-11,5,2,3),1300)
else: hand_('ha',[[7,13,8],[11,16,10],[15,20,12],[19,25,14]],OPP)
if not ROF: hand_('gr',[[28,50,40],[28,48,38],[29,50,40],[33,60,46]],GRIP,(-2,-.5,.5,2))
if not ROF: hand_('kn',[NAV]*4,KNUT,(0,0,0,0)); hand_('pe',[[3,6,4],NAV,NAV,NAV],KNUT,(0,0,0,0)); hand_('fi',[NAV,[3,6,4],NAV,NAV],KNUT,(0,0,0,0))
if KARL: hand_('grepp',[[58,34,14],[60,34,14],[61,35,15],[64,38,18]],[(-.7,-.9,.35,.62),(-1.4,-2.0,.60,.66),(-2.05,-2.9,.80,.57),(-2.45,-3.7,1.15,.53),(-2.6,-4.35,1.65,.50),(-2.6,-4.8,2.1,.36)],(-4,-1,1.5,5))
# handleden: från ärmen ut till kulan i leden, samma bredd som handens början
if not TJ:
    p,f=voxel([ror([(0,-15.5,.1,1.9),(0,-18,.05,1.5),(0,-20,0,1.22),(0,-21,0,1.18)],14,18),ell((0,-21,0),(1.2,1.16,1.14),16,12)],.16,4); stycke('led',*glesa(p,f,260),HUDM,1)
    # underarmen: ärmen smalnar ända ner till handleden, med en smal manschett
    p,f=voxel([ror([(0,1.5,0,3.3),(0,-4,0,3.8),(0,-10,.5,3.5),(0,-15,.25,2.6),(0,-18.6,0,1.95)],18,20)],.45,4); stycke('under',*glesa(p,f,320),SKJ,3.3)
    p,f=voxel([ror([(0,-16.6,.1,2.35),(0,-19.0,0,2.12)],6,18,runda=(.25,.25))],.28,3); stycke('under',*glesa(p,f,170),SKJ*1.35,3.3)
    N_=22; P=[];F=[]
    for y,r in((-16.9,2.44),(-17.35,2.42)): P+=[(math.sin(a)*r,y,.08+math.cos(a)*r) for a in np.arange(N_)/N_*2*math.pi]
    for j in range(N_): k=(j+1)%N_; F+=[[j,j+N_,k],[k,j+N_,k+N_]]
    P=A(P);F=A(F)
    if (normaler(P,F)*P*A([1,0,1])).sum()<0: F=F[:,::-1]
    stycke('under',P,F,KROMM,3.3)
def uppstall(satt):
    for k,x in(('ha',0),('gr',9),('kn',18),('grepp' if KARL else 'pe',27)):
        satt(k,k,(x,0,0),vr=(0,0,0)); satt(k,k+'2',(x,-13,0),vr=(0,math.pi,0))
BILDER={'hel':((13.5,-10,0),70,0.,4,50),'snett':((3.5,-3,0),26,-.7,18,50)}
# ---------- Roffes händer om Gamla Bettan, efter ägarens bild: korta tjocka fingrar som ligger runt träet ----------
# av: högerhanden om pistolgreppet med pekfingret på avtryckaren. pu: vänsterhanden under pumpen. Mitten av det han håller ligger i GREPPM (gfx.js): av (y -5.0, z 2.9, radie 1.5), pu (y -5.3, z 3.25, radie 1.75)
def gripp_(namn,cy,cz,R,slut,tum,pek=None,rf=(1.10,1.14,1.12,1.03),antal=1900):
    XF=A([-3.0,-1.02,.98,2.9]); L=[]
    for p,f in (platt_(ror([(0,1.2,0,1.16),(0,.5,0,1.17),(0,-.3,0,HLED[2]),(0,-1.1,0,HLED[3]),(0,-1.9,.0,HLED[4]),(0,-2.9,0,HLED[5])],16,18,1.)),ell((0,-2.5,.02),(1.52,1.75,.74),18,12),ell((0,-3.55,-.06),(2.0,1.75,.80),20,14),ell((0,-4.25,-.02),(1.98,1.0,.70),20,12),ell((-1.0,-2.35,.36),(.82,1.55,.62),14,10),ell((1.12,-2.7,.30),(.66,1.6,.54),14,10)): L.append((p*SKAL,f))
    top=[]
    for i in range(4):
        x,r=XF[i],rf[i]
        if pek and i==0: K=[(x*.95,-4.3,.15,1.0),*pek]   # fingrarna börjar vid knogen: går åsarna ända till handleden ser de dubbelt så långa ut (ägaren)
        else:
            K=[(x*.95,-4.3,.15,1.0)]; q=R+r*.97
            for a in np.linspace(14,slut[i],9):
                b=math.radians(a); k=1+.07*math.exp(-((a-62)/20)**2)+.05*math.exp(-((a-128)/18)**2); u=(a-14)/(slut[i]-14); K.append((x*(1-.03*u),cy-q*k*math.sin(b),cz-q*k*math.cos(b),r*(1.02-.14*u**3)))
        C=kurva(K,34); L.append(ror(C,0,14)); d=C[-1][:3]-C[-3][:3]; top.append((C[-1],d/np.linalg.norm(d),i,r))
    C=kurva(tum,20); L.append(ror(C,0,14)); d=C[-1][:3]-C[-3][:3]; top.append((C[-1],d/np.linalg.norm(d),4,C[-1][3]))
    p,f=voxel(L,.17,3,.5); n=normaler(p,f); dd=np.zeros(len(p))
    for i in range(4): dd+=bula(p,(XF[i],-5.0,-1.15),(.75,.6,.8),.26)
    p=p+n*dd[:,None]; p,f=glesa(p,f,antal); M=A([cy,cz])
    def fa_(P):
        h=np.broadcast_to(HUDM,(len(P),3)).copy()
        for e,_,_,_ in top: h=mix(h,HUDM*A([1.,.84,.80]),.55*sm(1.7,.3,np.linalg.norm(P-e[:3],axis=1)))
        for i in range(4): h=mix(h,HUDM*A([1.,.88,.84]),.4*sm(1.1,.2,np.linalg.norm(P-A([XF[i],-5.2,-1.0]),axis=1)))
        # skuggan mellan fingrarna, så att de skiljs åt som i bilden
        for i in range(1 if pek else 0,3): h=h*(1-.52*sm(.30,.04,np.abs(P[:,0]-(XF[i]+XF[i+1])/2))*sm(-5.3,-5.9,P[:,1]))[:,None]
        return h
    stycke(namn,p,f,fa_,1)
    for e,t,i,r in top:
        ut=e[:3]-A([e[0],cy,cz]) if not(pek and i==0) else A([0,-.5,-1.]) ; a=ut-t*(ut@t); a/=np.linalg.norm(a); b=np.cross(t,a); G=[]
        for s,w,u_ in((-.95,.50,.80),(-.5,.62,.93),(0,.64,.95),(.42,.60,.86),(.68,.42,.66)):
            for x in(-1,-.5,0,.5,1): G.append(e[:3]+t*s*r+a*r*(u_-.30*x*x*w)+b*x*w*r)
        G=A(G); F_=A([q for k in range(4) for j in range(4) for q in([k*5+j,k*5+j+1,k*5+j+6],[k*5+j,k*5+j+6,k*5+j+5])])
        if normaler(G,F_).mean(0)@a<0: F_=F_[:,::-1]
        stycke(namn,np.vstack([G+a*.08,G-a*.06]),np.vstack([F_,F_[:,::-1]+25]),NAGR,1)
if ROF:
    gripp_('av',-5.0,2.9,1.5,(0,150,146,138),[(-1.3,-1.0,.6,1.30),(-2.7,-1.7,1.6,1.36),(-3.3,-2.2,3.1,1.27),(-3.4,-3.1,4.5,1.20),(-3.3,-4.3,5.1,1.0)],pek=[(-3.15,-5.2,.0,1.16),(-3.5,-6.5,.1,1.15),(-3.75,-7.4,.7,1.12),(-3.85,-7.85,1.7,1.08),(-3.85,-7.6,2.7,.92)])
    gripp_('pu',-5.0,3.2,1.75,(104,110,108,98),[(-1.3,-1.0,.6,1.32),(-2.8,-1.7,1.5,1.38),(-3.7,-1.95,2.6,1.30),(-4.4,-2.1,3.6,1.24),(-4.8,-2.5,4.4,1.02)])
    # den knutna handen och den pekande: samma bygge, fingrarna hoprullade mot handflatan och tummen tvärs över dem
    KNT=[(-1.3,-1.0,.6,1.32),(-3.0,-2.1,1.7,1.38),(-3.3,-3.2,3.2,1.28),(-2.2,-4.1,4.35,1.2),(-.5,-4.5,4.7,1.02)]
    gripp_('kn',-5.2,1.5,.42,(222,224,222,216),KNT,antal=1700)
    gripp_('pe',-5.2,1.5,.42,(0,224,222,216),KNT,pek=[(-3.1,-5.6,-.1,1.16),(-3.15,-7.1,-.1,1.13),(-3.15,-8.6,0,1.08),(-3.1,-9.6,.15,.92)],antal=1700)
