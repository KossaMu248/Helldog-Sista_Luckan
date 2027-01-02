# Det som står i trädgårdarna i Stora Kyrkbyn i slut A (storby.js, TRADEL): fikabordet, trädgårdsstolen, långbordet med hela middagen, hammocken, grillen, vedhögen med huggkubben och midsommarstången.
# Läses in av bygg.py. Sitsarna är 28,6 höga (som bänken vid hållplatsen), bordsskivorna 51. Marken på y 0, framsidan mot +z.
_sy=open(f'{HAR}/syssla.py',encoding='utf-8').read(); exec(compile(_sy[:_sy.index("if vill('tva'):")],f'{HAR}/syssla.py','exec')); exec(compile(_sy[_sy.index('def fl_korg'):_sy.index("TY=[[")],f'{HAR}/syssla.py','exec')); exec(compile(_sy[_sy.index('def potatis'):_sy.index("if vill('korg')")],f'{HAR}/syssla.py','exec'))
PORS=A([.90,.89,.84]); BLA=A([.20,.32,.52]); VITM=A([.86,.84,.77]); SILV=A([.66,.68,.69])
def fjall(P,a=VITM,b=TRA,g=.62,s=.35,seed=1): return np.clip(mix(a*(1+.05*rng.normal(0,1,(len(P),1))),b,.85*sm(g,g+.3,brus(P,s,seed)+.25*brus(P,s*4,seed+3))),0,1)
def tallrik(d,x,y,z,r=6.4,rand=BLA):
    svarv(d,(x,y,z),[(0,.2),(r*.55,.2),(r*.66,.5),(r*.98,1.3),(r,1.6),(r*.94,1.6),(r*.62,.9),(0,.75)],lambda P:mix(PORS*np.ones((len(P),1)),rand,1.*((np.hypot(P[:,0]-x,P[:,2]-z)>r*.86)&(P[:,1]>y+.9))),20)
def kopp(d,x,y,z,fa=PORS,kaffe=1):
    svarv(d,(x,y,z),[(0,.3),(3.3,.3),(4.3,.9),(4.2,1.2),(2.2,.7),(1.5,.8),(1.7,1.4),(2.7,2.8),(3.,5.1),(2.75,5.1),(2.5,4.3)],fa,16)
    if kaffe: svarv(d,(x,y,z),[(2.55,4.3),(2.55,4.35),(0,4.35)],A([.17,.085,.04]),14)
    rep(d,[(x+2.7,y+4.4,z,.38),(x+4.5,y+4.1,z,.4),(x+4.3,y+2.5,z,.4),(x+2.4,y+2.2,z,.38)],fa,9,5)
def flaska(d,x,y,z,fa,et,h=17,r=2.3): svarv(d,(x,y,z),[(0,0),(r,0),(r*1.05,.5),(r*1.05,h*.52),(r*.9,h*.62),(r*.42,h*.76),(r*.36,h*.95),(r*.5,h*.95),(r*.5,h),(0,h)],lambda P:mix(fa*np.ones((len(P),1)),et,1.*((P[:,1]>y+h*.16)&(P[:,1]<y+h*.44))),14)
def ljus(d,x,y,z,h=9): svarv(d,(x,y,z),[(0,0),(3.4,0),(3.4,.6),(1,1.1),(1,2),(1.5,2.3),(1.5,2.9),(.95,2.9),(.95,2.9+h),(0,3.1+h)],lambda P:mix(A([.72,.56,.24])*np.ones((len(P),1)),A([.95,.92,.82]),1.*(P[:,1]>y+2.95)),12); stycke(d,*ell((x,y+4.8+h,z),(.75,1.9,.75),9,7),A([1.,.80,.36]),.3)
def blomvas(d,x,y,z,s=1.,f=([.86,.84,.78],[.72,.52,.74],[.80,.28,.24],[.88,.70,.22]),n=17):
    svarv(d,(x,y,z),[(0,0),(2.6*s,0),(3.6*s,3*s),(2.7*s,7*s),(2.2*s,8*s),(2.7*s,9*s),(2.2*s,9*s)],A([.52,.64,.66]),14)
    for i in range(n): a=i*2.4; r=(.5+math.sqrt(i)*1.5)*s; h=slump(13,19)*s-r*.35; px,pz=x+math.cos(a)*r,z+math.sin(a)*r; rep(d,[(x,y+7*s,z,.3),(x+math.cos(a)*r*.6,y+h*.7,z+math.sin(a)*r*.6,.26),(px,y+h,pz,.22)],A([.27,.38,.17]),5,4); stycke(d,*ell((px,y+h+.4,pz),(1.7*s,1.1*s,1.7*s),8,5),np.clip(A(f[i%len(f)])*slump(.85,1.1),0,1),.3)
    for i in range(9): a=i*1.7; stycke(d,*ell((x+math.cos(a)*3.4*s,y+10*s+slump(0,2),z+math.sin(a)*3.4*s),(2.4*s,.5,1.2*s),7,4),A([.26,.38,.17])*slump(.8,1.2),.3)
def bulle(d,x,y,z):
    p,f=ell((x,y+1.2,z),(2.7,1.7,2.7),14,9); a=np.arctan2(p[:,2]-z,p[:,0]-x); r=np.hypot(p[:,0]-x,p[:,2]-z); q=np.sin(r*3.6-a); p[:,1]+=.34*q*(p[:,1]>y+1.2); stycke(d,p,f,np.clip(mix(A([.66,.40,.17]),A([.36,.18,.07]),1.*(q<-.35))*(1+.06*rng.normal(0,1,(len(p),1))),0,1),.3)
def bordsduk(d,w,dj,y,fall,f,fro,rund=0,n=(60,26)):
    """duk över en skiva: platt ovanpå, veck i det som hänger"""
    P=[];Q=[];U=np.linspace(-1,1,n[0]);V=np.linspace(-1,1,n[1])
    for v in V:
        for u in U:
            if rund: q=max(abs(u),abs(v)); a=math.atan2(v,u); r=q*(w+fall); k=max(0,r-w); rr=min(r,w)+.07*k+(.9+.075*k)*math.sin(a*11+fro)*min(1,k/4); P.append((math.cos(a)*rr,y-k*.99,math.sin(a)*rr)); Q.append((math.cos(a)*r,math.sin(a)*r))
            else:
                X,Z=u*(w+fall),v*(dj+fall); kx,kz=max(0,abs(X)-w),max(0,abs(Z)-dj); k=max(kx,kz); ve=(.5+.07*k)*min(1,k/3); P.append((math.copysign(min(abs(X),w)+(.10*kx+ve*math.sin(Z*.55+fro)*(kx>0)),X),y-k,math.copysign(min(abs(Z),dj)+(.10*kz+ve*math.sin(X*.42+fro)*(kz>0)),Z))); Q.append((X,Z))
    F=[]
    for j in range(n[1]-1):
        for i in range(n[0]-1): a=j*n[0]+i; F+=[[a,a+n[0],a+1],[a+1,a+n[0],a+n[0]+1]]
    P,F=A(P,float),A(F); stycke(d,P,F,np.clip(f(A(Q,float))*(1+.025*rng.normal(0,1,(len(P),1))),0,1),.3)
def sits(d,x0,x1,z,bred,mal,ben=4,y=28.6):
    for i in range(3): brada(d,((x0+x1)/2,y-1.1,z+(i-1)*bred/3),(x1-x0,2.2,bred/3-.7),TRA,slit=.5,mal=mal)
    for i in range(ben):
        x=x0+10+(x1-x0-20)*i/(ben-1)
        for s in(-1,1): brada(d,(x,y/2-1,z+s*bred*.30),(3.4,y-2,3.4),TRA*.9,rot=(s*-.10,0,0),slit=.4,mal=mal)
        brada(d,(x,y-4,z),(3,3,bred*.8),TRA*.85,slit=.3)
if vill('fika'):
    svarv('fika',(0,0,0),[(0,0),(3,0),(2.4,6),(2.6,44),(5,49),(0,49)],lambda P:fjall(P),12)
    for i in range(3): a=i*2.0944+.5; rep('fika',[(0,9,0,1.5),(math.cos(a)*10,6,math.sin(a)*10,1.4),(math.cos(a)*19,1,math.sin(a)*19,1.5)],VITM,10,7)
    svarv('fika',(0,49,0),[(0,0),(31,0),(31,1.4),(0,1.4)],VITM,30)
    bordsduk('fika',31,31,51,15,lambda Q:mix(A([.89,.87,.80])*np.ones((len(Q),1)),A([.66,.17,.14]),.62*((np.mod(Q[:,0]+60,8)<4)*.5+(np.mod(Q[:,1]+60,8)<4)*.5)[:]),3,rund=1,n=(54,54))
    for a in(.5,2.6,4.7): kopp('fika',math.cos(a)*21,51,math.sin(a)*21,PORS if a<4 else A([.55,.68,.72])); tallrik('fika',math.cos(a+.62)*22,51,math.sin(a+.62)*22,4.8)
    # kaffepannan av emalj, bullfatet, tårtan och gräddkannan
    svarv('fika',(-6,51,-7),[(0,0),(6.4,0),(6.6,.8),(5.4,9),(4.2,13.4),(4.6,13.8),(4.4,14.4),(1.6,16.4),(.7,16.8),(1.1,17.8),(0,18.6)],lambda P:mix(A([.16,.28,.44])*np.ones((len(P),1)),A([.08,.09,.10]),.8*sm(.7,1,brus(P,.8))),22); rep('fika',[(-11.4,55,-9,1.5),(-15.4,60,-10.6,1.),(-17,64,-11.3,.8)],A([.16,.28,.44]),10,8); rep('fika',[(-1.6,64,-5.3,.7),(4.6,63.6,-3,.8),(5.4,57,-2.7,.8),(.2,54,-4.6,.7)],A([.10,.12,.14]),12,7)
    tallrik('fika',9,51,-9,9.4,A([.72,.24,.22])); [bulle('fika',9+math.cos(i*1.26)*4.9,52.2,-9+math.sin(i*1.26)*4.9) for i in range(5)]; bulle('fika',9,54.6,-9)
    svarv('fika',(2,51,10),[(0,0),(3,0),(3,1),(1.6,1.6),(1.6,4),(8.6,4.6),(8.8,5.2),(0,5.2)],PORS,20); svarv('fika',(2,56.2,10),[(0,0),(7,0),(7,2),(6.7,2.2),(7,2.5),(7,4.6),(6.4,5.2),(0,5.3)],lambda P:mix(A([.95,.92,.85])*np.ones((len(P),1)),A([.78,.62,.34]),1.*(np.abs(P[:,1]-58.3)<.45)),24)
    for i in range(9): a=i*.698; stycke('fika',*ell((2+math.cos(a)*5.1,62.2,10+math.sin(a)*5.1),(1.25,1.15,1.25),9,6),A([.74,.10,.09]),3.3)
    blomvas('fika',-1,51,1.5,.62,n=12)
if vill('stol'):
    M_=A([.84,.83,.76])
    for s in(-1,1):
        brada('stol',(s*11.4,13.6,10.5),(2.8,27,2.8),TRA,slit=.5,mal=M_,rot=(-.07,0,s*.04)); brada('stol',(s*11,34,-11.4),(2.8,68,2.8),TRA,slit=.5,mal=M_,rot=(-.12,0,0)); brada('stol',(s*11.6,25,0),(2.4,3.4,22),TRA,slit=.4,mal=M_); brada('stol',(s*12.6,43,0),(3.2,2,24),TRA,slit=.6,mal=M_); brada('stol',(s*12,35,10.4),(2.2,15,2.2),TRA,slit=.4,mal=M_)
    for i in range(5): brada('stol',(0,27.5,-9+i*4.9),(25,2.1,4.3),TRA,slit=.5,mal=M_)
    for i in range(4): brada('stol',(-7.5+i*5,49,-13.5),(3.4,30,1.5),TRA,slit=.5,mal=M_,rot=(-.12,0,0))
    brada('stol',(0,65,-15.4),(25.4,5.4,2.2),TRA,slit=.5,mal=M_,rot=(-.12,0,0)); brada('stol',(0,13,-9.4),(22,2.4,1.8),TRA,slit=.4,mal=M_)
if vill('bord'):
    for x in(-136,-46,46,136):
        for s in(-1,1): brada('bord',(x,24.5,s*17),(4.4,50,4.4),TRA*.9,rot=(s*-.16,0,0),slit=.4)
        brada('bord',(x,26,0),(3.4,4,34),TRA*.8,slit=.4)
    for i in range(5): brada('bord',(0,49,-26+i*13),(316,2.6,12.4),TRA,slit=.5)
    bordsduk('bord',159,33,51,13,lambda Q:mix(A([.91,.89,.83])*np.ones((len(Q),1)),A([.28,.40,.58]),1.*((np.abs(np.abs(Q[:,1])-42.5)<1)|(np.abs(np.abs(Q[:,1])-40)<.4)|(np.abs(np.abs(Q[:,0])-168.5)<1))),1,n=(150,30))
    for s in(-1,1): sits('bord',-156,156,s*56,15,A([.24,.34,.27]),5)
    R_=np.random.default_rng(8)
    for i in range(6):
        for s in(-1,1):
            x=-130+i*52; tallrik('bord',x,51,s*22,7.2)
            if (i+s)%3: [potatis('bord',(x-2+k*3.4,53.4,s*22+R_.uniform(-2,2)),1.9,i*3+k) for k in range(2)]; stycke('bord',*ell((x+1.6,53,s*22-3.4),(3.6,.9,1.6),9,6,),A([.72,.74,.72]),3.3)
            for o,l in((-9,9),(9,10)): brada('bord',(x+o,51.5,s*22),(.9,.4,l),SILV,slit=0,tal=1.2); stycke('bord',*ell((x+o,51.6,s*22-s*l*.55),(.9,.4,2),8,5),SILV,3.3)
            svarv('bord',(x+11,51,s*12),[(0,0),(1.9,0),(2.2,6.4),(1.9,6.4),(1.7,4.6),(0,4.6)],A([.80,.72,.44]) if i%2 else A([.72,.80,.82]),12)
    for x,k in((-104,0),(-20,1),(66,2)):
        svarv('bord',(x,51,-1),[(0,0),(6,0),(10.4,5.6),(10.8,6.4),(10,6.4),(6,2.4),(0,2.2)],PORS if k!=1 else A([.30,.42,.52]),22)
        if k!=2: [potatis('bord',(x+math.cos(i*2.4)*1.9*math.sqrt(i),55+2.6*(1-i/16),-1+math.sin(i*2.4)*1.9*math.sqrt(i)),2.5,i+k*40) for i in range(15)]; [stycke('bord',*ell((x+math.cos(i*1.9)*5,58.6,-1+math.sin(i*1.9)*5),(1.6,.4,.5),6,4),A([.30,.44,.17]),.3) for i in range(12)]
        else: [stycke('bord',*ell((x+math.cos(i*2.4)*2*math.sqrt(i),54.5+slump(0,3),-1+math.sin(i*2.4)*2*math.sqrt(i)),(2.4,1.3,2.1),8,5),A([.74,.11,.09])*slump(.85,1.15),3.3) for i in range(18)]
    svarv('bord',(-62,51,2),[(0,0),(9,0),(9.4,.8),(0,.8)],FLAT,20); svarv('bord',(-62,51.8,2),[(0,0),(6.6,0),(7.4,2),(6.6,5),(3,6.6),(0,6.9)],lambda P:np.clip(mix(A([.44,.25,.10]),A([.80,.68,.48]),.7*sm(.2,.8,brus(P,.6)))*(1+.06*rng.normal(0,1,(len(P),1))),0,1),20); brada('bord',(-52,52.2,9),(12,.4,1.8),SILV,rot=(0,.5,0),slit=0)
    for x,z,g,e in((-84,4,[.10,.20,.10],[.86,.82,.66]),(-78,-6,[.10,.20,.10],[.86,.82,.66]),(4,7,[.30,.14,.06],[.72,.20,.14]),(10,-5,[.30,.14,.06],[.72,.20,.14]),(90,6,[.70,.76,.78],[.24,.34,.56]),(97,-4,[.10,.20,.10],[.86,.82,.66]),(130,2,[.30,.14,.06],[.72,.20,.14])): flaska('bord',x,51,z,A(g),A(e))
    for x in(-120,-40,42,112): ljus('bord',x,51,-3 if x<0 else 3)
    for x in(-4-38,30,146): blomvas('bord',x if x!=-42 else -34,51,0,.72,n=14)
    # sillburkar och ett fat korv
    for x in(74,80): svarv('bord',(x,51,-9),[(0,0),(3.4,0),(3.6,1),(3.6,6),(3,6.6),(3.4,7),(3.4,8),(0,8)],lambda P:mix(A([.72,.70,.58])*np.ones((len(P),1)),A([.66,.60,.30]),1.*(P[:,1]>57.6)),14)
    tallrik('bord',24,51,12,9.6); [stycke('bord',*ror([(17+k*.4,53+(k%2)*1.2,7.5+k*2,1.35),(24,53.4+(k%2)*1.2,7+k*2.2,1.45),(31-k*.3,53+(k%2)*1.2,8+k*2,1.3)],8,8),A([.52,.18,.09])*slump(.9,1.2),3.3) for k in range(5)]
_rep=rep
def rep(d,K,farg,n=14,s=7,mt=.3,M=None):
    if not callable(farg): return _rep(d,K,farg,n,s,mt,M)
    p,f=ror(K,n,s); stycke(d,p,f,farg(p),mt)
if vill('hamm'):
    G_=A([.25,.36,.31]); gl=lambda P:fjall(P,G_,ROST,.72,.3,4)
    for s in(-1,1):
        rep('hamm',[(s*68,1,30,2),(s*66,60,12,2),(s*64,112,0,2)],gl,18,9); rep('hamm',[(s*68,1,-30,2),(s*66,60,-12,2),(s*64,112,0,2)],gl,18,9); rep('hamm',[(s*68,2,31,2),(s*68,2,-31,2)],gl,4,9)
        for z in(-12,12): rep('hamm',[(s*60,108,0,.5),(s*59,60,z*.7,.5),(s*58,29,z,.5)],SILV*.8,12,5)
        brada('hamm',(s*57,40,0),(4,2.4,27),TRA,slit=.5)
    rep('hamm',[(-66,112,0,2),(66,112,0,2)],gl,4,9)
    def rand(P): k=np.mod(P[:,0]+300,17)<8.5; return np.clip(mix(A([.86,.81,.68])*np.ones((len(P),1)),A([.66,.34,.15]),1.*k)*(1+.03*rng.normal(0,1,(len(P),1))),0,1)
    for x in(-37,0,37):
        for c,r in(((x,27.4,1),(18.6,3.6,14)),((x,43,-14),(18.6,14,3.6))): p,f=ell(c,r,26,16); q=(p-A(c))/A(r); p=A(c)+np.sign(q)*np.abs(q)**.55*A(r); stycke('hamm',p,f,rand,.3)
    p=[];n=40
    for i in range(n):
        x=-74+148*i/(n-1); p.append([(x,117+.5*math.sin(i*1.1)-abs(z)**1.5*.055,z) for z in np.linspace(-34,34,15)])
    for z,s in((-34,-1),(34,1)): pass
    P=A(p,float).reshape(-1,3); F=[]
    for i in range(n-1):
        for j in range(14): a=i*15+j; F+=[[a,a+1,a+15],[a+1,a+16,a+15]]
    stycke('hamm',P,A(F),rand,.3)
    for s in(-1,1):
        P=[];F=[]
        for i in range(61): x=-74+148*i/60; y=117-34**1.5*.055; P+=[(x,y,s*34),(x,y-7-2.2*abs(math.sin(i/60*math.pi*9)),s*35.4)]
        for i in range(60): a=i*2; F+=[[a,a+1,a+2],[a+1,a+3,a+2]] if s>0 else [[a,a+2,a+1],[a+1,a+2,a+3]]
        stycke('hamm',A(P,float),A(F),rand,.3)
if vill('grill'):
    K_=A([.08,.08,.09])
    for i in range(3): a=i*2.0944+.5; rep('grill',[(math.cos(a)*9,34,math.sin(a)*9,1),(math.cos(a)*19,0,math.sin(a)*19,1)],SILV*.8,4,7)
    svarv('grill',(0,30,0),[(0,0),(7,1),(13,5),(17.6,12),(18.4,17),(19.2,17),(19.2,18.4),(17.6,18),(16,12),(0,9)],lambda P:mix(K_*np.ones((len(P),1)),A([.95,.34,.07]),1.*((P[:,1]<41)&(np.hypot(P[:,0],P[:,2])<15.5)&(P[:,1]>38.5))),28)
    for i in range(46): a=i*2.4; r=2.2*math.sqrt(i); sten('grill',(math.cos(a)*r,40.6,math.sin(a)*r),(1.9,1.4,1.9),A([.95,.36,.08]) if i%3 else A([.20,.17,.16]))
    for i in range(13): x=-16.5+i*2.75; l=math.sqrt(max(1,18**2-x*x)); rep('grill',[(x,48,-l,.34),(x,48,l,.34)],SILV*.55,2,5)
    for i in range(7): x=-11+i*3.8; stycke('grill',*ror([(x,49.8,-7+(i%3),1.5),(x+.5,50.2,0,1.6),(x,49.8,7-(i%2)*2,1.5)],9,9),lambda P:np.clip(mix(A([.56,.20,.10])*np.ones((len(P),1)),A([.13,.06,.04]),.8*(np.sin(P[:,2]*1.9)>.72)),0,1),3.3)
    brada('grill',(29,47,0),(17,1.6,22),TRA,slit=.5); flaska('grill',26,47.8,-5,A([.72,.14,.10]),A([.9,.86,.7]),13,2); flaska('grill',32,47.8,-4,A([.84,.62,.12]),A([.9,.86,.7]),13,2); tallrik('grill',29,47.8,5,5.4)
if vill('ved'):
    def klabb(c,l,r,rot,fro):
        n=11; kil=fro%3; R=[]
        for t in(-.5,.5):
            ring_=[]
            for i in range(n): a=i/n*6.2832; q=r*(1+.10*math.sin(a*3+fro)); y=math.sin(a)*q; y=max(y,-r*.15) if kil else y; ring_.append((t*l,y,math.cos(a)*q))
            R.append(ring_)
        p,f=vand(*varv(R)); lock=[[n*k+j for j in range(n)] for k in(0,1)]; p=p@rot.T+A(c); stycke('ved',p,f,lambda P:np.clip(A([.30,.24,.19])*(1+.20*rng.normal(0,1,(len(P),1))),0,1),.3)
        for t,u in((-.5,-1),(.5,1)):
            q=[(t*l*1.004,0 if not kil else r*.3,0)]; c_=[A([.80,.62,.36])]
            for k in(.5,1.):
                for i in range(n): a=i/n*6.2832; w=r*k*(1+.10*math.sin(a*3+fro)); y=math.sin(a)*w; y=max(y,-r*.15) if kil else y; q.append((t*l*1.004,y,math.cos(a)*w)); c_.append(A([.66,.46,.24]) if k<1 else A([.84,.68,.42]))
            g=[]
            for i in range(n): j=(i+1)%n; g+=[[0,1+i,1+j],[1+i,1+n+i,1+n+j],[1+i,1+n+j,1+j]]
            g=A(g); g=g if u<0 else g[:,::-1]; P=A(q,float)@rot.T+A(c); ny=np.cross(P[g[0][1]]-P[g[0][0]],P[g[0][2]]-P[g[0][0]])@(rot@A([u,0,0.])); stycke('ved',P,g if ny>0 else g[:,::-1],np.clip(A(c_)*slump(.85,1.1),0,1),.3)
    svarv('ved',(0,0,0),[(0,0),(16,0),(15,3),(14.4,24),(14.8,26),(0,26)],lambda P:np.clip(mix(A([.30,.24,.19])*(1+.2*rng.normal(0,1,(len(P),1))),A([.74,.56,.32])*(1+.10*np.sin(np.hypot(P[:,0],P[:,2])*2.2))[:,None],1.*(P[:,1]>25.6)),0,1),26,.3); klabb((-3,36,1),20,5.6,vr(0,0,math.pi/2),4)
    for r in range(5):
        for i in range(9-r%2): klabb((-96+slump(-2,2),6+r*9.6,-44+i*10.6+(r%2)*5.3),34,5.6*slump(.9,1.1),vr(slump(0,6),slump(-.06,.06),0),r*11+i)
    for s in(-52,50): brada('ved',(-96,28,s),(5,58,4),TRA,slit=.4)
    for i in range(11): a=i*2.1; klabb((math.cos(a)*slump(24,46),4.4,math.sin(a)*slump(20,40)+8),slump(18,22),slump(4,5.4),vr(slump(0,3),slump(0,3),0),i+70)
    for i in range(50): a=slump(0,6.28); r=slump(12,48); brada('ved',(math.cos(a)*r,.5,math.sin(a)*r),(slump(2,5),.5,1.4),A([.82,.66,.40]),rot=(0,slump(0,3),0),slit=0,tal=1.2)
    brada('ved',(13,35,5),(2.6,2.9,36),TRA*1.25,rot=(-.62,.25,0),slit=.3); brada('ved',(7.6,26,-9),(1.7,13,7),SILV*.8,rot=(-.62,.25,0),slit=.2)
if vill('stang'):
    GR=[A([.24,.38,.15]),A([.30,.46,.18]),A([.19,.31,.13]),A([.36,.50,.22])]; BL=[A([.90,.88,.82]),A([.82,.66,.16]),A([.34,.40,.68]),A([.74,.28,.40])]
    def lov(c,n_,i,s=1.):
        p,f=ell((0,0,0),(5.4*s,.7,2.5*s),6,4); p[:,1]+=-.05*(p[:,0]/s)**2; e=A(n_,float); e/=np.linalg.norm(e); R=vr(slump(0,6),slump(0,6),slump(-.5,.5)); p=p@R.T; stycke('stang',p+A(c)+e*1.6,f,GR[i%4]*slump(.8,1.2),.3)
        if i%9==0: q=A(c)+e*4.4; stycke('stang',*ell(tuple(q),(2.4*s,2.4*s,2.4*s),7,5),BL[(i//9)%4],.3)
    svarv('stang',(0,0,0),[(0,0),(5,0),(3.6,392),(0,394)],TRA,10)
    for i in range(330): y=30+i*1.1; a=i*2.4; lov((math.cos(a)*4.4,y,math.sin(a)*4.4),(math.cos(a),.2,math.sin(a)),i)
    rep('stang',[(-84,318,0,3),(84,318,0,3)],TRA,4,8)
    for i in range(170): x=-84+i*.99; a=i*2.4; lov((x,318+math.cos(a)*3.6,math.sin(a)*3.6),(0,math.cos(a),math.sin(a)),i+5)
    for s in(-1,1):
        rep('stang',[(s*70,316,0,.6),(s*70,290,0,.6)],TRA,2,5)
        for i in range(140): a=i/140*6.2832; b=i*2.4; c=(s*70+math.cos(a)*24,266+math.sin(a)*24,0); lov((c[0]+math.cos(a)*math.cos(b)*2.8,c[1]+math.sin(a)*math.cos(b)*2.8,math.sin(b)*2.8),(math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b)),i)
    for i in range(7): a=i*.9; sten('stang',(math.cos(a)*11,2,math.sin(a)*11),(slump(5,8),slump(3,5),slump(5,7)),A([.44,.44,.41])*slump(.8,1.2))
    for a in(.3,2.4,4.5): C_=A([.70,.17,.14]) if a<1 else A([.86,.84,.77]) if a<3 else A([.24,.36,.60]); K=[(math.cos(a)*(5+t*34*math.sin(t*2)),384-t*150,math.sin(a)*(5+t*34*math.sin(t*2)),1.9) for t in np.linspace(0,1,8)]; p,f=ror(K,26,8,platt=.2); stycke('stang',p,f,C_,.3)
def lovverk(d,C,n,l,far,seed,tat=.55):
    """löv på klot: C är (mitt, radie). Varje löv är två trianglar vikta längs mitten. Mörkare inåt och nedåt"""
    q=np.random.default_rng(seed); P=[];F=[];K=[]; w=A([r[1]**2 for r in C],float); w/=w.sum(); far=A(far,float)
    for i in range(n):
        c,r=C[q.choice(len(C),p=w)]; u=q.normal(0,1,3); u/=np.linalg.norm(u); u[1]=u[1] if u[1]>-.55 else -u[1]; k=q.uniform(tat,1.04); p=A(c,float)+u*r*k*A([1,.86,1]); t=np.cross(u,q.normal(0,1,3)); t/=np.linalg.norm(t); b=np.cross(u,t); L=l*q.uniform(.7,1.3); u2=u+.45*q.normal(0,1,3)
        a=len(P); P+=[p-t*L,p+b*L*.5+u2*L*.16,p+t*L,p-b*L*.5+u2*L*.16]; F+=[[a,a+1,a+2],[a,a+2,a+3]]; lj=(.42+.58*(k-tat)/(1.04-tat))*(.72+.28*u[1]); K+=[np.clip(far[q.integers(len(far))]*lj*q.uniform(.85,1.2),0,1)]*4
    P,F=A(P,float),A(F); nn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); m=P[F].mean(1)-np.mean([c for c,_ in C],0); f=np.einsum('ij,ij->i',nn,m)<0; F[f]=F[f][:,::-1]; stycke(d,P,F,A(K),.3)
BARK=A([.34,.27,.21])
if vill('trad'):
    def gren(K,n=12,s=9): p,f=ror(K,n,s); p=p+normaler(p,f)*(.9*brus(p*A([1,.25,1]),.34,3))[:,None]; stycke('trad',p,f,np.clip(BARK*(1+.22*brus(p*A([1,.2,1]),.6,5))[:,None]*(1+.08*rng.normal(0,1,(len(p),1))),0,1),.3)
    gren([(0,-6,0,17),(1,14,1,11.5),(5,60,-2,9.5),(3,104,2,9)],18,11)
    for a,h,l,y in((.3,92,84,96),(1.6,100,78,110),(2.8,86,88,84),(4.1,104,76,104),(5.3,94,80,92)): c,s=math.cos(a),math.sin(a); gren([(3,h-10,1,6.4),(c*l*.35,h+y*.34,s*l*.35,4.8),(c*l*.8,h+y*.72,s*l*.8,2.8),(c*l*1.1,h+y,s*l*1.1,1.2)])
    LO=[((c*84,186+h,s*84),56) for c,s,h in((math.cos(a),math.sin(a),12*math.sin(a*3)) for a in(.3,1.35,2.4,3.5,4.5,5.5))]+[((0,236,0),68),((30,206,20),60),((-28,204,-22),60)]
    lovverk('trad',LO,3300,11.5,[[.27,.40,.16],[.35,.49,.20],[.20,.32,.13],[.42,.53,.24]],4)
    q=np.random.default_rng(6)
    for i in range(46): c,r=LO[i%6]; u=q.normal(0,1,3); u/=np.linalg.norm(u); u[1]=-abs(u[1])*.6; stycke('trad',*ell(tuple(A(c)+u*r),(4.2,4,4.2),8,6),np.clip(A([.74,.13,.08])*slump(.8,1.2),0,1),3.3)
    for i in range(12): a=slump(0,6.28); r=slump(40,140); stycke('trad',*ell((math.cos(a)*r,3,math.sin(a)*r),(4.1,3.8,4.1),8,6),np.clip(A([.68,.20,.08])*slump(.7,1.2),0,1),3.3)
if vill('buske'):
    BU=[((math.cos(a)*34,54+14*math.sin(a*2),math.sin(a)*26),36) for a in np.arange(6)*1.047]+[((0,88,0),42)]
    for i in range(7): a=i*.9; rep('buske',[(math.cos(a)*6,-2,math.sin(a)*5,2.6),(math.cos(a)*20,44,math.sin(a)*16,1.8),(math.cos(a)*30,84,math.sin(a)*22,1)],BARK,8,6)
    lovverk('buske',BU,1300,9.5,[[.24,.38,.18],[.32,.47,.22],[.18,.30,.14]],9)
    q=np.random.default_rng(3)
    for i in range(34):
        c,r=BU[i%7]; u=q.normal(0,1,3); u/=np.linalg.norm(u); u[1]=abs(u[1]); p=A(c)+u*r*1.02; f=A([.62,.46,.74]) if i%3 else A([.74,.60,.82])
        for k in range(5): stycke('buske',*ell(tuple(p+A([slump(-1.5,1.5),k*3.2,slump(-1.5,1.5)])),(4.6-k*.75,2.6,4.6-k*.75),7,5),np.clip(f*slump(.8,1.15),0,1),.3)
def uppstall(satt):
    L={'fika':(0,0,0),'stol':(62,0,0),'bord':(400,0,0),'hamm':(0,0,500),'grill':(400,0,500),'ved':(700,0,500),'stang':(1100,0,0),'trad':(1600,0,0),'buske':(1600,0,500)}
    for k,p in L.items():
        if k in FARDIG: satt(k,k,p,vr=(0,-1.2,0) if k=='stol' else (0,0,0))
BILDER={'hel':((550,80,250),1900,.2,300,36),'fika':((26,34,0),190,.35,90,36),'bord':((400,46,0),430,.35,150,36),'hamm':((0,60,500),330,.4,60,36),'grill':((410,36,500),150,.4,70,34),'ved':((660,24,500),260,.5,90,36),'stang':((1100,200,0),760,.3,20,36),'trad':((1600,150,0),640,.3,60,36),'buske':((1600,60,500),300,.3,50,36)}
