# Såren i slut A: halsen, de avslitna lemmarna, magen, köttbitar och ben. Läses in av bygg.py. Används av blodbad.js (SARDEL).
# Allt är skulpterat som en enda våt klump med trasiga kanter, aldrig raka cylindrar och koner: det såg ut som plast.
exec(compile(open(f'{HAR}/delat.py',encoding='utf-8').read(),f'{HAR}/delat.py','exec'))
rng=np.random.default_rng(13); BEN=A([.84,.77,.60]); MORK=A([.19,.012,.016]); KOTT=A([.47,.045,.040]); LJUS=A([.68,.15,.11]); FETT=A([.72,.52,.34]); TARM=A([.66,.33,.28])
brus=lambda P,f=1.,s=0.: (np.sin(P[:,0]*1.9*f+s)*np.sin(P[:,1]*2.3*f+1.3+s)*np.sin(P[:,2]*2.1*f+.7)+.6*np.sin(P[:,0]*4.1*f+P[:,1]*3.3*f+s*2)*np.sin(P[:,2]*4.7*f-P[:,1]*2.1*f))
def fiber(P,riktn=(0,1,0)):
    """muskelns trådar: fina strimmor längs riktningen"""
    r=enh(riktn); a=enh(np.cross(r,[.3,.2,1.])); b=np.cross(r,a); return np.sin((P@a)*6.3+np.sin(P@r)*.8)*np.sin((P@b)*5.7+1)
def kott_(P,fett=None,r=(0,1,0)):
    n=brus(P); c=mix(KOTT,LJUS,sm(.05,.7,n)*.8); c=mix(c,MORK,sm(-.05,-.75,n)*.85); c=c*(1+.16*fiber(P,r))[:,None]
    return c if fett is None else mix(c,FETT*(1+.12*n)[:,None],fett)
def trasa(d,fr,vag,l,r,mt=1,farg=KOTT):
    """en slamsa: bred i fästet, smal och vriden i änden"""
    fr=A(fr,float); K=[(*fr,r)]; p=fr.copy(); v=enh(vag)
    for i in range(3): v=enh(v+rng.normal(0,.42,3)+A([0,-.1,0])); p=p+v*l/3; K.append((*p,r*(.9,.6,.22)[i]))
    q,f=ror(K,9,7,slump(.22,.42),runda=(0,1)); q=q+normaler(q,f)*(brus(q,1.3)*.14)[:,None]; stycke(d,q,f,lambda P:kott_(P,r=v)*farg/KOTT,mt)
def klump(L,cell=.34,mjuk=3,puckel=.35,antal=1500):
    P,F=voxel(L,cell,mjuk); N=normaler(P,F); P=P+N*(brus(P,.55)*puckel+brus(P,1.1,2)*puckel*.3)[:,None]; return glesa(P,F,antal)
def benpipa(d,K,r,slut):
    """ett brutet ben: rör med skarpa flisor i änden och mörk märg"""
    p,f=ror([(*q,r*k) for q,k in zip(K,np.linspace(1.08,.94,len(K)))],10,11,runda=(0,0)); p=p+normaler(p,f)*(brus(p,.7)*.12)[:,None]; stycke(d,p,f,lambda P:mix(BEN,A([.62,.24,.16]),.55*sm(0,.8,brus(P,.8,4))),1.2)
    e=enh(A(K[-1])-A(K[-2])); a=enh(np.cross(e,[.2,.3,1])); b=np.cross(e,a); stycke(d,*ell(A(K[-1])-e*.15,(r*.8,)*3,9,7),A([.24,.03,.03]),1)
    for i in range(5):                                                                     # få och ojämna flisor: många smala ser ut som fingrar
        t=i/5*6.283+slump(-.5,.5); o=(a*math.cos(t)+b*math.sin(t))*r*.82; q,f=ror([(*(A(K[-1])+o-e*.6),r*.5),(*(A(K[-1])+o*1.02+e*slut*slump(.05,.3)),r*.44),(*(A(K[-1])+o*.8+e*slut*slump(.25,.95)),.05)],5,5,.5); stycke(d,q,f,BEN*slump(.86,1.06),1.2)
# ---------- halsen: +Y uppåt, sitter nere i kragen ----------
L=[ell((0,-2.2,0),(5.5,3.4,5.2),20,14)]
for i in range(11): a=i/11*6.283; h=slump(-.6,1.5); L.append(ell((math.sin(a)*4.2,h-.6,math.cos(a)*3.9),(slump(1.2,1.9),slump(1.3,2.2),slump(1.2,1.8)),10,8))
P,F=klump(L,.32,3,.38,1900); stycke('hals',P,F,lambda P:kott_(P,.5*sm(4.8,5.6,np.hypot(P[:,0],P[:,2]))*sm(-.6,.6,P[:,1])),1)
for (x,z,r,h,fg) in((.3,2.5,1.55,2.6,A([.74,.46,.38])),(-1.5,1.0,.85,1.9,A([.50,.10,.12])),(2.3,.4,.5,1.8,A([.34,.05,.13])),(-2.7,-.5,.5,2.2,A([.55,.05,.05]))):     # luftstrupen, matstrupen och kärlen: rör som man ser ner i
    K=[(x,-1.5,z),(x*1.04,h*.4,z*1.05),(x*1.12,h,z*1.16)]; p,f=ror([(*q,r) for q in K],8,12,runda=(0,0)); rf=1+.07*np.sin(p[:,1]*5.2) if r>1 else 1; p=p+normaler(p,f)*((np.asarray(rf)-1)*3+brus(p,1.1)*.1)[:,None] if r>1 else p; stycke('hals',p,f,lambda P:fg*(1+.15*brus(P))[:,None],1)
    stycke('hals',*ell((x*1.1,h-.12,z*1.13),(r*.74,.22,r*.74),11,6),A([.06,.005,.01]),1)
benpipa('hals',[(0,-1,-2.1),(.1,1,-2.3),(.2,2.7,-2.7)],1.45,1.5)
for i in range(5): a=i*1.257+.4; stycke('hals',*ell((math.sin(a)*1.75,1.3,-2.3+math.cos(a)*1.6),(.75,.55,.75),8,6),BEN*.9,1.2)                         # kotan runt ryggmärgen
for i in range(13): a=i/13*6.283+slump(-.2,.2); trasa('hals',(math.sin(a)*4.7,slump(-.6,.7),math.cos(a)*4.4),(math.sin(a)*.9,slump(-.7,.5),math.cos(a)*.9),slump(1.2,2.6),slump(.6,1.3))
# ---------- lemmen: -Y utåt, radie 6 ----------
for d,sd in(('lem',5),('lem2',21)):
    rng=np.random.default_rng(sd); L=[ell((0,1.2,0),(5.7,3.6,5.7),20,14)]
    for i in range(9): a=i/9*6.283+slump(-.2,.2); q=slump(2.4,4.1); L.append(ell((math.sin(a)*q,slump(-1.9,.2),math.cos(a)*q),(slump(1.3,2.2),slump(1.4,2.8),slump(1.3,2.2)),10,8))
    P,F=klump(L,.34,3,.42,1700); stycke(d,P,F,lambda P:kott_(P,.5*sm(5.0,5.9,np.hypot(P[:,0],P[:,2]))*sm(1.2,-.4,P[:,1])),1)
    benpipa(d,[(.5,0,.2),(.6,-2.4,.3),(.9,-5.0+(sd>9)*1.4,.5)],1.35,2.4)
    for i in range(14): a=i/14*6.283+slump(-.25,.25); q=slump(1.9,5.0); trasa(d,(math.sin(a)*q,slump(-1.6,-.2),math.cos(a)*q),(math.sin(a)*.5,-1,math.cos(a)*.5),slump(1.6,4.6),slump(.6,1.4))
    for i in range(3): a=i*2.1+sd; trasa(d,(math.sin(a)*2.2,-1,math.cos(a)*2.2),(math.sin(a)*.2,-1,math.cos(a)*.2),slump(6,8),.42,1,A([.74,.62,.52]))                    # senor
# ---------- magen: +Z utåt, hålet är ungefär 20 brett och 16 högt ----------
rng=np.random.default_rng(3); L=[]
for i in range(22): a=i/22*6.283; rx,ry_=9.4+slump(-1.1,1.4),7.6+slump(-.9,1.2); L.append(ell((math.sin(a)*rx,math.cos(a)*ry_,slump(-.5,.7)),(slump(1.5,2.5),slump(1.4,2.3),slump(1.1,2.0)),10,8))
P,F=klump(L,.42,3,.4,2300); stycke('mage',P,F,lambda P:kott_(P,.42*sm(9.4,11.2,np.hypot(P[:,0],P[:,1]*1.2)),(0,0,1)),1)
p,f=ell((0,0,-1.6),(9.6,7.8,1.5),24,12); stycke('mage',p,f,lambda P:mix(MORK*.5,KOTT*.6,.5*sm(0,.8,brus(P,.7))),1)
for q in(-1,1):
    for k,(y,l) in enumerate(((5.2,8.6),(2.5,8.9))): K=[(q*l,y+.5,-.6),(q*l*.62,y+.9,1.0),(q*l*.30,y+.1,1.3),(q*slump(.8,1.6),y-1.0,.9)]; benpipa('mage',K,.78,1.3)   # revbenen, avbrutna mot mitten
# tarmarna: ett långt band i täta bukter som väller ut över kanten
K=[];n=22
for i in range(n): u=i/(n-1); r_=5.6*(1-.25*u); K.append((math.sin(i*1.25)*r_+slump(-.6,.6),-.6-u*6.6+math.sin(i*2.1)*1.0,1.4+1.5*math.sin(i*.9)+u*2.0,1.45+.18*math.sin(i*1.7)))
p,f=ror(K,190,11); N=normaler(p,f); p=p+N*(.16*np.sin(np.linspace(0,150,len(p)))+brus(p,.8)*.10)[:,None]
stycke('mage',p,f,lambda P:mix(mix(TARM,TARM*A([1.2,1.25,1.2]),sm(0,.8,brus(P,.6))),A([.42,.06,.09]),.8*sm(.62,.9,np.sin(P[:,0]*1.4+np.sin(P[:,1]*2.2)*1.4)*np.sin(P[:,1]*1.3+P[:,2]))),1)      # ådrorna
for i in range(20): a=i/20*6.283+slump(-.15,.15); trasa('mage',(math.sin(a)*slump(8.6,10.2),math.cos(a)*slump(6.8,8.2),.7),(math.sin(a)*slump(-.5,1),math.cos(a)*.7-.4,slump(.2,.9)),slump(1.6,3.4),slump(.7,1.5))
# ---------- bitarna ----------
for i,sd in enumerate((2,8,17)):
    rng=np.random.default_rng(sd); L=[ell((slump(-1.6,1.6),slump(-.7,.7),slump(-1.2,1.2)),(slump(1.1,2.3),slump(.8,1.4),slump(1.0,1.9)),10,8) for _ in range(5)]; P,F=klump(L,.3,2,.4,420); stycke(f'bit{i}',P,F,lambda P:kott_(P,.9*sm(.4,.9,brus(P,.5,sd)),(1,0,0)),1)
    for k in range(3): trasa(f'bit{i}',(slump(-1.5,1.5),0,slump(-1,1)),(slump(-1,1),.1,slump(-1,1)),slump(1.5,3),.5)
rng=np.random.default_rng(4); benpipa('ben',[(0,5,0),(.15,1,0),(0,-4.6,0)],1.0,2.2)
for x in(-1,1): stycke('ben',*ell((x*1.05,5.5,.1),(1.35,1.25,1.3),11,8),BEN,1.2)
P,F=klump([ell((0,3.6,0),(1.4,1.3,1.4),9,7),ell((.5,2.2,.3),(1.3,1.5,1.2),9,7)],.3,2,.35,240); stycke('ben',P,F,kott_,1)
benpipa('rev',[(-6,0,0),(-3.6,2.5,.3),(0,3.6,.6),(3.4,2.3,.5)],.85,1.8); P,F=klump([ell((-4.8,1.3,0),(1.5,1.2,1.2),9,7),ell((-1.6,3.2,.4),(1.4,1.0,1.1),9,7)],.3,2,.3,260); stycke('rev',P,F,kott_,1)
def uppstall(satt):
    satt('hals','hals',(-26,10,0)); satt('lem','lem',(-9,10,0)); satt('lem2','lem2',(6,10,0)); satt('mage','mage',(26,8,0))
    for i,k in enumerate(('bit0','bit1','bit2','ben','rev')): satt(k,k,(-24+i*12,-10,0))
BILDER={'hel':((0,1,0),150,.35,46,24),'hals':((-26,10,0),52,.3,36,20),'lem':((-2,8,0),62,.3,-12,24),'mage':((26,7,0),62,.25,16,24),'bitar':((0,-9,0),100,.3,40,26)}
