# Det raggarna äter och dricker i slut A (raggmat i gfx.js, RAMDEL): varmkorven med ett bett ur, brödet utan korv, korven som far iväg, och ölburken.
# Läses in av bygg.py. Korven ligger längs z med öppningen uppåt (+y) och mitten i nollan. Måtten är spelets: handen greppar 4 från mitten. Etiketten på burken är en bild i spelet (folkol i gfx.js).
_sy=open(f'{HAR}/syssla.py',encoding='utf-8').read(); exec(compile(_sy[:_sy.index("if vill('tva'):")],f'{HAR}/syssla.py','exec')); exec(compile(_sy[_sy.index('def fl_korg'):_sy.index("TY=[[")],f'{HAR}/syssla.py','exec')); exec(compile(_sy[_sy.index('def potatis'):_sy.index("if vill('korg')")],f'{HAR}/syssla.py','exec'))
GUL=A([.80,.55,.08]); KETC=A([.55,.07,.04]); PAP=A([.86,.84,.77]); ALU=A([.66,.69,.70])
def brod(d,halv=10.2,r=4.3,oppen=1.):
    """brödet: en mjuk limpa med en skåra, mörk ovanpå, ljus i skåran och längs sidan där den suttit ihop med nästa"""
    n,m=40,40; P=[];C=[]
    for i in range(n+1):
        u=-1+2*i/n; s=(1-abs(u)**3.6)**(1/2.6) if abs(u)<1 else 0.; s=max(s,.04); z=u*halv
        for j in range(m):
            t=j/m
            if t<.66: a=math.radians(128+(412-128)*(t/.66)); q=A([math.cos(a)*r*1.02,math.sin(a)*r*.86]); inne=0.
            else: v=(t-.66)/.34; a=math.radians(38+104*0-v*(218)); q=A([math.cos(a)*2.55*oppen,math.sin(a)*2.5+1.5]); k_=sm(.80,.97,A(abs(u))); q=q*(1-k_)+A([q[0],3.0+.25*(1-(q[0]/2.6)**2)])*k_; inne=float(1-k_)
            bul=1+.025*math.sin(z*.9+j*.5); P.append((q[0]*s*bul,(q[1]-.3)*(.35+.65*s)+.3*0,z)); C.append(inne)
    P=A(P); C=A(C); F=[]
    for i in range(n):
        for j in range(m): a,b=i*m+j,i*m+(j+1)%m; F+=[[a,b,a+m],[b,b+m,a+m]]
    def f(Q):
        x,y,z=Q.T; b=brus(Q,.55,3)+.5*brus(Q,1.7,5); topp=sm(-1.8,2.2,y); c=mix(np.broadcast_to(A([.80,.60,.33]),(len(Q),3)),A([.55,.28,.09]),.95*topp); c=mix(c,A([.38,.17,.05]),.6*sm(.3,1.1,b)*topp); c=mix(c,A([.88,.76,.52]),.8*sm(-1.4,-2.6,y)); i=np.minimum(C[:len(Q)],1); return np.clip(mix(c,A([.90,.80,.58])*(1+.06*b[:,None]),i),0,1)
    stycke(d,P,F,f,1.)
def korv(d,cy=2.3,halv=12.2,r=2.45,bett=0):
    """korven: lite böjd, skinn som spruckit på grillen, mörka ränder, avknipna ändar. bett: hur mycket som är uppätet vid +z"""
    K=[]; n=46; e=halv-bett
    for i in range(n+1):
        z=-halv+(e+halv)*i/n; u=z/halv; k=max(0,1-abs(u)**7)**.5; K.append((.35*math.sin(u*2.2),cy+.55*u*u,z,max(.16,r*k*(1+.02*math.sin(z*2.1)))))
    p,q=ror(K,n*2,22,runda=(0,0))
    def f(Q):
        x,y,z=Q.T; b=brus(Q,.9,11); c=mix(np.broadcast_to(A([.58,.20,.085]),(len(Q),3)),A([.72,.33,.14]),.7*sm(-.2,1.,b)); ra=sm(.72,.93,np.sin(z*1.28+x*.45))*sm(-.9,.9,y-cy); c=mix(c,A([.13,.045,.025]),.85*ra); c=mix(c,A([.20,.07,.03]),.8*sm(halv*.90,halv*.99,np.abs(z))); return np.clip(c,0,1)
    stycke(d,p,q,f,3.2)
    if bett:
        # snittytan: ljus och grynig, med tandmärken
        P=[(.2,cy+.5,e-.55)];F=[];N=26
        for g in(.55,1.):
            for j in range(N): a=j/N*2*math.pi; P.append((math.cos(a)*r*g*1.0+.2,cy+.5+math.sin(a)*r*g,e+(.28*abs(math.sin(a*3.5)) if g==1. else -.35)))
        for j in range(N): k=(j+1)%N; F+=[[0,1+j,1+k],[1+j,1+N+j,1+k],[1+k,1+N+j,1+N+k]]
        stycke(d,A(P),A(F),lambda Q:np.clip(A([.80,.46,.33])*(1+.16*brus(Q,3.2,7)[:,None]),0,1),1.)
def senap(d,y,a,b,f=GUL,r=.52,amp=1.25,fas=0.,v=2.1):
    n=70; K=[(amp*math.sin((a+(b-a)*i/n)*v*.62+fas),y+.5*((a+(b-a)*i/n)/12)**2-.25*abs(math.sin((a+(b-a)*i/n)*v*.62+fas)),a+(b-a)*i/n,r*(1+.22*math.sin(i*1.7))) for i in range(n+1)]
    p,q=ror(K,n*2,8); stycke(d,p,q,np.clip(f*(1+.05*rng.normal(0,1,(len(p),1))),0,1),3.3)
def lok(d,y,a,b,n=30):
    for i in range(n):
        z=slump(a,b); x=slump(-1.9,1.9); p,q=ell((0,0,0),(slump(.35,.7),slump(.14,.24),slump(.3,.55)),7,5); w=slump(0,6.3); c,s=math.cos(w),math.sin(w); p=p@A([[c,.3*s,s],[0,1,0],[-s,.2,c]])+A([x,y+.35-.16*x*x+slump(0,.3),z]); stycke(d,p,q,A([.62,.36,.12])*slump(.6,1.2),1.)
def papper(d,a,b): papp(d,a,b,4.85,1); papp(d,a,b,4.68,-1)
def papp(d,a,b,r,ut):
    """servetten runt nedre delen: skrynklig, med taggig kant"""
    n,m=26,34; P=[];F=[]
    for i in range(n+1):
        for j in range(m+1):
            z=a+(b-a)*i/n; w=math.radians(158+(382-158)*j/m); kn=.16*math.sin(j*1.9+i*.5)+.13*math.sin(i*1.3+j*.7)+(.35*(i/n)**3)*math.sin(j*1.1); s=max(.55,(1-abs(min(1,z/10.9))**4)**.4) if z<0 else 1.; rr=(r+kn)*(s if z<0 else 1); P.append((math.cos(w)*rr*1.03,math.sin(w)*rr*.9-.2,z+(.5*math.sin(j*2.4) if i==n else 0)))
    for i in range(n):
        for j in range(m): q=i*(m+1)+j; F+=[[q,q+1,q+m+1],[q+1,q+m+2,q+m+1]] if ut>0 else [[q,q+m+1,q+1],[q+1,q+m+1,q+m+2]]
    def f(Q): x,y,z=Q.T; ru=((np.floor(z/1.5)+np.floor(np.arctan2(y,x)*3.1))%2==0); c=mix(np.broadcast_to(PAP,(len(Q),3)),A([.62,.14,.10]),.75*ru*(z<b-1.2)); return np.clip(c*(1-.10*sm(.2,1,brus(Q,.8,9)))[:,None],0,1)
    stycke(d,A(P),A(F),f,.3)
if vill('hel'): brod('hel'); korv('hel',bett=4.6); senap('hel',4.75,-10,6.2); senap('hel',4.62,-9.4,6,KETC,.42,1.0,2.2); lok('hel',4.5,-9,6); papper('hel',-10.6,-.6)
if vill('brod'): brod('brod',oppen=1.06); senap('brod',-.5,-7,5,GUL,.4,.8); senap('brod',-.4,-5,2,KETC,.36,.9,1.4); papper('brod',-10.6,-.6)
if vill('wurst'): korv('wurst',cy=0.,bett=4.6); senap('wurst',2.45,-9.6,6); senap('wurst',2.3,-8,4,KETC,.4,1.,2.2); lok('wurst',2.2,-8,5,12)
# burken: 11,6 hög, midjan uppe och nere, kanten, locket med öppningen och ringen, en buckla efter tummen
if vill('burk'):
    svarv('burk',(0,0,0),[(0,-5.15),(1.7,-5.2),(2.25,-5.75),(2.5,-5.8),(2.62,-5.55),(3.1,-4.75),(3.12,-4.55),(3.12,3.9),(3.1,4.1),(2.66,5.1),(2.6,5.35),(2.78,5.6),(2.74,5.85),(2.58,5.86),(2.46,5.45),(0,5.4)],lambda P:np.clip(ALU*(1+.07*np.sin(np.arctan2(P[:,2],P[:,0])*9)[:,None])*(1-.35*sm(-4.9,-5.7,P[:,1]))[:,None],0,1),34)
    p,f=ell((0,5.44,1.35),(.95,.07,.72),16,6); stycke('burk',p,f,A([.035,.03,.025]),.3)
    K=[(math.cos(a)*.78,5.66,-.35+math.sin(a)*1.05,.15) for a in np.linspace(0,2*math.pi,18)]; rep('burk',K,ALU*.86,34,6,3.3); p,f=ell((0,5.58,.35),(.34,.16,.34),9,6); stycke('burk',p,f,ALU*.8,3.3)
    for i in range(46):
        a=slump(0,6.28); y=slump(-4.3,3.7); s=slump(.10,.24); p,f=ell((math.cos(a)*3.14,y,math.sin(a)*3.14),(s,s*slump(1.1,2.1),s),6,5); stycke('burk',p,f,A([.80,.86,.88]),3.3)
def uppstall(satt):
    for k,x in(('hel',0),('brod',16),('wurst',30),('burk',44)):
        if k in FARDIG: satt(k,k,(x,0,0),vr=(0,0,0))
BILDER={'hel':((22,0,0),62,.55,35,50),'snett':((6,0,0),34,.7,-40,50)}
# ---------- hamburgaren: mitten i (0,0), samma höjder som den gamla (-4,6 till 10,4) så att såserna (strang i vagnprylar.js) ligger rätt. Papperet sitter runt nedre halvan, där händerna håller ----------
def skiva_(d,y,r,h,farg,vag=0.,n=72,m=7,mt=1.,fas=0.,hang=0.,hal=None):
    """en rund skiva med mjuk kant. vag: hur mycket kanten böljar, hang: hur mycket den hänger ner utanför"""
    P=[];F=[]
    for s in(1,-1):
        for i in range(m+1):
            u=i/m; rr=u**.8
            for j in range(n):
                a=j/n*2*math.pi; w=vag*(math.sin(a*5+fas)+.6*math.sin(a*11+fas*2)+.4*math.sin(a*17+1)); q=r*(1+.05*w)*rr; P.append((math.cos(a)*q,y+s*h*.5*(1-u**6)+w*.55*u**4-hang*u**6*(1+.3*w),math.sin(a)*q))
    for s in range(2):
        for i in range(m):
            for j in range(n):
                o=s*(m+1)*n; a,b,c,e=o+i*n+j,o+i*n+(j+1)%n,o+(i+1)*n+j,o+(i+1)*n+(j+1)%n; F+=[[a,b,c],[b,e,c]] if s else [[a,c,b],[b,c,e]]
    P=A(P);F=A(F); g=normaler(P,F); k=g[:(m+1)*n,1].mean(); F=F if k>0 else F[:,::-1]; stycke(d,P,F,farg,mt)
def bulle(d,under):
    n,m=64,22; P=[];F=[]
    for i in range(m+1):
        u=i/m
        if under: x=7.5*(min(1,u*1.5)**.55 if u<.67 else 1-.06*(u-.67)/.33*1.0); y=-4.3+3.9*sm(.12,1,u); x=7.5*math.sin(min(1,u/.55)*math.pi/2)**.8 if u<.55 else 7.5*(1-.03*((u-.55)/.45)**2)
        else: a=u*math.pi/2*1.12; x=7.7*math.sin(min(a,math.pi/2))**.92*(1 if a<math.pi/2 else 1-.10*(a-math.pi/2)/.19); y=4.5+5.9*math.cos(a)**.95 if a<math.pi/2 else 4.5-.75*(a-math.pi/2)/.19
        for j in range(n): a_=j/n*2*math.pi; b=1+.014*math.sin(a_*3+1)+.010*math.sin(a_*7+u*5); P.append((math.cos(a_)*x*b,y+(.12*math.sin(a_*2+.6)*u if not under else 0),math.sin(a_)*x*b))
    for i in range(m):
        for j in range(n): a,b,c,e=i*n+j,i*n+(j+1)%n,(i+1)*n+j,(i+1)*n+(j+1)%n; F+=[[a,b,c],[b,e,c]]
    P=A(P);F=A(F); N=normaler(P,F); F=F if ((N*(P-A([0,0 if under else 4,0]))).sum(1)).mean()>0 else F[:,::-1]
    def f(Q):
        x,y,z=Q.T; b=brus(Q,.35,5)+.5*brus(Q,1.3,8)
        if under: return np.clip(mix(mix(np.broadcast_to(A([.66,.40,.16]),(len(Q),3)),A([.90,.76,.50]),sm(-2.2,-.8,y+.25*b)),A([.42,.20,.07]),.6*sm(-3.2,-4.3,y)),0,1)
        c=mix(np.broadcast_to(A([.80,.53,.24]),(len(Q),3)),A([.58,.27,.08]),sm(5.2,9.2,y+.5*b)); c=mix(c,A([.44,.18,.05]),.55*sm(8.6,10.4,y+.6*b)); return np.clip(mix(c,A([.93,.80,.55]),.9*sm(5.3,4.4,y)),0,1)
    stycke(d,P,F,f,3.2 if not under else 1.)
def biff(d,y=1.2,r=7.9,h=2.5):
    L=[ell((0,y,0),(r,h*.52,r),40,18)]
    for i in range(40): a=i*2.399; q=r*(.80+.20*slump(0,1)); L.append(ell((math.cos(a)*q,y+slump(-.45,.5),math.sin(a)*q),(slump(.7,1.35),slump(.5,.85),slump(.7,1.35)),8,6))
    p,f=voxel(L,.5,2); nn=normaler(p,f); p=p+nn*(.34*brus(p,1.1)+.2*brus(p,2.6,4))[:,None]; p,f=glesa(p,f,1700)
    def g(Q): x,yy,z=Q.T; b=brus(Q,1.2,6); c=mix(np.broadcast_to(A([.33,.15,.075]),(len(Q),3)),A([.17,.07,.035]),sm(-.2,.9,b)); c=mix(c,A([.50,.25,.13]),.6*sm(.3,1.1,brus(Q,2.2,2))); return np.clip(mix(c,A([.07,.035,.02]),.7*sm(.86,.97,np.sin(x*1.35))*sm(.4,1.1,yy-y)),0,1)
    stycke(d,p,f,g,3.0)
def ost(d,y=2.75,a=6.9):
    """osten: en fyrkantig skiva som smält. Hörnen hänger ner över biffen"""
    n=22; P=[];F=[]
    for t in(.2,-.2):
        for i in range(n+1):
            for j in range(n+1): u,v=-1+2*i/n,-1+2*j/n; x,z=u*a,v*a; q=math.hypot(x,z); ut=max(0,q-7.4); w=.63; P.append(((x*math.cos(w)-z*math.sin(w))*(1-.035*ut),y+t-.62*ut**1.25-.25*math.sin(u*5+v*3)*(q/9)**2,(x*math.sin(w)+z*math.cos(w))*(1-.035*ut)))
    k=(n+1)**2
    for s in(0,1):
        for i in range(n):
            for j in range(n): o=s*k+i*(n+1)+j; F+=[[o,o+1,o+n+1],[o+1,o+n+2,o+n+1]] if not s else [[o,o+n+1,o+1],[o+1,o+n+1,o+n+2]]
    kant=[i*(n+1) for i in range(n)]+[n*(n+1)+j for j in range(n)]+[n*(n+1)+n-i*(n+1) for i in range(n)]+[n-j for j in range(n)]
    for i in range(len(kant)): p_,q_=kant[i],kant[(i+1)%len(kant)]; F+=[[p_,q_,p_+k],[q_,q_+k,p_+k]]
    P=A(P);F=A(F); stycke(d,P,F,lambda Q:np.clip(A([.93,.62,.10])*(1+.05*brus(Q,.8,3)[:,None]),0,1),3.2)
def tomat(d,x,z,y=3.55,r=3.9):
    n=40; P=[(x,y+.42,z)];F=[]; RI=[(.45,.42),(.82,.42),(.95,.36),(1.,.0),(.95,-.36)]
    for g,h in RI:
        for j in range(n): a=j/n*6.2832; P.append((x+math.cos(a)*r*g,y+h,z+math.sin(a)*r*g))
    for j in range(n): F.append([0,1+(j+1)%n,1+j])
    for i in range(len(RI)-1):
        for j in range(n): a,b,c,e=1+i*n+j,1+i*n+(j+1)%n,1+(i+1)*n+j,1+(i+1)*n+(j+1)%n; F+=[[a,b,c],[b,e,c]]
    stycke(d,A(P),A(F),lambda Q:np.clip(mix(np.broadcast_to(A([.72,.13,.07]),(len(Q),3)),A([.86,.34,.18]),.8*(np.hypot(Q[:,0]-x,Q[:,2]-z)<r*.5)),0,1),3.2)
def sallad(d,y=4.1,r=8.1):
    """salladen: ett rynkat blad vars kant böljar i små veck"""
    n,m=132,7; P=[];F=[]
    for s in(.07,-.07):
        for i in range(m+1):
            u=i/m
            for j in range(n): a=j/n*2*math.pi; v=u**3; w=math.sin(a*13)+.7*math.sin(a*21+1.2)+.45*math.sin(a*34+.4); q=r*(.25+.75*u)*(1+.055*v*math.sin(a*4+.7)+.03*v*w); P.append((math.cos(a)*q,y+s-.55*v+.62*v*w*(.75+.25*math.sin(a*3)),math.sin(a)*q))
    for s in range(2):
        for i in range(m):
            for j in range(n): o=s*(m+1)*n; a,b,c,e=o+i*n+j,o+i*n+(j+1)%n,o+(i+1)*n+j,o+(i+1)*n+(j+1)%n; F+=[[a,b,c],[b,e,c]] if not s else [[a,c,b],[b,c,e]]
    P=A(P);F=A(F); k=normaler(P[:(m+1)*n],F[:len(F)//2])[:,1].mean(); F=F if k>0 else F[:,::-1]
    stycke(d,P,F,lambda Q:np.clip(mix(mix(np.broadcast_to(A([.60,.72,.30]),(len(Q),3)),A([.27,.47,.11]),sm(5.2,8.,np.hypot(Q[:,0],Q[:,2]))),A([.16,.33,.07]),.5*sm(.1,.9,brus(Q,1.2,4))),0,1),1.)
def sesam(d,n=46):
    for i in range(n):
        u=((i+.5)/n)**.5*.92; a=i*2.399+slump(-.25,.25); t=u*math.pi/2*.86; x=7.7*math.sin(t)**.92; y=4.5+5.9*math.cos(t)**.95; p,q=ell((0,0,0),(.52,.2,.3),8,6); w=slump(0,6.3); c,s=math.cos(w),math.sin(w); p=p@A([[c,0,s],[0,1,0],[-s,0,c]]); l=t*.86; p=p@A([[math.cos(l),-math.sin(l),0],[math.sin(l),math.cos(l),0],[0,0,1]]); c,s=math.cos(a),math.sin(a); p=p@A([[c,0,s],[0,1,0],[-s,0,c]])+A([math.cos(a)*x,y+.05,math.sin(a)*x]); stycke(d,p,q,A([.95,.87,.66])*slump(.9,1.04),1.)
def omslag(d,y0=-4.9,y1=1.2,r=8.0):
    """papperet: vikt under, skrynkligt runt sidorna med ojämn överkant, öppet framtill uppåt"""
    n,m=104,10
    for ut in(1,-1):
        P=[];F=[]
        for i in range(m+1):
            u=i/m
            for j in range(n):
                a=j/n*2*math.pi; kn=.26*math.sin(a*9+u*3)+.17*math.sin(a*17-u*6)+.12*math.sin(a*29+2); topp=y1+.9*math.sin(a*2+.5)+.55*math.sin(a*7+1)+.3*math.sin(a*19); w=sm(0,.28,u); q=(r+.25)*max(.02,w)**.7+kn*w*(.5+.7*u)+.55*u**4; y=y0+(topp-y0)*sm(.10,1,u)**1.05; P.append((math.cos(a)*(q-(0 if ut>0 else .14)),y+(0 if ut>0 else .05),math.sin(a)*(q-(0 if ut>0 else .14))))
        for i in range(m):
            for j in range(n): a,b,c,e=i*n+j,i*n+(j+1)%n,(i+1)*n+j,(i+1)*n+(j+1)%n; F+=[[a,c,b],[b,c,e]] if ut>0 else [[a,b,c],[b,e,c]]
        P=A(P);F=A(F)
        if ut>0:
            N=normaler(P,F); vand=((N*A([1,0,1])*P).sum(1)).mean()<0
        if vand: F=F[:,::-1]
        def f(Q):
            x,y,z=Q.T; w=np.arctan2(z,x); ru=((np.floor(y/1.45)+np.floor(w*5.09))%2==0); c=mix(np.broadcast_to(PAP,(len(Q),3)),A([.62,.14,.10]),.78*ru*(y<-.6)); return np.clip(c*(1-.13*sm(.1,1,brus(Q,.9,9)))[:,None],0,1)
        stycke(d,P,F,f,.3)
if vill('burg'): bulle('burg',1); biff('burg'); ost('burg'); tomat('burg',-3.1,1.9); tomat('burg',3.2,.9,3.6); tomat('burg',.1,-3.6,3.5); sallad('burg'); bulle('burg',0); sesam('burg'); omslag('burg')
if vill('burgN'): biff('burgN',2.0); ost('burgN',3.5)
