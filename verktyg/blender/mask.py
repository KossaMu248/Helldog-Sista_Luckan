# Allt till gasmasken och elden: masken, Roffes bara överkropp, ytan där tatueringen ligger, lågorna, röken och fasadens bitar. Läses in av bygg.py (bas_roffe.json).
# Används av maskg.js (masken och kroppen), lagor.js (lågor och rök) och elden.js (raset).
exec(compile(open(f'{HAR}/delat.py',encoding='utf-8').read(),f'{HAR}/delat.py','exec'))
W=1.08; GUMMI=A([.115,.118,.115]); GUM2=A([.20,.205,.19]); STAL=A([.66,.68,.63]); MASSI=A([.66,.52,.26]); OLIV=A([.30,.33,.20])
# ================= MASKEN (samma nollpunkt som huvudet) =================
skal=[ell((0,-.2,1.4),(10.7*W,11.9,10.6),26,18),ell((0,-7.4,4.6),(8.2,6.6,8.6),20,14),ror([(0,-3.6,8,4.6),(0,-5.6,12,4.5),(0,-6.6,15,4.2)],8,18)]+[ror([(q*3,-5,8,4),(q*7.2,-6.6,9.4,3.9)],5,16) for q in(-1,1)]+[ell((q*3.95*W,1.6,8.4),(4.3,4.4,3.6),16,12) for q in(-1,1)]
P,F=voxel(skal,.5,5); N=normaler(P,F); Y0=Yta(P,F); d=np.zeros(len(P))
d+=veck(P,[(0,10.5,8),(0,7,11),(0,4,12)],.8,.5)                                            # sömmen mitt i pannan
for q in(-1,1): d+=veck(P,[(q*8.4,-1,8),(q*6.6,-3.2,10),(q*4.6,-2.6,12)],.7,.7)+veck(P,[(q*9.4,-4,5),(q*8.8,-8,5.4),(q*6,-12,6)],.8,.6)+veck(P,[(q*3,8,10),(q*6.4,7.6,8.6),(q*9.4,5,5)],.7,.6)
P=P+N*d[:,None]; P,F=snitt(P,F,(0,0,-1.6),(0,-.10,1)); P,F=glesa(P,F,2300); YM=Yta(P,F)
stycke('mask',P,F,lambda P:mix(GUMMI,GUM2,.55*sm(4,11,P[:,1])),3.3)
def skiva_(c,n_,r0,prof,farg,mt,n=22):
    """en rund detalj: prof är (radie, höjd) längs riktningen n_"""
    n_=enh(A(n_,float)); a=np.cross(n_,[0,1.,0]); a/=np.linalg.norm(a); b=np.cross(n_,a); c=A(c,float); R=[[c+(a*math.cos(t)+b*math.sin(t))*r0*r+n_*h for t in np.arange(n)/n*6.2832] for r,h in prof]
    R.append([c+n_*prof[-1][1]]*n); p,f=vand(*varv(R)); stycke('mask',p,f,farg,mt)
# kanten av gummi runt ansiktet
K=[]
for a in np.arange(40)/40*2*math.pi:
    h=YM.ra((math.sin(a)*30,math.cos(a)*30-.5,.1),(-math.sin(a),-math.cos(a),0)); K.append((*h,.62)) if h is not None else 0
K.append(K[0]); stycke('mask',*ror(K,0,6,runda=(0,0)),GUMMI*.8,3.3)
for q in(-1,1):
    c=A([q*4.05*W,1.7,11.0]); n_=A([q*.30,.05,1]); skiva_(c,n_,1,[(4.25,-1.4),(4.25,.5),(3.95,.95),(3.35,.95),(3.3,.35)],STAL,3.3,26)      # ringen runt glaset
    for t in np.arange(8)/8*6.2832+.2: e=enh(n_); a_=np.cross(e,[0,1,0]); a_/=np.linalg.norm(a_); b_=np.cross(e,a_); stycke('mask',*ell(c+(a_*math.cos(t)+b_*math.sin(t))*3.72+e*.95,(.3,.3,.3),6,5),STAL*.55,3.3)
    e=enh(n_); p,f=ell((0,0,0),(3.35,3.35,1.25),20,12); ax=np.cross([0,0,1.],e); R_=A([[1,0,e[0]],[0,1,e[1]],[-e[0],-e[1],e[2]]]); stycke('glas',(p@R_.T)+c+e*.45,f,A([.42,.86,.22]),1)
    # filterburken på sidan
    n_=A([q*.86,-.20,.62]); c=A([q*8.0,-6.9,10.0]); skiva_(c,n_,1,[(3.5,-1),(3.5,1.2),(4.25,1.5),(4.25,5.6),(3.95,6.0),(3.5,6.0),(3.4,5.6)],OLIV,3.3,20); skiva_(c+enh(n_)*.1,n_,1,[(4.33,2.3),(4.42,2.6),(4.33,2.9)],OLIV*.6,3.3,20); skiva_(c+enh(n_)*.1,n_,1,[(4.33,4.1),(4.42,4.4),(4.33,4.7)],OLIV*.6,3.3,20)
    for t in np.arange(6)/6*6.2832: e=enh(n_); a_=np.cross(e,[0,1,0]); a_/=np.linalg.norm(a_); b_=np.cross(e,a_); stycke('mask',*ell(c+(a_*math.cos(t)+b_*math.sin(t))*2+e*5.7,(.5,.5,.3),8,6),A([.05,.05,.05]),3.3)
# nosen: ventilen med galler
n_=(0,-.30,1); c=A([0,-6.9,17.6]); skiva_(c,n_,1,[(4.7,-1.6),(4.7,.4),(4.3,1.0),(3.4,1.0),(3.3,.3)],STAL,3.3,24)
for x in(-1.9,0,1.9): l=math.sqrt(3.3**2-x*x); p,f=ror([(x,-6.9+l,17.9+l*.3,.42),(x,-6.9,18.3,.42),(x,-6.9-l,17.9-l*.3,.42)],5,6); stycke('mask',p,f,A([.10,.10,.10]),3.3)
# remmarna runt skallen, med spännen
HV=Yta(*voxel([(BAS['head'][0]*A([1.0,1,1]),BAS['head'][1]),ell((0,0,-.5),(10*W,11.4,10.6),20,14)],.6,3))
for pk in ([(8.6,4.6),(10,5.2),(10,6.4),(0,8)],):
    for q in(-1,1):
        for y0,y1,y2 in((5.4,7.0,8.0),(-1.6,-1.0,-.4)):
            K=[]
            for a in np.linspace(.95,math.pi,12):
                y=y0+(y1-y0)*sm(.95,2,a)+(y2-y1)*sm(2,3.14,a); h=HV.ra((q*math.sin(a)*30,y,math.cos(a)*30),(-q*math.sin(a),0,-math.cos(a)))
                if h is not None: n=enh(A([q*math.sin(a),0,math.cos(a)])); K.append([h-n*.3+A([0,-1.05,0]),h+n*.45+A([0,-.95,0]),h+n*.45+A([0,.95,0]),h-n*.3+A([0,1.05,0])])
            p,f=vand(*varv(K)); stycke('mask',p,f,A([.25,.21,.15]),.3); b=A(K[1]).mean(0); stycke('mask',*ell(b,(.9,1.5,.9),8,6),STAL*.9,3.3)
K=[]
for a in np.linspace(.25,math.pi-.1,14):
    h=HV.ra((0,math.sin(a)*30+2,math.cos(a)*30),(0,-math.sin(a),-math.cos(a)))
    if h is not None: n=A([0,math.sin(a),math.cos(a)]); K.append([h-n*.3+A([1.05,0,0]),h+n*.5+A([.95,0,0]),h+n*.5-A([.95,0,0]),h-n*.3-A([1.05,0,0])])
p,f=vand(*varv(K)); stycke('mask',p,f,A([.25,.21,.15]),.3)
# ================= BAR ÖVERKROPP (samma nollpunkt som bålen) =================
w=1.2; b=8; mork=HUD*A([.76,.60,.54]); S_=17.5*w+b*.4-3.4
P,F=voxel([ell((0,33,-.6),(20,14.5,12.8),26,18),ell((0,16,4.6),(25,18,21.6),30,22),ell((0,9,-2),(22.5,13.5,15),24,16),ell((0,47,-.6),(8.8,6,8),16,10)]+[ell((q*8.8,33.2,8.4),(9.8,6.8,7.2),18,12) for q in(-1,1)]+[ell((q*20,7,-3),(5.5,6,8),14,10) for q in(-1,1)]+[ror([(q*5,46,-1.4,6),(q*12,43.4,-1.4,7),(q*S_,39,-1.2,7.6)],10,14) for q in(-1,1)],.9,7)
YB=Yta(P,F); N=normaler(P,F)
for L,br,dj in [([(q*2.6,29.2,16),(q*8.5,26.8,16),(q*16,29.8,12)],.9,.95) for q in(-1,1)]+[([(0,41,12),(0,35,14),(0,29.5,16)],.9,.5)]+[([(q*15,7.5,18),(q*21,11,6),(q*20,12,-6)],1.2,.9) for q in(-1,1)]+[([(q*18,17.5,12),(q*23,20,2),(q*19,21,-8)],1.1,.6) for q in(-1,1)]+[([(0,42,-12),(0,30,-13),(0,14,-15)],1.,.8)]+[([(q*3,24,-14),(q*12,22,-13),(q*19,24,-6)],1.1,.8) for q in(-1,1)]: P=P+N*veck(P,[tuple(YB.nara(p)[0]) for p in L],br,dj)[:,None]
P=P+N*bula(P,(0,11.5,26),(1.7,1.9,4),-1.5)[:,None]                                         # naveln
P2,F2=glesa(P,F,2600); YB=Yta(P2,F2)
stycke('bal',P2,F2,lambda P:mix(mix(HUD,HUD*A([1.02,.88,.83]),.6*sm(9,2,np.abs(P[:,1]-33))*sm(4,10,P[:,2])),mork,.8*np.exp(-(((P-A([0,11.5,24]))/A([1.5,1.7,5]))**2).sum(1))),1)
for q in(-1,1): lapp('bal',YB,[(q*10.6+math.sin(a)*1.7,31.8+math.cos(a)*1.4) for a in np.arange(12)/12*6.2832],.12,mork,1.2,3,False,.1)
g=np.random.default_rng(5); hr=mix(HUD*.5,HAR_,.5)
for x,y in [(g.normal(0,2.2),g.uniform(39,43)) for _ in range(12)]+[(g.normal(0,.6),y) for y in(9.2,8,6.8,5.6,4.6)]:
    p=YB.ra((x,y,60),(0,0,-1)); tofs_('bal',YB,p,(-x*.12+g.uniform(-.5,.5),-1,0),g.uniform(1.4,2.2),.3,hr*g.uniform(.8,1.3),.12,fast=.9) if p is not None else 0
J,G=voxel([ell((0,-2,1),(22.4,10,17.4),26,16),ell((0,-6,0),(21,8,13.4),20,12)],.9,5); J,G=snitt(J,G,(0,3.6,0),(0,-1,0)); J,G=glesa(J,G,560); stycke('bal',J,G,JEANS,4.3); YJ=Yta(J,G)
ring('bal',YJ,(0,.4),[(3.4,-.2,3.4),(3.3,.9,3.3),(.4,.9,.4),(.3,-.2,.3)],A([.13,.10,.09]),44,3.3); p=YJ.ra((0,1.8,60),(0,0,-1)); stycke('bal',*ell((0,1.8,p[2]+1.1),(3,1.9,.5),14,8),MASSI*1.15,3.3)
# ytan för tatueringen: ett fint nät en aning utanför skinnet. Spelet lägger bilden på den rakt framifrån (maskg.js: TATM)
TX=np.linspace(-19.5,19.5,40); TY_=np.linspace(4.6,44.6,41); H=A([[YB.ra((x,y,60),(0,0,-1)) if YB.ra((x,y,60),(0,0,-1)) is not None else A([x,y,-5]) for x in TX] for y in TY_]).reshape(-1,3); f=[]
for i in range(40):
    for j in range(39):
        q=i*40+j; f+=[[q,q+1,q+41],[q,q+41,q+40]]
nn=normaler(H,A(f)); stycke('tatu',H+nn*.16,A(f),HUD,1)
# armarna: bara, lika långa som i tröjan. Underarmen smalnar av mot handen
p,f=voxel([ror([(0,2,0,6.9),(0,-4,0,7.9),(0,-11,.6,7.6),(0,-18,.3,6.5),(0,-25,0,5.9)],16,20),ell((0,-11,2.4),(5.6,6.8,6),14,10),ell((0,-9,-2.4),(5.4,7.4,5.4),14,10)],.7,4); n=normaler(p,f); p=p+n*(veck(p,[(-5,-19.5,4),(0,-20.6,6),(5,-19.4,4)],.7,.5))[:,None]; stycke('arm',*glesa(p,f,620),HUD,1)
p,f=voxel([ror([(0,1.5,0,5.9),(0,-3,0,6.1),(0,-8,.2,5.7),(0,-14,.1,4.5),(0,-19,0,3.7),(0,-22.6,0,3.5)],16,20),ell((1.2,-5,1.2),(4.8,6,4.8),14,10)],.6,4); stycke('under',*glesa(p,f,520),HUD,1)
OA=Yta(p,f); g=np.random.default_rng(9)
for _ in range(30):
    a=g.uniform(2.2,5.2); y=g.uniform(-17,-3); q=OA.runt((0,0),a,y); tofs_('under',OA,q,(g.uniform(-.3,.3),-1,0),g.uniform(1.2,1.9),.16,mix(hr,HUD,.55)*g.uniform(.9,1.1),.08,fast=.9)
# ================= LÅGORNA =================
# (sparas 50 gånger större: filen har 1/64 som minsta steg) tre sorter, varje låga i tre lager (rött, orange, gult) som ligger framför varandra. Bredd 1, höjd 1, foten på 0. mt är sorten och lagret: sort*3+lager (delat med tio i spelet)
def lager(tung,bas,z,k,farg,mt):
    L=[ell((x*k,.10*k+.02,0),(r*k,.13*k+.02,.06),14,8) for x,r in bas]
    for K in tung: L.append(ror([(x*k,y*k+.02,0,r*k) for x,y,r in K],12,12,runda=(1,0)))
    p,f=voxel(L,.018,3); p[:,2]*=.30; p[:,2]+=z; p[:,1]=np.maximum(p[:,1],0); p,f=glesa(p,f,110); stycke('laga',p*50,f,farg,mt/10)
SORT=[([[(0,.05,.25),(-.05,.35,.23),(.06,.62,.14),(0,1.0,.008)],[(-.2,.05,.16),(-.31,.28,.12),(-.24,.48,.06),(-.3,.62,.006)],[(.22,.05,.15),(.30,.25,.10),(.25,.40,.05),(.32,.52,.006)]],[(-.16,.24),(.16,.24)]),
 ([[(.05,.05,.24),(.14,.3,.21),(.02,.58,.13),(.13,.92,.008)],[(-.15,.05,.19),(-.27,.32,.15),(-.15,.56,.07),(-.24,.76,.006)]],[(-.14,.24),(.14,.24)]),
 ([[(-.03,.05,.22),(.03,.28,.20),(-.10,.52,.12),(-.01,.8,.008)],[(.2,.05,.16),(.32,.3,.12),(.2,.52,.07),(.31,.72,.006)],[(-.24,.05,.14),(-.36,.2,.09),(-.31,.34,.045),(-.38,.46,.005)]],[(-.18,.22),(.18,.22)])]
for s,(tu,ba) in enumerate(SORT):
    for l,(k,z,fa) in enumerate(((1,0,A([.80,.10,.02])),(.74,.09,A([.98,.42,.05])),(.46,.18,A([1,.84,.36])))): lager(tu,ba,z,k,fa,s*3+l)
# ================= RÖKEN: en bulle av mjuka knölar, radie ungefär 1 =================
g=np.random.default_rng(3); L=[ell((0,0,0),(.66,.62,.66),16,12)]
for i in range(15):
    a=i*2.4; h=1-2*(i+.5)/15; r=math.sqrt(1-h*h); s=g.uniform(.30,.46); L.append(ell((math.cos(a)*r*.62,h*.55,math.sin(a)*r*.62),(s,s*.95,s),12,10))
p,f=voxel(L,.06,2); p,f=glesa(p,f,420); stycke('rok',p*50,f,A([.5,.5,.5]),0)
# ================= FASADEN I BITAR: 100 bred, 100 hög, framsidan på z 0. mt är bitens nummer delat med tio =================
g=np.random.default_rng(12); KX,KY=5,5; C=A([[(i+.5+g.uniform(-.34,.34))/KX,(j+.5+g.uniform(-.34,.34))/KY] for j in range(KY) for i in range(KX)])
def klipp(Q,a,n_):
    U=[]
    for i in range(len(Q)):
        p,q=Q[i],Q[(i+1)%len(Q)]; u,v=(p-a)@n_,(q-a)@n_
        if u<=0:U.append(p)
        if (u<0<v) or (v<0<u):U.append(p+(q-p)*u/(u-v))
    return U
def hack(Q,nr):
    """taggig brottkant: samma taggar på båda sidor om sprickan"""
    U=[]
    for i in range(len(Q)):
        p,q=Q[i],Q[(i+1)%len(Q)]; U.append(p); d_=q-p; l=np.linalg.norm(d_); rand=any(abs(p[k]-v)<1e-6 and abs(q[k]-v)<1e-6 for k in(0,1) for v in(0,1)); m=int(l/.045) if not rand else 0
        for t in range(1,m): h=p+d_*t/m; s=math.sin(h[0]*231.7+h[1]*157.3)*.5+math.sin(h[0]*93+h[1]*411)*.5; n_=A([d_[1],-d_[0]])/l; n_=n_ if (n_[0]+.31*n_[1])>0 else -n_; U.append(h+n_*s*.011)
    return A(U)
for i,c in enumerate(C):
    Q=[A(x,float) for x in((0,0),(1,0),(1,1),(0,1))]
    for j,o in enumerate(C):
        if j!=i: Q=klipp(Q,(c+o)/2,o-c)
    Q=hack(Q,i); m=len(Q); ct=Q.mean(0); fr=[[*q,0] for q in Q]; ba=[[*(ct+(q-ct)*.93),-1] for q in Q]; p=A(fr+[[*ct,0]]); f=[[k,(k+1)%m,m] for k in range(m)]; stycke('bit',p*100,f,A([1,1,1]),i/10)
    p=A(fr+ba+[[*ct,-1]]); f=[]
    for k in range(m): a=(k+1)%m; f+=[[k,k+m,a],[a,k+m,a+m],[a+m,k+m,2*m]]
    stycke('bit',p*100,A(f),lambda P:np.broadcast_to(A([.42,.24,.18]),(len(P),3))*np.where(np.sin(P[:,1]*1.9)>.55,1.35,.95)[:,None],i/10)
def uppstall(satt):
    satt('mask','Masken',(0,96,2)); satt('glas','Glasen',(0,96,2)); satt('bal','Kroppen',(0,38,0))
    for s in(1,-1): u=satt('arm','Överarm',(s*23,77,-1),(s,1,1)); satt('under','Underarm',(0,-24.6,0),par=u)
    satt('laga','Lågor',(80,0,0),(.8,1.2,.8)); satt('rok','Rök',(130,30,0),(.4,.4,.4)); satt('bit','Fasad',(160,0,0),(.9,.9,.1))
BILDER=dict(mask=((0,94,2),190,.45,10,13),sida=((0,94,2),190,1.5,10,13),hel=((0,75,0),330,.35,20,20),laga=((80,30,0),230,0,5,20),rok=((130,30,0),200,.4,20,16),bit=((205,45,0),330,.5,40,22))
