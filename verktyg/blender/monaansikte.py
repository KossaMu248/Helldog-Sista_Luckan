# Monas ansikte i delar: ögon, ögonlock, fransar, bryn, läppar och tänder. Läses in av land.py och används av src/monaansikte.js.
# Delar som rör sig finns i flera lägen med exakt samma punkter i samma ordning (mona_lock och mona_lockS), så att spelet kan gå mellan dem. Glesa dem därför aldrig.
OGE=A([3.05,.92]); OGR=3.25; OGUT=.72                                                             # ögats mitt på ansiktet, radie och hur mycket det buktar ut
def ogonhal(P):
    """ögonhålorna: skinnet trycks in där ögat sitter"""
    k=np.abs(P[:,0]); d=np.hypot((k-OGE[0])/2.2,(P[:,1]-OGE[1])/1.5); P=P.copy(); P[:,2]-=3.2*sm(1.05,.8,d)*(P[:,2]>3); return P
def nat_(R):
    """öppet rutnät av punkter R[rad][kolumn]"""
    R=A(R); n,m=R.shape[:2]; F=[]
    for i in range(n-1):
        for j in range(m-1): a=i*m+j; F+=[[a,a+1,a+m+1],[a,a+m+1,a+m]]
    return R.reshape(-1,3),A(F)
def utat(P,F,c=(0,0,0)):
    n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); return F if np.einsum('ij,ij->i',n,P[F].mean(1)-A(c)).sum()>0 else F[:,::-1]
def monadelar(n,sp,Y):
    S=lambda x,y:Y.ra((x,y,40),(0,0,-1))[2]; hud=hx(sp['skin']); SV=A([.055,.035,.045]); PLOM=A([.33,.15,.20]); PLJUS=A([.55,.32,.31]); LP=A([.69,.06,.10]);
    zc=S(*OGE)-OGR+OGUT
    # ---------- ögat: rena ringar, framsidan +z. Mitten är (0,0,0) ----------
    gr=hx(sp['eye']); N_=40
    def band(a0,a1,farg,k=3):
        R=[[A([math.sin(t)*math.cos(v),math.sin(t)*math.sin(v),math.cos(t)])*OGR*(1-.5*float(sm(.84,1.15,A(t)))) for v in np.arange(N_)/N_*6.2832] for t in np.linspace(a0,a1,k)]; P,F=varv(R); stycke('mona_oga',P,utat(P,F),farg,.3)
    iris=lambda P:np.where((P[:,1]<-.12-.25*np.abs(P[:,0]))[:,None],gr*1.55,gr*.95)*np.where((np.sin(np.arctan2(P[:,1],P[:,0])*11)>.55)[:,None],.72,1)
    band(.002,.185,SV*.6); band(.185,.425,iris,5); band(.425,.495,gr*.28); band(.495,1.15,A([.93,.89,.80]),6)
    # ---------- ögonlocken ----------
    AZ=.83                                                                                       # mungipa till ögonvrå i vinkel
    horn=lambda u:-.055+.115*u                                                                   # yttre ögonvrån högre: kattöga
    form=lambda u:np.clip(1-abs(u)**2.3,0,1)**.8
    ned=lambda u:horn(u)-.28*form(u)*(1+.18*u)
    def over(u,s): o=horn(u)+.57*form(u)*(1+.18*u); return o*(1-s)+(ned(u)+.02)*s                # s 0 öppet, 1 stängt
    pk=lambda u,e,r:A([math.sin(u*AZ)*math.cos(e),math.sin(e),math.cos(u*AZ)*math.cos(e)])*r
    U=np.linspace(-1.5,1.5,33)
    for s,d in((0,'mona_lock'),(1,'mona_lockS')):
        e0=[over(u,s) for u in U]; tj=[.40*(.45+.65*min(1,max(0,(u+1)/1.5)))*(1 if abs(u)<1.12 else 0) for u in U]                                              # tjock svart kant som växer utåt
        P,F=nat_([[pk(u,e-.01,OGR-.02) for u,e in zip(U,e0)],[pk(u,e-.015,OGR+.25) for u,e in zip(U,e0)],[pk(u,e+t*.42,OGR+.27) for u,e,t in zip(U,e0,tj)]]); stycke(d,P,utat(P,F),SV,.3)
        topp=[horn(u)+1.05 for u in U]; P,F=nat_([[pk(u,e+t*.42+(b-e-t*.42)*v,OGR+.26-.10*v) for u,e,t,b in zip(U,e0,tj,topp)] for v in(0,.12,.3,.5,.72,1)]); stycke(d,P,utat(P,F),lambda P:mix(PLOM,PLJUS,(P[:,1]>1.5)*1.),1.2)
        # vingen: från ögonvrån ut mot tinningen
        q=[pk(.5,over(.5,s)+.03,OGR+.3),pk(.86,over(.86,s)+.03,OGR+.34),None,None]
        for i,(x,y,l) in enumerate(((5.35,1.75-.35*s,.26),(6.2,2.35-.55*s,.2))): q[2+i]=A([x-OGE[0],y-OGE[1],S(x,y)+l-zc])
        P,F=ror([(*p,r) for p,r in zip(q,(.20,.40,.30,.02))],9,6,.45,(0,.2,1)); stycke(d,P,F,SV,.3)
        # fransarna: längst vid yttre ögonvrån, böjda uppåt. När hon blundar pekar de ner och ut
        for i,u in enumerate((-.62,-.34,-.06,.2,.44,.66,.86)):
            e=over(u,s)+.02; l=(.62,.74,.86,1.0,1.18,1.34,1.3)[i]; b=pk(u,e,OGR+.24); ut=pk(u,e,1); sid=A([.28+.62*max(0,u)+.3*u,0,0]); upp=A([0,1.,0])*(1 if not s else -.75); m=b+(ut*.62+sid*.45+upp*.28)*l; t=b+(ut*.72+sid*1.0+upp*1.0)*l
            P,F=ror([(*b,.15),(*m,.12),(*t,.015)],6,5,.7); stycke(d,P,F,SV,.3)
    P,F=nat_([[pk(u,ned(u),OGR-.02) for u in U],[pk(u,ned(u)-.005,OGR+.13) for u in U]]); stycke('mona_undre',P,utat(P,F),A([.45,.19,.20]),.3)
    def kind_(u,v):                                                                              # undre locket: från kanten på ögat ner till kinden, utan påse
        a=pk(u,ned(u)-.005,OGR+.13); e=ned(u)-.005-.62*v*(.75+.25*max(0,1-abs(u/1.3)**2)); b=pk(u,e,OGR); x,y=b[0]*(1+.10*v),b[1]; s=S(OGE[0]+x,OGE[1]+y)-zc; k=sm(0,1,A(v)); z=a[2]*(1-k)+(s+.05)*k; r2=OGR**2-x*x-y*y; return A([x,y,max(z,(math.sqrt(r2)+.05) if r2>0 else -9)])
    P,F=nat_([[kind_(u,v) for u in U] for v in(0,.18,.38,.6,.8,1)]); stycke('mona_undre',P,utat(P,F),lambda P:mix(hud*.97,hud*.97,P[:,0]*0),1.2)
    for i,u in enumerate((.3,.52,.74)): b=pk(u,ned(u)-.01,OGR+.14); stycke('mona_undre',*ror([(*b,.09),(*(b+pk(u,-.2,.16)+A([.10,-.08,0])),.055),(*(b+pk(u,-.3,.24)+A([.24,-.24,0])),.01)],5,4,.7),SV,.3)
    c=A([OGE[0],OGE[1],zc]); stycke('mona_pos',A([c,c+A([1,0,0]),c+A([0,1,0])]),A([[0,1,2]]),SV,.3)                # ögats plats: första punkten läses av spelet
    # ---------- brynen: välvda, tunnare utåt, ligger på skinnet i alla lägen ----------
    for d,K in(('mona_bryn',((1.55,3.55),(2.6,3.95),(4.1,4.45),(5.5,4.05),(6.8,3.0))),('mona_brynU',((1.6,4.1),(2.7,4.95),(4.2,5.6),(5.6,5.05),(6.9,3.8))),('mona_brynA',((1.15,2.15),(2.4,3.0),(4.0,3.95),(5.5,3.9),(6.75,3.1)))):
        C=kurva(K,15); R=[]
        for i,(x,y) in enumerate(C):
            t=i/14; x0,y0=C[max(i-1,0)]; x1,y1=C[min(i+1,14)]; T=A([x1-x0,y1-y0]); T/=np.linalg.norm(T); W_=A([-T[1],T[0]]); h=np.interp(t,[0,.14,.45,.75,1],[.14,.36,.37,.23,.02]); r=[]
            for w,l in((-1,-.12),(-.8,.26),(0,.42),(.8,.26),(1,-.12)): px,py=x+W_[0]*w*h,y+W_[1]*w*h; q_=A([px,py,S(px,py)]); r.append(q_+Y.nara(q_)[1]*(l*(.35+.65*min(1,h/.3))+.07))
            R.append(r)
        P,F=nat_(R); stycke(d,P,utat(P,F,(4,3.5,0)),hx(sp['hair'])*.42,.3)
    # ---------- läpparna: en ring runt munnen, från svalget ut över läppen. lägena har samma punkter ----------
    MY=-6.15; n_=56
    def lappar(d,b,v,h,iu,il,U_,L_,ful,zx=0,bage=1.):
        """b halva bredden, v/h mungiporna i höjdled, iu/il öppningen, U_/L_ läpparnas höjd, ful hur fylliga, zx fram"""
        yc=lambda x:(v*(1-x/b)+h*(1+x/b))/2*abs(x/b)**1.7
        amor=lambda x:1-.24*bage*math.exp(-(x/.34)**2)+.12*bage*math.exp(-((abs(x)-.62)/.34)**2)
        def rad(k,inat=0):
            r=[]
            for i in range(n_):
                a=i/n_*6.2832; c,s=math.cos(a),math.sin(a); x=b*math.copysign(abs(c)**.9,c); e=max(0,1-abs(x/b)**2.2); y0=MY+yc(x)
                if s>=0: yi=y0+iu*e**.7; yo=yi+U_*amor(x)*e**.62+.05
                else: yi=y0+il*e**.7; yo=yi-L_*e**.55*(1-.10*math.exp(-(x/.5)**2))-.05
                if inat: f=inat; r.append([x*f,MY+(yi-MY)*f,0,-.1+.35*(f>.95)+zx*.5]); continue
                fy=ful*(.35+.65*e)*(1.15 if s<0 else .92); hh={0:.32,.16:.72,.38:1.,.62:.92,.84:.5,1:-.06}[k]; r.append([x*(1+.04*k)+math.copysign(.10*k*(1-e),x),yi+(yo-yi)*k,0,hh*fy+zx*(1-k*.75)])
            return [[x,y,S(x,y)+l] for x,y,_,l in r]
        M=A([.17,.035,.05]); P,F=varv([rad(0,.02),rad(0,.5),rad(0,.97)]); stycke(d,P,utat(P,F,(0,MY,-30)),lambda P:np.where((P[:,1]<MY+il*.45)[:,None],A([.47,.13,.15]),M),.3)
        R=[rad(0,1.)]+[rad(k) for k in(0,.16,.38,.62,.84,1)]; P,F=varv(R); m=n_
        def fa(P):
            C=np.broadcast_to(LP,(len(P),3)).copy(); i=np.arange(len(P)); rd,a=i//m,(i%m)/m*6.2832; C[(np.sin(a)>=0)]*=.74; C[rd<=1]*=.55; g=(rd>=3)&(rd<=4)&(np.sin(a)<-.5)&(np.abs(P[:,0]+.35)<.62); C[g]=mix(LP,A([1.,.70,.66]),.42); return C
        stycke(d,P,utat(P,F,(0,MY,-30)),fa,1.2)
    lappar('mona_lapp', 2.32,.10,.92,.02,-.02,1.16,1.42,1.05)
    lappar('mona_lappO',2.08,.08,.42,.42,-1.15,1.02,1.22,1.0,.15)
    lappar('mona_lappG',2.75,.62,.98,.22,-.50,.90,1.12,.9)
    lappar('mona_lappS',2.15,-.34,-.30,.02,-.02,1.0,1.2,1.0)
    lappar('mona_lappP',1.28,.0,.04,.13,-.20,1.05,1.12,1.25,.75,1.25)
    # tänderna: en vit båge bakom överläppen
    X=np.linspace(-1.7,1.7,19); P,F=nat_([[[x,MY+.75-.02,S(x,MY)+.10] for x in X],[[x,MY+.02-.10*(abs(math.sin(x*3.3))<.16)+.10*abs(x/1.7)**2,S(x,MY)+.17] for x in X]]); stycke('mona_tand',P,utat(P,F,(0,MY,-30)),A([.93,.89,.80]),.3)
