# Kängorna, om hunden ska ha skor (bygg.py hund <mapp> --skor). Läses in av hund.py
# ================= KÄNGORNA =================
def fot(t,ut=0):
    z=math.cos(t); x=math.sin(t); Z=5.6+15.6*np.sign(z)*abs(z)**.88; w=np.interp(Z,[-10,-5,3,12,18,21.2],[6.2,7.5,7.1,8.5,7.9,6.6]); return A([abs(x)**.78*np.sign(x)*(w+ut),0,Z+np.sign(z)*ut*abs(z)])
n=48; tt=np.arange(n)/n*2*math.pi
def sulring(y,ut,mon=0):
    R=[]
    for i,t in enumerate(tt): p=fot(t,ut-(1.0 if mon and i%6<2 else 0)); v=float(sm(-2.5,0,A(p[2]))*sm(7.5,4.5,A(p[2]))); p[1]=y+(v*1.7 if y<-18 else 0); R.append(p)
    return R
p,f=vand(*varv([sulring(-14.2,-1.),sulring(-14.4,.45),sulring(-15.6,.5),sulring(-15.8,.05),sulring(-16.8,.05,1),sulring(-20.1,-.1,1),sulring(-20.2,-.8)])); stycke('bo',p,f,lambda P:np.where((P[:,1]>-15.7)[:,None],SUL*1.15,SUL*.95),3.3)
R=sulring(-20.2,-.8); c=np.mean(R,axis=0); c[1]=-20; stycke('bo',np.vstack([R,[c]]),A([[(i+1)%n,i,n] for i in range(n)]),SUL*.5,3.3)
p,f=voxel([ror([(0,6,-.6,9.6),(0,0,-.7,9.2),(0,-5,-.8,8.5),(0,-9.5,-.8,7.9)],10,22),ell((0,-10.6,-2.4),(7.7,5,7),22,14),ror([(0,-5,3,7.1),(0,-8.4,8.5,7.3),(0,-10.9,14.4,6.9)],8,22,.88,(0,1,.4)),ell((0,-11.6,15),(7.5,4.5,6.3),22,14)],.75,6); nn=normaler(p,f); d=np.zeros(len(p))
d+=veck(p,[(-7.5,-9,9),(-.5,-2.6,10),(7.2,-9,8.6)],.8,.8)+veck(p,[(-7.5,-8,6),(-.3,-.8,6.8),(7.4,-8,5.8)],.8,.8)+veck(p,[(8,-5,0),(5,-6,-7.5),(-5,-6,-7.5),(-8,-5,0)],.9,.6); p=p+nn*d[:,None]; p[:,1]=np.maximum(p[:,1],-14.6); LY=Yta(p,f); pp,ff=p,f
p,f=glesa(p,f,820); stycke('bo',p,f,KANGA,3.3)
q=pp+normaler(pp,ff)*.55; p,f=snitt(q,ff,(0,0,14.6),(0,.1,1)); p,f=glesa(p,f,420,np.where(np.abs(p[:,2]+p[:,1]*.1-14.6)<1e-2,1,.1)); stycke('bo',p,f,TAH*.82,3.3)
Q=Yta(q,ff); L=[]
for a in np.linspace(-1.75,1.75,21):
    h=Q.ra((math.sin(a)*18,-12+math.cos(a)*18,15.8),(-math.sin(a),-math.cos(a),0))
    if h is not None: L.append((*h,.5))
stycke('bo',*ror(L,0,6),TAH*.5,3.3)
p,f=vand(*varv([[A([math.sin(a)*r,y,-.6+math.cos(a)*r]) for a in np.arange(26)/26*6.2832] for y,r in((2.6,9.3),(3.1,10.3),(5.4,10.6),(6.8,10.1),(7,8.9),(3,8.2))])); stycke('bo',p,f,TAH*.5,3.3)
somm('bo',LY,[(8.5,-14,-4),(9.5,-8,-3),(8,-4,-5),(0,-3,-11),(-8,-4,-5),(-9.5,-8,-3),(-8.5,-14,-4)],.36,TAH*.55)   # hällappen
def pf(x,y):
    """punkt på skaftets eller vristens framsida"""
    h=LY.ra((x,y+9,30),(0,-.42,-1)) if y<-3 else LY.ra((x,y,30),(0,0,-1)); return h if h is not None else A([x,y,9])
rad=[(3.3,1.8),(3.3,-.9),(3.3,-3.6),(3.2,-6.0),(3.1,-8.0)]
for i,(x,y) in enumerate(rad):
    for s_ in(-1,1):
        p=pf(s_*x,y); stycke('bo',*ell(p,(.75,.75,.6),8,6),METALL*.5,3.3)
        if i: a=pf(s_*rad[i-1][0],rad[i-1][1]); m_=pf(0,(y+rad[i-1][1])/2); b=pf(-s_*x,y); stycke('bo',*ror([(*(a+A([0,.15,.3])),.46),(*(m_+A([0,.3,.45+.4*(s_>0)])),.48),(*(b+A([0,.15,.3])),.46)],7,6),TAH*1.1,3.3)
