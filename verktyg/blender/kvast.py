# Gatukvasten: en bred piassavakvast med skaft av ask, järnbeslag och silvertejp där den har gått av en gång. Läses in av bygg.py (behöver ingen grundform ur spelet).
# Måtten är spelets: borstens spetsar på 0, skaftet lutar LUT grader bakåt (-z) från mitten av borsten, som när man sopar. Samma tal som KVLUT i src/kvast.js.
LUT=math.radians(30); S_=A([0,math.cos(LUT),-math.sin(LUT)]); N_=A([0,math.sin(LUT),math.cos(LUT)]); LANG=112
TRA=A([.56,.41,.24]); TRA2=A([.40,.27,.15]); ROD=A([.45,.13,.10]); JARN=A([.30,.32,.33]); PIA=A([.47,.31,.15]); PIA2=A([.27,.17,.09]); TEJP=A([.62,.63,.61])
from functools import partial
def lada_(c,h,r=1.2):
    c,h=A(c,float),A(h,float); L=[]
    for s,i in((-1,r),(-1,r*.3),(-1,0),(1,0),(1,r*.3),(1,r)):
        y=s*(h[1]-(0 if i==r else r*.35 if i else r)); X,Z=h[0]-i,h[2]-i; q=r*.8
        L.append([c+A([a,y,b]) for a,b in((-X+q,-Z),(X-q,-Z),(X,-Z+q),(X,Z-q),(X-q,Z),(-X+q,Z),(-X,Z-q),(-X,-Z+q))])
    p,f=varv(L); m=len(L); p=np.vstack([p,[A(L[0]).mean(0)],[A(L[-1]).mean(0)]]); f=np.vstack([f,[[(j+1)%8,j,m*8] for j in range(8)],[[(m-1)*8+j,(m-1)*8+(j+1)%8,m*8+1] for j in range(8)]]); return vand(p,f)
# huvudet: en träkloss som är sliten i kanterna, lite välvd
P,F=lada_((0,13.6,0),(17,2.5,4.9),1.5); o=obj(P,F); m=o.modifiers.new('s','SUBSURF'); m.levels=2; m.subdivision_type='SIMPLE'; P,F=nat(o); P[:,1]+=.9*(1-(P[:,0]/17)**2)
rand=lambda P:mix(ROD,TRA2,np.clip(sm(14.6,17,np.abs(P[:,0]))+sm(3.7,4.9,np.abs(P[:,2]))*.55+sm(.5,.9,np.sin(P[:,0]*1.7+P[:,2]*2.1)*np.sin(P[:,0]*.6+2)),0,1))
stycke('kvast',P,F,rand,.3)
# borsten: tofsar i tre rader, utåtböjda och ojämna nertill, kortare i den ände som brukar gå först
for rad,z0 in enumerate((-3.1,0,3.1)):
    for i in range(11):
        x0=-14.6+i*2.92+(rad%2)*.7; u=x0/15; kort=max(0,-u-.35)*2.6; ut=u*3.4+rng.normal(0,.35); zz=z0*1.5+rng.normal(0,.45); y=max(0,kort+rng.uniform(0,.9))
        K=[(x0,12.6,z0,1.25),(x0+ut*.25,8.6,z0*1.08,1.5),(x0+ut*.62,4.6,z0*1.25,1.72),(x0+ut,y,zz,1.5)]; p,f=ror(K,6,6,runda=(0,0)); n=len(p); ned=p[:,1]<y+1.3; p[ned]+=rng.normal(0,.42,(ned.sum(),3))*A([1,.9,1]); p[:,1]=np.maximum(p[:,1],0)
        c=mix(PIA,PIA2,rng.uniform(0,.75)); stycke('kvast',p,f,lambda P,c=c:mix(c*1.12,c*.62,sm(6,0,P[:,1])),2.4)
# hylsan och beslaget
B0=A([0,15.5,0]); pa=lambda t,r,dx=0:[*(B0+S_*t+A([dx,0,0])),r]
p,f=ror([pa(-2.5,3.3),pa(1,3.0),pa(5,2.5),pa(9,2.25)],8,12); stycke('kvast',p,f,lambda P:mix(JARN,A([.36,.2,.11]),sm(.3,.8,np.sin(P[:,0]*1.9+P[:,1]*1.3)*.5+.5)),3.3)
for k in(-1,1):
    p,f=ror([(k*1.4,16.2,-.4,.75),(k*5.2,16.9,0,.7),(k*9.4,15.9,0,.7)],7,6,platt=.5); stycke('kvast',p,f,JARN*.9,3.3); stycke('kvast',*ell((k*8.6,16.5,0),(.85,.5,.85),8,5),A([.5,.5,.48]),3.3)
# skaftet: inte helt rakt, blankslitet där händerna sitter
K=[[*(B0+S_*t+A([.5*math.sin(t*.05),0,0])),r] for t,r in((4,1.55),(24,1.5),(46,1.55),(68,1.5),(88,1.52),(LANG-15,1.6),(LANG-12.5,1.45))]
p,f=ror(K,30,10); t_=lambda P:(P-B0)@S_; stycke('kvast',p,f,lambda P:mix(mix(TRA,TRA2,sm(.2,.9,np.sin(t_(P)*.55+P[:,0]*3)*.5+.5)*.45),TRA*1.18,sm(44,54,t_(P))*sm(98,84,t_(P))*.8),.3)
# tejpen där det har gått av, och en ögla av snöre i toppen
p,f=ror([pa(27,1.95),pa(29,2.05),pa(33,2.0),pa(35,1.95)],6,10); stycke('kvast',p,f,lambda P:TEJP*(1-.22*(np.sin(t_(P)*3.1)>.5))[:,None],3.3)
T_=B0+S_*(LANG-15); p,f=ror([[*(T_+A([math.sin(a)*2.6,math.cos(a)*3.4-2.9,1.4+.3*a])),.34] for a in np.linspace(-.4,5.9,9)],20,5); stycke('kvast',p,f,A([.55,.5,.4]),.3)
def uppstall(satt): satt('kvast','kvast',(0,0,0))
BILDER={'hel':((0,48,-20),330,.7,70,24),'huvud':((0,10,0),120,.6,40,26)}
