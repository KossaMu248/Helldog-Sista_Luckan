"""Steg 2 av 3: raggarna byggs fint i Blender och bakas. Körs utan fönster, en i taget (kan köras samtidigt):
   blender -b -P verktyg/blender/raggare.py -- <mapp> conny|tompa|mona
   <mapp> har bas_land.json (exportera.js) och duk_*.npz (raggarduk.py). Ger atl_<namn>.npz och atl_<namn>.json, som raggarpack.py gör spelets fil av.
   Ansiktet målas av malaAnsikte() i figur.js: huvudets skinn är kvar som det var (land.py), men håret och allt nedanför är nytt."""
import sys, os
_h=os.path.dirname(os.path.abspath(__file__)); _a=sys.argv[sys.argv.index('--')+1:]; VEM=_a[1]; sys.argv=['x','--','land',_a[0]]
_s=open(_h+'/bygg.py',encoding='utf-8').read(); __file__=_h+'/bygg.py'; exec(compile(_s[:_s.index('\nB=json.load')],'bygg','exec'))
B=json.load(open(f'{MAPP}/bas_land.json')); SPK={VEM:B['sp'][VEM]}; BAS={k:(A(v['p'],float).reshape(-1,3),A(v['i']).reshape(-1,3),A(v['c'],float).reshape(-1,3),A(v['m'],float)) for k,v in B.items() if k.startswith(VEM+'_')}; del B
_s=open(_h+'/land.py',encoding='utf-8').read(); exec(compile(_s[:_s.index('\nfor n,sp in SPK.items():')],'land','exec'))
exec(compile(open(_h+'/atlas.py',encoding='utf-8').read(),'atlas','exec'))
sp=SPK[VEM]; n=VEM; w=sp['w']; HY=hx(sp['skin']); h=hx(sp['hair']); rng=np.random.default_rng(sp['v'])
H_=lambda d,P,F,C,mt,antal:hel(n,d,P,F,C,mt,antal)
def runt_(P,r): return np.arctan2(P[:,0],P[:,2])*r
# ---------------- hud ----------------
def hudfarg(P,N,sol=None,frak=1.,seed=1):
    """huden: varmare där blodet går nära, svagt fläckig, fräknar. sol: var solen tagit (0-1)"""
    a=brus(P,.16,seed); b=brus(P,.7,seed+1); c=HY*(1+.05*a+.03*b)[:,None]; c=mix(c,HY*A([1.02,.84,.78]),.35*np.clip(a*1.3,0,1)); 
    if sol is not None: c=mix(c,HY*A([.97,.74,.64]),.6*sol)
    f=brus(P,2.6,seed+3); return mix(c,HY*A([.74,.56,.46]),frak*.75*sm(.46,.58,f))
def hudform(P,F,L):
    """L: (kurva eller punkt, bredd, djup): muskler, senor och ben"""
    N=normaler(P,F); d=np.zeros(len(P))
    for t,*a in L: d+=veck(P,*a) if t=='v' else bula(P,*a)
    return P+N*d[:,None]
def har_(Y,punkter,rikt,l,farg,r=.07):
    """korta hårstrån på huden: ritade som mörka streck på den fina formen"""
    ut=[]
    for p in punkter:
        q,nn=Y.nara(p); g=A(rikt,float)+rng.normal(0,.45,3); g-=nn*(g@nn); g=enh(g); L=l*rng.uniform(.6,1.3); k=np.cross(nn,g)*rng.normal(0,.3)*L; ut.append((q,q+g*L*.5+k*.4,q+g*L+k))
    def f(P,C):
        for a,b,c in ut:
            m=np.abs(P-b).max(1)<l*1.6; 
            if m.any(): d,t=avst(P[m],[a,b,c]); C[m]=mix(C[m],farg,.85*sm(r*(1.9-t*1.2),r*.5,d))
        return C
    return f
# ---------------- tyg ----------------
def tyg_(P1,F,P0,bild,niv=2,d=.75,hojd=1.,vik=.26,sida=None,slit=None,tradf=None):
    """från simulerat tyg till färdigt: finare, målat, med fåll och tjocklek. bild: (bak,fram) eller en. P0: hur det låg innan det föll"""
    P,F2,Q=fin(P1,F,niv,P0); N0=normaler(Q,F2); N=normaler(P,F2); z=(sida(Q) if sida else N0[:,2])>0
    if isinstance(bild,tuple): u=bage(Q); (cf,af),(cb,hb)=bild[1].prov(u,Q[:,1]),bild[0].prov(-u,Q[:,1]); C=np.where(z[:,None],cf,cb); h=np.where(z,af,hb)
    else: C,h=bild.prov(Q[:,0],Q[:,1])
    C=C[:,:3]; from mathutils.kdtree import KDTree
    e=np.unique(kant(F2)); kd=KDTree(len(e)); [kd.insert(Q[i],k) for k,i in enumerate(e)]; kd.balance(); de=A([kd.find(q)[2] for q in Q]); h=h+vik*sm(1.15,.95,de); s=sm(.11,.05,np.abs(de-.78))*(np.sin((Q[:,0]*1.1+Q[:,1]+Q[:,2]*1.2)*6.6)>-.35)
    if tradf is not None: C=mix(C,tradf,s); h=h+.1*s-.12*sm(.3,.1,np.abs(de-.78))*(1-s)
    if slit is not None: f=slit(Q)*sm(1.5,.0,de+.7*brus(Q,1.9,5)); C=mix(C,A([.78,.83,.86]),f*.85); h=h-.2*f
    C=mix(C,C*1.28+.03,.5*sm(.35,.0,de))                                               # kanten är nött ljus
    P=P+N*(h*hojd)[:,None]; p,f=tjock(P,F2,d); return p,f,np.vstack([C,C*.62])
def byxtop(W_,D_,f,balte,y=4.4):
    """byxlinningen: knapp, gylf, hällor, bälte och spänne"""
    J,G=voxel([ell((0,-2,.2),(W_,10,D_),30,20),ell((0,-6,0),(W_*.94,8,D_*.9),24,14)],.55,5); J,G=snitt(J,G,(0,y,0),(0,-1,0)); N=normaler(J,G)
    for q in(-1,1): J=J+N*(veck(J,[(q*2,-7,D_),(q*7,-3.4,D_*.9),(q*W_*.85,-1.4,D_*.4)],.8,.5)+veck(J,[(q*3,-9,D_),(q*8,-6.6,D_*.8),(q*W_*.9,-6,0)],.8,.45))[:,None]
    J,G=fin(J,G,1); N=normaler(J,G); b=Duk(f); u=runt_(J,W_*.9); c,h=b.prov(33-np.abs(33-np.abs(u)),J[:,1]-2); c=c[:,:3]; gy=sm(.16,.05,np.abs(np.where(J[:,1]>-4,np.abs(J[:,0]-2.6),9)))*(J[:,2]>0); c=mix(c,A([.79,.55,.24]),gy*(np.sin(J[:,1]*6.6)>-.3)); h=h+.3*sm(2.9,2.5,np.abs(J[:,0]-1.1))*(J[:,2]>0)*(J[:,1]>-5); H_('bal',J+N*h[:,None],G,c,4.3,900); Yj=Yta(J,G)
    R=[]
    for yy,ut in((3.9,-.2),(3.9,.75),(3.4,.95),(1.4,.95),(.9,.75),(.9,-.2)): R.append([Yj.runt((0,0),a,2.4)*A([1,0,1])+A([math.sin(a)*ut,yy,math.cos(a)*ut]) for a in np.arange(96)/96*6.2832])
    p,g=vand(*varv(R)); p,g=fin(p,g,2); cb=mix(balte,balte*1.7,.5+.5*brus(p,1.1,3)); cb=mix(cb,balte*.4,sm(.16,.06,np.abs(np.abs(p[:,1]-2.4)-1.15))); H_('bal',p,g,cb,3.3,420); z=Yj.runt((0,0),0,2.4)[2]+1.
    p,g=voxel([ell((0,2.4,z+.3),(3.3,2.3,.55),26,16)],.16,2); X,Y_=p[:,0],p[:,1]-2.4; r=np.hypot(X/3.3,Y_/2.3); v=np.minimum(np.abs(X+1.2+Y_*.28*np.sign(X+1.2)),9); p=p+normaler(p,g)*(.22*sm(.1,.03,np.abs(r-.82))-.0)[:,None]; H_('bal',p,g,mix(MASS*1.25,MASS*.5,sm(.72,.78,r)*sm(.9,.84,r)),3.3,160)
    for a in(-2.3,-1.05,-.5,.5,1.05,2.3,3.1): q=Yj.runt((0,0),a,2.4); d=A([math.sin(a),0,math.cos(a)]); p,g=ror([(*(q+d*.8+A([0,-2.6,0])),.5),(*(q+d*1.5+A([0,-1.2,0])),.55),(*(q+d*1.55+A([0,1.2,0])),.55),(*(q+d*.9+A([0,2.4,0])),.5)],10,10,.4,d); H_('bal',p,g,np.tile(b.prov(np.zeros(1),np.zeros(1))[0][:,:3],(len(p),1)),4.3,40)
    return Yj
def rortyg(d,rs,nal,farg,mt,antal,vaxt=.06,bilder=34,styv=.55,mass=.3,boj=2.5,ring_=44,platt=1.,n_=.35):
    """ett rör av tyg som faller och lägger sig i veck runt en arm eller ett ben. rs: (höjd, radie, framåt). farg(läge före, läge efter, normal) ger färg och höjd"""
    f=lambda k:vand(*varv([[(math.sin(a)*(r+k)*platt,y,math.cos(a)*(r+k)+z) for a in np.arange(ring_)/ring_*6.2832] for y,r,z in rs])); P,F=f(0); P1=duk(P,F,f(-.35),nal(P[:,1]),vaxt,bilder,styv,mass,.3,1.4,boj); P1,F2,Q=fin(P1,F,2,P); N=normaler(P1,F2); c,h=farg(Q,P1,N); H_(d,*tjock(P1+N*h[:,None],F2,n_),np.vstack([c,c*.5]),mt,antal)
def skinn_(ljus=1.,bas=A([.085,.075,.088]),seed=2):
    """svart skinn: fina sprickor i vecken, blekare där det nöts"""
    def f(Q,P,N):
        k=np.abs(brus(Q*A([1,1.6,1]),.55,seed)); h=-.08*sm(.07,.0,k)-.03*sm(.1,0,np.abs(brus(Q,1.5,seed+1)))+.03*brus(Q,3.1,seed+2); n=brus(Q,.22,seed+3); c=bas*ljus*(1+.35*n)[:,None]; c=mix(c,bas*ljus*3.1+.03,.42*sm(.15,.6,brus(Q,.35,seed+4))*sm(.02,.25,k)); return mix(c,bas*.45,.7*sm(.07,0,k)),h
    return f
def ben(namn,bild,r0,r1,r2,uppvik=True,vaxt=.055):
    """lår och smalben: jeanstyg som glidit ner och lagt sig i veck. Höften i nollan, knät -28. Smalbenet: knät i nollan, foten -25"""
    b=Duk(bild)
    def ror_(rs,ring_=44): return varv([[(math.sin(a)*r,y,math.cos(a)*r+z) for a in np.arange(ring_)/ring_*6.2832] for y,r,z in rs])
    for d,rs,nal in(('lar',[(y,np.interp(y,[-31,-26,-14,-3,4],[r1*1.02,r1,(r0+r1)/2,r0,r0*.9]),np.interp(y,[-31,-14,4],[0,.5,-.4])) for y in np.linspace(4,-31,40)],lambda y:np.maximum(sm(-1,3,y),sm(-28.5,-30.5,y))),('smal',[(y,np.interp(y,[-25,-16,-7,3],[r2,r2*1.02,r1*.98,r1*1.0]),np.interp(y,[-25,-9,3],[0,-.9,0])) for y in np.linspace(3,-24.6,36)],lambda y:np.maximum(sm(-1,2,y),sm(-22.8,-24,y)))):
        K,G=vand(*ror_([(y,r-.35,z) for y,r,z in rs])); P,F=vand(*ror_(rs)); P1=duk(P,F,(K,G),nal(P[:,1]),vaxt,34,.55,.3,.3,1.4,2.5)
        P1,F2,Q=fin(P1,F,2,P); N=normaler(P1,F2); rad=(r0+r1)/2 if d=='lar' else r1; u=runt_(Q,rad); c,h=b.prov(u*.999,Q[:,1]); c=c[:,:3]; ny=np.abs(u)<9
        if d=='lar': c=mix(c,c*1.35+.04,.5*sm(.2,.9,np.sin(Q[:,1]*1.3+np.abs(u)*.5))*sm(-9,-2,Q[:,1])*ny)
        else: c=mix(c,c*1.35+.05,.55*np.exp(-(Q[:,1]/5)**2)*ny)
        P2=P1+N*h[:,None]; H_(d,*tjock(P2,F2,.4),np.vstack([c,c*.5]),4.3,760)
        if d=='lar':                                                                     # knät under tyget: syns när han sitter
            p,g=ell((0,-28,.2),(r1*1.0,r1*.95,r1*1.02),44,30); N=normaler(p,g); c,h=b.prov(runt_(p,r1)*.999,p[:,1]); p=p+N*(h+.35*brus(p*A([.5,1.5,.5]),.35,3))[:,None]; H_(d,p,g,c[:,:3],4.3,110)
        if d=='smal' and uppvik:                                                         # uppvikta ben, den ljusa avigan utåt
            R=[[(math.sin(a)*(r+.12*math.sin(a*5+y)),y+.15*math.sin(a*3),math.cos(a)*(r+.1*math.cos(a*4))) for a in np.arange(60)/60*6.2832] for y,r in((-24.9,r2+.2),(-25.2,r2+.8),(-24.8,r2+1.25),(-23,r2+1.15),(-20.9,r2+1.1),(-20.6,r2+.8),(-20.9,r2+.3))]; p,g=vand(*varv(R)); p,g=fin(p,g,2); t=.5+.5*np.sin(runt_(p,r2)*5+p[:,1]*5); H_(d,p,g,mix(A([.52,.62,.70]),A([.70,.78,.83]),.5*t+.5*brus(p,1.3,8)),4.3,260)
def stovel_(farg,sula,hog=0):
    """kängan: fotleden i nollan, marken -6.9"""
    p,f=voxel([ror([(0,3,-.6,4.3),(0,-1,-.4,4.4),(0,-3.2,1.5,4.3),(0,-3.9,6,4.2),(0,-4.1,10,4.)],18,20,.84,(0,1,0)),ell((0,-3.9,11.2),(4.2,2.7,4.4),22,14),ell((0,-3.8,-1.8),(3.9,3.1,3.7),20,14)],.42,5); p[:,1]=np.maximum(p[:,1],-5.9); N=normaler(p,f); v=sum(veck(p,[(-4,-2.6+o*.2,5.6+o),(0,-.9-o*.25,6.6+o),(4,-2.6+o*.2,5.6+o)],.35,.4) for o in(0,1.3,2.5)); p=p+N*v[:,None]; p,f=fin(p,f,1); c=mix(farg*.75,farg*1.45,.5+.5*brus(p,.5,2)); c=mix(c,farg*2.1,.5*sm(.1,.5,brus(p,1.4,7))*sm(6,12,p[:,2])); so=sm(.16,.05,np.abs(p[:,2]-7.2-.12*p[:,0]**2*-1)); c=mix(c,farg*.35,so); H_('sko',p,f,c,3.3,620)
    G=[(math.sin(a)*(4.3+.35*math.cos(a)),math.cos(a)) for a in np.arange(56)/56*6.2832]; R=[[(x*k,y,5.0+z_*(10.9 if z_>0 else 10.)*k) for x,z_ in G] for y,k in((-5.2,.9),(-5.2,1.03),(-6.1,1.05),(-6.9,1.02),(-6.9,.1))]; p,g=vand(*varv(R)); p,g=fin(p,g,1); H_('sko',p,g,sula,.3,220)
    p,g=voxel([ell((0,-5.4,-1.6),(4.3,1.9,4.2),20,12)],.4,1); p[:,1]=np.clip(p[:,1],-6.9,-4.6); H_('sko',p,g,sula*.8,.3,120)
# ---------------- armar ----------------
def arm(d,r0,r1,tv=None,sidv=1,muskel=1.,seed=3,hel_=True,plagg=None):
    """överarmen: axeln i nollan, armbågen -24.6. sidv: åt vilket håll utsidan är"""
    p,f=voxel([ror([(0,1.8,0,r0*.84),(0,-4,0,r0*.98),(0,-11,.3,r0*.9),(0,-18,.1,r0*.80),(0,-25.4,-.2,r1)],26,26),ell((sidv*.9,-3.4,0),(r0*.86,6.6,r0*.95),20,14),ell((0,-11.6,2.2*muskel),(r0*.68,6.2,r0*.74),18,12),ell((0,-10.4,-2.0*muskel),(r0*.7,7.,r0*.66),18,12)],.5,4)
    p=hudform(p,f,[('v',[(sidv*r0,-6,2.8),(sidv*r0*.5,-10.4,r0*.8),(0,-12.4,r0)],.7,.38*muskel),('v',[(sidv*r0,-7.4,-2),(sidv*r0*.9,-13,-.6),(sidv*r0*.8,-20,0)],.7,.35*muskel),('v',[(-sidv*r0*.9,-8,.4),(-sidv*r0*.9,-15,.4),(-sidv*r0*.8,-22,.8)],.7,.35*muskel),('v',[(-2.4,-23.6,r1),(0,-24.2,r1+1),(2.4,-23.6,r1)],.4,.3)]); p,f=fin(p,f,1); N=normaler(p,f); c=hudfarg(p,N,sm(-7.5,-9.5,p[:,1]+.8*brus(p,.4,9))*.8,1.,seed)
    if tv: T=Duk(tv); u=np.arctan2(-p[:,2]*sidv*1.,p[:,0]*sidv)*r0*1.02; t,_=T.prov(u,p[:,1]); c=mix(c,t[:,:3]*.92+HY*.08,t[:,3]*(np.abs(u)<r0*2.6))
    H_(d,p,f,c,1,620)
def under(d,r0,sidv=1,tv=None,seed=5,har=None,muskel=1.):
    """underarmen: armbågen i nollan, handleden -19"""
    O=BAS[n+'_fo'][0]; rh=np.percentile(np.hypot(*O[np.abs(O[:,1]+18)<1.6][:,[0,2]].T),70); p,f=voxel([ror([(0,2.2,-.2,r0*.86),(0,-1,0,r0*.98),(0,-5,.2,r0*1.04),(0,-11,.1,(r0+rh)*.5),(0,-16.4,0,rh*1.02),(0,-20.6,0,rh*.98)],26,26,.94,(0,0,1)),ell((sidv*1.2,-5,.8),(r0*.84,6.4,r0*.8),18,12),ell((0,-1.2,-2.),(r0*.6,2.8,r0*.6),14,10)],.42,4)
    p=hudform(p,f,[('v',[(sidv*r0*.5,-1,r0),(sidv*.8,-8,r0*.9),(0,-14,rh)],.6,.3*muskel),('v',[(sidv*r0,-3,-1),(sidv*r0*.8,-10,-.8),(sidv*rh,-16,-.6)],.6,.26*muskel),*[('v',[(x,-12,rh*.9),(x*.8,-16,rh),(x*.7,-19.4,rh)],.3,-.16) for x in(-.9,.5)],('b',(-sidv*rh,-18,-1),(1,1,1),.35)]); p,f=fin(p,f,1); N=normaler(p,f); c=hudfarg(p,N,np.full(len(p),.8)*sm(-19,-14,p[:,1]),1.2,seed)
    if tv: T=Duk(tv); u=np.arctan2(-p[:,2]*sidv,p[:,0]*sidv)*r0; t,_=T.prov(np.clip(u*1.15,-19.5,19.5),p[:,1]); c=mix(c,t[:,:3]*.9+HY*.1,t[:,3]*.94)
    if har is not None: Y=Yta(p,f); i=rng.choice(np.where((p[:,1]<-3)&(p[:,1]>-17))[0],130); c=har_(Y,p[i],(0,-1,0),1.5,har,.055)(p,c.copy())
    c=mix(HY,c,sm(-20,-17.5,p[:,1])); H_(d,p,f,c,1,520)
# ---------------- hår: buntar av strån ----------------
HARK=[]
def bunt(K,m,farg,platt=.7,upp=None,sprid=.8,tj=.34,vrid=1.2,ljus=.0,rot=.62):
    """en slinga: m strån runt mitten av K (punkter med radie), så att man ser att det är hår"""
    K=A(K,float); HARK.append(ror([(*k[:3],max(.12,k[3]*.9)) for k in K],14,9,platt,upp)); C=kurva(K,12); T=np.gradient(C[:,:3],axis=0); up=A([0,0,1.]) if upp is None else A(upp,float)
    if up.ndim==1: up=np.tile(up,(len(C),1))
    else: up=kurva(up,len(C))
    for i in range(m):
        v0=rng.uniform(0,6.28); q=sprid*math.sqrt(rng.uniform(.25,1)); k_=rng.uniform(-1,1)*vrid; L=[]
        for j,c in enumerate(C):
            t=j/(len(C)-1); tt=enh(T[j]); a=enh(np.cross(tt,up[j])); b=np.cross(a,tt); v=v0+k_*t; L.append((*(c[:3]+(a*math.cos(v)+b*math.sin(v)*platt)*c[3]*q),max(.03,min(tj,c[3]*.55)*(1-.55*t**3))))
        p,f=ror(L,11,5,.8); g=farg*rng.uniform(.72,1.22); tt=np.repeat(np.linspace(0,1,13),5)[:len(p)]; tt=np.r_[tt,np.ones(max(0,len(p)-len(tt)))]; H_('har',p,f,np.clip(mix(g*rot,g*(1+ljus),sm(0,.45,tt)),0,1),2.4,0)
def skalhar(P,F,farg,fo=1.):
    """bottenhåret: tätt skinn under slingorna"""
    N=normaler(P,F); HARK.append((P,F)); P,F=fin(P,F,1); s=.5+.5*np.sin(np.arctan2(P[:,0],P[:,2]+4)*70+brus(P,.5,2)*3); t=.5+.5*np.sin(P[:,0]*7+brus(P,.5,3)*3); s=np.where(P[:,1]>9,t,s); N=normaler(P,F); H_('har',P+N*(.16*s)[:,None],F,mix(farg*.45,farg*.95,s),2.4,0)
def harklar(antal,cell=.5):
    """alla strån blir en enda lätt form, och stråna bakas på den"""
    st=ATL[n].pop('har'); P,F=ihop([(a,b) for a,b,*_ in st]); C=np.vstack([c for _,_,c,_,_ in st]); p,f=voxel(HARK,cell,2); HARK.clear(); p,f=glesa(p,f,antal); ATL[n]['har']=[(P,A(F),C,np.full(len(P),2.4),(p,f))]
def huvud_(W_fn=None):
    """skinnet och öronen som förr. Ger allt som behövs för att sätta hår"""
def bara_huden(d,behall=()):
    """det som inte är hår stannar som hörnfärger: ansiktet målas på det"""
    return DEL[d]
import time; T0=time.time(); 
FLYTT={'har':(0,64,1),'armv':(0,41,-1),'armh':(0,41,-1),'underv':(0,16.4,-1),'underh':(0,16.4,-1),'lar':(0,0,0),'smal':(0,-28,0),'sko':(0,-53,0)}
def visa(namn,vr=(.5,2.6)):
    """en bild av det som är byggt hittills, framifrån och bakifrån: <mapp>/../steg_<vem>_<namn>.png. Utan fönster"""
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.use_denoising=False; sc.render.resolution_x,sc.render.resolution_y=620,820; sc.view_settings.view_transform='Standard'; O=[]; sw=17.5*w*sp['ax']+sp['b']*.4; hx_=6.6*w
    try: q=bpy.context.preferences.addons['cycles'].preferences; q.compute_device_type='OPTIX'; q.get_devices(); [setattr(x,'use',True) for x in q.devices]; sc.cycles.device='GPU'
    except Exception: pass
    mv=bpy.data.materials.new('visa'); mv.use_nodes=True; t=mv.node_tree; c=t.nodes.new('ShaderNodeVertexColor'); c.layer_name='c'; g=t.nodes.new('ShaderNodeGamma'); g.inputs[1].default_value=2.2; t.links.new(c.outputs[0],g.inputs[0]); bs=[x for x in t.nodes if x.type=='BSDF_PRINCIPLED'][0]; t.links.new(g.outputs[0],bs.inputs['Base Color']); bs.inputs['Roughness'].default_value=.7
    for d,st in {**ATL.get(n,{}),'hud':[(x[0],x[1],x[2],0,0) for x in DEL.get(n+'_head',[])]}.items():
        for P,F,C,*_ in st:
            f=A(FLYTT.get(d,(0,64,1) if d=='hud' else (0,0,0)),float)
            for k in((1,-1) if d in('lar','smal','sko') else (1,)):
                x=f+A([k*hx_ if d in('lar','smal','sko') else sw if d[-1]=='v' and d[:-1] in('arm','under') else -sw if d in('armh','underh') else 0,0,0]); o=_nat(A(P)*A([k,1,1])+x,A(F) if k>0 else A(F)[:,::-1],C); o.data.materials.append(mv); O.append(o)
    wd=sc.world=sc.world or bpy.data.worlds.new('w'); wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(.35,.38,.45,1); wd.node_tree.nodes['Background'].inputs[1].default_value=.6
    l=bpy.data.objects.new('sol',bpy.data.lights.new('sol','SUN')); l.data.energy=3.2; sc.collection.objects.link(l); k=bpy.data.objects.new('k',bpy.data.cameras.new('k')); k.data.clip_end=2000; k.data.lens=70; sc.collection.objects.link(k); sc.camera=k
    for i,v in enumerate(vr): m=Vector((0,0,22)); k.location=m+Vector((math.sin(v)*300,-math.cos(v)*300,40)); k.rotation_euler=(m-k.location).to_track_quat('-Z','Y').to_euler(); l.rotation_euler=(.9,.1,v-.7); sc.render.filepath=f'{MAPP}/../steg_{n}_{namn}_{i}.png'; bpy.ops.render.render(write_still=True)
    bpy.data.libraries.write(f'{MAPP}/../visa_{n}_.blend',set(O),fake_user=True); os.replace(f'{MAPP}/../visa_{n}_.blend',f'{MAPP}/../visa_{n}.blend')      # till det synliga fönstret (visa.py)
    for x in O: q=x.data; bpy.data.objects.remove(x); bpy.data.meshes.remove(q)
    bpy.data.objects.remove(l); bpy.data.objects.remove(k)
VISA=os.environ.get('VISA','')
def tid(s):
    print('tid',s,round(time.time()-T0),flush=True)
    if VISA=='1' or VISA and VISA==s: visa(s)
_s=open(_h+f'/ragg_{VEM}.py',encoding='utf-8').read()
if os.environ.get('DEL'):                                                                 # bara en bit, för att prova: DEL='# ---- bålen|# ---- armar'
    a_,b_=os.environ['DEL'].split('|'); _s=_s[_s.index(a_):_s.index(b_)]
exec(compile(_s,'ragg_'+VEM,'exec'))
# ---------------- bakning och fil ----------------
if VISA=='1' or VISA: visa('klar')
if os.environ.get('BARA_VISA'): sys.exit(0)
ST=int(os.environ.get('ATL',1024)); R=baka(n,ST,MAPP)
ut={'del':{d:[{'p':np.round(p,3).tolist(),'f':A(f).tolist(),'uv':u.tolist(),'mt':float(m)} for p,f,u,m in L] for d,L in R.items()}}
# huvudet: hörnfärger, samma skugga i vecken som förr
L=DEL[n+'_head']; P=np.vstack([x[0] for x in L]); n0=np.cumsum([0]+[len(x[0]) for x in L]); F=np.vstack([A(x[1])+n0[i] for i,x in enumerate(L)]); ut['huvud']={'p':np.round(P,3).tolist(),'f':F.tolist(),'c':np.round(np.vstack([x[2] for x in L]),4).tolist(),'m':np.concatenate([x[3] for x in L]).tolist()}
json.dump(ut,open(f'{MAPP}/atl_{n}.json','w')); print('KLAR',n,{d:sum(len(x[0]) for x in L) for d,L in R.items()},'huvud',len(P))
