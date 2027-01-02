# Conny: lång och mager. Hockeyfrilla, skärmmössan är borta, tvättat linne, jeansväst med avklippta ärmar och märken. Läses in av raggare.py.
# ---- huvudet: skinnet, öronen och mustaschen ----
d,W,hud,Y,P,F=huvud(n,sp,.5,.9); oron(d,W,hud,Y,n_=1.05); h=hx(sp['hair']); m_=hx(sp['must'])*1.3
for q in(-1,1):
    for i in range(16):                                                                   # mustaschen: tunna strån
        t=i/15; K=[(q*x*W,y,Y.ra((q*x*W,y,30),(0,0,-1))[2]+u,r_) for x,y,r_,u in((.15+t*1.9,-3.75-t*.3+rng.uniform(-.1,.1),.2,.15),(.7+t*2.1,-4.4-t*.5,.24,.4),(1.2+t*2.5,-5.1-t*1.2+rng.uniform(-.2,.2),.05,.3))]; stycke(d,*ror(K,5,4,.7),m_*rng.uniform(.75,1.3),2.4)
LN=kortlinje(W,7.2,2.8,-5.5,.6); TP,TF=TAT[d]; l=LN(TP); m=(l>-.2); f=TF[m[TF].all(1)]; u=np.unique(f); ix=np.full(len(TP),-1); ix[u]=np.arange(len(u)); N=normaler(TP,TF); Q=TP[u]+N[u]*(.1+(.7+.5*sm(5,11,TP[u,1]))*sm(0,2.4,l[u]))[:,None]; skalhar(Q,ix[f],h)
YH=Yta(Q,ix[f]); iu=np.where(l[u]>.5)[0]
for i in rng.choice(iu,420,replace=False):                                                 # kort och rufsigt: framåt och uppåt på hjässan, neråt på sidorna
    p=Q[i]; nn=N[u][i]; topp=sm(5.5,9,p[1]); g=mix(A([0,-1,.25]),A([rng.normal(.1,.35),.35,1]),topp)[()]; g=enh(g-nn*(g@nn)*.75); L_=(3.2+1.9*topp)*rng.uniform(.75,1.2); K=[]
    for t in(0,.33,.66,1.): a=p+g*L_*t+nn*(.15+.9*topp*t*t+.1*t); c,cn=YH.nara(a); a=a if (a-c)@cn>.1 else c+cn*.15; K.append((*a,(.62,.66,.5,.06)[round(t*3)]))
    bunt(K,8,h*rng.uniform(.86,1.16),.5,nn,1.05,.13,.6,.25)
for lag,(r_,y1,m) in enumerate(((8.6,-22,26),(7.9,-24,22),(9.1,-19.5,18))):                 # nacken: långt och rakt ner på ryggen
    for i in range(m):
        s_=i/(m-1)*2-1; a=math.pi+s_*(1.34-.16*lag); x,z=math.sin(a),math.cos(a); e=y1+abs(s_)*6+rng.uniform(-2,2); j=rng.uniform(-.5,.5,3); K=[(x*8.9*W,7.2+j[0],z*9.6-1.2,.8),(x*9.6*W,2.5+j[0],z*10.5-1.4,1.1),(x*10.1*W,-3,z*10.9-1.6,1.25),(x*(r_+1.9)*W,-10,z*9.7-2.4,1.3),(x*(r_+1.5)*W+j[1],(e-10)/2-2,z*9.5-3.2,1.1),(x*(r_+2.3)*W+j[2]*2,e,z*9.9-3.4+j[1],.12)]; bunt(K,11,h*rng.uniform(.8,1.18),.55,(x,0,z),1.05,.15,.8,.3)
harklar(2600)
tid('har')
# ---- bålen: mager, med revben, nyckelben och liten ölmage ----
S_=17.5*sp['w']+sp['b']*.4-4; hud=HY
P,F=kropp_(n,[ell((0,33,-.6),(13.4,14,9.2),30,20),ell((0,16,.9),(12.4,15,9.9),28,18),ell((0,6,-.4),(12.6,10,9.6),22,14),ell((0,46.6,-1),(6.6,6,6),18,12),ror([(0,44,-1.2,5.3),(0,54,.1,5.1)],8,20)]+[ell((q*6.1,34.8,5.0),(6.3,4.6,4.3),18,12) for q in(-1,1)]+[ror([(q*4,45,-1.3,4.2),(q*9,42.8,-1.2,4.7),(q*S_,39.2,-1,5.3)],12,18) for q in(-1,1)],.7,6)
P=hudform(P,F,[x for q in(-1,1) for x in(('v',[(q*1.3,43.4,8),(q*5,43.9,7),(q*10,44.6,3)],.55,-.55),('v',[(q*1.6,42,8),(q*5.4,42.3,7.4),(q*10,42.8,4)],.7,.45),('v',[(q*.8,54,5),(q*1.2,49,6),(q*1.1,44.4,7.5)],.5,-.45),('v',[(q*2,30.4,9.6),(q*6.6,29.4,9),(q*11,31.6,6)],.8,.45),*[('v',[(q*4,26.6-i*2.5,10),(q*9,27.4-i*2.5,7),(q*12.6,29-i*2.4,1)],.55,.26) for i in range(3)])]+[('v',[(0,41,8),(0,35,9.5),(0,30,10)],.7,.4),('b',(0,50.2,5.4),(1.3,1.5,1.2),.55)]); BAS[n+'_torso']=(P,F,None,None); Yk=Yta(P,F); Ph,Fh=fin(P,F,1); N=normaler(Ph,Fh); c=hudfarg(Ph,N,np.maximum(sm(43.5,46,Ph[:,1]),sm(36,44,Ph[:,1])*sm(6,2,np.abs(Ph[:,0]))*(Ph[:,2]>0)),1.1,2); i=rng.choice(np.where((Ph[:,2]>4)&(np.abs(Ph[:,0])<5)&(Ph[:,1]>32)&(Ph[:,1]<41))[0],42); c=har_(Yk,Ph[i],(0,-1,0),1.7,h*.75,.06)(Ph,c.copy()); tid('bal')
byxtop(14.2,10.9,'conny_ben',A([.20,.13,.09]))
# ---- linnet ----
def val(P): x,y,z=P.T; k=np.abs(x); return np.minimum.reduce([y-1.2,np.hypot(k-15.2,(y-40)*.62)-6.4,(np.hypot(x/5.4,(y-50)/np.where(z>0,12.2,7.2))-1)*5,49-y])
m=(val(Ph)<1.6)&(Ph[:,1]>3); H_('bal',Ph,Fh[m[Fh].all(1)],c,1,1300)                         # huden under linnet syns aldrig
T0_=T0; T0,G=skal_(P,F,val,.5); T1=duk(T0,G,(P,F),sm(38,43,T0[:,1])+sm(3.4,2.2,T0[:,1]),.03,22,.5,.15,.35,1.,3.,5,False); p,f,c=tyg_(T1,G,T0,Duk('conny_linne'),2,.45,.8,.16); H_('bal',p,f,c,.3,1500); Kl=ihop([(P,F),(T1+normaler(T1,G)*.25,G)])
T0=T0_; tid('linne')
# ---- västen: jeans, avklippta ärmar ----
hal=lambda P:np.hypot(np.abs(P[:,0])-17.9,(P[:,1]-38.4)*.74)-6.9; bredd=lambda y:np.interp(y,[5,20,36,48],[5.6,4.2,3.4,5.2])
def val(P): x,y,z=P.T; return np.minimum.reduce([y-4.6,48.6-y+np.where(z<0,1.8,0),hal(P),np.where(z>0,np.abs(x)-bredd(y),9),np.hypot(x,z+.6)-7.6+np.where(y<43,9,0)])
V0,G=skal_(P,F,val,1.5); nal=sm(40.5,45,V0[:,1]); V1=duk(V0,G,Kl,*eval(os.environ.get('VP','(np.maximum(nal,.25),.02,30,1.5,.45,.5,1.,3.,10,False,.25)'))); p,f,c=tyg_(V1,G,V0,(Duk('conny_bak'),Duk('conny_fram')),2,.8,1.,.22,slit=lambda Q:sm(2.2,.6,hal(Q)),tradf=A([.79,.55,.24])); H_('pa',p,f,c,.3,3000); Yv=Yta(V1,G)
tid('vast')
def krage(Yv,bild,ut=5.0,spets=3.2,a0=.50,farg=None,y0=47.6,mt=.3,antal=620,tj=.6):
    """nedvikt krage: står upp runt halsen och faller ut över axlarna, spetsar fram"""
    R=[]; m=44
    for j,t in enumerate((0,.12,.25,.42,.6,.8,1.)):
        for i in range(m):
            s=i/(m-1); a=a0+s*(6.2832-2*a0); fr=abs(s*2-1); l=ut+spets*sm(.72,1.,fr); rr=6.9+1.6*(1-abs(math.cos(a)))+(0 if t<.2 else (t-.2)/.8*l); yy=y0-3.0*sm(.55,1,fr)-(0 if t<.2 else (t-.2)/.8*l*(.30+.95*sm(.5,1,fr)))
            q,nn=Yv.nara((math.sin(a)*rr,yy,math.cos(a)*rr-.8)); lyf=(.35,1.5,1.75,1.35,.95,.75,.65)[j]; nn=nn if nn[1]>-.2 else -nn; R.append(q+nn*lyf+A([0,(0,.9,.9,.4,.1,0,0)[j],0]))
    R=A(R); g=A([q for j in range(6) for i in range(m-1) for k in [j*m+i] for q in([k,k+1,k+m+1],[k,k+m+1,k+m])]); g=g if normaler(R,g)[3*m+m//2][1]>0 else g[:,::-1]; p,f,q=fin(R,g,2,R); uv=np.linspace(0,1,7); N=normaler(p,f); c,_=bild.prov(np.clip(q[:,0],-25,25),np.clip(q[:,2]+30,1,50)); c=c[:,:3] if farg is None else np.broadcast_to(farg,(len(p),3))
    e=np.unique(kant(f)); from mathutils.kdtree import KDTree; kd=KDTree(len(e)); [kd.insert(p[i],k) for k,i in enumerate(e)]; kd.balance(); de=A([kd.find(x)[2] for x in p]); s=sm(.11,.05,np.abs(de-.7))*(np.sin((p[:,0]+p[:,2])*6.6)>-.35); c=mix(c,A([.79,.55,.24]) if farg is None else farg*.5,s); c=mix(c,c*1.3+.03,.5*sm(.3,0,de)); p,f=tjock(p+N*(.12*s+.1*sm(1,.8,de))[:,None],f,tj); H_('pa',p,f,np.vstack([c,c*.6]),mt,antal)
krage(Yv,Duk('conny_krage'))
for q in(-1,1):                                                                            # jeansknapparna
    for y in(33.5,26.5,19.5,12.5):
        j=np.argmin(np.abs(V0[:,0]-q*(bredd(y)+1.1))+np.abs(V0[:,1]-y)+9*(V0[:,2]<0)); pt,nn=Yv.nara(V1[j]); nn=nn*np.sign(nn[2] or 1); a=enh(np.cross(nn,[0,1,.01])); b=np.cross(nn,a); R=[[pt+nn*hh+(a*math.cos(t)+b*math.sin(t))*.8*k for t in np.arange(20)/20*6.2832] for hh,k in((.1,1),(.55,1),(.7,.85),(.58,.7),(.62,.4),(.62,.05))]; p,f=vand(*varv(R)); H_('pa',p,f,MASS*1.1,3.3,44)
tid('krage')
# ---- armar, ben, kängor ----
arm('armv',5.3,3.9,'conny_arm',1,1.,3); arm('armh',5.3,3.9,None,-1,1.,4); under('underv',4.3,1,None,5,h*.9); under('underh',4.3,-1,None,6,h*.9)
ben(n,'conny_ben',7.7,5.9,5.1); stovel_(hx('#5a3a24'),hx('#1c1613')); tid('ben')
