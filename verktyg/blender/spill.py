# Blodet som flyger och ligger, och det som går sönder, på färden i slut A (blodbad.js och storby.js, SPIDEL). Läses in av bygg.py.
# Blodet är skulpterat som tjock vätska: armar som dras ut, droppar som släpper, hinnor som spricker, pölar med rundad kant. Ungefär 10 stort, skalas i spelet. +Y är åt det håll det flyger.
# Virket är brutet på riktigt: bräder med stickor i brottet. Höet är strån.
_sy=open(f'{HAR}/syssla.py',encoding='utf-8').read(); exec(compile(_sy[:_sy.index("if vill('tva'):")],f'{HAR}/syssla.py','exec')); exec(compile(_sy[_sy.index('def fl_korg'):_sy.index("TY=[[")],f'{HAR}/syssla.py','exec')) if 'def fl_korg' in _sy and "TY=[[" in _sy else None
B1=A([.40,.010,.012]); B2=A([.62,.030,.022]); B3=A([.15,.004,.008]); ROD=A([.50,.13,.09]); VITM=A([.84,.82,.75])
def blod(P):
    n=brus(P,.42,3); return np.clip(mix(mix(B1,B2,sm(.05,.8,n)),B3,sm(-.1,-.8,n)),0,1)
def kul(c,r,pl=1.): return ell(tuple(c),(r,r*pl,r),9,7)
def arm(fr,v,l,r0,r1,n=9,boj=.25,knopp=1.,dra=0.):
    """en arm av blod: smalnar av, böjer sig och slutar i en droppe"""
    p=A(fr,float); v=enh(A(v,float)); b=rng.normal(0,boj,3); L=[]
    for i in range(n):
        t=i/(n-1); r=r0*(1-t)**1.3+r1*(1+.35*math.sin(t*17+fr[0]*3)); L.append(kul(p,max(r,.3))); v=enh(v+b/n*2+A([0,-dra/n,0])); p=p+v*l/(n-1)
    L.append(kul(p,knopp)); return L,p,v
def vat(d,L,cell=.42,antal=900,mj=3):
    P,F=voxel(L,cell,mj); N=normaler(P,F); P=P+N*(brus(P,.5)*.10)[:,None]; P,F=glesa(P,F,antal); stycke(d,P,F,blod,1)
def los(d,c,r,drag=1.): p,f=ell(tuple(c),(r,r*drag,r),8,6); stycke(d,p,f,blod(p),1)
# ---------- smällen: armar åt alla håll framåt, hinna emellan ----------
for k,(nn,sp) in enumerate(((13,.75),(10,1.15),(15,.5))):
    if not vill(f'stank{k}'): continue
    rng=np.random.default_rng(40+k); L=[ell((0,0,0),(3.1,2.5,2.9),14,10)]
    for i in range(nn):
        a=i/nn*6.283+slump(-.3,.3); u=sp*slump(.25,1.1); v=(math.sin(a)*math.sin(u),math.cos(u),math.cos(a)*math.sin(u)); M_,p,w=arm((v[0]*1.2,v[1]*1.2,v[2]*1.2),v,slump(7,17),slump(1.1,1.9),slump(.28,.45),10,.5,slump(.6,1.25)); L+=M_
        for j in range(2): los(f'stank{k}',p+w*slump(1.6,5)+rng.normal(0,.5,3),slump(.35,.95),slump(1,1.9))
    for i in range(7): a=slump(0,6.28); L.append(ell((math.sin(a)*2.6,slump(1.5,3.6),math.cos(a)*2.6),(1.9,.55,1.9),9,6))
    vat(f'stank{k}',L,.44,1150)
# ---------- kronan: där något tungt slår ner i en pöl ----------
if vill('krona'):
    rng=np.random.default_rng(51); L=[]
    for i in range(30): a=i/30*6.283; L.append(ell((math.sin(a)*5.6,.9+.5*math.sin(a*5),math.cos(a)*5.6),(.95,1.5,.95),8,6))
    for i in range(15):
        a=i/15*6.283+slump(-.12,.12); M_,p,w=arm((math.sin(a)*5.9,1.8,math.cos(a)*5.9),(math.sin(a)*.62,1,math.cos(a)*.62),slump(4,9.5),.85,.3,8,.3,slump(.5,.95),.5); L+=M_; los('krona',p+w*slump(1.4,3.4),slump(.35,.8),1.3)
    vat('krona',L,.42,1300)
# ---------- strängar som dras ut mellan två droppar ----------
for k in range(3):
    if not vill(f'slinga{k}'): continue
    rng=np.random.default_rng(60+k); L=[]; f=slump(0,6); n=44; l=(26,20,32)[k]
    for i in range(n): t=i/(n-1); r=.34+.95*max(0,math.sin(t*(9+k*4)+f))**5+.9*(t<.06)+.75*(t>.95); L.append(kul((1.9*math.sin(t*5.2+f),t*l-l/2,1.6*math.sin(t*4.1+f*2)),r))
    vat(f'slinga{k}',L,.38,720)
    for i in range(4): los(f'slinga{k}',(slump(-3,3),slump(-l/2,l/2),slump(-3,3)),slump(.3,.7),1.5)
# ---------- hinnan: ett blad av blod med hål i, trasigt i kanten ----------
for k in range(2):
    if not vill(f'hinna{k}'): continue
    rng=np.random.default_rng(70+k); L=[]; f=slump(0,9)
    for i in range(-9,10):
        for j in range(-8,13):
            x,y=i*.95,j*.95; r=math.hypot(x/8.2,(y-1.5)/10.5)
            if r>1+.22*math.sin(math.atan2(y,x)*7+f) or math.sin(x*.72+f)*math.sin(y*.61+f*1.7)>.52-.25*r: continue
            L.append(ell((x,y,1.7*math.sin(x*.3+f)+.035*y*y),(.98,.98,.46+.25*(r>.8)),7,5))
    for i in range(9): a=slump(-1.25,1.25); M_,p,w=arm((math.sin(a)*6.6,2+math.cos(a)*7.6,1+2.2*math.cos(a)),(math.sin(a),math.cos(a),.25),slump(4,9),.75,.3,8,.4,slump(.5,.9)); L+=M_; los(f'hinna{k}',p+w*2.4,slump(.3,.7),1.5)
    vat(f'hinna{k}',L,.42,1500,2)
if vill('dropp'): vat('dropp',[kul((0,y,0),r) for y,r in((-.35,1.02),(0,1.),(.5,.84),(1,.64),(1.5,.47),(2,.33))],.17,150,3)
# ---------- pölarna: platta, rund kant, fingrar och stänk runt om. Tjockleken sätts i spelet ----------
for k in range(4):
    if not vill(f'pol{k}'): continue
    rng=np.random.default_rng(80+k); L=[ell((0,0,0),(5.6,.85,5.2),26,8)]
    for i in range(11): a=i/11*6.283+slump(-.25,.25); q=slump(3.4,6); L.append(ell((math.sin(a)*q,0,math.cos(a)*q),(slump(1.7,3.3),.8,slump(1.7,3.3)),14,7))
    for i in range((5,8,6,9)[k]):
        a=slump(0,6.28); q=slump(6.6,8.2)
        for j in range(7): r=(1.25-.13*j); L.append(ell((math.sin(a+.04*j)*(q+j*.62),0,math.cos(a+.04*j)*(q+j*.62)),(r,.62,r),9,6))
    for i in range(20): a=slump(0,6.28); q=slump(9,14.5); r=slump(.3,1.05); p,f=ell((math.sin(a)*q,0,math.cos(a)*q),(r,.45,r),9,5); stycke(f'pol{k}',p,f,blod(p),1)
    P,F=voxel(L,.5,3); P,F=glesa(P,F,900); stycke(f'pol{k}',P,F,blod,1)
# ---------- virket ----------
def brott(d,c,vag,w,t,farg,n=7,l=(3,11)):
    """stickor ur ett brott: långa och smala åt samma håll som ådringen"""
    for i in range(n):
        o=(i/(n-1)-.5)*w*.84; h=l[0]+(l[1]-l[0])*slump(0,1)**2; b=w/n*slump(.55,.95); K=[(c[0]+o,c[1]-vag*1.8,c[2],b),(c[0]+o+slump(-.2,.2),c[1]+vag*h*.45,c[2]+slump(-.2,.2)*t,b*.72),(c[0]+o+slump(-.5,.5)*b,c[1]+vag*h,c[2]+slump(-.4,.4)*t,.06)]
        q,f=ror(K,5,5,.4,runda=(0,0)); q=A(q); q[:,2]=c[2]+(q[:,2]-c[2])*min(1,t*.62/b); stycke(d,q,f,np.clip(farg*slump(.95,1.5)*(1+.1*rng.normal(0,1,(len(q),1))),0,1),.3)
LJT=A([.70,.54,.34])
for n_,mal,sd in(('spjalv',VITM,1),('spjalr',ROD,2)):
    for k in range(2):
        d=f'{n_}{k}'
        if not vill(d): continue
        rng=np.random.default_rng(100+sd*10+k); l=(46,32)[k]; brada(d,(0,0,0),(7,l,2),TRA,slit=.7,mal=mal); brott(d,(0,l/2,0),1,7,1.4,LJT,7); 
        if k: brott(d,(0,-l/2,0),-1,7,1.4,LJT,6,(2,7))
        else: brada(d,(0,-l/2-1.2,0),(4.4,4,2),TRA,slit=.7,mal=mal)
for k,(l,w,t) in enumerate(((58,11,3),(40,5.4,5),(76,6,4))):
    d=f'virke{k}'
    if not vill(d): continue
    rng=np.random.default_rng(140+k); brada(d,(0,0,0),(w,l,t),GRA if k==2 else TRA*1.15,slit=.6); brott(d,(0,l/2,0),1,w,t*.7,LJT,8,(4,15)); brott(d,(0,-l/2,0),-1,w,t*.7,LJT,6,(2,9))
if vill('flis'):
    rng=np.random.default_rng(150)
    for i in range(5): a=slump(-.3,.3); q,f=ror([(slump(-1,1),-slump(4,8),slump(-1,1),.1),(0,0,0,slump(.5,.9)),(math.sin(a)*8,slump(5,10),0,.07)],6,5,.4,runda=(0,0)); stycke('flis',q,f,np.clip(LJT*slump(.8,1.2)*np.ones((len(q),3)),0,1),.3)
# ett helt stycke staket som slitits loss: två reglar, spjälor på sned, några borta
for n_,mal,sd in(('stakv',VITM,5),('stakr',ROD,6)):
    if not vill(n_): continue
    rng=np.random.default_rng(160+sd)
    for y in(-13,13): brada(n_,(2,y,-2),(62,5,2.4),TRA,rot=(0,0,slump(-.05,.05)),slit=.6,mal=mal)
    for i,(h,dy,rz) in enumerate(((54,0,.04),(54,-2,-.07),(30,-12,.16),(54,1,.02),(38,-8,-.24))):
        x=-24+i*12.4; brada(n_,(x,dy,0),(7,h,2),TRA,rot=(0,0,rz),slit=.7,mal=mal)
        if h<50: brott(n_,(x-math.sin(rz)*h/2,dy+h/2,0),1,7,1.4,LJT,7,(3,9))
# halva långbordet, avbrutet på mitten
if vill('bordh'):
    rng=np.random.default_rng(170)
    for i in range(4): w=12.5; L_=slump(64,92); brada('bordh',(L_/2-45,0,(i-1.5)*w),(L_,3,w-.7),TRA,slit=.5)
    for i in range(4):
        for j in range(5): q,f=ror([(slump(18,46),0,(i-1.5)*12.5+slump(-5,5),1),(slump(48,54),slump(-1,1),(i-1.5)*12.5+slump(-5,5),.7),(slump(56,68),slump(-2,2),(i-1.5)*12.5+slump(-5,5),.08)],5,5,.4,runda=(0,0)); stycke('bordh',q,f,np.clip(LJT*slump(.9,1.2)*np.ones((len(q),3)),0,1),.3)
    for z in(-18,18): brada('bordh',(-34,-14,z),(4,26,4),TRA*.9,rot=(0,0,.12),slit=.5)
    brada('bordh',(-34,-12,0),(3,3,40),TRA*.85,slit=.3)
# höet: tofsar av strån
for k in range(2):
    if not vill(f'ho{k}'): continue
    rng=np.random.default_rng(180+k); n=(90,46)[k]; R=(15,9)[k]; P=[];F=[];C=[]
    for i in range(n):
        c=rng.normal(0,R*.34,3)*A([1,.6,1]); v=enh(rng.normal(0,1,3)*A([1,.55,1])); l=slump(.5,1.25)*R; s=enh(np.cross(v,[.2,1,.3]))*slump(.28,.5); b=A([0,-1,0])*slump(0,l*.16); m=len(P)
        for t in(-1,0,1): P+=[c+v*l*t*.5+b*abs(t)-s,c+v*l*t*.5+b*abs(t)+s]; C+=[A([.74,.60,.30])*slump(.6,1.15)]*2
        for j in(0,2): F+=[[m+j,m+j+1,m+j+2],[m+j+1,m+j+3,m+j+2],[m+j,m+j+2,m+j+1],[m+j+1,m+j+2,m+j+3]]
    stycke(f'ho{k}',A(P,float),A(F),np.clip(A(C),0,1),.3)
def uppstall(satt):
    L=[('stank0',0,0),('stank1',45,0),('stank2',90,0),('krona',135,0),('slinga0',170,0),('slinga1',185,0),('slinga2',200,0),('hinna0',230,0),('hinna1',262,0),('dropp',285,0),('pol0',0,60),('pol1',45,60),('pol2',90,60),('pol3',135,60),('spjalv0',400,0),('spjalv1',420,0),('spjalr0',440,0),('spjalr1',460,0),('virke0',490,0),('virke1',515,0),('virke2',540,0),('flis',565,0),('stakv',620,0),('stakr',700,0),('bordh',810,0),('ho0',900,0),('ho1',940,0)]
    for k,x,z in L:
        if k in FARDIG: satt(k,k,(x,0,z),vr=(0,0,0))
BILDER={'hel':((470,0,20),1100,.2,200,50),'blod':((140,0,20),330,.6,20,40),'small':((45,4,0),120,.15,20,40),'hinnor':((225,0,0),130,.1,15,40),'virke':((490,0,0),190,.1,25,40),'bitar':((770,0,0),330,.25,25,40)}
