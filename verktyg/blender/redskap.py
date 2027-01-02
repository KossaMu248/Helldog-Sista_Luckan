# Spaden, yxan och högaffeln: det Roffe, Verner och Evald håller i med båda händerna. Läses in av bygg.py (behöver ingen grundform ur spelet).
# Måtten är spelets. Arbetsänden ligger på 0 och skaftet går rakt upp (+y). Framsidan (spadens skål, yxans egg, grepens böj) är +z. Samma längder som RED_L i src/redskap.js.
ASK=A([.55,.42,.26]); ASK2=A([.36,.25,.15]); JARN=A([.34,.36,.37]); JARN2=A([.20,.20,.20]); SLIP=A([.66,.69,.70]); ROST=A([.38,.22,.12]); ROD=A([.42,.12,.09]); JORD=A([.27,.20,.13]); JORD2=A([.17,.12,.08])
bru=lambda P,s:np.sin(P[:,0]*1.7*s+P[:,1]*1.1*s)*np.sin(P[:,1]*.9*s-P[:,2]*1.9*s+1)*.5+.5
tra=lambda y0,y1:(lambda P:mix(mix(ASK,ASK2,sm(.25,.95,np.sin(P[:,1]*.6+P[:,0]*3)*.5+.5)*.5),ASK*1.2,sm(y0,y0+8,P[:,1])*sm(y1,y1-8,P[:,1])*.75))
def skiva_(R,tj):
    """en plåt: R[i][j] är mittytan, tj tjockleken. Fram- och baksida med rundad kant"""
    R=A(R); k,n=R.shape[:2]; du=np.gradient(R,axis=0); dv=np.gradient(R,axis=1); N=np.cross(dv,du); N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-9; t=np.broadcast_to(A(tj),(k,n))[...,None]*.5
    L=[np.vstack([R[i]+N[i]*t[i],(R[i]-N[i]*t[i])[::-1]]) for i in range(k)]; p,f=varv(L); m=len(L[0]); e=len(p); p=np.vstack([p,[L[0].mean(0)],[L[-1].mean(0)]]); f=np.vstack([f,[[(j+1)%m,j,e] for j in range(m)],[[(k-1)*m+j,(k-1)*m+(j+1)%m,e+1] for j in range(m)]]); return vand(p,f)
# ---------- spaden: smidd plåt, skålad, med trampkant. Tre spikar i hylsan, handtag av ask ----------
V_=np.linspace(-1,1,11); Y_=[0,1.2,3.5,7,12,17,21,23.2]; B_=[3.2,5.0,6.3,7.1,7.5,7.6,7.6,7.5]
R=[[[u*b,y+(1-abs(u))*(0 if i else -1.6)*1+(abs(u)**3)*(1.4 if i<2 else 0),-1.9*(1-u*u)*sm(0,8,A([y]))[0]-.25*(1-u*u)] for u in V_] for i,(y,b) in enumerate(zip(Y_,B_))]
p,f=skiva_(R,[[.35]*11]+[[.7]*11]*7); stycke('spade',p,f,lambda P:mix(mix(JARN,ROST,sm(.62,.95,bru(P,.8))*.6),SLIP,sm(6,1,P[:,1])*.9)*(1-.35*sm(17,5,P[:,1])*sm(.4,.8,bru(P,.5)))[:,None],3.3)
for k in(-1,1):
    p,f=ror([(k*2.2,23.2,-.6,.7),(k*5,23.5,-.2,.75),(k*7.6,23.1,.2,.6)],8,7); stycke('spade',p,f,JARN*.9,3.3)
p,f=ror([(0,15,-1.9,.5),(0,19,-1.9,1.3),(0,24,-.9,2.0),(0,29,0,2.15),(0,35,0,1.95)],14,10); stycke('spade',p,f,lambda P:mix(JARN,ROST,sm(.6,.95,bru(P,1.4))*.7),3.3)
for y in(28,32.5): stycke('spade',*ell((0,y,2.0),(.6,.6,.35),8,5),SLIP*.9,3.3)
p,f=ror([(0,33,0,1.5),(0,50,.3,1.48),(0,68,.1,1.5),(0,80,0,1.6),(0,83,0,1.75)],26,10); stycke('spade',p,f,tra(42,64),.3)
for k in(-1,1):
    p,f=ror([(0,81,0,1.5),(k*2.6,84.4,0,1.35),(k*4.9,88,0,1.3),(k*5.3,91.4,0,1.35)],12,8); stycke('spade',p,f,tra(200,300),.3)
p,f=ror([(-6.4,91.6,0,1.35),(-3,91.6,0,1.55),(3,91.6,0,1.55),(6.4,91.6,0,1.35)],12,9); stycke('spade',p,f,lambda P:ASK*1.12*(1-.25*sm(3.5,6,np.abs(P[:,0])))[:,None],.3)
# jorden på bladet
p,f=ell((0,0,0),(1,1,1),16,11); u=p/np.linalg.norm(p,axis=1,keepdims=True); w=1+.16*np.sin(u[:,0]*7+1)*np.sin(u[:,1]*6)+.1*np.sin(u[:,2]*11+u[:,0]*9); p=u*w[:,None]*A([6.6,8.6,4.4])+A([0,12,2.2]); p[:,2]=np.maximum(p[:,2],-1.2); stycke('jord',p,f,lambda P:mix(JORD,JORD2,bru(P,1.3)),.3)
p,f=ell((0,0,0),(1,1,1),8,6); p=p*(1+.22*np.sin(p[:,:1]*9+p[:,1:2]*7)); stycke('koka',p,f,lambda P:mix(JORD,JORD2,bru(P,2)),.3)
# ---------- yxan: huvudet på 0, eggen framåt (+z), nacken bakåt. Svängt skaft med knopp ----------
def yx(z): # halva höjden och halva tjockleken längs huvudet
    h=np.interp(z,[-5.5,-4.6,0,3.2,6,9,11.4],[3.0,3.3,3.2,3.0,3.7,5.0,6.2]); t=np.interp(z,[-5.5,-4.6,-2,1.6,4,8,11.4],[1.7,2.1,2.3,2.25,1.5,.7,.05]); return h,t
L=[]
for z in(-5.5,-4.8,-3,-1,1,2.6,4,5.6,7.4,9.2,10.6,11.4):
    h,t=yx(z); r=.35
    L.append([(sx*t*(1-(.3 if abs(sy)==1 else 0)),sy*h-.5*max(0,z-3)*.25,z+(1.1*(1-abs(sy)**2)*sm(7,11.4,A([z]))[0])) for sx,sy in((1,-1),(1,-.6),(1,0),(1,.6),(1,1),(-1,1),(-1,.6),(-1,0),(-1,-.6),(-1,-1))])
p,f=varv(L); m=10; e=len(p); p=np.vstack([p,[A(L[0]).mean(0)],[A(L[-1]).mean(0)]]); f=np.vstack([f,[[(j+1)%m,j,e] for j in range(m)],[[(len(L)-1)*m+j,(len(L)-1)*m+(j+1)%m,e+1] for j in range(m)]]); p,f=vand(p,f)
stycke('yxa',p,f,lambda P:mix(mix(mix(JARN2,ROD,sm(-3,-1,P[:,2])*sm(6.4,5,P[:,2])*(.55+.45*(bru(P,1.1)>.42))),ROST,sm(.72,.95,bru(P,1.7))*.5),SLIP,sm(8.4,9.6,P[:,2])),3.3)
K=[(0,-4.4,-.2,1.25),(0,0,0,1.5),(0,10,.3,1.42),(0,28,.9,1.35),(0,46,.3,1.4),(0,60,-.9,1.5),(0,68,-1.5,1.65),(0,72,-.6,1.95),(0,74,.3,1.5)]
p,f=ror([(x,y,z,r*1.18) for x,y,z,r in K],34,10,platt=1.); p[:,0]*=.78; stycke('yxa',p,f,tra(30,66),.3)
p,f=ror([(0,-4.9,-1.6,.5),(0,-4.9,1.6,.5)],4,6); stycke('yxa',p,f,JARN*.8,3.3)
# ---------- högaffeln: tre klor som böjer sig framåt ----------
for k in(-1,0,1):
    p,f=ror([(k*7.2,0,5.4,.28),(k*7.1,6,3.4,.62),(k*6.6,14,1.1,.72),(k*5.4,21,.2,.78),(k*2.6,25.6,0,.85),(0,28,0,.95)],18,7); stycke('grep',p,f,lambda P:mix(JARN,SLIP,sm(8,0,P[:,1])*.8),3.3)
p,f=ror([(0,26,0,1.2),(0,30,0,1.9),(0,38,0,1.8)],8,10); stycke('grep',p,f,lambda P:mix(JARN,ROST,sm(.5,.95,bru(P,1.4))*.8),3.3)
p,f=ror([(0,36,0,1.35),(0,60,.6,1.4),(0,90,-.2,1.42),(0,112,.2,1.5),(0,118,.2,1.35)],30,10); stycke('grep',p,f,tra(56,98),.3)
def uppstall(satt): satt('spade','spade',(0,0,0)); satt('yxa','yxa',(30,0,0)); satt('grep','grep',(-34,0,0))
BILDER={'hel':((0,55,0),330,.5,160,20),'blad':((0,12,0),120,.6,60,16),'yxa':((30,4,2),120,1.1,45,16)}
