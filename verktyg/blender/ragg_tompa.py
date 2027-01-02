# Tompa: bred och rund, bar mage, skinnväst. Brylkräm, polisonger och mörka glasögon. Läses in av raggare.py.
# ---- huvudet ----
d,W,hud,Y,P,F=huvud(n,sp,.5,1.); oron(d,W,hud,Y,n_=1.05); h=hx(sp['hair'])*1.25; BLA=A([.16,.20,.30])
for q in(-1,1):                                                                            # solglasögon, mitt i natten
    g=[[A([q*(3.55+math.sin(a)*s_*2.75)*W,1.1+math.cos(a)*s_*1.95*(1.1 if math.cos(a)<0 else .9),10.35+e-abs(math.sin(a)*s_*q+.5)*.25]) for a in np.arange(26)/26*6.2832] for s_,e in((1.,-.5),(1.,.1),(.94,.28),(.85,.16))]; p,f=vand(*varv(g)); c=len(p); p=np.vstack([p,[np.mean(g[3],axis=0)+A([0,0,.1])]]); f2=A([[78+j,78+(j+1)%26,c] for j in range(26)]); f2=f2[:,::-1] if normaler(p,f2)[c][2]<0 else f2
    stycke(d,p,f,A([.10,.08,.07]),3.3); stycke(d,p,f2,lambda P:mix(A([.03,.03,.04]),A([.20,.23,.27]),sm(.2,2.2,P[:,1]-1.1+(P[:,0]*q-3.5)*.3)),3.3); stycke(d,*ror([(q*6.2*W,1.7,9.9,.38),(q*8.6*W,1.7,6,.36),(q*9.6*W,1.5,-.5,.36)],8,8),A([.10,.08,.07]),3.3); stycke(d,*ell((q*6.1*W,1.9,10.25),(.34,.24,.16),8,6),MASS*1.3,3.3)
stycke(d,*ror([(-1.2,1.9,10.7,.4),(0,2.3,10.9,.4),(1.2,1.9,10.7,.4)],6,8),A([.10,.08,.07]),3.3)
LN=kortlinje(W,7.9,2.6,-5.5,1.2); TP,TF=TAT[d]; l=LN(TP); m=(l>-.2); f=TF[m[TF].all(1)]; u=np.unique(f); ix=np.full(len(TP),-1); ix[u]=np.arange(len(u)); N=normaler(TP,TF); Q=TP[u]+N[u]*(.1+(.8+.9*sm(6,11,TP[u,1]))*sm(0,2.4,l[u]))[:,None]; skalhar(Q,ix[f],h); YH=Yta(Q,ix[f])
def pa_(L,r,lyft=.25):                                                                     # en kammad slinga längs huvudet
    K=[]
    for i,c in enumerate(kurva(L,8)): a,nn=YH.nara(c); K.append((*(a+nn*lyft),r*(.55,.9,1,1,1,1,.85,.2)[i]))
    return K
for x in np.linspace(-6.4,6.4,30): bunt(pa_([(x*.95,9.4-abs(x)*.1,7),(x*1.02,13.2-abs(x)*.2,2),(x*.9,11.5,-6),(x*.55,3,-12),(x*.22,-4,-11.5)],.62),8,h*rng.uniform(.85,1.2),.5,(0,1,-.4),1.,.13,.3,.9,.6)
for q in(-1,1):
    for i in range(15): bunt(pa_([(q*8.6,7.6-i*.55,4-i*.1),(q*9.4,6.2-i*.6,-2.5),(q*8,3.4-i*.62,-8),(q*(.5+i*.06),1-i*.45,-12)],.6),8,h*rng.uniform(.85,1.2),.5,(q,.3,0),1.,.13,.3,.8,.6)
for lag in(0,1):                                                                           # bågen: en rulle som faller framåt
    for i,x in enumerate(np.linspace(-5.7,5.7,15)): k=1-(x/7)**2; o=-.9*lag; bunt([(x*.9*W,10.5+o,2.5,1.0),(x*1.0*W,13.9+k*1.7+o,5.2,1.25),(x*1.02*W,14.6+k*2.5+o*1.2,8.6+o*.5,1.3),(x*.9*W+.4,11.9+k*1.9+o*.4,11.1+k*.9+o,1.05),(x*.72*W+.8,9.5+k*.8,9.6+o*.4,.25)],11,h*rng.uniform(.85,1.25),.75,(1,0,0),1.,.16,.5,1.0,.6)
for q in(-1,1):                                                                            # polisongerna
    for i in range(16): a=i/15; c0=A([q*8.4*W,3.6-a*4.6,2.2+(i%3)*1.0]); K=[]; 
    for i in range(30):
        c0=A([q*8.4*W,3.8-rng.uniform(0,6.6),rng.uniform(1.2,4.4)]); K=[]
        for t in(0,.5,1): a,nn=Y.nara(c0+A([0,-2.1*t,.5*t])); K.append((*(a+nn*(.2+.2*t)),(.4,.42,.05)[round(t*2)]))
        bunt(K,5,h*rng.uniform(.8,1.1),.6,(q,0,.4),1.,.12,.4,.3)
harklar(2600,.45); tid('har')
# ---- bålen: bar mage över bältet ----
b_=sp['b']; S_=17.5*w+b_*.4-4
P,F=voxel([ell((0,33,-.4),(18.6,14,12.6),30,20),ell((0,17.5,4.6),(23.4,17,20.6),34,26),ell((0,10,-2),(21.5,13,15),28,18),ell((0,46.8,-1),(7.6,6.5,7),18,12),ror([(0,44,-1.2,6.3),(0,54,.1,6.)],8,20)]+[ell((q*8.2,33.8,8.0),(9.0,6.2,6.2),20,14) for q in(-1,1)]+[ror([(q*5,45.5,-1.4,5.4),(q*12,43,-1.4,6.3),(q*S_,38.7,-1,7.)],12,18) for q in(-1,1)],.8,7)
P=hudform(P,F,[x for q in(-1,1) for x in(('v',[(q*2.4,29.8,16),(q*8.5,27.6,16),(q*15,30.5,12)],1.,.95),('v',[(q*15,9.5,16),(q*20,13,6),(q*19,14,-6)],1.1,.8),('v',[(q*12,6.5,-14),(q*18,10,-9),(q*21,12,0)],1.1,.6),('v',[(q*1.6,43.8,8),(q*6,44.2,7),(q*11,44.6,3)],.6,-.35),('v',[(q*1,53,5.5),(q*1.4,48,7),(q*1.4,44.4,8)],.55,-.3))]+[('v',[(0,40,12),(0,34,14),(0,29,16)],1.,.55),('v',[(0,42,-12),(0,30,-13),(0,14,-15)],1.1,.75),('b',(0,15.2,25),(1.25,1.5,2.4),-1.5),('v',[(-9,9.2,22),(0,8.0,24.5),(9,9.2,22)],1.,.55)])
BAS[n+'_torso']=(P,F,None,None); Yk=Yta(P,F); Ph,Fh=fin(P,F,1); N=normaler(Ph,Fh); c=hudfarg(Ph,N,sm(44,47,Ph[:,1]),.55,2)
for q in(-1,1):
    r=np.hypot(Ph[:,0]-q*9.6,(Ph[:,1]-32.4)*1.05); fr=Ph[:,2]>4; c=mix(c,HY*A([.78,.52,.46]),.85*sm(1.75,1.35,r)*fr); Ph=Ph+N*((.16*sm(1.7,1.4,r)+.55*np.exp(-(r/.5)**2))*fr)[:,None]
c=mix(c,HY*A([.6,.4,.33]),.8*sm(1.5,.5,np.hypot(Ph[:,0],(Ph[:,1]-15.2)*.85))*(Ph[:,2]>15)); i=np.where((Ph[:,2]>6))[0]; v=np.exp(-(Ph[i,0]/5.2)**2)*sm(29,33,Ph[i,1])*sm(43,39,Ph[i,1])+.9*np.exp(-(Ph[i,0]/1.1)**2)*sm(30,26,Ph[i,1])*sm(9,13,Ph[i,1])*(Ph[i,2]>12)+.12*np.exp(-(Ph[i,0]/9)**2)*sm(8,12,Ph[i,1])*sm(28,20,Ph[i,1]); j=rng.choice(i,330,p=v/v.sum()); c=har_(Yk,Ph[j],(0,-1,0),2.1,h*.8+.03,.075)(Ph,c.copy()); tid('bal')
OPP=lambda y:np.interp(y,[3,14,30,48],[11.5,9.6,6.4,6.2]); hal=lambda P:np.hypot(np.abs(P[:,0])-22.8,(P[:,1]-38)*.78)-8.4
def val(P): x,y,z=P.T; return np.minimum.reduce([y-2.4,49-y+np.where(z<0,1.6,0),hal(P),np.where(z>0,np.abs(x)-OPP(y),9),np.hypot(x,z+.6)-8.8+np.where(y<43.5,9,0)])
m=(val(Ph)<2.2)&(Ph[:,1]>1); H_('bal',Ph,Fh[m[Fh].all(1)],c,1,1900)
byxtop(20.2,15.6,'tompa_ben',A([.10,.08,.075]))
# ---- västen: skinn, med text på ryggen ----
V0,G=skal_(P,F,val,1.15); nal=sm(40.5,45,V0[:,1]); V1=duk(V0,G,(P,F),*eval(os.environ.get('VP','(np.maximum(nal,.3),.015,26,1.5,.5,.5,1.,4.,8,False,.3)'))); p,f,c=tyg_(V1,G,V0,(Duk('tompa_bak'),Duk('tompa_fram')),2,.8,1.,.26,tradf=A([.05,.045,.045])); nk=np.abs(brus(p,.55,2)); c=mix(c,c*.5,.5*sm(.05,0,nk)); H_('pa',p,f,c,3.3,3000); Yv=Yta(V1,G); tid('vast')
def krage(Yv,ut=5.4,spets=3.,a0=.62,farg=A([.15,.125,.115]),y0=48.6,mt=3.3,antal=620,tj=.6):
    """slagen på skinnvästen: står upp i nacken och faller ut"""
    R=[]; m=44
    for j,t in enumerate((0,.12,.25,.42,.6,.8,1.)):
        for i in range(m):
            s=i/(m-1); a=a0+s*(6.2832-2*a0); fr=abs(s*2-1); l=ut+spets*sm(.72,1.,fr); rr=8.3+1.6*(1-abs(math.cos(a)))+(0 if t<.2 else (t-.2)/.8*l); yy=y0-3.0*sm(.55,1,fr)-(0 if t<.2 else (t-.2)/.8*l*(.30+.95*sm(.5,1,fr))); q,nn=Yv.nara((math.sin(a)*rr,yy,math.cos(a)*rr-.8)); nn=nn if nn[1]>-.2 else -nn; R.append(q+nn*(.35,1.5,1.75,1.35,.95,.75,.65)[j]+A([0,(0,.9,.9,.4,.1,0,0)[j],0]))
    R=A(R); g=A([q for j in range(6) for i in range(m-1) for k in [j*m+i] for q in([k,k+1,k+m+1],[k,k+m+1,k+m])]); g=g if normaler(R,g)[3*m+m//2][1]>0 else g[:,::-1]; p,f=fin(R,g,2); N=normaler(p,f); c,hh=skinn_(1.5,farg*.8)(p,p,N); p,f=tjock(p+N*hh[:,None],f,tj); H_('pa',p,f,np.vstack([c,c*.6]),mt,antal)
krage(Yv)
for q in(-1,1):                                                                            # tryckknappar
    for y in(33,24,15,7):
        j=np.argmin(np.abs(V0[:,0]-q*(OPP(y)+1.3))+np.abs(V0[:,1]-y)+9*(V0[:,2]<0)); pt,nn=Yv.nara(V1[j]); nn=nn*np.sign(nn[2] or 1); a=enh(np.cross(nn,[0,1,.01])); e=np.cross(nn,a); R=[[pt+nn*hh+(a*math.cos(t)+e*math.sin(t))*.95*k for t in np.arange(20)/20*6.2832] for hh,k in((.1,1),(.5,1),(.8,.75),(.95,.4),(1.,.05))]; p,f=vand(*varv(R)); H_('pa',p,f,KROM_*1.1,3.3,40)
K=[]                                                                                       # kedjan till plånboken: riktiga länkar
for t in np.linspace(0,1,9): a=1.0+t*1.15; q=Yk.runt((0,1),a,4-2*math.sin(t*3.14)); K.append(q+A([math.sin(a),0,math.cos(a)])*(1.3+1.2*math.sin(t*3.14))-A([0,6*math.sin(t*3.14),0]))
C=kurva(K,34)[:,:3]; T=np.gradient(C,axis=0)
for i in range(33): t=enh(T[i]); a=enh(np.cross(t,[0,1,0] if i%2 else enh([C[i][0],0,C[i][2]]))); H_('bal',*ror([(*(C[i]+t*math.cos(v)*.95+a*math.sin(v)*.55),.2) for v in np.linspace(0,6.2832,13)],0,7,runda=(0,0)),KROM_,3.3,34)
# ---- armar, ben, kängor ----
arm('armv',7.3,5.2,'tompa_arm',1,.75,3); arm('armh',7.3,5.2,None,-1,.75,4); under('underv',5.7,1,None,5,h*.9+.03); under('underh',5.7,-1,'tompa_under',6,h*.9+.03)
ben(n,'tompa_ben',9.6,7.4,6.1); stovel_(hx('#2b2422'),hx('#14110f')); tid('ben')
