# Satsen: skor, byxben och ärmar som alla människor delar. Läses in av bygg.py.
# Färgerna är RELATIVA: spelet gångar dem med personens egen färg på plagget (MANM i blmodell.js). REL = plaggets färg rakt av. Lägg 6 till mt (FAST) för en färg som är sig själv.
# Måtten är för en person med w 1 och b 0. Spelet skalar i sidled.
exec(compile(open(f'{HAR}/delat.py',encoding='utf-8').read(),'delat','exec'))
REL=A([.5,.5,.5]); FAST=6.
def ben(namn,bas,VE,antal,kap=None,just=None,farg=None):
    P,F,_,_=BAS[bas]; P=P.copy()
    if just: P=just(P)
    Y=Yta(P,F); N=normaler(P,F); d=np.zeros(len(P))
    for L,b,dj in VE: d+=veck(P,[CY(Y,v,y) for v,y in L],b,dj)
    P=P+N*d[:,None]
    if kap is not None: P,F=skuren(P,F,kap)
    p,f=glesa(P,F,antal,vikta(P,F)); stycke(namn,p,f,farg or REL,4); return Yta(p,f)
LT,LS=29,24
slit=lambda s,y0,y1:lambda P:mix(REL,REL*1.34,s*sm(2,6,P[:,2])*sm(5.5,1,np.abs(P[:,0]))*sm(y0,y1,P[:,1]))
def lar(P): P[:,2]*=np.where(P[:,2]<0,1-.1*sm(-9,-3,P[:,1]),1); return P
VT=[([(-.9,-2),(-.1,-4.5),(.8,-4)],.9,.7),([(-1.2,-9),(-.3,-11.5),(.6,-12)],.9,.6),([(-1.3,-23),(0,-21.6),(1.3,-23.2)],.8,.9),([(-1.2,-28),(.1,-29.2),(1.2,-27.8)],.8,.9),([(2.2,-10),(3.1,-12),(4.1,-10.5)],1.,.7),([(2,-24),(3.14,-25.8),(4.3,-24)],.9,1.),([(2.1,-29),(3.14,-30),(4.2,-29)],.8,.9)]
VS=[([(-1.2,-1.5),(0,-3),(1.2,-1.6)],.8,.8),([(2,-1),(3.14,-2.2),(4.2,-.8)],.8,.9),([(-1.4,-11),(-.3,-12.6),(.9,-11.6)],.8,.7),([(1.3,-9),(2.4,-11),(3.6,-10)],.9,.7),([(-1.3,-17.6),(0,-18.8),(1.5,-17.4)],.75,1.),([(1.9,-17),(3.1,-18.6),(4.4,-17.2)],.75,1.),([(-1.5,-21),(-.2,-22),(1.3,-21)],.7,.9),([(1.7,-21),(3,-22.2),(4.5,-21)],.7,.9)]
SIDA=lambda y0,y1,n=8:[(math.pi/2,y) for y in np.linspace(y0,y1,n)]
SM=rgb_=A([.50,.36,.20])
def sida(d,Y,y0,y1,farg,mt,r=.24): remsa(d,Y,[CY(Y,v,y) for v,y in SIDA(y0,y1)],r,farg,mt,16)
# jeans med uppvikt kant
Y=ben('tj','byx_th',VT,760,None,lar,slit(.8,-4,-20)); sida('tj',Y,3,-31,SM,FAST+3.1)
Y=ben('sj','byx_sh',VS,700,-19,None,slit(.7,-14,-2)); sida('sj',Y,2,-18.6,SM,FAST+3.1)
ring('sj',Y,(0,0),[(-18.6,-.5,-18.7),(-18.7,.5,-18.7),(-19.3,.72,-18.7),(-22.4,.7,-18.7),(-23.1,.5,-18.7),(-23.2,-.5,-18.7),(-21,-.9,-18.7)],REL*1.45,24,4)
for y in(-19.5,-22.5): ring('sj',Y,(0,0),[(y+.16,.78,-18.7),(y-.16,.78,-18.7)],SM,24,FAST+3.1)
# arbetsbyxor med benfickor, samlade i vaden
Y=ben('tc','byx_th',VT,740,None,lar); sida('tc',Y,3,-31,REL*.5,4)
def benficka(d,Y,y):
    K=[]
    for dx,dy,ut in((-1,1,0),(1,1,0),(1,-1,0),(-1,-1,0)): pass
    R=[]
    for s_,ut in((1.,-.3),(1.,1.5),(.9,1.9)):
        R.append([CY(Y,math.pi/2+a*.72*s_,y+b*4.6*s_)+enh(CY(Y,math.pi/2,y)*A([1,0,1]))*ut for a,b in((-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1),(-1,0))])
    p,f=vand(*varv(R)); c=len(p); m=p[16:24].mean(0); p=np.vstack([p,[m]]); f2=A([[16+j,16+(j+1)%8,c] for j in range(8)]); 
    if normaler(p,f2)[c][0]<0: f2=f2[:,::-1]
    stycke(d,p,np.vstack([f,f2]),REL*.95,4)
    R=[]
    for s_,ut in((1.04,-.2),(1.04,2.1),(.94,2.4)): R.append([CY(Y,math.pi/2+a*.75*s_,y+3.3+b*1.5*s_)+enh(CY(Y,math.pi/2,y)*A([1,0,1]))*ut for a,b in((-1,1),(0,1),(1,1),(1,-1),(0,-1.25),(-1,-1))])
    p,f=vand(*varv(R)); c=len(p); m=p[12:18].mean(0); p=np.vstack([p,[m]]); f2=A([[12+j,12+(j+1)%6,c] for j in range(6)])
    if normaler(p,f2)[c][0]<0: f2=f2[:,::-1]
    stycke(d,p,np.vstack([f,f2]),REL*1.12,4); knapp(d,m+A([.1,-.5,0]),(1,0,0),.55,A([.42,.38,.32]),FAST+3.3)
benficka('tc',Y,-17)
Y=ben('sc','byx_sh',VS,700,-21.5); sida('sc',Y,2,-21,REL*.5,4); ring('sc',Y,(0,0),[(-20.6,-.4,-21),(-20.8,.45,-21),(-22.6,.4,-21),(-23,-.2,-21),(-22,-1,-21)],REL*.86,24,4)
# vanliga byxor, och samma med knälappar (lapp)
Y=ben('tp','byx_th',VT,720,None,lar); sida('tp',Y,3,-31,REL*.55,4)
Y=ben('sp','byx_sh',VS,680,-21.5); sida('sp',Y,2,-21,REL*.55,4); ring('sp',Y,(0,0),[(-21,-.4,-21.4),(-21.2,.25,-21.4),(-23,.3,-21.4),(-23.3,0,-21.4),(-22,-1,-21.4)],REL*.92,24,4)
def flik(d,Y,v,y,bv,by,farg,mt,sk=.45):
    """en påsydd lapp med rundade hörn, och stygn runt om"""
    U_=[(math.copysign(abs(math.sin(a))**.6,math.sin(a)),math.copysign(abs(math.cos(a))**.6,math.cos(a))) for a in np.arange(16)/16*6.2832]; R=[]
    for s_,ut in((1.,.05),(1.,.34),(.86,.42),(.5,.44)):
        r=[]
        for a,b in U_: q,nn=Y.nara(CY(Y,v+a*bv*s_,y+b*by*s_)); r.append(q+nn*ut)
        R.append(r)
    p,f=vand(*varv(R)); c=len(p); q,nn=Y.nara(CY(Y,v,y)); p=np.vstack([p,[q+nn*.45]]); f2=A([[48+j,48+(j+1)%16,c] for j in range(16)])
    if normaler(p,f2)[c]@nn<0: f2=f2[:,::-1]
    stycke(d,p,np.vstack([f,f2]),farg,mt); remsa(d,Y,[CY(Y,v+a*bv*.84,y+b*by*.84) for a,b in U_],.16,farg*1.9 if mt<6 else A([.60,.5,.34]),mt,34,True,.55)
flik('tk',Y:=Yta(*DEL['tp'][0][:2]),0,-27,.72,4.6,hx('#6b4a3a'),FAST+4)
# kostymbyxor med pressveck
def press(P): z=P[:,2]; P[:,2]=z+np.sign(z)*.8*np.exp(-(P[:,0]/1.1)**2)*sm(2,5,np.abs(z)); return P
VF=[([(-.9,-3),(0,-5),(.9,-4.4)],.9,.5),([(-1.2,-27),(0,-28.4),(1.2,-27)],.8,.6),([(2.1,-27),(3.14,-28.6),(4.2,-27)],.8,.7)]
Y=ben('tf','fin_th',VF,660,None,lambda P:press(lar(P))); remsa('tf',Y,[CY(Y,0,y) for y in np.linspace(-4,-31,9)],.16,REL*1.4,4,14)
Y=ben('sf','fin_sh',[([(-1.3,-18),(0,-19.4),(1.4,-18)],.7,.8),([(1.9,-18),(3.1,-19.6),(4.4,-18)],.7,.8)],620,-21.8,press); remsa('sf',Y,[CY(Y,0,y) for y in np.linspace(1,-21,9)],.16,REL*1.4,4,14); ring('sf',Y,(0,0),[(-21.4,-.4,-21.7),(-21.6,.15,-21.7),(-23.4,.2,-21.7),(-23.6,-.1,-21.7),(-22,-1,-21.7)],REL*.94,24,4)
# ---------- ärmar (samma på båda sidor, spelet speglar) ----------
def arm(namn,bas,VE,antal,kap=None):
    P,F,_,_=BAS[bas]; Y=Yta(P,F); N=normaler(P,F); d=np.zeros(len(P))
    for L,b,dj in VE: d+=veck(P,[CY(Y,v,y) for v,y in L],b,dj)
    P=P+N*d[:,None]
    if kap is not None: P,F=skuren(P,F,kap)
    p,f=glesa(P,F,antal,vikta(P,F)); stycke(namn,p,f,REL,0); return Yta(p,f)
VU_=[([(-.9,2),(-.2,-2),(.6,-4)],.9,.7),([(2.2,2),(2.9,-2),(3.6,-4.5)],.9,.7),([(-1.5,-9),(-.6,-11),(.3,-11)],.85,.6),([(-1.2,-18),(-.2,-20),(1,-19)],.75,.9),([(-1.5,-22.5),(0,-23.5),(1.5,-22)],.75,.95),([(1.8,-20),(2.8,-22),(3.9,-20.5)],.85,.7)]
VO_=[([(-1.3,.6),(-.1,-.2),(1.2,.8)],.7,.8),([(-1.5,-2.8),(0,-3.8),(1.4,-2.6)],.75,.9),([(1.7,-4),(2.7,-6),(3.7,-5)],.8,.5),([(-1.2,-12.8),(.3,-13.8),(1.6,-12.8)],.7,.8),([(1.9,-13.6),(3.1,-14.4),(4.3,-13.4)],.7,.8),([(-.9,-16.2),(.5,-16.9),(1.9,-16)],.6,.7)]
half=lambda L:[(a,b,c*.6) for a,b,c in L]
arm('ub','blixt_up',VU_,620)                                                                   # jacka eller tröja med ribbad mudd
Y=arm('fb','blixt_fo',VO_,560,-19); ring('fb',Y,(0,0),[(-18.6,-.4,-18.8),(-18.7,.55,-18.8),(-19.3,.7,-18.8,.5),(-20.2,.55,-18.8,1),(-22.3,.4,-18.8,1),(-23,.1,-18.8,.5),(-23,-.6,-18.8),(-20.5,-1,-18.8)],REL*.92,0,0,16,.2)
arm('uk','kavaj_up',half(VU_),520)                                                             # kavaj: skjortmanschett och knappar
Y=arm('fk','kavaj_fo',half(VO_),470,-20.6); ring('fk',Y,(0,0),[(-20,-.3,-20.5),(-20.2,.2,-20.5),(-21.6,.25,-20.5),(-21.8,-.1,-20.5),(-21,-.8,-20.5)],REL*.95,22,0); ring('fk',Y,(0,0),[(-21.2,-.9,-20.5),(-21.4,-.45,-20.5),(-23.1,-.45,-20.5),(-23.3,-.8,-20.5),(-22,-1.3,-20.5)],A([.85,.82,.75]),20,FAST+.0)
flik('ua',Yta(*DEL['uk'][0][:2]),math.pi,-21.4,.95,4.4,REL,0)
for y in(-19.4,-18.0,-16.6): q,nn=Y.nara(CY(Y,2.5,y)); knapp('fk',q,nn,.5,REL*.55)
arm('ul','lang_up',half(VU_),560)                                                              # rock: slät ärm med slejf
Y=arm('fl','lang_fo',half(VO_),500,-20.8); ring('fl',Y,(0,0),[(-20.2,-.3,-20.7),(-20.4,.25,-20.7),(-22.6,.35,-20.7),(-22.9,0,-20.7),(-21.6,-.9,-20.7)],REL*.94,22,0); ring('fl',Y,(0,0),[(-16.6,.1,-17.3),(-16.7,.5,-17.3),(-18.1,.5,-17.3),(-18.2,.1,-17.3)],REL*.8,22,0); q,nn=Y.nara(CY(Y,1.3,-17.4)); knapp('fl',q+nn*.5,nn,.6,REL*.5)
arm('us','vid_up',VU_,600)                                                                     # skjorta: vid ärm med manschett
Y=arm('fs','vid_fo',VO_,540,-19.4); ring('fs',Y,(0,0),[(-19,-.4,-19.2),(-19.1,.3,-19.2),(-19.4,.4,-19.2),(-22.6,.1,-19.2),(-22.9,-.3,-19.2),(-21,-1,-19.2)],REL*1.06,22,0); q,nn=Y.nara(CY(Y,2.6,-19.2)); knapp('fs',q+A([0,-1.6,0])+nn*.2,nn,.45,A([.8,.77,.7]),FAST+3.3)
# dunjacka: valkar runt ärmen
def dun(P,y0,L,djup): a=(P[:,1]-y0)/L*math.pi; r=np.sqrt(np.abs(np.sin(a)))*djup-djup*.62; s=np.hypot(P[:,0],P[:,2])[:,None]; Q=P.copy(); Q[:,[0,2]]*=1+r[:,None]/np.maximum(s,1); return Q
P,F,_,_=BAS['dun_up']; P=dun(P,0,5.4,1.35); p,f=glesa(P,F,900,.3+.6*sm(.05,.5,np.linalg.norm(P-mjuka(P,F,4),axis=1)*3)); stycke('ud',p,f,REL,0)
P,F,_,_=BAS['dun_fo']; P,F=skuren(dun(P,-2,5.2,1.3),F,-18.6); p,f=glesa(P,F,780,.3+.6*sm(.05,.5,np.linalg.norm(P-mjuka(P,F,4),axis=1)*3)); stycke('fd',p,f,REL,0); Y=Yta(p,f); ring('fd',Y,(0,0),[(-18.2,-.6,-17.5),(-18.3,.1,-17.5),(-19,.2,-17.5,.5),(-20,0,-17.5,1),(-21.8,-.3,-17.5,1),(-22.4,-.6,-17.5,.5),(-22.3,-1.2,-17.5)],REL*.7,0,0,15,.18)
# ---------- skor (+x är utsidan, foten står på y = -7) ----------
MARK=-7.05
def kontur(Z0,Z1,B):
    zz=[b[0] for b in B]; ww=[b[1] for b in B]; xx=[b[2] for b in B]
    def f(t,ut=0): z=math.cos(t);x=math.sin(t); Z=(Z0+Z1)/2+(Z1-Z0)/2*np.sign(z)*abs(z)**.9; return A([np.interp(Z,zz,xx)+abs(x)**.82*np.sign(x)*(np.interp(Z,zz,ww)+ut),0,Z+np.sign(z)*ut*abs(z)])
    return f
def sula(d,f,lager,n=36,monster=0,valv=None,bott=None):
    """lager: [(höjd, utanför, färg, mt), ...] uppifrån och ner; varje par av lager är en egen färg"""
    R=[]
    for y,ut,*_ in lager:
        r=[]
        for i,t in enumerate(np.arange(n)/n*2*math.pi):
            p=f(t,ut-(monster if i%2 and y<lager[-2][0]+1.2 and monster else 0)); v=float(sm(valv[0]-1.5,valv[0],A(p[2]))*sm(valv[1]+1.5,valv[1],A(p[2])))*valv[2] if valv and y<-6.3 else 0; p[1]=y+v; r.append(p)
        R.append(r)
    for i in range(len(lager)-1):
        if lager[i][2] is None: continue
        p,g=vand(*varv([R[i],R[i+1]])); stycke(d,p,g,lager[i][2],lager[i][3])
    c=np.mean(R[-1],axis=0); c[1]=lager[-1][0]; k=len(R[-1]); stycke(d,np.vstack([R[-1],[c]]),A([[(i+1)%k,i,k] for i in range(k)]),bott if bott is not None else lager[0][2]*.6,lager[0][3])
def lader(d,L,cell,mj,antal,farg,mt,VE=(),golv=-5.2):
    p,f=voxel(L,cell,mj); n_=normaler(p,f); dd=np.zeros(len(p))
    for K,b,dj in VE: dd+=veck(p,K,b,dj)
    p=p+n_*dd[:,None]; p[:,1]=np.maximum(p[:,1],golv); q,g=glesa(p,f,antal); stycke(d,q,g,farg,mt); return p,f,Yta(p,f)
def skal(d,pp,ff,pkt,rikt,lyft,antal,farg,mt):
    p,f=snitt(pp+normaler(pp,ff)*lyft,ff,pkt,rikt); ka=np.abs((p-A(pkt))@enh(rikt))<2e-3; p,f=glesa(p,f,antal,np.where(ka,1,.1)); stycke(d,p,f,farg,mt)
def snore(d,Y,rad,farg,mt,r=.36):
    pf=lambda x,z:(lambda h:h if h is not None else A([x,0,z]))(Y.ra((x,14,z+4),(0,-1,-.33)))
    for i,(x,z) in enumerate(rad):
        if not i: a,b,c=pf(-x,z),pf(x,z),pf(0,z); stycke(d,*ror([(*(a+A([0,.15,0])),r),(*(c+A([0,.45,.05])),r),(*(b+A([0,.15,0])),r)],5,5),farg,mt); continue
        for s_ in(-1,1): a=pf(s_*rad[i-1][0],rad[i-1][1]); m=pf(0,(z+rad[i-1][1])/2); b=pf(-s_*x,z); stycke(d,*ror([(*(a+A([0,.15,0])),r),(*(m+A([0,.4+.25*(s_>0),.05])),r),(*(b+A([0,.15,0])),r)],6,5),farg,mt)
    a=pf(0,rad[0][1]-.4)
    for s_ in(-1,1): stycke(d,*ror([(*(a+A([0,.5,0])),r),(*(a+A([s_*1.5,1.3,.3])),r),(*(a+A([s_*2.7,.4,1.0])),r),(*(a+A([s_*1.6,.2,.9])),r),(*(a+A([0,.5,.2])),r)],9,5),farg,mt)
LEST=[(-7,3.9,0),(-4,4.7,0),(1,4.4,-.1),(7,5.6,-.3),(11,5.3,-.6),(15.4,3.9,-.9)]
VIT=A([.80,.77,.70]); GUMMI=A([.66,.60,.50])
# gympasko
f=kontur(-6.9,15.6,LEST); sula('bg',f,[(-3.9,-.5,VIT*.96,FAST+3.3),(-4.1,.35,VIT,FAST+3.3),(-5.6,.45,A([.42,.33,.30]),FAST+3.3),(-5.75,.1,VIT*.9,FAST+3.3),(-6.9,.05,VIT*.9,FAST+3.3),(MARK,-.5)],36,.25,None,GUMMI*.6)
pp,ff,Y=lader('bg',[ror([(0,4.2,-1.2,5.0),(0,0,-1.5,4.9),(0,-3,-1.5,4.7)],7,20),ell((0,-2.8,-2.6),(4.7,3.9,4.4),18,12),ror([(0,-.4,1.4,4.4),(-.2,-1.9,5,4.5),(-.5,-3.3,9,4.5),(-.7,-4.2,11.4,4.0)],9,20,.84,(0,1,.35)),ell((-.7,-4.1,11),(4.7,2.5,3.9),20,12)],.42,5,620,REL,3.3,[([(4.6,-1,7),(0,1.8,7.6),(-4.8,-1,7)],.35,.3)],-4.6)
skal('bg',pp,ff,(0,0,11.2),(0,-.25,1),.3,240,VIT,FAST+3.3); skal('bg',pp,ff,(0,0,-4.6),(0,.1,-1),.28,160,REL*.72,3.3)
p,g=vand(*varv([[A([math.sin(a)*r,y-.12*math.cos(a)*r*0,-1.2+math.cos(a)*r]) for a in np.arange(20)/20*6.2832] for y,r in((2.0,4.9),(2.4,5.5),(3.6,5.6),(4.3,5.1),(4.3,4.2),(3,3.9))])); stycke('bg',p,g,REL*.7,3.3); stycke('bg',*ell((0,4.1,3.6),(2.7,2.9,1.0),12,8),VIT*.9,FAST+3.3)
snore('bg',Y,[(2.0,3.4),(2.15,4.9),(2.25,6.4),(2.2,7.9)],VIT,FAST+3.3)
for a,b in((-.2,2.2),(1.6,4)): remsa('bg',Y,[(6,.4,b+.4),(6,-1.8,a+.6),(6,-4,a-.6)],.52,VIT*.92,FAST+3.3,8)                                                     # två ränder på utsidan
# känga
TAR=1.75
f=kontur(-7.1,16,[(z,w+.25,x) for z,w,x in LEST]); sula('bk',f,[(-3.7,-.6,SULA*1.25,FAST+3.3),(-3.9,.35,SULA*1.25,FAST+3.3),(-4.7,.4,SULA*.72,FAST+3.3),(-4.85,0,SULA*.72,FAST+3.3),(-5.5,0,SULA*.72,FAST+3.3),(-7,-.05,SULA*.72,FAST+3.3),(MARK,-.6)],36,.42,(0,3.6,1.1),SULA*.5)
pp,ff,Y=lader('bk',[ror([(0,7.2,-1.4,5.3),(0,3,-1.4,5.2),(0,-1,-1.4,5.0),(0,-3,-1.3,4.8)],10,20),ell((0,-2.5,-2.5),(4.8,3.8,4.4),18,12),ror([(0,.2,1.7,4.6),(-.2,-1.4,5,4.7),(-.5,-2.8,8.8,4.7),(-.7,-3.6,11.2,4.3)],9,20,.87,(0,1,.35)),ell((-.7,-3.5,11.2),(4.9,2.9,4.0),20,12)],.42,5,680,REL,3.3,[([(-5,-2.5,5.6),(-.3,2.4,6),(4.8,-2.5,5.4)],.5,.4),([(5,1,-1),(3,.4,-5.5),(-3,.4,-5.5),(-5,1,-1)],.55,.3)],-4.4)
skal('bk',pp,ff,(0,0,9.8),(0,0,1),.34,260,REL*TAR,3.3); p,g=vand(*varv([[A([math.sin(a)*r,y,-1.4+math.cos(a)*r]) for a in np.arange(20)/20*6.2832] for y,r in((5,5.1),(5.4,5.8),(6.8,5.9),(7.6,5.4),(7.6,4.4),(6,4.2))])); stycke('bk',p,g,REL*1.4,3.3)
snore('bk',Y,[(2.1,3.6),(2.25,5.2),(2.3,6.8),(2.2,8.4)],SNORE,FAST+3.3,.4)
# finsko
FL=[(-6.8,3.6,0),(-4,4.2,0),(1,3.7,-.1),(7,4.7,-.3),(12,4.0,-.6),(16.8,2.2,-1.0)]; SV=A([.10,.08,.07])
f=kontur(-6.8,17,FL); sula('bf',f,[(-4.9,-.5,SV*1.6,FAST+3.3),(-5.05,.3,SV*1.6,FAST+3.3),(-5.6,.3,SV,FAST+3.3),(-7,0,SV,FAST+3.3),(MARK,-.5)],36,0,(-1.5,5,1.25),SV*.8)
pp,ff,Y=lader('bf',[ror([(0,2.2,-1.5,4.5),(0,-1,-1.6,4.4),(0,-3.4,-1.6,4.2)],6,20),ell((0,-3.4,-2.6),(4.1,3.3,4.1),18,12),ror([(0,-1,1.4,4.0),(-.2,-2.6,5,4.0),(-.5,-4,9.4,3.8),(-.8,-4.7,12.6,2.9)],9,20,.78,(0,1,.35)),ell((-.8,-4.8,12.4),(3.5,1.8,4.0),20,12)],.4,5,620,REL,3.3,[],-5.4)
skal('bf',pp,ff,(0,0,10.6),(0,0,1),.16,200,REL*1.08,3.3); remsa('bf',Y,[(-4.5,-3,10.6),(-2.5,0,10.6),(-.5,2,10.6),(1.6,0,10.6),(4,-3,10.6)],.2,REL*.45,3.3,12); snore('bf',Y,[(1.5,3.2),(1.6,4.5),(1.6,5.8)],SV*1.3,FAST+3.3,.28)
p,g=vand(*varv([[A([math.sin(a)*r,y,-1.5+math.cos(a)*r]) for a in np.arange(18)/18*6.2832] for y,r in((.8,4.3),(1.2,4.75),(1.9,4.7),(1.9,3.8),(.8,3.6))])); stycke('bf',p,g,REL*.7,3.3)
def uppstall(satt):
    for i,(a,b,c) in enumerate((('tj','sj','bg'),('tc','sc','bk'),('tp','sp','bk'),('tf','sf','bf'))): t=satt(a,a,(i*28,60,0)); s_=satt(b,b,(0,-28,0),par=t); satt(c,c,(0,-25,0),par=s_)
    for i,(a,b) in enumerate((('ub','fb'),('uk','fk'),('ul','fl'),('us','fs'),('ud','fd'))): t=satt(a,a,(i*24-6,120,0)); satt(b,b,(0,-24.6,0),par=t)
BILDER=dict(hel=((42,64,0),620,.35,60,20),bak=((42,64,0),620,2.8,60,20),sko=((20,8,4),200,.7,60,22),skob=((70,8,4),200,.7,60,22),arm=((42,104,0),330,.3,20,22))
