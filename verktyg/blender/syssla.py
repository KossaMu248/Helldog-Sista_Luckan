# Det folk har för händer innan bilen kommer i slut A (syssla.js, SYSDEL): tvättlinan med riktigt tyg, busshållplatsen med bänk och papperskorg, potatiskorgen, tvättkorgen, zinkhinken, trälådan, ölen, mobilen och stolparna till skylten där byn tar slut.
# Läses in av bygg.py (behöver ingen grundform). Måtten är desamma som i syssla.js: marken på y 0. Det man håller i (hink, lada, ol, mobil, tkorg) ligger kring handens plats, med samma mått som de enkla former det ersätter i gfx.js (sakH).
_s=open(f'{HAR}/stuga.py',encoding='utf-8').read(); exec(compile(_s[:_s.index('# ---------- spisen')],f'{HAR}/stuga.py','exec'))
rng=np.random.default_rng(666); BAR_=set(filter(None,os.environ.get('BARA','').split(','))); vill=lambda *d:not BAR_ or any(x in BAR_ for x in d)
ZINK=A([.56,.59,.60]); STAL=A([.50,.52,.53]); KNYP=A([.72,.55,.34]); FLAT=A([.66,.50,.30]); FLAT2=A([.50,.36,.21])
zink=lambda P:np.clip(mix((ZINK*(1+.06*np.sign(brus(P,.9,3))*np.abs(brus(P,.9,3))**.5+.05*rng.normal(0,1,len(P)))[:,None]),ROST,.55*sm(.62,1.05,brus(P,.33,1))),0,1)
# ---------- tyg ----------
def simma(bitar,nal,vaxt=.13,bilder=46,vind=.5,styv=.12,fro=0):
    """tyg som hänger. bitar: rutnät av punkter (x,y) i vila. nal: platser (x,y,radie) där det sitter fast. Ger punkter, ytor och vilolägena"""
    ix={};V=[];F=[]
    def nr(p):
        k=(round(p[0]*20),round(p[1]*20))
        if k not in ix: ix[k]=len(V); V.append(p)
        return ix[k]
    for g in bitar:
        I=[[nr(p) for p in r] for r in g]
        for a,b in zip(I,I[1:]):
            for j in range(len(a)-1):
                f=[a[j],a[j+1],b[j+1],b[j]]; f=[x for i,x in enumerate(f) if x not in f[:i]]
                if len(f)>2: F.append(f)
    Q=A(V,float); r=np.random.default_rng(fro); z=.5*np.sin(Q[:,0]*.5+fro)+.35*np.sin(Q[:,0]*.23+Q[:,1]*.11+fro*2)+r.normal(0,.05,len(Q)); P=np.c_[Q,z]*.01
    o=obj(P,F,'duk'); g=o.vertex_groups.new(name='n')
    for i,q in enumerate(Q):
        if any(math.hypot(q[0]-n[0],q[1]-n[1])<n[2] for n in nal): g.add([i],1.,'REPLACE')
    m=o.modifiers.new('c','CLOTH'); s=m.settings; s.quality=8; s.mass=.25; s.tension_stiffness=s.compression_stiffness=12; s.shear_stiffness=6; s.bending_stiffness=styv; s.air_damping=1.4; s.vertex_group_mass='n'; s.pin_stiffness=1; s.shrink_min=-vaxt; m.collision_settings.use_self_collision=False; m.point_cache.frame_start=1; m.point_cache.frame_end=bilder
    bpy.ops.object.effector_add(type='WIND',location=(0,2,0),rotation=(math.pi/2,0,.35)); w=bpy.context.object; w.field.strength=vind*6; w.field.noise=3; w.field.seed=fro+1
    sc=bpy.context.scene
    for f in range(1,bilder+1): sc.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); me=e.to_mesh(); me.calc_loop_triangles(); W=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',W); W=W.reshape(-1,3).astype(float)*100; T=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',T); e.to_mesh_clear(); d_=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(d_); bpy.data.objects.remove(w); sc.frame_set(1)
    return np.c_[W[:,0],W[:,2],-W[:,1]],T.reshape(-1,3),Q
def spann(y0,y1,l,r,n,m): return [[(l(y)+(r(y)-l(y))*j/n,y) for j in range(n+1)] for y in np.linspace(y0,y1,m+1)]
def dela(P,F,Q):
    """varje yta blir fyra, så att mönstret får skarpa kanter"""
    n=len(P); E={}; L=[];
    def m(a,b):
        k=(min(a,b),max(a,b))
        if k not in E: E[k]=n+len(L); L.append(k)
        return E[k]
    G=[]
    for a,b,c in F: ab,bc,ca=m(a,b),m(b,c),m(c,a); G+=[[a,ab,ca],[ab,b,bc],[ca,bc,c],[ab,bc,ca]]
    L=A(L); return np.vstack([P,(P[L[:,0]]+P[L[:,1]])/2]),A(G),np.vstack([Q,(Q[L[:,0]]+Q[L[:,1]])/2])
def hang(d,x,lin,bitar,nal,farg,fin=0,**k):
    P,F,Q=simma(bitar,nal,**k)
    if fin: P,F,Q=dela(P,F,Q); P=mjuka(P,F,2)
    N=normaler(P,F); P=P+N*(.10*brus(np.c_[Q,Q[:,:1]*0],.9,k.get('fro',0)))[:,None]; P=P+A([x,lin(x),0]); C=farg(Q)*(1+.035*rng.normal(0,1,(len(Q),1))+.035*np.sin(Q[:,0]*5.1)[:,None]*np.sin(Q[:,1]*5.3)[:,None]); C=C*(1-.10*sm(.0,1.,-N[:,1:2])); stycke(d,P,F,np.clip(C,0,1),.3)
    for n in nal: klyka(d,x+n[0],lin(x+n[0])+n[1]*0,.2)
def klyka(d,x,y,z):
    f=KNYP*slump(.8,1.15); v=slump(-.14,.14)
    for s in(-1,1): brada(d,(x,y-.6,z+s*.95),(1.5,6.4,.9),f,rot=(s*.13,0,v),slit=.1,tal=1)
    svarv(d,(x,y+.1,z),[(0,-1),(.5,-1),(.5,1),(0,1)],STAL,7,rot=(0,0,math.pi/2))
LIN=lambda x:94-8*math.sin(min(1,max(0,(x+92)/184))*math.pi)
hv=lambda c,Q:np.broadcast_to(A(c,float),(len(Q),3)).copy()
def lakan(c,rand,w,h,ruta=0):
    def f(Q):
        C=hv(c,Q); x,y=Q[:,0],Q[:,1]
        if ruta: a=(np.sin(x*.62)>.0)*.5+(np.sin(y*.62)>.0)*.5; C=mix(C,A(rand),a*.8)
        else:
            for b0,b in((6,1.4),(9,.7),(11.4,.7)): C=mix(C,A(rand),1.*((np.abs(y+h-b0)<b)|(np.abs(y+b0)<b*.0)))
        fall=(np.abs(x)>w/2-1.3)|(y<-h+1.4); return mix(C,C*.86,fall*1.)
    return f
def skjorta(d,x,f1,f2,fro,krage,ruta=1):
    bo=spann(0,-34,lambda y:-11.6-1.2*sm(-10,-34,y),lambda y:11.6+1.2*sm(-10,-34,y),14,20); K=[bo]
    for s in(-1,1):
        kant=[r[0 if s<0 else -1] for r in bo[:7]]; K.append([[(p[0]+s*(t*17.5),p[1]*(1-.34*t)-t*13.5-abs(p[1])*.0) for p in kant] for t in np.linspace(0,1,10)])
    def farg(Q):
        X,Y=Q[:,0],Q[:,1]; C=hv(f1,Q)
        if ruta: C=mix(C,A(f2),.62*((np.mod(X+40,5.2)<2.1)*.55+(np.mod(Y+60,5.2)<2.1)*.55)); C=mix(C,A([.93,.90,.80]),.5*((np.mod(X+41,5.2)<.5)|(np.mod(Y+61,5.2)<.5)))
        C=mix(C,C*.72,1.*((np.abs(X)>1.5)&(np.abs(X)<2.1)&(Y>-33))); fi=(np.abs(X-6.3)<3.4)&(np.abs(Y+12)<3.8); C=mix(C,C*.80,1.*(fi&~((np.abs(X-6.3)<2.9)&(np.abs(Y+12)<3.3)))); C=mix(C,A(f2)*.8,1.*((np.abs(X)>26.6))); return mix(C,C*.8,1.*(Y<-32.8))
    hang(d,x,LIN,K,[(-9.5,0,1.9),(9.5,0,1.9),(0,0,1.4)],farg,fro=fro,vaxt=.10,fin=1)
    for i in range(5): stycke(d,*ell((x,LIN(x)-4.5-i*6.2,1.7),(.75,.75,.4),8,5),A([.90,.87,.78]),.3)
    for s in(-1,1): p,f=ror([(x+s*.6,LIN(x)-.2,1.6,1.1),(x+s*3.4,LIN(x)+.9,1.7,1.5),(x+s*5.4,LIN(x)+.3,.4,1.)],8,7,platt=.35); stycke(d,p,f,A(krage),.3)
def ben(d,x,c,w,h,gr,fro,farg=None,mud=None):
    K=[]
    for s in(-1,1): K.append(spann(0,-h,lambda y:(-w/2+.10*w*sm(-gr,-h,y)) if s<0 else .09*w*sm(-gr+2,-gr-5,y),lambda y:(w/2-.10*w*sm(-gr,-h,y)) if s>0 else -.09*w*sm(-gr+2,-gr-5,y),7,24))
    def f(Q):
        C=farg(Q) if farg else hv(c,Q); X,Y=Q[:,0],Q[:,1]; C=mix(C,C*.76,1.*((Y>-3)&(np.abs(np.sin(X*2.1))<.35))); C=mix(C,C*(.8 if mud is None else 1)*(1 if mud is None else A(mud)),1.*(Y<-h+5)*(np.abs(np.sin(X*3))<.6)); return mix(C,C*.7,1.*((np.abs(X)<.5)&(Y>-gr)))
    hang(d,x,LIN,K,[(-w/2+1.6,0,1.7),(w/2-1.6,0,1.7),(0,0,1.2)],f,fro=fro,vaxt=.10)
def strumpa(d,x,c,rand,s,fro):
    P=[(0,0),(0,-6),(0,-12),(.6,-17),(2.6,-20.4),(6.4,-22)]; R=[2.5,2.45,2.3,2.6,2.7,1.9]; K=[(x+s*a,LIN(x)+b-.4,.3*math.sin(b+fro),r) for (a,b),r in zip(P,R)]; p,f=ror(K,22,10,platt=.42,upp=(0,0,1)); y0=LIN(x); stycke(d,p,f,lambda P:np.clip(np.where(((P[:,1:2]>y0-4.2)&(np.sin(P[:,1:2]*4.2)>-.2))|((P[:,1:2]<y0-20.6)&(s*(P[:,0:1]-x)>4)),A(rand),A(c))*(1+.08*np.sin(P[:,0:1]*6)+.06*rng.normal(0,1,(len(P),1))),0,1),.3); klyka(d,x,y0,0)
def handduk(d,x,c,rand,w,h,fro): hang(d,x,LIN,[spann(0,-h,lambda y:-w/2,lambda y:w/2,max(7,int(w/1.9)),int(h/1.8))],[(-w/2+1.4,0,1.6),(w/2-1.4,0,1.6)]+([(0,0,1.3)] if w>34 else []),lakan(c,rand,w,h),fro=fro)
if vill('tva'):
    hang('tva',-58,LIN,[spann(0,-54,lambda y:-22,lambda y:22,22,27)],[(-20.5,0,1.6),(0,0,1.5),(20.5,0,1.6)],lakan([.88,.87,.82],[.30,.42,.60],44,54),fro=3,vaxt=.22); skjorta('tva',-15,[.62,.15,.12],[.20,.07,.08],5,[.56,.13,.11]); ben('tva',18,[.86,.82,.71],22,44,15,7,mud=[.9,.55,.5]); strumpa('tva',36,[.42,.43,.45],[.70,.22,.16],1,1); strumpa('tva',46,[.42,.43,.45],[.70,.22,.16],1,2); handduk('tva',67,[.90,.87,.80],[.70,.16,.13],24,34,9)
def klanning(d,x,c,fro):
    K=[spann(0,-50,lambda y:-(8.6-.8*sm(0,-14,y)+10*sm(-15,-50,y)),lambda y:(8.6-.8*sm(0,-14,y)+10*sm(-15,-50,y)),18,27)]
    for s in(-1,1): kant=[r[0 if s<0 else -1] for r in K[0][:5]]; K.append([[(p[0]+s*t*6.5,p[1]*(1+.1*t)-t*5) for p in kant] for t in np.linspace(0,1,5)])
    def f(Q):
        X,Y=Q[:,0],Q[:,1]; C=hv(c,Q); r=np.floor(Y/5.2); a=np.mod(X+2.6*np.mod(r,2)+60,5.2)-2.6; b=np.mod(Y,5.2)-2.6; C=mix(C,A([.93,.90,.84]),1.*(np.hypot(a,b)<1.25)); C=mix(C,A([.90,.87,.80]),1.*(Y<-47.6)); return mix(C,A(c)*.55,1.*(np.abs(Y+15)<1.3))
    hang(d,x,LIN,K,[(-7,0,1.7),(7,0,1.7)],f,fro=fro,vaxt=.16,fin=1)
    for s in(-1,1): p,f2=ror([(x+s*.4,LIN(x)-3.2,1.7,1.4),(x+s*3.4,LIN(x)-1.4,1.9,1.8),(x+s*6.2,LIN(x)-.2,.8,1.3)],8,7,platt=.3); stycke(d,p,f2,A([.91,.88,.81]),.3)
def jeansf(Q): X,Y=Q[:,0],Q[:,1]; C=hv([.20,.28,.41],Q)*(1+.10*np.sin((X+Y)*3.4)[:,None]); C=mix(C,A([.42,.50,.60]),.55*np.exp(-((np.abs(X)-6)/2.6)**2-((Y+26)/7)**2)); C=mix(C,A([.70,.50,.24]),.8*((np.abs(np.abs(X)-10.1)<.28)|(np.abs(Y+4)<.28))); return mix(C,A([.30,.24,.18]),.45*sm(-34,-46,Y))
if vill('tvb'):
    hang('tvb',-62,LIN,[spann(0,-42,lambda y:-19,lambda y:19,20,23)],[(-17.5,0,1.6),(0,0,1.5),(17.5,0,1.6)],lakan([.89,.86,.76],[.78,.58,.26],38,42,1),fro=13,vaxt=.22,fin=1); klanning('tvb',-22,[.33,.47,.58],15); ben('tvb',10,[.2,.28,.41],23,46,15,17,farg=jeansf)
    for s in(-1,1): p,f=ror([(10+s*7.5,LIN(10)-.5,.9,1.3),(10+s*6.4,LIN(10)-9,1.9,1.3),(10+s*7.4,LIN(10)-17,2.1,1.2)],10,7,platt=.28); stycke('tvb',p,f,A([.55,.18,.14]),.3)
    skjorta('tvb',42,[.80,.79,.72],[.42,.52,.48],19,[.86,.84,.78]); strumpa('tvb',65,[.60,.55,.42],[.24,.34,.26],1,4); strumpa('tvb',75,[.60,.55,.42],[.24,.34,.26],1,5)
# ---------- stolparna, linan och tvättkorgen på marken ----------
def fl_korg(d,c,prof,n=22,rader=10,tj=.72,M=None,topp=1.25):
    """flätad korg. prof(t) ger radie och höjd, t 0 till 1. Varannan vidja går utanför staken, varannan innanför"""
    c=A(c,float); g=(lambda p:M(p)+c) if M else (lambda p:p+c)
    for i in range(n): a=i/n*6.2832; K=[(math.cos(a)*prof(t)[0],prof(t)[1],math.sin(a)*prof(t)[0],.62) for t in np.linspace(0,1,5)]; p,f=ror(K,7,5); stycke(d,g(p),f,np.clip(FLAT2*(1+.14*rng.normal(0,1,(len(p),1))),0,1),.3)
    for j in range(rader):
        r,y=prof((j+.5)/rader); R=[];m=n*2
        for i in range(m): a=i/m*6.2832; o=.95*math.cos(a*n/2+j*math.pi); h=(prof((j+.5)/rader)[1]*0+ (prof(1)[1]-prof(0)[1])/rader*.56); R.append([((r+o+.45*math.cos(b))*math.cos(a),y+h*math.sin(b),(r+o+.45*math.cos(b))*math.sin(a)) for b in(0.6,1.57,3.9,5.2)])
        R.append(R[0]); p,f=vand_ring(R); fa=mix(FLAT,FLAT2,slump(0,.55)); stycke(d,g(p),f,lambda P:np.clip(fa*(1+.16*np.sin(P[:,0:1]*1.3+P[:,2:3]*1.1+j)+.10*rng.normal(0,1,(len(P),1))),0,1),.3)
    for fas in(0,math.pi/2,math.pi): r,y=prof(1); R=[[((r+topp*.55*math.cos(k*9+fas*2))*math.cos(k),y+.5+topp*.45*math.sin(k*9+fas*2),(r+topp*.55*math.cos(k*9+fas*2))*math.sin(k),.8)] for k in np.linspace(0,6.2832,54)]; p,f=ror([x[0] for x in R],0,5,runda=(0,0)); stycke(d,g(p),f,np.clip(FLAT*(1+.12*rng.normal(0,1,(len(p),1))),0,1),.3)
    r,y=prof(0); svarv(d,tuple(g(A([[0,y,0]]))[0]),[(0,0),(r,0),(r,.9),(0,.9)],FLAT2*.7,18,.3)
def vand_ring(R):
    p,f=varv(R); k=len(R[0]); mid=np.repeat(A([A(r).mean(0) for r in R]),k,0); v=np.einsum('ij,ij->i',p[f[:,0]]-mid[f[:,0]],np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]])).sum(); return (p,f) if v>0 else (p,f[:,::-1])
def tyghog(d,c,r,h,fa,fro,n=5):
    """en hög med hopknycklat tyg"""
    q=np.random.default_rng(fro); L=[ell((c[0]+q.uniform(-.42,.42)*r,c[1]+q.uniform(.1,.5)*h,c[2]+q.uniform(-.42,.42)*r),(r*q.uniform(.45,.62),h*q.uniform(.4,.62),r*q.uniform(.45,.62)),14,10) for _ in range(n)]+[ell((c[0],c[1],c[2]),(r*.94,h*.35,r*.94),18,10)]
    p,f=voxel(L,max(.6,r*.07),3); N=normaler(p,f); p=p+N*(r*.055*(np.abs(brus(p,5.5/r,fro))**.6*np.sign(brus(p,5.5/r,fro)))+r*.03*brus(p,11/r,fro+2))[:,None]; p,f=glesa(p,f,900); k=brus(p,2.1/r,fro+5); C=A(fa)[np.clip(((k+1.3)/2.6*len(fa)).astype(int),0,len(fa)-1)]; stycke(d,p,f,np.clip(C*(1+.04*rng.normal(0,1,(len(p),1))),0,1),.3)
TY=[[.88,.86,.80],[.55,.63,.72],[.89,.87,.81],[.66,.22,.18]]
if vill('lina'):
    for s in(-1,1):
        brada('lina',(s*92,51,0),(5.4,102,5.4),GRA,slit=.5); brada('lina',(s*92,95.5,0),(4.4,4.4,36),GRA*.95,slit=.4)
        for k in(-1,1): brada('lina',(s*92,87,k*7.4),(2.6,17,2.6),GRA*.88,rot=(k*.78,0,0),slit=.3); svarv('lina',(s*92,98,k*14),[(0,0),(.6,0),(.6,1.5),(1.3,1.7),(1.1,2.5),(0,2.7)],JARN,8)
        for i in range(5): a=i*1.3+s; sten('lina',(s*92+math.cos(a)*5,1,math.sin(a)*5),(slump(2.4,4),slump(1.4,2.4),slump(2.4,3.6)),A([.42,.42,.39])*slump(.8,1.2))
        K=[(s*92,96,0,.42),(s*103,50,-3*s,.42),(s*113,.5,-5*s,.42)]; rep('lina',K,A([.68,.64,.52]),8,5); brada('lina',(s*113,2.5,-5*s),(1.6,9,1.6),TRA*.8,rot=(0,0,-s*.4))
    for z in(0,-13.5): rep('lina',[(x,LIN(x)-(0 if z==0 else 1.5),z,.46) for x in np.linspace(-92,92,9)],A([.76,.72,.60]),26,5)
    # pinnen som håller upp linan på mitten, och knypåsen
    brada('lina',(3,43,2.2),(2.6,87,2.2),TRA*1.1,rot=(.03,0,.05),slit=.4); tyghog('lina',(-80,80,-13.5),5.4,11,[[.62,.50,.33],[.55,.43,.28]],4,3)
    pk=lambda t:(13.2+3.6*sm(0,1,t)-.5*math.sin(t*3.1),.6+15.5*t); fl_korg('lina',(34,0,-32),pk); tyghog('lina',(34,13,-32),14.5,9,TY,8,7)
    for s in(-1,1): rep('lina',[(34+s*16.4,14,-37,.85),(34+s*18.4,20,-34.5,.85),(34+s*18.4,20,-29.5,.85),(34+s*16.4,14,-27,.85)],FLAT2,10,6)
# ---------- busshållplatsen ----------
LACK=A([.20,.27,.24])
if vill('buss'):
    svarv('buss',(58,0,-8),[(0,0),(9,0),(9.4,1),(9,4.4),(7.6,5.6),(2.6,6),(2.6,7.4),(0,7.4)],lambda P:np.clip(A([.47,.46,.43])*(1+.12*brus(P,.5)+.09*rng.normal(0,1,len(P)))[:,None],0,1),22,.3); svarv('buss',(58,6,-8),[(0,0),(2.1,0),(2.1,131),(2.5,131.2),(2.5,132.6),(1.2,134.4),(0,134.6)],zink,12)
    # skylten: plåt med vikt kant, två klämmor och bultar. Framsidan (z -9,6) målas i syssla.js
    brada('buss',(58,118,-11.0),(38,38,1.5),STAL,slit=.15); [brada('buss',(58,y,-9.6),(9,3,2.4),STAL*.8,slit=.1) for y in(108,128)]
    for s in(-1,1):
        brada('buss',(58+s*19,118,-11.2),(1.3,39,3.2),STAL*.95,slit=.1,tal=.8); brada('buss',(58,118+s*19,-11.2),(39,1.3,3.2),STAL*.95,slit=.1,tal=.8)
        for y in(108,128): svarv('buss',(58+s*6,y,-11.7),[(0,0),(.8,0),(.8,.5),(.45,.9),(0,1)],STAL*.7,6,rot=(-math.pi/2,0,0))
    # tidtabellen: låda med ram, papper och ett litet tak
    brada('buss',(58,70,-9.6),(19,27,2.4),LACK,slit=.3); brada('buss',(58,70,-11.0),(15.4,22.6,.5),A([.88,.86,.77]),slit=.05,tal=2.5); brada('buss',(58,85,-11),(22,1.4,7),LACK*.9,rot=(.16,0,0),slit=.3)
    for s in(-1,1): brada('buss',(58+s*8.6,70,-11.4),(1.7,26,1.5),LACK*1.1,slit=.3,tal=.8); brada('buss',(58,70+s*12.4,-11.4),(18.6,1.7,1.5),LACK*1.1,slit=.3,tal=.8)
    brada('buss',(58,79,-11.5),(12.4,2.4,.24),A([.13,.30,.55]),slit=.05,tal=1)
    for r in range(7):
        for k in range(4): brada('buss',(58-5+k*3.3,75.4-r*2.1,-11.45),(2.2 if (r*3+k)%4 else 1.3,.75,.2),A([.22,.22,.24]),slit=.0,tal=.7)
    # bänken: gjutna gavlar och ribbor med avnött grön färg
    for x in(-44,32):
        K=lambda L:[(x,y,z,r) for y,z,r in L]
        for L in([(1,-10,1.5),(8,-8,1.3),(16,-7,1.2),(24.6,-6,1.3)],[(1,13,1.5),(9,10,1.3),(18,8.5,1.2),(26,9,1.3),(38,12,1.25),(52,16,1.1)],[(24.4,-7,1.3),(25,0,1.3),(25,8,1.3)],[(6,-7,.8),(11,0,.9),(7.4,9.6,.8)],[(26,-4,1.),(36,-7,1.1),(38.6,-2,1.2),(37.6,10,1.1)]): p,f=ror(K(L),12,8); stycke('buss',p,f,lambda P:np.clip(mix(JARN*1.3*(1+.12*rng.normal(0,1,(len(P),1))),ROST,.6*sm(.3,.9,brus(P,.5))),0,1),3.3)
        for z in(-10,13): brada('buss',(x,.8,z),(5.4,1.6,5),JARN*1.2,slit=.1)
    GRO=A([.20,.34,.25])
    for i,z in enumerate((-5,.2,5.4)): brada('buss',(-6,27.2,z),(92,2.4,4.4),TRA,slit=.5,mal=GRO)
    for y,z in((36,12.4),(43,14.4),(50,16.4)): brada('buss',(-6,y,z-1.9),(92,4.8,1.9),TRA,rot=(.27,0,0),slit=.5,mal=GRO)
    for x in(-44,32):
        for z in(-5,.2,5.4): svarv('buss',(x,28.3,z),[(0,0),(.9,0),(.8,.35),(0,.6)],STAL,7)
    # papperskorgen på stolpen
    svarv('buss',(58,34,-15),[(0,0),(6.2,0),(6.6,1),(7.4,18),(7.9,18.2),(7.9,19.4),(7.2,19.4),(6.6,17),(5.8,2),(0,1.6)],lambda P:np.clip(mix(A([.20,.34,.25])*(1+.06*rng.normal(0,1,(len(P),1))),ROST,.8*sm(.5,1,brus(P,.45,2))),0,1),18); brada('buss',(58,46,-8.5),(5,2.4,3),STAL*.7,slit=.1); tyghog('buss',(58,50,-15),6,4.4,[[.84,.82,.74],[.60,.44,.27],[.82,.80,.72]],12,5); svarv('buss',(61,51,-16),[(0,0),(1.9,0),(2.2,7),(1.6,7)],A([.80,.22,.17]),10,.3,rot=(.5,0,-.5))
# ---------- potatiskorgen ----------
def potatis(d,c,r,fro):
    p,f=ell((0,0,0),(1,1,1),13,9); p=p*(1+.11*brus(p,1.8,fro)+.05*brus(p,4,fro+1))[:,None]*A([1.28,.88,.98])*r; p=p@vr(slump(0,3),slump(0,3),slump(0,3)).T; w=slump(.82,1.16); n=rng.normal(0,1,(5,3)); n/=np.linalg.norm(n,axis=1,keepdims=True); oga=np.max([(enh_(p)@q) for q in n],axis=0)>.965
    C=A([.72,.58,.36])*w*(1+.07*rng.normal(0,1,(len(p),1))); C=mix(C,A([.24,.17,.11]),.75*sm(.1,.8,brus(p,2.3/r,fro+4))); C=mix(C,A([.34,.24,.14]),.8*oga); stycke(d,p+A(c),f,np.clip(C,0,1),.3)
enh_=lambda p:p/np.maximum(np.linalg.norm(p,axis=1,keepdims=True),1e-9)
if vill('korg'):
    fl_korg('korg',(4,0,-6),lambda t:(13.5+4.2*sm(0,1,t),.6+16*t),n=20,rader=9); K=[(4+17.2*math.cos(a),16+20*math.sin(a),-6,1.1) for a in np.linspace(0,math.pi,9)]
    for o in(-.7,.7): rep('korg',[(x,y,z+o+.5*math.sin(i*1.9),.85) for i,(x,y,z,r) in enumerate(K)],FLAT,24,6)
    svarv('korg',(4,12,-6),[(0,0),(15.5,0),(15.5,.6),(0,.6)],A([.16,.12,.09]),16,.3)
    for i in range(20): a=i*2.4; r=3.1*math.sqrt(i*.95); potatis('korg',(4+math.cos(a)*r,15.2+2.6*(1-(r/14)**2)*1.5,-6+math.sin(a)*r),slump(3.2,4.2),i*.7)
    for i in range(9): a=i*2.1; potatis('korg',(-22+math.cos(a)*slump(4,17),2.6,-9+math.sin(a)*slump(3,13)),slump(2.9,4),20+i)
    for i in range(26): a=slump(0,6.28); r=slump(2,22); sten('korg',(-22+math.cos(a)*r,.4,-9+math.sin(a)*r*.8),(slump(1,3),slump(.7,1.8),slump(1,2.6)),A([.20,.14,.10])*slump(.8,1.3),60)
    # blasten som dragits upp, och hackan
    for i in range(16): a=slump(-.9,.9); l=slump(11,19); rep('korg',[(-34,1,-2,.5),(-34-math.cos(a)*l*.5,3.5+slump(0,2),-2+math.sin(a)*l*.6,.42),(-34-math.cos(a)*l,1.2,-2+math.sin(a)*l,.3)],A([.30,.40,.18])*slump(.7,1.3),5,4); stycke('korg',*ell((-34-math.cos(a)*l*.8,2.6,-2+math.sin(a)*l*.85),(2.9,.5,2),7,5),np.clip(A([.28,.42,.18])*slump(.7,1.3),0,1),.3)
    rep('korg',[(-6,1.4,12,1.1),(20,1.7,16,1.15),(48,1.5,19,1.2)],TRA*1.15,10,8); brada('korg',(-7.5,5.2,11.8),(2,10,8),JARN*1.5,rot=(0,.1,.12),slit=.3)
# ---------- det man håller i ----------
if vill('hink'):
    svarv('hink',(0,-6.5,1),[(0,1.2),(6.6,1.2),(6.9,0),(7.4,0),(7.5,1),(8.3,6.6),(8.75,6.9),(8.75,7.5),(8.45,7.8),(9.5,15.6),(10.2,15.9),(10.3,16.9),(9.9,17.2),(9.3,16.8),(9.,14.9)],zink,26); svarv('hink',(0,-6.5,1),[(9.0,14.9),(9.0,15),(0,15)],lambda P:mix(A([.10,.17,.20])*np.ones((len(P),1)),A([.45,.60,.66]),.6*sm(.3,.9,brus(P,.45))),26)
    for s in(-1,1): brada('hink',(s*9.9,7.4,1),(.9,4,3.6),STAL*.8,slit=.1,tal=1); svarv('hink',(s*10.4,8.2,1),[(0,-.6),(.9,-.6),(.9,.6),(0,.6)],STAL*.7,8,rot=(0,0,math.pi/2))
    K=[(10.6*math.cos(a),8.2+1.6*math.sin(a),1+12.2*math.sin(a),.42) for a in np.linspace(0,math.pi,9)]; rep('hink',K,STAL*.75,20,6,3.3); rep('hink',[(-3.6,9.8,13.1,1.15),(0,9.9,13.3,1.3),(3.6,9.8,13.1,1.15)],TRA*1.2,6,8)
if vill('lada'):
    for y in(-8.3,-3.4,1.5):
        for s in(-1,1): brada('lada',(0,y,9+s*7.9),(22,4.3,1.1),FLAT*1.08,slit=.5); brada('lada',(s*10.5,y,9),(1.1,4.3,14.8),FLAT,slit=.5)
    for x in(-1,1):
        for z in(-1,1): brada('lada',(x*9.1,-3,9+z*6.5),(1.9,14.6,1.9),FLAT2*1.2,slit=.3)
    for i in range(5): brada('lada',(0,-10.2,9-6.4+i*3.2),(21,.8,2.9),FLAT2,slit=.3); brada('lada',(0,4.4,9-6.5+i*3.25),(22,.9,2.9),FLAT*slump(.92,1.15),slit=.5)
    for s in(-1,1):
        rep('lada',[(s*11.2,-.6,5.4,.6),(s*12.7,-3.6,6.6,.6),(s*12.9,-4.3,9,.6),(s*12.7,-3.6,11.4,.6),(s*11.2,-.6,12.6,.6)],A([.66,.58,.42]),14,6)
        for x in(-9,9): svarv('lada',(x,-3.4+s*4.9,17.5),[(0,0),(.5,0),(.4,.3),(0,.35)],STAL*.7,6,rot=(math.pi/2,0,0))
    brada('lada',(0,-3.4,17.55),(12.6,3.4,.16),A([.42,.14,.11]),slit=.1,tal=1)
if vill('ol'):
    R=[];n=24;OL=A([.86,.50,.09])
    for y,r,k in((-6.2,3.4,0),(-6.2,4.0,.2),(-5.2,4.15,.3),(-4.4,3.9,1),(3.9,3.85,1),(5.0,4.0,.2),(6.6,4.1,0),(6.7,3.8,0)): R.append([((r+(.22*k if i%3==0 else -.16*k))*math.cos(i/n*6.2832),y,3+(r+(.22*k if i%3==0 else -.16*k))*math.sin(i/n*6.2832)) for i in range(n)])
    p,f=vand(*varv(R)); gl=np.repeat([.5,.55,.5,0,0,0,.35,.4],n); ka=np.tile([1. if i%3==0 else 0 for i in range(n)],8); C=mix(OL*(1-.30*sm(3,-6,p[:,1]))[:,None],A([1,.80,.42]),.7*ka*(gl<.1)); C=mix(C,A([.86,.80,.62]),gl); stycke('ol',p,f,np.clip(C,0,1),3.3)
    q,f=voxel([ell((math.cos(i*1.05)*2.3,6.8+.5*(i%2),3+math.sin(i*1.05)*2.3),(1.9,1.5,1.9),10,8) for i in range(6)]+[ell((0,7.7,3),(2.7,1.5,2.7),12,8),ell((3.4,4.9,4.6),(1.0,2.1,.9),8,6)],.42,2); q,f=glesa(q,f,520); stycke('ol',q,f,lambda P:np.clip(A([.97,.94,.84])*(1-.10*(brus(P,2.2)>.5))[:,None],0,1),.3)
    rep('ol',[(0,3.6,-.7,.72),(0,3.4,-3.4,.8),(0,0,-4.3,.85),(0,-3.2,-3.2,.8),(0,-3.9,-.8,.72)],A([.88,.72,.42]),16,8,3.3)
if vill('mobil'):
    brada('mobil',(0,0,0),(7.2,13.8,1.25),A([.075,.078,.09]),slit=.05,tal=.8); brada('mobil',(0,0,-.55),(7.4,14,.7),A([.50,.17,.14]),slit=.05,tal=.8); svarv('mobil',(-2,4.9,-.95),[(0,0),(1,0),(1,.3),(0,.3)],A([.09,.09,.10]),12,rot=(math.pi/2,0,0)); svarv('mobil',(-2,2.5,-.95),[(0,0),(.8,0),(.8,.3),(0,.3)],A([.09,.09,.10]),12,rot=(math.pi/2,0,0)); brada('mobil',(3.75,2.4,0),(.3,2.2,.5),A([.3,.3,.32]),slit=0,tal=.6)
if vill('tkorg'):
    B_=A([1.06,1,.74]); fl_korg('tkorg',(0,-9.5,9),lambda t:(9.4+2*sm(0,1,t),12.6*t),n=18,rader=8,M=lambda p:p*B_,topp=1); tyghog('tkorg',(0,1.5,9),9,7.5,TY,21,7)
    for s in(-1,1): rep('tkorg',[(s*11.6,1.6,5.4,.7),(s*13.4,4.6,7.2,.7),(s*13.4,4.6,10.8,.7),(s*11.6,1.6,12.6,.7)],FLAT2,10,6)
# ---------- skylten där byn tar slut. Plåtarna målas i bygfx.js, här är stolparna, ramarna och fästena. x bort från bilen, z längs skylten ----------
if vill('skylt'):
    for k in(-1,1):
        svarv('skylt',(3.2,0,k*58),[(0,0),(2.7,0),(2.7,163),(3.1,163.2),(3.1,165),(1.6,167),(0,167.2)],zink,14); svarv('skylt',(3.2,0,k*58),[(0,0),(8,0),(7.4,2.6),(3.2,3.4),(0,3.4)],lambda P:np.clip(A([.45,.44,.41])*(1+.12*brus(P,.5)+.08*rng.normal(0,1,len(P)))[:,None],0,1),16,.3)
        for y in(122,152,78,98):
            brada('skylt',(2.6,y,k*58),(7.4,2.6,8.4),STAL*.75,slit=.1,tal=1.2)
            for z in(-1,1): svarv('skylt',(-.55,y,k*58+z*2.4),[(0,0),(1,0),(1,.5),(.6,1),(0,1.1)],STAL*.9,6,rot=(0,0,math.pi/2))
    for y,h in((137,50),(88,40)):
        brada('skylt',(.95,y,0),(1.3,h+1.6,172),STAL,slit=.1,tal=6)
        for s in(-1,1): brada('skylt',(.3,y+s*(h/2+.9),0),(3.2,1.5,174),STAL*.95,slit=.15,tal=.9); brada('skylt',(.3,y,s*86.2),(3.2,h+3.2,1.5),STAL*.95,slit=.15,tal=.9)
def uppstall(satt):
    L={'lina':(0,0,0),'tva':(0,0,0),'buss':(300,0,0),'korg':(500,0,0),'tkorg':(600,20,0),'hink':(660,20,0),'lada':(720,20,0),'ol':(770,20,0),'mobil':(800,20,0),'skylt':(1100,0,0),'tvb':(0,0,500)}
    for k,p in L.items():
        if k in FARDIG: satt(k,k,p,vr=(0,math.pi/2,0) if k=='skylt' else (0,0,0))
BILDER={'hel':((300,50,0),1500,.2,300,36),'tva':((0,52,0),300,.2,30,36),'tvb':((0,52,500),300,-.2,30,36),'buss':((310,62,0),300,math.pi-.45,40,36),'korg':((490,10,0),150,.4,70,34),'hall':((705,22,6),270,.35,90,32),'skylt':((1100,80,0),380,math.pi+.3,20,34)}
