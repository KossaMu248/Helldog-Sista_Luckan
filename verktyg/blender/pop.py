# Delarna till ögonen på skaft (första mötet med Mona): ögonlocken, fästet bakom ögat, hjärtat, brynen, tänderna och tungan. Läses in av bygg.py (bas_roffe.json).
# Används av popogon.js, som också öppnar käken på det riktiga huvudet. mt 1 hud, 2.4 hår (samma yta som huvudet), övrigt har egen färg.
exec(compile(open(f'{HAR}/delat.py',encoding='utf-8').read(),f'{HAR}/delat.py','exec'))
k_=open(f'{HAR}/roffe.py',encoding='utf-8').read(); exec(compile(k_[:k_.index('# skägget: tofsar')],'huvud','exec')); DEL.clear()      # huvudets yta (HY), samma som i roffemodell.js
ROD=A([.60,.13,.12]); MORK=A([.16,.03,.03]); TAND=A([.90,.84,.68]); TUNG=A([.80,.22,.24])
# ---------- ögonlocken: vänster öga (spelarens höger), nollpunkt i ögats mitt på ansiktet. Spänd hud i en krage runt skaftet, tjockt övre lock, påse under ----------
C=A([3.3*W,.95,0]); z0=HY.ra((C[0],C[1],30),(0,0,-1))[2]; C[2]=z0
L=[]
for i in range(26):
    a=i/26*6.2832; up=max(0,math.cos(a)); ner=max(0,-math.cos(a)); rx,ry=2.35,1.95; x,y=math.sin(a)*rx,math.cos(a)*ry; h=HY.ra((C[0]+x*1.15,C[1]+y*1.15,30),(0,0,-1)); z=(h[2] if h is not None else z0)-z0
    L.append(ell((x,y,z*.75+.35+up*.25),(.78+.10*up,.70+.34*up+.16*ner,.95+.35*up+.1*ner),10,8))
P,F=voxel(L,.17,4); N=normaler(P,F); r=np.hypot(P[:,0],P[:,1]); a=np.arctan2(P[:,0],P[:,1]); d=np.zeros(len(P))
for q,(dy,s) in enumerate(((3.05,1),(3.55,.7))): d+=-.16*s*np.exp(-((r-dy)/.13)**2)*sm(.1,.7,np.cos(a))                                                       # vecken i övre locket
d+=-.05*np.cos(a*17)*sm(3.0,2.2,r)*sm(.3,1.,P[:,2])                                                                                                            # huden är spänd: små strålar inåt
P,F=glesa(P+N*d[:,None],F,1500)
def lockf(P):
    r=np.hypot(P[:,0]/1.1,P[:,1]); c=mix(np.broadcast_to(HUD,(len(P),3)),HUD*A([.78,.44,.38]),sm(2.35,1.7,r)*.9); return mix(c,ROD*.8,sm(1.75,1.35,r)*.8)
stycke('lock',P,F,lockf,1)
# ---------- fästet: köttet som griper om ögats baksida. Ögat har radie 1 (mitt i nollan, +z framåt) ----------
L=[ell((0,0,-.98),(.52,.52,.34),14,8)]
for i in range(7):
    a=i/7*6.2832+.2; l=(.62,.34,.55,.28,.66,.40,.5)[i]; K=[(math.sin(t)*math.sin(a)*1.0,math.sin(t)*math.cos(a)*1.0,-math.cos(t)*1.0,w) for t,w in((.25,.26),(.55,.2),(.55+l*.6,.13),(.62+l,.05))]; L.append(vand(*ror(K,9,8,.7)))
P,F=voxel(L,.05,3); P,F=glesa(P,F,900); stycke('faste',P,F,lambda P:mix(A([.66,.27,.24]),A([.50,.10,.11]),sm(-.95,-.3,P[:,2])),1)
# ---------- hjärtat: buktigt, ungefär 2 brett, framsidan +z ----------
t=np.arange(44)/44*6.2832; hx_=16*np.sin(t)**3/16; hy_=(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t)+2.5)/15.5; R=[]
for s,z in((.90,-.16),(1.0,-.06),(1.02,.06),(.95,.2),(.80,.33),(.58,.43),(.32,.48),(.1,.5)): R.append([(x*s,(y+.02)*s-.02*(1-s),z) for x,y in zip(hx_,hy_)])
P,F=vand(*varv(R)); n=len(P); P=np.vstack([P,[[0,0,.505]]]); k=n-44; F=np.vstack([F,[[k+(j+1)%44,k+j,n] for j in range(44)]])
if normaler(P,F)[n][2]<0: F[-44:]=F[-44:][:,::-1]
stycke('hjarta',P,F,lambda P:mix(A([.52,.03,.07]),A([.86,.07,.12]),sm(-.1,.4,P[:,2])),3.3)
# ---------- brynen: buskiga, nollpunkt mitt i brynet ----------
BR=A([.17,.13,.11])
for i in range(15):
    u=i/14; x=-2.5+u*5.2; y=.35*math.sin(u*2.6)-.2+slump(-.18,.18); lg=1.55-.5*u; v=.55+.75*u
    stycke('bryn',*ror([(x-.3,y-.35,0,.16),(x+.1*v,y,.42,.34),(x+.75*v,y+.35*(1-u)+.1,.5,.26),(x+lg*v,y+.55*(1-u)-.25*u+slump(-.12,.12),.28,.05)],8,6,.7),BR*slump(.75,1.7),2.4)
# ---------- tänderna: övre raden vid huvudet, nedre vid käken. Nollpunkt som huvudet, mun i y -6.1 ----------
def rad(d,y,s,bredd,antal,zf,hojd):
    """tandrad i en båge. s: 1 tänderna pekar uppåt, -1 nedåt"""
    b=lambda u:A([math.sin(u)*bredd,0,zf-bredd*1.15*(1-math.cos(u))])
    stycke(d,*ror([(*(b(u)+A([0,y-s*.35,-.15])),.62) for u in np.linspace(-1.25,1.25,15)],22,9,.9),lambda P:mix(A([.62,.20,.20]),A([.74,.30,.28]),sm(-.4,.4,(P[:,1]-y)*s)),3.3)
    for i in range(antal):
        u=(i-(antal-1)/2)/(antal-1)*2.05; c=b(u); w=.60*(1.25 if abs(u)<.35 else .95)*bredd/3.; h=hojd*(1.1 if abs(u)<.35 else .92+slump(-.1,.1)); lut=slump(-.09,.09); R=[]
        for hh,wx,wz in((-.25,.78,.5),(.2,.95,.52),(.65,1.,.42),(.92,.92,.28),(1.,.7,.14)): R.append([(math.copysign(abs(math.cos(v))**.6,math.cos(v))*w*wx,hh*h*s,math.copysign(abs(math.sin(v))**.6,math.sin(v))*.55*wz) for v in np.arange(12)/12*6.2832])
        R.append([(0,h*s*1.01,0)]*12); q,f=vand(*varv(R)); S_,C_=math.sin(u*.9),math.cos(u*.9); q=np.c_[q[:,0]+q[:,1]*lut,q[:,1],q[:,2]]; q=np.c_[q[:,0]*C_+q[:,2]*S_,q[:,1],-q[:,0]*S_+q[:,2]*C_]+c+A([0,y,.1]); fg=TAND*slump(.84,1.03)*(A([.9,.8,.55]) if (d=='tann' and i==1) else 1)
        stycke(d,q,f,lambda P,fg=fg:mix(fg*A([.78,.66,.5]),fg,sm(-.2,.45,(P[:,1]-y)*s/h)),3.3)
rad('tanu',-5.55,-1,3.05,8,8.0,1.35); rad('tann',-6.9,1,2.8,8,7.5,1.25)
# ---------- tungan: rak längs +z, 1 lång. x bredd och y tjocklek i huvudets mått. Böjs i popogon.js ----------
n,m=46,20; R=[]
for i in range(n):
    u=i/(n-1); b=(2.35+.55*math.sin(min(1,u/.62)*1.5708))*(1-max(0,(u-.85)/.15)**2)**.5 if u<1 else .02; tj=(1.05-.42*u)*(1-max(0,(u-.86)/.14)**3)**.5 if u<1 else .02; R.append([])
    for j in range(m):
        v=j/m*6.2832; c,s=math.cos(v),math.sin(v); x=math.copysign(abs(c)**.8,c)*b; y=math.copysign(abs(s)**.9,s)*tj; y-=(.46*tj*math.exp(-(x/.42)**2) if s>0 else 0)*sm(.02,.2,u)*sm(1,.86,u); y+=.16*(x/max(b,.1))**2*tj*2; R[-1].append((x,y,u))
P,F=vand(*varv(R)); stycke('tunga',P,F,lambda P:np.clip(mix(mix(TUNG*A([.72,.62,.66]),TUNG,sm(-.3,.5,P[:,1])),TUNG*A([.66,.35,.42]),.8*np.exp(-(P[:,0]/.34)**2)*sm(.0,.3,P[:,1]))*(1+.05*np.sin(P[:,2]*260)*np.sin(P[:,0]*9))[:,None],0,1),3.3)
def uppstall(satt): satt('lock','Lock',(0,0,0)); satt('bryn','Bryn',(0,6,0)); satt('faste','Fäste',(12,0,0),(4,4,4)); satt('hjarta','Hjärta',(24,0,0),(4,4,4)); satt('tanu','Tänder uppe',(-14,6,-6)); satt('tann','Tänder nere',(-14,4,-6)); satt('tunga','Tunga',(-26,0,0),(1,1,20))
BILDER=dict(hel=((0,1,0),110,.25,16,36))
