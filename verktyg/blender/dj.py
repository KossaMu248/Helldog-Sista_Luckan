# Utrustningen på rejvet i skogen (rejvet.js, DJDEL): bordet, två skivspelare, mixern, slutstegen, skivbackarna och sladdarna, högtalarna vid tallarna, lasrarna och lamporna. Och det gröna överdraget som ligger över allt på dagen: riktigt simulerat tyg.
# Läses in av bygg.py (behöver ingen grundform). Nollan: mitt på bordet, marken på y 0, publiken åt +z. Bordsskivan är på 43,5. topp, bas, laser, lampa, huva och hbas har egna nollor.
_s=open(f'{HAR}/stuga.py',encoding='utf-8').read(); exec(compile(_s[:_s.index('# ---------- spisen')],f'{HAR}/stuga.py','exec'))
rng=np.random.default_rng(126); BAR_=set(filter(None,os.environ.get('BARA','').split(','))); vill=lambda *d:not BAR_ or any(x in BAR_ for x in d)
SV=A([.075,.078,.088]); SV2=A([.13,.135,.15]); GR=A([.34,.35,.37]); LJ=A([.62,.62,.60]); STAL=A([.52,.54,.55]); MASS=A([.62,.47,.18]); GRON=A([.105,.215,.115]); BLA=A([.16,.32,.58])
hv_=lambda c,P:np.broadcast_to(A(c,float),(len(P),3)).copy()
def ask(d,c,s,farg,b=.5,steg=6.,rot=(0,0,0),mt=1.,M=None):
    """låda med fasade kanter, rutnät på sidorna så att färgen kan variera"""
    h=A(s,float)/2; b=min(b,h.min()*.45); R=vr(*rot); P=[];F=[]
    for ax in range(3):
        u,v=[i for i in range(3) if i!=ax]; nu,nv=max(1,int(round(s[u]/steg))),max(1,int(round(s[v]/steg)))
        for sg in(-1,1):
            o=len(P)
            for i in range(nu+1):
                for j in range(nv+1): q=[0,0,0]; q[ax]=sg*h[ax]; q[u]=(-1+2*i/nu)*(h[u]-b); q[v]=(-1+2*j/nv)*(h[v]-b); P.append(q)
            for i in range(nu):
                for j in range(nv):
                    a=o+i*(nv+1)+j; f=[[a,a+nv+1,a+1],[a+1,a+nv+1,a+nv+2]]; F+=f if (sg>0)==(ax!=1) else [x[::-1] for x in f]
    def fyr(a,b_,c_,e,ut):
        o=len(P); P.extend([a,b_,c_,e]); n=np.cross(A(b_)-A(a),A(c_)-A(a)); F.extend([[o,o+1,o+2],[o,o+2,o+3]] if n@A(ut)>0 else [[o,o+2,o+1],[o,o+3,o+2]])
    for ax in range(3):
        u,v=[i for i in range(3) if i!=ax]
        for su in(-1,1):
            for sv_ in(-1,1):
                def p(t,k): q=[0,0,0]; q[ax]=t*(h[ax]-b); q[u]=su*(h[u]-(0 if k else b)); q[v]=sv_*(h[v]-(b if k else 0)); return q
                ut=[0,0,0]; ut[u]=su; ut[v]=sv_; fyr(p(-1,0),p(1,0),p(1,1),p(-1,1),ut)
    for a in(-1,1):
        for e in(-1,1):
            for g in(-1,1):
                S_=A([a,e,g]); o=len(P); T=[S_*(h-A([0 if i==k else b for i in range(3)])) for k in range(3)]; P.extend([list(t) for t in T]); n=np.cross(T[1]-T[0],T[2]-T[0]); F.append([o,o+1,o+2] if n@S_>0 else [o,o+2,o+1])
    P=A(P)@R.T+A(c,float); P=M(P) if M else P; stycke(d,P,A(F),farg if callable(farg) else np.clip(A(farg)*(1+.05*brus(P,.5)+.03*rng.normal(0,1,len(P)))[:,None],0,1),mt)
def skiv(d,c,r,h,farg,n=40,rot=None,mt=3.3,ringar=()):
    svarv(d,c,[(0,-h/2)]+[(r*.97,-h/2),(r,-h/2+min(.25,h*.3)),(r,h/2-min(.25,h*.3)),(r*.97,h/2)]+[(r*q,h/2) for q in ringar]+[(0,h/2)],farg,n,mt,rot)
def skruv(d,c,rot=None,r=.55): skiv(d,c,r,.5,STAL,9,rot)
def sladd(d,K,farg=SV,r=.62,n=18): rep(d,[(*k,r) for k in K],farg,n,7)
FR=(math.pi/2,0,0)                                                                   # en skiva som vänder framsidan mot publiken
# ---------- bordet: tre plankor på två bockar ----------
if vill('bord'):
    for i,z in enumerate((-14.4,0,14.4)): brada('bord',(slump(-1.5,1.5),41.6,z),(152+slump(-3,3),3.8,13.9),A([.47,.36,.24])*slump(.86,1.1),slit=.7,tal=2)
    for s in(-1,1):
        brada('bord',(s*54,38,0),(7,4,42),A([.42,.31,.20]),slit=.5)
        for z in(-1,1):
            for x in(-1,1): brada('bord',(s*54+x*5.5,18.6,z*16.5),(3.6,40,4.6),A([.44,.33,.22])*slump(.9,1.1),rot=(-z*.13,0,x*.19),slit=.5)
            brada('bord',(s*54,13,z*18),(18,3.4,2),A([.40,.30,.20]),slit=.5)
        brada('bord',(s*54,15,0),(2.4,3.4,34),A([.40,.30,.20]),slit=.5)
    for x in(-60,-48,48,60):
        for z in(-16,-11,-3,3,11,16): skruv('bord',(x,43.6,z),None,.5)
# ---------- skivspelarna (skivan snurrar i spelet och är en egen del) ----------
def spelare(s):
    x=s*42; ask('rigg',(x,48.2,0),(41,5.4,33),SV2,.9,5); ask('rigg',(x,51.2,0),(40,1,32),A([.19,.195,.21]),.4,5)
    for a in(-1,1):
        for b in(-1,1): svarv('rigg',(x+a*16.5,43.5,b*13),[(0,0),(2.6,0),(2.7,1.3),(2.1,2.1),(0,2.1)],SV,14)
    svarv('rigg',(x-4,51.5,0),[(13.9,0),(14.3,.3),(14.3,1.7),(13.9,2),(13.3,2),(13.1,1.7),(0,1.7)],lambda P:np.where(((np.hypot(P[:,0],P[:,2])>13.9)&(np.floor(np.arctan2(P[:,2],P[:,0])*14.3+np.floor(P[:,1]*2.4)*.5)%2==0))[:,None],LJ,GR),90)   # tallriken med prickarna i kanten
    svarv('rigg',(x+14.3,51.6,-10.4),[(0,0),(4.3,0),(4.3,1),(3.4,1.3),(3.2,3.3),(2.3,3.8),(0,3.8)],STAL,24)                    # tonarmens fäste
    sladd('rigg',[(x+14.4,56,-14.5),(x+14.3,56.1,-10),(x+14.1,56,-3),(x+12.6,55.7,3),(x+9.6,55.4,7)],LJ,.55,16); svarv('rigg',(x+14.4,56,-14),[(0,-2),(1.7,-2),(1.9,-1),(1.9,1.6),(0,1.7)],SV,14,rot=FR); ask('rigg',(x+8.6,55,8.2),(2.4,1.3,4),SV,.25,3,(0,-.6,0)); ask('rigg',(x+8.2,54.4,9.4),(.5,1.4,.5),LJ,.1,3)
    ask('rigg',(x+16.3,52.1,6),(3.4,.8,15),SV,.2,3); ask('rigg',(x+16.3,52.9,6+s*2.4),(3,1.2,1.7),LJ,.3,3)                       # tempot
    for i in range(7): ask('rigg',(x+18.6,52,.2+i*1.95),(.9,.25,.28),LJ,.05,3)
    ask('rigg',(x-16.4,52.1,13),(4.2,1,3),GR,.3,3); svarv('rigg',(x-17,51.6,8.6),[(0,0),(1.5,0),(1.4,1.5),(0,1.7)],STAL,14); svarv('rigg',(x+4.5,51.6,13.6),[(0,0),(1.1,0),(.9,2.4),(0,2.6)],LJ,12)
if vill('rigg'):
    spelare(-1); spelare(1)
    # mixern: plåten med reglagen, rattarna i fyra kolumner
    ask('rigg',(0,47.9,0),(37,8.4,33),SV,.9,5); ask('rigg',(0,52.4,0),(35.6,.8,31.6),A([.155,.16,.18]),.2,4)
    for i in range(4):
        x=-12.9+i*7.1
        for j in range(4):
            svarv('rigg',(x,52.7,-12.4+j*4.3),[(0,0),(1.65,0),(1.6,.5),(1.15,.7),(1.05,2.1),(0,2.25)],[A([.72,.24,.10]),GR,GR,A([.20,.38,.62])][j],13); ask('rigg',(x,55,-13+j*4.3),(.3,.2,1.1),LJ,.04,3)
        ask('rigg',(x,52.95,8.2),(1,.3,10),A([.02,.02,.025]),.05,4); ask('rigg',(x,54,5.4+(i*2.7)%5.6),(2.9,1.7,1.9),[LJ,GR,LJ,A([.75,.20,.12])][i],.35,3)
    ask('rigg',(-1.2,52.95,14.6),(17,.3,.9),A([.02,.02,.025]),.05,4); ask('rigg',(3.2,54,14.6),(1.9,1.8,2.7),LJ,.35,3)
    for a in(-1,1):
        for b in(-1,1): skruv('rigg',(a*16.6,52.9,b*14.6))
        ask('rigg',(a*18.6,50,0),(1,5,20),SV2,.3,5)
    # hörlurarna hänger över högra kanten på mixern
    for k in(-1,1): svarv('rigg',(20.4,56+k*0,-6+k*6.2),[(0,-1.7),(3.4,-1.7),(4,-.6),(4,.7),(3,1.5),(0,1.6)],lambda P:np.where((P[:,1]<-.3)[:,None],SV*1.5,A([.62,.20,.10])),18,rot=(math.pi/2*k,0,0))
    sladd('rigg',[(20.4,56,-11.4),(20.6,62,-10.6),(20.8,64.8,-6),(20.6,62,-1.4),(20.4,56,-.6)],SV2,.8,16)
    # på bordet: skivor som står lutade i en back bakom, en öl, en flaska vatten, ficklampan, tejpen, askfatet
    svarv('rigg',(-68,43.5,8),[(0,0),(2.5,0),(3.1,.9),(3.1,9.7),(2.6,10.6),(2.7,11.1),(2.4,10.8),(0,10.7)],lambda P:mix(hv_(A([.70,.64,.44]),P),A([.58,.15,.09]),1.*((P[:,1]>3)&(P[:,1]<7.6))),22)
    svarv('rigg',(-69.5,43.5,-3),[(0,0),(2.5,0),(2.8,.7),(2.8,5),(2.5,5.6),(2.8,6.2),(2.8,10.6),(1.3,13),(1.3,14),(1.6,14),(1.6,15.5),(0,15.6)],lambda P:np.where((P[:,1]>13.8)[:,None],BLA,A([.48,.58,.60])),18)
    svarv('rigg',(69,43.5,10),[(2.1,0),(4.1,0),(4.1,3.4),(2.1,3.4),(2.1,0)],A([.44,.45,.46]),24); svarv('rigg',(68,43.5,0),[(0,0),(3.6,0),(4.2,1.5),(3.7,1.6),(3,.5),(0,.5)],GR,20)
    for i in range(4): v=i*1.7; rep('rigg',[(68+math.cos(v)*1,44.5,math.sin(v)*1,.38),(68+math.cos(v)*2.6,44.8,math.sin(v)*2.6,.38)],A([.80,.72,.58]),2,6)
    # arbetslampan i klämma på kanten
    ask('rigg',(71,44.6,-12),(5,5,3.4),A([.66,.36,.08]),.5,3); sladd('rigg',[(71,46,-12),(73,54,-12),(71,61,-9),(65,63,-5)],SV2,.7,14); svarv('rigg',(63,61.6,-3.6),[(1.4,3.6),(1.8,1.6),(5.2,-2.6),(5.5,-3),(5,-2.9),(1.4,1.2)],A([.66,.36,.08]),22,rot=(.5,0,.5))
    # under bordet: slutstegen i sin låda, två backar skivor och grenuttaget
    ask('rigg',(-19,17,0),(46,31,30),A([.16,.145,.13]),.8,6)
    for i in range(3):
        y=7.4+i*9.6; ask('rigg',(-19,y,15.3),(42,8.6,1.4),[GR,SV2,GR*.8][i],.25,5)
        for k in(-1,1): sladd('rigg',[(-19+k*18.5,y-2.6,16),(-19+k*18.5,y-2.2,18.4),(-19+k*18.5,y+2.2,18.4),(-19+k*18.5,y+2.6,16)],STAL,.5,8)
        for k in(-1,1): svarv('rigg',(-19+k*8,y,16),[(0,0),(2.1,0),(1.9,1.6),(0,1.8)],LJ*.8,16,rot=FR)
        for k in range(5): ask('rigg',(-23+k*2,y+2.4,16.1),(1.1,.7,.3),A([.25,.62,.22]) if k<3 else A([.80,.45,.10]),.05,3)
    for a in(-1,1):
        for y in(2.4,31.6): ask('rigg',(-19+a*22,y,14),(3.4,3.4,3.4),STAL,.5,3)
    FODR=[A(c) for c in([.62,.16,.10],[.80,.66,.22],[.15,.28,.45],[.72,.70,.62],[.20,.42,.30],[.10,.10,.12],[.56,.30,.52],[.78,.40,.12],[.40,.56,.58])]
    for x,fa,ro in((22,A([.55,.13,.09]),.06),(44,A([.13,.27,.47]),-.05)):
        M=lambda P,x=x,ro=ro:P@vr(0,ro,0).T+A([x,0,2]); w,h,l=19.5,17,26
        for a in(-1,1):
            for y in(2.5,7.5,12.5,16): ask('rigg',(a*w/2,y,0),(1.3,2.7,l),fa,.3,6,M=M); ask('rigg',(0,y,a*l/2),(w,2.7,1.3),fa,.3,6,M=M)
            for b in(-1,1): ask('rigg',(a*w/2,h/2,b*l/2),(1.9,h+.8,1.9),fa*.85,.4,6,M=M)
        ask('rigg',(0,1,0),(w,1.4,l),fa*.8,.3,6,M=M)
        for i in range(22): ask('rigg',(slump(-.3,.3),10.4+slump(-.7,.9),-11.4+i*1.04),(17.4,17.6,.62),FODR[(i*5+int(x))%9]*slump(.75,1.1),.1,6,(slump(-.09,.02),0,slump(-.02,.02)),M=M)
    ask('rigg',(0,3.2,-19),(26,3.4,5),LJ,.7,4)
    for i in range(4): skiv('rigg',(-9+i*6,5,-19),1.9,.5,SV2,14); ask('rigg',(-9+i*6,7,-19),(2.9,4,2.9),SV,.5,3)
    for i,(a,b) in enumerate((((-42,48,-16),(-9,9,-19)),((42,48,-16),(-3,9,-19)),((0,48,-16),(3,9,-19)),((-19,24,-15),(9,9,-19)))): m=[(a[0]+b[0])/2+(-1)**i*7,10+i*3,-25-i*1.4]; sladd('rigg',[a,(a[0],a[1]-2,-21),(a[0]*.9+m[0]*.1,28,-24),m,(b[0],b[1]+5,-21),b],SV,.7,26)
    for s in(-1,1):                                                                      # kablarna ut till högtalarna, i slingor på marken
        K=[(s*20,20,-15),(s*40,4,-22),(s*62,.9,-20)]+[(s*(70+9*math.cos(v)),1+i*.12,-14+8*math.sin(v)) for i,v in enumerate(np.linspace(-1.5,9,13))]+[(s*88,.9,-6),(s*104,.9,4)]; sladd('rigg',K,[A([.70,.33,.07]),SV][s>0],.75,64)
    svarv('rigg',(-70,11,-4),[(3.4,-7.5),(10.6,-7.5),(10.9,-7.2),(10.9,-6.3),(10.5,-6),(4.6,-5.8),(4.6,5.8),(10.5,6),(10.9,6.3),(10.9,7.2),(10.6,7.5),(3.4,7.5)],A([.58,.16,.09]),36,rot=(0,.3,math.pi/2))    # den långa sladden
    M=lambda P:P@vr(0,.3,math.pi/2).T+A([-70,11,-4])
    sladd_=[(math.cos(v)*(8.2+.5*math.sin(v*.5)),-5.2+10.4*(.5-.5*math.cos(v/6)),math.sin(v)*(8.2+.5*math.sin(v*.5)),.72) for v in np.linspace(0,6.283*9,200)]; p,f=ror(sladd_,0,6); stycke('rigg',M(p),f,np.clip(A([.80,.38,.07])*(1+.08*rng.normal(0,1,(len(p),1))),0,1),.3)
if vill('skiva'):
    def f(P): r=np.hypot(P[:,0],P[:,2]); c=mix(hv_(A([.045,.045,.055]),P),A([.16,.16,.19]),.8*(np.sin(r*5.2)>.55)*(r>4.6)); c=mix(c,A([.80,.44,.10]),1.*(r<4.4)); c=mix(c,A([.10,.06,.04]),1.*((r<4.4)&(r>1)&(np.abs(P[:,2]-1.9)<.5)&(np.abs(P[:,0])<2.6))); return mix(c,LJ,1.*(r<.6))
    svarv('skiva',(0,0,0),[(0,-.25),(13,-.25),(13.2,0),(13,.25)]+[(r,.25) for r in np.arange(12.6,.3,-.4)]+[(.3,1.5),(0,1.6)],f,60)
# ---------- högtalarna ----------
def element(d,c,r,mt=1.):
    svarv(d,c,[(r*1.16,-.4),(r*1.16,.7),(r*1.10,1),(r*1.02,1),(r*.98,1.5),(r*.88,1.7),(r*.80,1),(r*.78,.1),(r*.34,-r*.30),(r*.32,-r*.16),(r*.20,0),(0,r*.05)],lambda P:np.where((np.hypot(P[:,0],P[:,2])>r*1.04)[:,None],GR,np.where((np.hypot(P[:,0],P[:,2])>r*.79)[:,None],SV*.8,np.where((np.hypot(P[:,0],P[:,2])>r*.33)[:,None],A([.17,.165,.16]),A([.30,.30,.32])))),34,mt,rot=FR)
    for i in range(8): v=i*.785+.2; skruv(d,(c[0]+math.cos(v)*r*1.09,c[1]+math.sin(v)*r*1.09,c[2]+1),FR,.5)
def horna(d,b,h,t,hand=True):
    for x in(-1,1):
        for y in(-1,1):
            for z in(-1,1): ask(d,(x*(b/2-1.4),y*(h/2-1.4),z*(t/2-1.4)),(3.6,3.6,3.6),STAL*.8,.7,4)
    if hand:
        for x in(-1,1): ask(d,(x*(b/2+.1),h*.08,0),(.7,6,13),SV*.5,.3,4); sladd(d,[(x*(b/2+.3),h*.08,-5),(x*(b/2+1.8),h*.08,-4),(x*(b/2+1.8),h*.08,4),(x*(b/2+.3),h*.08,5)],GR,.7,10)
matta=lambda P:np.clip(SV2*(1+.35*np.sign(brus(P,2.1))*.4+.16*rng.normal(0,1,len(P)))[:,None],0,1)
if vill('topp'):
    ask('topp',(0,0,-.6),(36,66,27),matta,.9,3); ask('topp',(0,0,13),(32.5,62.5,1),SV*.7,.3,5); horna('topp',36,66,28); element('topp',(0,-12,13.6),11.4)
    for i,(w,h,z) in enumerate(((27,15,14.2),(22,11.4,13.4),(15,7.6,11.4),(8,4.4,8.4))): ask('topp',(0,19,z-.0+(-i*.02)),(w,h,.8),[GR,SV2,SV,A([.02,.02,.025])][i],.3,5)
    for k in(-1,1): ask('topp',(0,19+k*6.6,14.5),(25,1.3,1.6),GR*.9,.4,4); ask('topp',(k*12.6,19,14.5),(1.3,13,1.6),GR*.9,.4,4); ask('topp',(k*4.4,19,14.3),(.8,11,1.2),GR*.8,.2,4)
    svarv('topp',(11,2.6,13.7),[(0,0),(2.6,0),(2.5,.6),(1.4,.8),(0,.3)],GR,16,rot=FR); ask('topp',(-10,2.8,13.8),(9,2.6,.5),A([.72,.60,.24]),.2,3)
    for y in(-22,22):                                                                    # spännbanden runt stammen, med spärren på sidan
        K=[(18.6,y,13.2),(18.9,y,0),(18.7,y,-14),(13,y+.4,-34),(0,y+.6,-45),(-13,y+.4,-34),(-18.7,y,-14),(-18.9,y,0),(-18.6,y,13.2),(-17,y,14.6),(0,y,14.9),(17,y,14.6),(18.6,y,13.2)]; C=kurva(A(K),60)
        for ut in(0,):
            R=[]; n=len(C); T=np.gradient(C,axis=0); N=np.cross(T,A([0,1,0])); N/=np.linalg.norm(N,axis=1,keepdims=True); N*=np.sign((N*C).sum(1)).reshape(-1,1)
            for c,m in zip(C,N): R.append([c+A([0,2.1,0])+m*.25,c+A([0,-2.1,0])+m*.25,c+A([0,-2.1,0])-m*.25,c+A([0,2.1,0])-m*.25])
            p,f=vand(*varv([[tuple(q) for q in r] for r in R])); stycke('topp',p,f,np.clip(BLA*(1+.10*rng.normal(0,1,(len(p),1))),0,1),.3)
        ask('topp',(19.9,y,4),(1.8,5,8),STAL,.4,3); ask('topp',(21.2,y+1,7),(1.3,3.8,6),STAL*.8,.4,3,(0,.25,0))
if vill('bas'):
    ask('bas',(0,0,-.5),(52,50,41),matta,.9,3); ask('bas',(0,0,20.2),(48.5,46.5,1),SV*.7,.3,5); horna('bas',52,50,42); element('bas',(0,1,20.8),18.6)
    for x in(-1,1):
        svarv('bas',(x*19.6,-18.6,20.6),[(0,0),(3.5,0),(3.4,.7),(2.6,.7),(2.4,-.2),(0,-.3)],SV*.5,18,rot=FR)
        for z in(-1,1): svarv('bas',(x*19,-25.6,z*14),[(0,0),(2.6,0),(2.4,1.6),(0,1.6)],SV,12)
    for i in range(6): ask('bas',(0,-15+i*6.4,22.9+(.8 if 0<i<5 else .1)),(38,.55,.55),GR*.8,.1,8)
    for i in range(6): ask('bas',(-16+i*6.4,1,22.7+(.8 if 0<i<5 else .1)),(.55,38,.55),GR*.8,.1,8)
# ---------- lasern på sin hylla, och lampan som lyser upp granarna ----------
if vill('laser'):
    ask('laser',(0,0,0),(20,10,15),SV2,.7,3)
    for i in range(7): ask('laser',(0,5.5,-6+i*2),(18.4,1.6,.6),GR*.7,.15,6)
    for s in(-1,1): svarv('laser',(s*10.2,0,0),[(0,0),(3.2,0),(3.1,.9),(2.2,1),(0,.3)],SV*.6,20,rot=(0,0,-s*math.pi/2)); sladd('laser',[(s*9,-3,8),(s*11.4,-6.4,4),(s*11.4,-6.4,-4),(s*9,-3,-8)],STAL,.7,12)
    ask('laser',(-3,1,7.8),(8,4.4,.6),A([.78,.62,.10]),.15,3); ask('laser',(-3,1,8.1),(1,2.6,.3),SV,.1,3); skiv('laser',(6,1,7.8),1.2,.6,A([.62,.10,.07]),12,FR)
    sladd('laser',[(-6,-2,-7.5),(-7,-4,-10),(-6,-14,-11),(-9,-34,-10),(-8,-70,-9.6)],SV,.6,20)
if vill('lampa'):
    svarv('lampa',(0,12,0),[(0,-8.2),(3,-8.2),(3.3,-7.4),(5,-5.6),(6.1,-3),(6.2,3),(6.9,3.3),(6.9,4.3),(6.2,4.3),(5.8,2.2),(5.5,1),(0,.6)],lambda P:np.where((np.hypot(P[:,0],P[:,2])<5.6)[:,None]&(P[:,1:2]>.4),LJ,SV2),26,rot=(-.3,0,0))
    for s in(-1,1): ask('lampa',(s*7.5,7.6,0),(.7,11,2.4),GR,.2,4); svarv('lampa',(s*7.9,12,0),[(0,0),(1.9,0),(1.6,1.5),(0,1.6)],SV,10,rot=(0,0,-s*math.pi/2))
    ask('lampa',(0,1.6,0),(15.6,.8,3),GR,.2,4); ask('lampa',(0,.9,0),(9,1.2,12),SV,.3,4)
    for i in range(4): ask('lampa',(4.9*math.cos(i*1.571),17,4.9*math.sin(i*1.571)-1.4),(1.6,.5,1.6),GR,.1,3)
# ---------- det gröna överdraget: faller på utrustningen, lägger sig i veck och hänger ner nästan till marken ----------
def fall(bredd,djup,kropp,start,steg=3.,bilder=58,vrid=0.,boj=.35,cell=2.2,ring=None,fro=0):
    k,kf=voxel([lada(c,s) for c,s in kropp],cell,3,.5); S_=.01; K=obj(k*S_,kf,'kropp'); K.modifiers.new('c','COLLISION'); K.collision.thickness_outer=.006; K.collision.cloth_friction=18; K.collision.damping=.7
    nx,nz=int(bredd/steg),int(djup/steg); Q=A([[-bredd/2+bredd*i/nx,-djup/2+djup*j/nz] for i in range(nx+1) for j in range(nz+1)]); F=[[i*(nz+1)+j,i*(nz+1)+j+1,(i+1)*(nz+1)+j+1,(i+1)*(nz+1)+j] for i in range(nx) for j in range(nz)]
    c,s=math.cos(vrid),math.sin(vrid); r=np.random.default_rng(fro); P=np.c_[Q[:,0]*c-Q[:,1]*s,start[1]+.5*np.sin(Q[:,0]*.21+fro)+.5*np.sin(Q[:,1]*.27+fro*2)+r.normal(0,.05,len(Q)),Q[:,0]*s+Q[:,1]*c]+A([start[0],0,start[2]])
    o=obj(P*S_,F,'duk'); m=o.modifiers.new('t','CLOTH'); t=m.settings; t.quality=8; t.mass=.45; t.tension_stiffness=t.compression_stiffness=22; t.shear_stiffness=9; t.bending_stiffness=boj; t.tension_damping=t.compression_damping=9; t.air_damping=1.6; q=m.collision_settings; q.use_collision=True; q.collision_quality=4; q.distance_min=.006; q.use_self_collision=True; q.self_distance_min=.006; m.point_cache.frame_end=bilder+2; sc=bpy.context.scene; sc.frame_start=1; sc.frame_end=bilder+2
    for b in range(1,bilder+1): sc.frame_set(b)
    p,f=nat(o,False); sc.frame_set(1)
    for x in(o,K): d=x.data; bpy.data.objects.remove(x); bpy.data.meshes.remove(d)
    return p/S_,f,Q
def repring(d,P,y,farg,n=72,r=.75,knut=0.):
    """ett rep runt det täckta på höjden y: följer tygets utsida. Ger också hur långt ut repet ligger åt varje håll"""
    m=(np.abs(P[:,1]-y)<5); q=P[m]; c=A([(P[:,0].min()+P[:,0].max())/2,(P[:,2].min()+P[:,2].max())/2]); v=np.arctan2(q[:,2]-c[1],q[:,0]-c[0]); R=np.hypot(q[:,0]-c[0],q[:,2]-c[1]); ut=[]
    for i in range(n):
        a=-math.pi+i/n*2*math.pi; e=np.abs((v-a+math.pi)%(2*math.pi)-math.pi)<.13; ut.append(np.quantile(R[e],.55) if e.any() else 0)
    ut=A(ut); ut[ut==0]=ut[ut>0].mean(); ut=np.convolve(np.r_[ut[-3:],ut,ut[:3]],np.ones(5)/5,'same')[3:-3]; return c,ut
def tarp(d,namn,P,F,Q,bredd,djup,repY,oglor=20,fro=0,knyt=1.):
    c,ut=repring(d,P,repY,None); v=np.arctan2(P[:,2]-c[1],P[:,0]-c[0]); R=np.hypot(P[:,0]-c[0],P[:,2]-c[1]); ur=np.interp(v,-math.pi+np.arange(len(ut)+1)/len(ut)*2*math.pi,np.r_[ut,ut[0]])-.6; w=np.exp(-((P[:,1]-repY)/4.2)**2); k=np.where(R>ur*.55,1-w*np.clip(R-ur,-2.5,30)/np.maximum(R,1)*.92*knyt,1); P=P.copy(); P[:,0]=c[0]+(P[:,0]-c[0])*k; P[:,2]=c[1]+(P[:,2]-c[1])*k   # repet snör ihop tyget
    P,F,Q=dela_(P,F,Q); P=mjuka(P,F,2); P[:,1]=np.maximum(P[:,1],.9 if d!='huva' else -99); N=normaler(P,F)
    if N[np.argmax(P[:,1])][1]<0: F=F[:,::-1]; N=-N
    def farg(Q):
        q3=np.c_[Q,Q[:,:1]*0]; x,z=Q.T; C=hv_(GRON,q3)*(1+.11*brus(q3,.07,fro)+.045*rng.normal(0,1,len(q3)))[:,None]; C*=(1+.07*np.sign(np.sin(x*2.1)*np.sin(z*2.1)))[:,None]
        fl=np.minimum(np.abs((x+bredd/2)%(bredd/6)-bredd/12),np.abs((z+djup/2)%(djup/4)-djup/8)); C=mix(C,GRON*1.75+.02,.55*sm(.8,.15,fl))                                       # vecken efter hur den legat hopvikt
        ka=np.minimum(bredd/2-np.abs(x),djup/2-np.abs(z)); C=mix(C,GRON*.55,.8*(ka<3.2)); C=mix(C,GRON*1.5,.6*sm(.5,.1,np.abs(ka-3.3))); C=mix(C,A([.17,.16,.10]),.55*sm(.35,1.1,brus(q3,.11,fro+4))); return C
    C=farg(Q)*(1-.25*sm(.2,-.5,N[:,1:2])); C=mix(C,A([.20,.16,.10]),.55*sm(10,1,P[:,1]+3*brus(P,.3))); stycke(d,P,F,np.clip(C,0,1),2.2); G=F[:,::-1]; stycke(d,P-N*.35,G,np.clip(C*.55,0,1),1.)
    # repet, knuten, öljetterna i kanten
    K=[(c[0]+math.cos(-math.pi+i/72*6.2832)*(ut[i%72]+.3),repY+.5*math.sin(i*.4),c[1]+math.sin(-math.pi+i/72*6.2832)*(ut[i%72]+.3),.8) for i in range(73)]; p,f=ror(K,150,7); stycke(d,p,f,np.clip(A([.70,.62,.44])*(1+.22*np.sign(np.sin(np.arange(len(p))*.9))[:,None]*.5),0,1),.3)
    i=int(72*.70); a=-math.pi+i/72*6.2832; e=A([c[0]+math.cos(a)*(ut[i]+1),repY,c[1]+math.sin(a)*(ut[i]+1)]); p,f=ell((0,0,0),(2,1.7,1.7),12,8); stycke(d,p+e,f,A([.66,.58,.40]),.3); t=A([-math.sin(a),0,math.cos(a)]); o=A([math.cos(a),0,math.sin(a)])
    for s in(-1,1): rep(d,[(*(e+o*.6),.6),(*(e+t*s*4+o*1.6+A([0,1.6,0])),.6),(*(e+t*s*4.6+o*1.4-A([0,1.4,0])),.6),(*(e+o*.8-A([0,.4,0])),.6)],A([.70,.62,.44]),12,6); rep(d,[(*(e+o*.8),.6),(*(e+t*s*2+o*1.6-A([0,5,0])),.6),(*(e+t*s*2.8+o*1.8-A([0,10,0])),.55)],A([.70,.62,.44]),8,6)
    LI=[]; L=[(-bredd/2+2+(bredd-4)*i/round(bredd/oglor),s*(djup/2-2)) for i in range(round(bredd/oglor)+1) for s in(-1,1)]+[(s*(bredd/2-2),-djup/2+2+(djup-4)*i/round(djup/oglor)) for i in range(1,round(djup/oglor)) for s in(-1,1)]
    for x,z in L:
        j=int(np.argmin((Q[:,0]-x)**2+(Q[:,1]-z)**2)); n_=N[j]; u=enh_(np.cross(n_,A([.31,.9,.2]))); w=np.cross(n_,u); R=[[tuple(P[j]+n_*(.15+h)+(u*math.cos(t)+w*math.sin(t))*r_) for t in np.arange(12)/12*6.2832] for r_,h in((1.75,0),(1.6,.35),(1.1,.4),(.8,.1),(.05,.05))]; p,f=varv(R); p=A(p);f=A(f); f=f if (normaler(p,f)@n_).mean()>0 else f[:,::-1]; stycke(d,p,f,np.where((np.linalg.norm(p-P[j],axis=1)<.9)[:,None],A([.03,.04,.03]),MASS),3.3); LI.append(P[j])
    # löv och barr som har ramlat ner, mest där den är platt
    up=np.where(N[:,1]>.72)[0]
    for i in rng.choice(up,min(len(up),int(bredd*.34)),False):
        n_=N[i]; u=enh_(np.cross(n_,A([math.cos(i),.1,math.sin(i)]))); w=np.cross(n_,u); g=slump(1.2,2.3); p=A([P[i]+n_*.3+u*a*g+w*b*g+n_*h for a,b,h in((-1.2,0,.1),(-.3,.62,.35),(1.1,0,.15),(-.3,-.62,.35))]); f=A([[0,2,1],[0,3,2]]); f=f if (normaler(p,f)@n_).mean()>0 else f[:,::-1]; stycke(d,p,f,[A([.62,.42,.10]),A([.50,.25,.08]),A([.40,.38,.12]),A([.66,.52,.16])][i%4],.3)
    return A(LI)
enh_=lambda v:A(v,float)/max(np.linalg.norm(v),1e-9)
def dela_(P,F,Q):
    n=len(P); E={}; L=[]
    def m(a,b):
        k=(min(a,b),max(a,b))
        if k not in E: E[k]=n+len(L); L.append(k)
        return E[k]
    G=[]
    for a,b,c in F: ab,bc,ca=m(a,b),m(b,c),m(c,a); G+=[[a,ab,ca],[ab,b,bc],[ca,bc,c],[ab,bc,ca]]
    L=A(L); return np.vstack([P,(P[L[:,0]]+P[L[:,1]])/2]),A(G),np.vstack([Q,(Q[L[:,0]]+Q[L[:,1]])/2])
MARK=((0,-4,0),(420,8,320))
if vill('presen'):
    P,F,Q=fall(236,132,[MARK,((0,22,0),(152,44,43)),((-42,48,0),(42,16,34)),((42,48,0),(42,16,34)),((0,48,0),(38,20,34)),((67,52,-4),(9,24,9)),((-69,48,2),(7,20,14)),((-70,11,-4),(18,22,22))],(0,76,0),3.4,62,.025,fro=3); LI=tarp('presen','',P,F,Q,236,132,24,22,3)
    # fyra pinnar med lina i hörnen, och tyngder på nederkanten
    for sx,sz in((-1,1),(1,1),(1,-1),(-1,-1)):
        e=LI[np.argmax(LI[:,0]*sx*.8+LI[:,2]*sz)]; b=A([e[0]+sx*9,0,e[2]+sz*6]); brada('presen',(b[0],4,b[2]),(2.2,12,2.2),A([.50,.38,.24]),rot=(-sz*.3,0,sx*.35),slit=.5); rep('presen',[(*e,.45),(*((e+b)/2+A([0,1.6,0])),.45),(b[0],6.5,b[2],.45)],A([.70,.62,.44]),10,6)
    for x,z,r in((-38,31,6),(22,33,7.4),(63,30,5.4),(-66,30,5.8)): sten('presen',(x,r*.45,z),(r*1.3,r*.8,r),A([.40,.41,.38]))
    p,f=ror([(-26,62,-3,3.4),(-6,62.4,1,3.6),(14,62,-2,3.3)],14,14); H=P[(np.abs(P[:,0]+6)<22)&(np.abs(P[:,2])<5)][:,1].max(); p[:,1]+=H+3.2-62; stycke('presen',p,f,lambda q:np.clip(mix(hv_(A([.36,.27,.19]),q),A([.60,.55,.46]),.6*sm(.2,.8,brus(q,.5)))*(1+.12*rng.normal(0,1,(len(q),1))),0,1),.3)   # en vedklabb ovanpå
if vill('hbas'):
    P,F,Q=fall(134,126,[((0,-4,0),(200,8,200)),((0,25.6,.6),(55,52.4,49))],(0,60,0),3.6,52,.03,cell=2.,fro=5); tarp('hbas','',P,F,Q,134,126,20,26,5)
if vill('huva'):
    # högtalaren på stammen: överdraget når ner över halva lådan och är snört två gånger. Nollan mitt i lådan
    P,F,Q=fall(112,104,[((0,0,1),(42,67,34))],(0,40,1),3.2,50,.03,cell=2.,fro=7); tarp('huva','',P,F,Q,112,104,6,24,7)
def uppstall(satt):
    for d,p in(('bord',(0,0,0)),('rigg',(0,0,0)),('skiva',(-46,53.6,0)),('topp',(-130,100,0)),('bas',(-130,25,0)),('laser',(120,20,0)),('lampa',(120,0,40)),('presen',(0,0,-260)),('hbas',(-130,0,-260)),('huva',(-130,110,-260))):
        if d in FARDIG: satt(d,d,p)
    if 'skiva' in FARDIG: satt('skiva','skiva2',(38,53.6,0))
BILDER={'hel':((-20,40,0),420,.45,230,40),'bak':((0,40,0),300,math.pi-.5,190,40),'presen':((-30,40,-260),420,.45,240,44)}
