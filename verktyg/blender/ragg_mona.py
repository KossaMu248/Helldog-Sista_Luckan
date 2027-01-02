# Mona: kort skinnjacka, svart topp, skinnbyxor, rött skärp, röd scarf och röda klackskor. Långt rött hår i vågor. Läses in av raggare.py.
# ---- huvudet: skinnet, ringar i öronen, födelsemärket ----
d,W,hud,Y,P,F=huvud(n,sp,0,.1); h=hx(sp['hair'])
for q in(-1,1): stycke(d,*ror([(q*9.9*W+math.sin(a)*.5*q,-7.4+math.cos(a)*2.7,4.2+math.sin(a)*2.7,.3) for a in np.linspace(0,6.2832,31)],0,8,runda=(0,0)),A([.90,.70,.28]),3.3)
p=Y.ra((3.9*W,-4.2,40),(0,0,-1)); stycke(d,*ell(p,(.3,.3,.18),8,6),A([.14,.07,.06]),.3)
P,F=voxel([ell((0,4.8,-2.4),(10.6*W,10.6,11.),28,20),ell((1.6,11.2,1.2),(8.2*W,4.9,7.8),22,14),ell((0,-5.5,-6.4),(10.6*W,12.5,6.2),24,18),*[ell((q*9.2*W,-2.6,-1.4),(3.0,9.5,5.2),16,12) for q in(-1,1)]],.55,7)
m=np.where(P[:,2]>.2,1-np.hypot((P[:,0]-.3)/(7.5*W),(P[:,1]+3.2)/9.8),-1)<=0; f=F[m[F].all(1)]; u=np.unique(f); ix=np.full(len(P),-1); ix[u]=np.arange(len(u)); skalhar(P[u],ix[f],h); YH=Yta(P[u],ix[f])
def topp_(a,ut=0.):                                                                       # från benan över hjässan och ner
    s,c=math.sin(a),math.cos(a); K=[(3.4+s*.6,15.4,-3+c*1.5,.9)]
    for t in(.25,.5,.75,1.): g=t*1.75; q,nn=YH.nara((3.4*(1-t)+s*13*W*math.sin(g),4.5+12*math.cos(g),-2+c*13*math.sin(g))); K.append((*(q+nn*(.5+ut)),(1.15,1.3,1.3,.9)[round(t*4)-1]))
    return K
for i,a in enumerate(np.linspace(.95,5.9,34)): bunt(topp_(a,.2*(i%2)),12,h*rng.uniform(.84,1.2),.5,(math.sin(a),.6,math.cos(a)),1.05,.17,.5,.45)
for i in range(16):                                                                       # från benan och ner över pannan, åt båda hållen
    s=-1 if i<11 else 1; x=3.2+s*(.3+(i%11)*.55); K=[(3.3+s*.3,15.4-(i%11)*.1,2.5,.9)]
    for t in(.25,.5,.75,1.):                                                              # över skinnet, inte över hårets kant
        q0=A([x+s*t*(6.2 if s<0 else 3.6),14.2-t*t*(6.6+(i%3)*.5),5.+t*4]); a,nn=Y.nara(q0); a2,n2=YH.nara(q0); a,nn=(a2,n2) if t<.4 else (a,nn); K.append((*(a+nn*(1.1+.3*math.sin(t*3))),(1.3,1.5,1.35,.35)[round(t*4)-1]))
    bunt(K,11,h*rng.uniform(.9,1.2),.5,(0,.5,1),1.05,.16,.5,.5)
for lag,(m,y1,rr,ut) in enumerate(((17,-26,2.0,.1),(15,-22,1.9,1.4),(12,-17,1.7,2.0))):    # de långa vågorna: runt nacken och fram över axlarna
    for i in range(m):
        a=math.pi+(i/(m-1)*2-1)*(2.02-.18*lag); sx,cz=math.sin(a),math.cos(a); e=y1+4.5*(abs(i/(m-1)*2-1)**2)*(1 if lag==0 else .5)+rng.uniform(-1.2,1.2); f0=rng.uniform(0,6.28) if lag else i*.8; K=[]
        for k,y in enumerate(np.linspace(7.5-2.4*lag,e,9)): t=k/8; w_=1.35*math.sin(t*9.5+f0)*min(1,t*2.5); R_=10.5+ut+.9*math.sin(t*3.1)+(1.6*t if y<-12 else 0); K.append(((sx*R_+math.cos(a)*w_)*W,y,cz*(R_*.86)-3.1*(1-t*.3)-sx*w_*(1 if sx>0 else -1)*.5,(.7,1.3,1.7,1.95,2.0,1.95,1.7,1.2,.2)[k]*rr/2.1))
        bunt(K,17,h*rng.uniform(.8,1.2),.62,(sx,0,cz),1.05,.2,1.5,.5)
for K,s_,m in(([(4.2,13.6,5.4,1.3),(.6,13.6,8.6,2.1),(-4.4,10.4,10.3,2.4),(-7.9,4.6,9.0,2.2),(-8.9,-2,7.4,2.0),(-7.7,-8.6,7.5,1.9),(-9.4,-15,7.4,1.8),(-8.2,-20.5,8.2,.3)],1.1,26),([(4.6,14.8,3,1.4),(-.8,15.2,6.2,2.3),(-6.6,12.2,7.2,2.5),(-9.8,5.6,6,2.4),(-10.9,-2,4.6,2.2),(-10,-10,4.6,2.1),(-11.6,-17,5,1.9),(-10.6,-23,5.6,.3)],.95,26),([(4.4,13.4,5.6,1.1),(7.2,11.6,7.2,1.8),(9.,6.4,5.8,1.9),(9.7,0,3.4,1.7),(9.3,-6,2.6,1.4),(10.2,-12,3.4,1.2),(9.4,-18,4.4,.2)],1.05,20)): bunt([(x*W,y,z,r_) for x,y,z,r_ in K],m,h*s_,.66,(0,.15,1),1.05,.24,1.2,.5)                              # vågen från benan
harklar(3400,.5); tid('har')
# ---- bålen ----
ROD_=A([.66,.09,.09]); GULD=A([.88,.68,.28]); SKB=A([.095,.083,.10])
P,F=kropp_(n,[ell((0,35.5,-.8),(10.4,10,7.2),26,18),ror([(0,30,-.4,9.2),(0,23,-.3,7.9),(0,17,-.3,7.2),(0,10,-.6,9.),(0,4,-.8,10.8)],18,26,.80,(0,0,1)),ell((0,.5,-1.),(12.3,8.6,9.4),26,18),ror([(0,43,-1.4,4.2),(0,54,.2,3.9)],10,18)]+[ell((q*4.5,32.8,4.7),(5.5,5.3,5.1),18,14) for q in(-1,1)]+[ror([(q*3,44,-1.3,3.3),(q*8,42.6,-1.2,3.8),(q*12.6,40.6,-1,4.2)],12,16) for q in(-1,1)],.58,5)
P=hudform(P,F,[x for q in(-1,1) for x in(('v',[(q*1.2,42.4,6),(q*5,42.7,5),(q*9.6,43.2,1.5)],.45,-.4),('v',[(q*.7,52,4),(q*1,47,4.6),(q*.9,43.4,5.4)],.4,-.3))]); BAS[n+'_torso']=(P,F,None,None); Ph,Fh=fin(P,F,1); m=(Ph[:,1]>37.4); c=hudfarg(Ph,normaler(Ph,Fh),None,.25,2); H_('bal',Ph,Fh[m[Fh].all(1)],c,1,700); Y=Yta(P,F)
T0_,G=skal_(P,F,lambda P:np.minimum(P[:,1]-7,40.2-np.abs(P[:,0])*.06-P[:,1]),.35); p,f=fin(T0_,G,1); N=normaler(p,f); rb=.5+.5*np.cos(bage(p)*2*math.pi/.55); p,f=tjock(p+N*(.07*rb+.05*brus(p,.5,3))[:,None],f,.35); c=A([.085,.08,.095])*(.8+.5*np.r_[rb,rb])[:,None]; m=(np.abs(p[:,0])<10)&(p[:,2]>-1); H_('bal',p,f[m[f].all(1)],c,.3,700)
B0_,G=skal_(P,F,lambda P:9.9-P[:,1],.45); p,f=fin(B0_,G,2); N=normaler(p,f); c,hh=skinn_(1.15,SKB)(p,p,N); hh=hh+sum(veck(p,[(q*1,-6.4,8),(q*6,-2.6-o,8),(q*12,-1.-o,2)],.7,.4) for q in(-1,1) for o in(0,2.6)); p=p+N*hh[:,None]; H_('bal',p,f,c,3.3,700); tid('bal')
R=[]
for yy,ut in((9.6,.2),(9.6,1.3),(10.2,1.5),(12.4,1.5),(13.,1.3),(13.,.2)): R.append([max((Y.runt((0,-.5),a,q) for q in(9.6,11.3,13)),key=lambda q:np.hypot(q[0],q[2]))*A([1,0,1])+A([math.sin(a)*ut,yy,math.cos(a)*ut]) for a in np.arange(90)/90*6.2832])
p,g=vand(*varv(R)); p,g=fin(p,g,2); c=mix(ROD_*.9,ROD_*1.35,.5+.5*brus(p,.8,3)); c=mix(c,ROD_*.45,sm(.16,.06,np.abs(np.abs(p[:,1]-11.3)-1.3))); H_('bal',p,g,c,3.3,420); q_=Y.ra((0,11.3,60),(0,0,-1)); p,g=ror([(math.sin(v)*2.5,11.3+math.cos(v)*2.1,q_[2]+1.95,.42) for v in np.linspace(0,6.2832,33)],0,12,runda=(0,0)); H_('bal',p,g,GULD,3.3,130); H_('bal',*ror([(-2.2,11.3,q_[2]+2.1,.28),(1.6,11.3,q_[2]+2.3,.26)],4,10),GULD,3.3,40)
# ---- jackan: kort, öppen, med slag och dragkedjor ----
OPP=lambda y:np.where(y>30,3.6+(y-30)*.18,3.6+(30-y)*.16); hal=lambda P:np.hypot(np.abs(P[:,0])-17.9,(P[:,1]-37.4)*.7)-4.6
def val(P): x,y,z=P.T; return np.minimum.reduce([y-14.6,47.6-y+np.where(z<0,1.6,0),hal(P),np.where(z>0,np.abs(x)-OPP(y),9),np.hypot(x,z+.6)-5.8+np.where(y<43,9,0)])
V0,G=skal_(P,F,val,1.25); nal=sm(39.5,44,V0[:,1]); V1=duk(V0,G,(P,F),np.maximum(nal,.25),.03,28,1.2,.4,.5,1.,2.5,8,False,.25); p,f,q=fin(V1,G,2,V0); N=normaler(p,f); c,hh=skinn_(1.35,SKB)(q,p,N); z=normaler(q,f)[:,2]; u=bage(q)
for L in((np.abs(np.abs(u)-9.4)+9*(q[:,1]>36)),np.abs(q[:,1]-36.4-np.abs(u)*.05)+9*(z>0),np.abs(u)+9*(z>0)+9*(q[:,1]>36)): s=sm(.14,.05,L); hh=hh-.16*s; c=mix(c,SKB*.4,.7*s); s2=sm(.09,.04,np.abs(L-.45))*(np.sin((q[:,0]+q[:,1]+q[:,2])*7)>-.3); c=mix(c,SKB*3.2,.6*s2)
p,f=tjock(p+N*hh[:,None],f,.7); H_('pa',p,f,np.vstack([c,A([.40,.05,.06])*np.ones((len(c),1))]),3.3,2400); Yv=Yta(V1,G); tid('vast')
def ytskiva(poly,lyft,farg,antal=150,tj=.5):                                               # en bit skinn ovanpå jackan
    import bmesh; bm=bmesh.new(); bm.faces.new([bm.verts.new((x,y,0)) for x,y in poly]); lo,hi=A(poly).min(0),A(poly).max(0)
    for ax in(0,1):
        for c in np.arange(lo[ax]+.7,hi[ax]-.2,.7): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(c,0,0) if ax==0 else (0,c,0),plane_no=(1,0,0) if ax==0 else (0,1,0),dist=1e-4)
    bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.verts.index_update(); P=[]
    for v in bm.verts: q=Yv.ra((v.co.x,v.co.y,60),(0,0,-1)); q=q if q is not None and q[2]>-1 else Y.ra((v.co.x,v.co.y,60),(0,0,-1)); P.append(q if q is not None else A([v.co.x,v.co.y,0]))
    P=A(P); F=A([[v.index for v in f.verts] for f in bm.faces]); bm.free(); F=F if normaler(P,F).mean(0)[2]>0 else F[:,::-1]; P=mjuka(P,F,4); e=np.unique(kant(F)); N=normaler(P,F); P=P+N*lyft; p,f=fin(P,F,2); N=normaler(p,f); c,hh=skinn_(1.9,SKB,8)(p,p,N); de=np.min(np.linalg.norm(p[:,None,:2]-p[np.unique(kant(f))][None,:,:2],axis=2),1); s=sm(.1,.04,np.abs(de-.5))*(np.sin((p[:,0]+p[:,1])*7)>-.3); c=mix(c,SKB*4,.7*s); p,f=tjock(p+N*(hh+.12*sm(.8,.5,de))[:,None],f,tj); H_('pa',p,f,np.vstack([c,c*.6]) if farg is None else farg,3.3,antal)
def kedja(L,r=.34):                                                                        # dragkedja: tand för tand
    C=kurva(L,int(np.linalg.norm(np.diff(A(L,float),axis=0),axis=1).sum()/.5)); T=np.gradient(C,axis=0); B=[]
    for i,(x,t) in enumerate(zip(C,T)): q,nn=Yv.nara(x); nn=nn*(1 if nn[2]>=0 or q[2]<0 else -1); b=enh(np.cross(t,nn)); B.append(ell(q+nn*.75+b*(.12 if i%2 else -.12),(r,.17,r*.7),8,6))
    p,f=ihop(B); q,g=ror([(*(Yv.nara(x)[0]+Yv.nara(x)[1]*.6),r*1.1) for x in C[::2]],0,6); g=A(g); H_('pa',p,A(f),KROM_*1.05,3.3,(q,g))
for q in(-1,1):
    ytskiva([(q*4.4,45),(q*9.6,43.6),(q*11,37.4),(q*8.3,36.8),(q*9.3,34.2),(q*4.2,26)],.95,None); kedja([(q*(float(OPP(y))+.35),y,8) for y in(25,22,19,16)]); kedja([(q*7.4,21.6,8),(q*11,25.4,3)])
    for y in(41.4,39): z=Yv.ra((q*8.8,y,40),(0,0,-1)); H_('pa',*ell(z+A([0,0,1.6]),(.5,.5,.35),12,8),KROM_*1.1,3.3,24) if z is not None else 0
p,f=voxel([ror([(math.sin(a)*4.9,46.6-1.2*math.cos(a)*.8+.5*math.sin(a*7),math.cos(a)*4.7-.9,1.15) for a in np.linspace(0,6.2832,40)],0,14,runda=(0,0)),ell((1.6,45.2,4.6),(1.6,1.3,1.2),14,10),ror([(1.6,45,4.9,1.1),(3.6,42.6,6.,1.4),(4.4,40.2,6.8,.5)],10,12,.4,(0,0,1)),ror([(1.4,45,4.9,1.),(.8,42.4,5.8,1.3),(.2,40.4,6.4,.5)],10,12,.4,(0,0,1))],.24,2); N=normaler(p,f); k=.5+.5*np.sin(brus(p,.5,4)*11+p[:,1]*1.2); pr=np.zeros(len(p))
g=A([[x,y,z] for x in np.arange(-7,7.1,1.5) for y in np.arange(38,50,1.5) for z in np.arange(-7,8,1.5)])+A([.3,.2,.1]); from mathutils.kdtree import KDTree; kd=KDTree(len(g)); [kd.insert(x,i) for i,x in enumerate(g)]; kd.balance(); pr=sm(.52,.40,A([kd.find(x)[2] for x in p])); H_('pa',p+N*(.22*(k-.5))[:,None],f,mix(ROD_*(.75+.5*k)[:,None],A([.95,.90,.82]),pr),.3,620); tid('krage')      # scarfen: röd med vita prickar
# ---- ärmar, ben och skor ----
def armsk(d,q):
    rortyg(d,[(y,np.interp(y,[-26,-18,-8,0,3],[3.95,4.2,4.7,4.9,3.4]),0) for y in np.linspace(3,-25.6,34)],lambda y:np.maximum(sm(-1,2,y),sm(-23,-25,y)),skinn_(1.3,SKB,4+q),3.3,520,.085,26,.5,.3,1.2,36)
    H_(d,*ell((0,.4,0),(4.5,3.6,4.5),20,14),SKB*1.3,3.3,90)
    u='under'+d[-1]; rortyg(u,[(y,np.interp(y,[-20.2,-12,-3,2],[3.1,3.5,4.0,3.9]),0) for y in np.linspace(2,-20.2,30)],lambda y:np.maximum(sm(0,2,y),sm(-18,-20,y)),skinn_(1.3,SKB,7+q),3.3,420,.085,26,.5,.3,1.2,34)
    p,f=vand(*varv([[(math.sin(a)*r,y,math.cos(a)*r) for a in np.arange(40)/40*6.2832] for y,r in((-16.6,3.3),(-16.6,3.75),(-20.3,3.7),(-20.3,2.6))])); p,f=fin(p,f,2); c,hh=skinn_(1.7,SKB,5)(p,p,normaler(p,f)); H_(u,p,f,c,3.3,120); H_(u,*ror([(0,-19.8,0,2.6),(0,-22.4,.2,2.4)],4,20),HY,1,50)
    B=[ell((q*3.9*math.cos(.5)+.0,y,3.9*math.sin(.5)),(.3,.16,.3),8,6) for y in np.arange(-20,-11.5,.48)]; p,f=ihop(B); g,k=ror([(q*3.42,-20,1.87,.34),(q*3.42,-11.6,1.87,.34)],8,6); H_(u,p,A(f),KROM_*1.05,3.3,(g,A(k)))
armsk('armv',1); armsk('armh',-1); tid('armar')
rortyg('lar',[(y,np.interp(y,[-31,-28,-22,-13,-4,3],[4.3,4.3,4.75,5.7,6.6,6.5]),np.interp(y,[-31,-13,3],[.2,0,-.5])) for y in np.linspace(3,-30.6,40)],lambda y:np.maximum(sm(-2,2,y),sm(-28,-30,y)),skinn_(1.15,SKB,11),3.3,620,.05,26,.5,.3,1.2,40)
rortyg('smal',[(y,np.interp(y,[-25.6,-17,-9,-4,2],[3.05,3.5,4.4,4.25,4.35]),np.interp(y,[-25,-9,2],[0,-.8,.1])) for y in np.linspace(2,-25.4,36)],lambda y:np.maximum(sm(-1,2,y),sm(-23,-25,y)),skinn_(1.15,SKB,12),3.3,560,.06,26,.5,.3,1.2,36)
p,f=ell((0,-27.6,.3),(4.5,4.2,4.5),40,28); c,hh=skinn_(1.15,SKB,13)(p,p,normaler(p,f)); H_('lar',p,f,c,3.3,90)                 # knät: syns när hon sitter
H_('sko',*ror([(0,2.4,0,2.3),(0,-.8,.4,2.5),(0,-3,4.4,2.3),(0,-4.6,8,1.9)],14,20,.9),HY,1,120)
p,f=voxel([ror([(0,-1.2,-2.,2.5),(0,-2.6,1.,2.7),(0,-4.5,5.4,2.6),(0,-5.3,9.6,2.5),(0,-5.9,13,1.5),(0,-6.1,14.6,.7)],20,22,.86,(0,1,0))],.3,3); p[:,1]=np.maximum(p[:,1],-6.5); m=~((p[:,2]>.2)&(p[:,2]<8.4)&(p[:,1]>np.interp(p[:,2],[0,8.4],[-2.2,-4.2]))); f=f[m[f].all(1)]; c=mix(ROD_*.9,ROD_*1.8+.05,sm(.55,.95,normaler(p,f)[:,1])*.6); H_('sko',p,f,c,3.3,360); H_('sko',*ror([(0,-2.,-2.9,1.7),(0,-4.2,-3.4,1.),(0,-6.8,-3.6,.75)],10,16),ROD_*.7,3.3,80); tid('ben')
