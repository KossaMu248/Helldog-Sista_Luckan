"""Förortsbladet: tidningen, rullad (Roffe på avdelningen) och uppslagen (alla som läser). Sidorna i tidning/ är från ett annat spel, av en vän till ägaren: ändra dem inte.
   blender -b -P verktyg/blender/tidning.py -- <mapp> tidning|uppslag     Ger atl_<namn>.npz/.json. Sedan raggarpack.py <mapp>
   Rullen ligger längs z med mitten i 9 (spelet lägger högerhanden i -6 och vänsterhanden i 14), radien är 3,8. Uppslaget är två sidor på 13,4 x 19 med mitten i höjd 8; läsaren sitter på -z."""
import sys, os
_h=os.path.dirname(os.path.abspath(__file__)); _a=sys.argv[sys.argv.index('--')+1:]; VEM=_a[1]; sys.argv=['x','--','land',_a[0]]
_s=open(_h+'/bygg.py',encoding='utf-8').read(); __file__=_h+'/bygg.py'; exec(compile(_s[:_s.index('\nB=json.load')],'bygg','exec'))
exec(compile(open(_h+'/atlas.py',encoding='utf-8').read(),'atlas','exec'))
def sida(n):
    i=bpy.data.images.load(f'{_h}/tidning/{n}.png'); i.colorspace_settings.name='Non-Color'; w,h=i.size; return np.asarray(i.pixels[:],np.float32).reshape(h,w,-1)[::-1,:,:3]
def prov(B,u,v):
    """u 0-1 från vänster, v 0-1 uppifrån. Medel av några punkter, så att tunna streck inte går sönder"""
    h,w=B.shape[:2]; s=0
    for a in(-.5,0,.5):
        for b in(-.5,0,.5): s=s+B[np.clip((v*h+b*h/900).astype(int),0,h-1),np.clip((u*w+a*w/700).astype(int),0,w-1)]
    return s/9
def nat_(nu,nv): i=np.arange(nu*nv).reshape(nv,nu); a,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(); return np.vstack([np.c_[a,b,d],np.c_[a,d,c]])
def ratt(P,F,ut):
    """vänder ytorna så att de pekar åt ut(P)"""
    N=normaler(P,F); return F if (N*ut).sum()>0 else F[:,::-1]
def papper(C,P,N,s=1.):
    """billigt papper: fibrer, lite gulare i kanterna, trycket är blekare där det skavt"""
    f=brus(P,2.2,3)*.5+brus(P,.35,4)*.5; C=C*(1+.045*f*s)[:,None]; m=C.mean(1); return np.clip(mix(C,C+.10,.5*sm(.35,.7,brus(P,.9,6))*(m<.4)),0,1)
GRA=A([.80,.77,.67])
if VEM=='tidning':
    FR=sida('framsida'); L=40.; M=9.; BRED=57.                                              # sidans överkant är rullens lösa kant, texten går längs rullen
    def rulle(s,z,dz=0):
        """s: hur långt in på arket, från den lösa kanten. Ger punkten och riktningen ut"""
        varv_=s/(2*math.pi*3.8); r=3.8-.36*np.maximum(varv_-.0,0); a=.35-s/3.72; zz=(z-M)/L
        los=sm(3.4,0,s); r=r+los**1.6*(.55+.5*np.abs(zz*2)**3)                                # kanten har släppt, mest i hörnen
        for q in(-6.,14.): r=r-.16*np.exp(-((z-q)/3.2)**2)                                     # nävarna har klämt åt
        X=np.c_[np.cos(a)*3.8,np.sin(a)*3.8,z]; r=r+.16*brus(X,.16,1)+.07*brus(X*A([1,1,.35]),.5,2)
        for a0,z0,z1,d in((1.2,-9,12,.16),(2.6,4,27,.14),(4.0,-6,20,.15),(5.3,10,29,.12),(.3,-10,2,.12)): r=r-d*np.exp(-((np.mod(a-a0-.02*z+math.pi,2*math.pi)-math.pi)/.07)**2)*sm(z0-2,z0+2,z)*sm(z1+2,z1-2,z)
        return np.c_[np.cos(a)*r,np.sin(a)*r,z+dz],np.c_[np.cos(a),np.sin(a),0*a]
    def ark(ns,nz,s0,s1,ut=0.): s,z=np.meshgrid(np.linspace(s0,s1,ns),np.linspace(M-L/2,M+L/2,nz)); s,z=s.ravel(),z.ravel(); hack=.16*np.maximum(0,brus(np.c_[z,z*0,z*0],.9,7))*(s<.3); P,U=rulle(s+hack,z); return P+U*ut,U,s,z,nat_(ns,nz)
    V=2*math.pi*3.8*1.06
    P,U,s,z,F=ark(560,860,0,V); F=ratt(P,F,U); u=(z-(M-L/2))/L; C=prov(FR,u,np.clip(s/BRED+.004,0,1)); C=mix(C,C*.9,sm(.5,0,s)); C=papper(C,P,U)
    lp,lU,ls,lz,lF=ark(33,11,0,V); hel(VEM,'bal',P,F,C,.3,(lp,ratt(lp,lF,lU)))
    P,U,s,z,F=ark(60,200,0,4.5,-.14); lp,lU,ls,lz,lF=ark(5,11,0,4.5,-.14); hel(VEM,'bal',P,ratt(P,F,-U),papper(np.tile(GRA,(len(P),1)),P,U),.3,(lp,ratt(lp,lF,-lU)))      # avigan på den lösa kanten
    for k in(-1,1):                                                                          # ändarna: varv på varv, lite ojämnt inskjutna
        Q=[]; z0=M+k*L/2
        for b in range(9):                                                                   # samma spiral som arket utanpå, fortsatt inåt
            n=150; t=b+np.linspace(0,1,n); a=.35-t*2*math.pi*3.8/3.72; r=3.8-.36*t-.16-.13*sm(.6,1.6,t); m_=(r>1.55)&(t>.12); a,r,t=a[m_],r[m_],t[m_]
            if len(a)<4: continue
            ut=-k*(.10+.22*(.5+.5*brus(np.c_[np.cos(a)*r,np.sin(a)*r,a*0+b],.5,9))); r=r+.05*brus(np.c_[np.cos(a),np.sin(a),a*0+b],1.2,5)*sm(1,2,t); R=[]
            for dr,dz in((-.13,-1.2*k),(-.13,0),(.0,.05*k),(.10,0),(.10,-1.2*k)): R.append(np.c_[np.cos(a)*(r+dr),np.sin(a)*(r+dr),z0+ut+dz])
            p=np.vstack(R); f=nat_(len(a),5); mitt=np.vstack([np.c_[np.cos(a)*r,np.sin(a)*r,0*a+z0+ut-.6*k]]*5); Q.append((p,ratt(p,f,p-mitt)))
        g=np.linspace(0,2*math.pi,61)[:-1]; p=np.vstack([[0,0,z0-k*1.05],np.c_[np.cos(g)*3.3,np.sin(g)*3.3,0*g+z0-k*1.05]]); f=A([[0,i+1,(i+1)%60+1] for i in range(60)]); bott=len(p); Q.append((p,ratt(p,f,np.tile(A([0,0,k]),(len(p),1)))))
        p,f=ihop(Q); c=np.tile(GRA*1.06,(len(p),1))*(1+.10*brus(p,1.6,8))[:,None]; c[-bott:]=A([.10,.085,.07])
        rr=A([3.72,2.4,1.1,0.]); g=np.linspace(0,2*math.pi,29)[:-1]; yt=3.8-.36*np.mod(.35-g,2*math.pi)/(2*math.pi)-.1; q=np.vstack([np.c_[np.cos(g)*np.minimum(r,yt),np.sin(g)*np.minimum(r,yt),0*g+z0-k*(.02 if r>3 else .12)] for r in rr[:-1]]+[[0,0,z0-k*.12]]); F_=[]
        for j in range(2):
            for i in range(28): a,b_=j*28+i,j*28+(i+1)%28; F_+=[[a,b_,b_+28],[a,b_+28,a+28]]
        F_+=[[56+i,56+(i+1)%28,84] for i in range(28)]; hel(VEM,'pa',p,f,np.clip(c,0,1),.3,(q,ratt(q,A(F_),np.tile(A([0,0,k]),(len(q),1)))))
else:
    FR,BA,UP=sida('framsida'),sida('baksida'),sida('uppslag'); B_,H_=13.4,19.
    def blad(x,y,ut=0.):
        """x -13,4 till 13,4, y 0-19 nerifrån. Bladen står i vinkel från ryggen, bågnar lite och har vikts på mitten"""
        t=np.abs(x)/B_; k=np.sign(x); v=y/H_; X=np.c_[x,y,0*x]
        z=-1.4+1.75-3.3*t**1.25+.75*np.sin(t*math.pi)*(.35+.65*v)                            # böjd, mest upptill
        z=z+.34*np.exp(-np.abs(y-H_*.5)/.7)-.55*sm(.78,1,t)*sm(.72,1,v)*(1+.5*k)             # vecket på mitten och hörnen som hänger
        z=z+.16*brus(X,.22,1)+.07*brus(X,.6,2)
        for a,b,c,d in((.30,.2,.9,.12),(-.45,.9,.15,.11),(.72,.85,.3,.10),(-.8,.3,.75,.10)): l=(x/B_-a)*.9+(v-b)*(c-.5); z=z-d*np.exp(-(l/.018)**2)*sm(.5,.2,np.abs(v-b))
        return np.c_[x*(.985-.02*t),y-1.5-.25*t*t,z+ut]
    def duk_(nx,ny,ut): x,y=np.meshgrid(np.linspace(-B_,B_,nx),np.linspace(0,H_,ny)); x,y=x.ravel(),y.ravel(); return blad(x,y,ut),x,y,nat_(nx,ny)
    for k,d in((1,'bal'),(-1,'pa')):                                                         # k 1: utsidan (framsida till höger, baksida till vänster), -1: uppslaget som läsaren ser
        P,x,y,F=duk_(1100,800,k*.14); N=np.tile(A([0,0,k*1.]),(len(P),1)); v=1-y/H_
        C=np.where((x>0)[:,None],prov(FR,np.clip(x/B_,0,.999),v),prov(BA,np.clip(1+x/B_,0,.999),v)) if k>0 else prov(UP,np.clip(.5-x/B_/2,0,.999),v)
        C=papper(C,P,N); C=mix(C,C*.82,.8*np.exp(-np.abs(x)/.25)); C=mix(C,C*1.08,.5*np.exp(-np.abs(y-H_*.5)/.12)); lp,lx,ly,lF=duk_(25,13,k*.14); hel(VEM,d,P,ratt(P,F,N),np.clip(C,0,1),.3,(lp,ratt(lp,lF,np.tile(A([0,0,k*1.]),(len(lp),1)))))
    R=[]                                                                                     # kanten: fler ark än ett, lite snett på varandra
    for j,(dx,dy) in enumerate(((.0,.0),(.14,-.12),(-.10,.10))):
        o=[(x,0) for x in np.linspace(-B_,B_,60)]+[(B_,y) for y in np.linspace(0,H_,40)][1:]+[(x,H_) for x in np.linspace(B_,-B_,60)][1:]+[(-B_,y) for y in np.linspace(H_,0,40)][1:-1]; o=A(o); R.append(o)
    o=R[0]; n=len(o); a,b=blad(o[:,0],o[:,1],.14),blad(o[:,0],o[:,1],-.14); p=np.vstack([a,b]); i=np.arange(n); f=np.vstack([np.c_[i,(i+1)%n,(i+1)%n+n],np.c_[i,(i+1)%n+n,i+n]]); mi=A([0,8,-1.4]); f=ratt(p,f,(p-mi)*A([1,1,0])); hel(VEM,'bal',p,f,GRA*1.02,.3,(p[::1],f))
if VEM=='tidning':                                                                       # åt andra hållet: texten läses från högerhanden och utåt
    SP=lambda P,F:(P*A([1,-1,1]),A(F)[:,::-1]); ATL[VEM]={d:[(*SP(P,F),C,m,SP(*x)) for P,F,C,m,x in L] for d,L in ATL[VEM].items()}
if os.environ.get('VISA'):                                                                 # till det synliga fönstret (visa.py)
    O=set()
    for d,L in ATL[VEM].items():
        for P,F,C,*_ in L: O.add(_nat(P,F,C))
    bpy.data.libraries.write(f'{MAPP}/../visa_{VEM}_.blend',O,fake_user=True); os.replace(f'{MAPP}/../visa_{VEM}_.blend',f'{MAPP}/../visa_{VEM}.blend')
    for x in O: q=x.data; bpy.data.objects.remove(x); bpy.data.meshes.remove(q)
R=baka(VEM,int(os.environ.get('ATL',1024 if VEM=='tidning' else 1536)),MAPP)
json.dump({'del':{d:[{'p':np.round(p,3).tolist(),'f':A(f).tolist(),'uv':u.tolist(),'mt':float(m)} for p,f,u,m in L] for d,L in R.items()}},open(f'{MAPP}/atl_{VEM}.json','w')); print('KLAR',VEM,{d:sum(len(x[0]) for x in L) for d,L in R.items()})
