# Gubbens egna kläder ovanpå jackan: halsduken, repet om midjan, lapparna, revorna och den trasiga fållen. Delen heter pa_gubben och byts mot tillbehören när sp.pa är satt.
# Måtten är i hans egen kropp (BAS['pa']), inte i förebildens, så inget töjs efteråt.
rng=np.random.default_rng(92); d='pa_gubben'; P0,F0=A(BAS['pa']['gubben']['p'],float).reshape(-1,3),A(BAS['pa']['gubben']['i']).reshape(-1,3); FARG.update(lapp=hx(BAS['sp']['gubben']['lapp']),coat=hx(BAS['sp']['gubben']['coat'])); GY=Yta(P0,F0)
G1,G2,G3,G4='#76654c','#4a4033','#7a4a30','#8f8468'                                     # grundgarn, mörkt, urblekt rost, smutsvitt
def stick(C,bredd,tj,ut,a,rander,n_s=18,ribb=7,slut=(1,1),smuts=.35,hal=()):
    """ett stickat stycke längs en kurva. C: punkter, ut: riktningen utåt per punkt. Ribborna går längs med, ränderna tvärs, kanterna är ojämna"""
    C=A(C,float); n=len(C); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); R=[];S=[]
    for i in range(n):
        u=A(ut[i],float); u-=T[i]*(u@T[i]); u/=np.linalg.norm(u); v=np.cross(T[i],u); b=bredd*(1+.07*math.sin(i*1.9)+rng.normal(0,.025)); t=tj*(1+.1*math.sin(i*2.3+1)); rad=[]
        for j in range(n_s):
            w=j/n_s*2*pi; c,s_=math.cos(w),math.sin(w); x=np.sign(c)*abs(c)**.75; y=np.sign(s_)*abs(s_)**.6; r=1+.13*math.cos(ribb*pi*x)*(abs(s_)>.3); rad.append(C[i]+v*b*x+u*t*y*r); S.append((.62 if math.cos(ribb*pi*x)<-.25 and abs(s_)>.3 else 1.)*(1-smuts*max(0,math.sin(i*.83+j*.5)*math.sin(i*.31+2))))
        R.append(rad)
    S=A(S).reshape(n,n_s); i0=0
    while i0<n-1:                                                                          # ett stycke per rand, så att färggränsen blir skarp
        f=rander(i0); i1=i0+1
        while i1<n-1 and rander(i1)==f: i1+=1
        r=[R[i] for i in range(i0,i1+1)]; s_=S[i0:i1+1].ravel(); p,g=varv(r); lock_=[]
        for e,fl in((0,1),(len(r)-1,0)):
            if (e==0 and i0==0 and slut[0]) or (e and i1==n-1 and slut[1]): p=np.vstack([p,[np.mean(r[e],axis=0)]]); s_=np.r_[s_,.6]; k=len(p)-1; lock_+=[[k,e*n_s+(j+1)%n_s,e*n_s+j] if fl else [k,e*n_s+j,e*n_s+(j+1)%n_s] for j in range(n_s)]
        if lock_: g=np.vstack([g,lock_])
        m=p[g].mean(1); c=np.cross(p[g[:,1]]-p[g[:,0]],p[g[:,2]]-p[g[:,0]]); mitt=A([np.mean(r[min(len(r)-1,int(q//n_s))],axis=0) for q in g[:,0]]) if len(g) else 0
        if np.einsum('ij,ij->',c[:2*n_s],(m-mitt)[:2*n_s])<0: g=g[:,::-1]
        stycke(d,p,g,f,0,s=s_); i0=i1
    return R
rand=lambda i:{0:G1,1:G1,2:G1,3:G2,4:G4,5:G2}[i%9 if i%9<6 else 0] if i%18<9 else {3:G3,4:G3}.get(i%9,G1)
# två varv om halsen: ett löst och lågt, ett ovanpå som korsar snett
def varvet(r,y,lut,fas,n,bredd,tj,buk):
    C=[];U=[]
    for i in range(n):
        v=fas+i/(n-1)*2*pi; k=1+.05*math.sin(3*v+fas); C.append((math.sin(v)*r*k*1.06,y+lut*math.cos(v+.5)+.5*math.sin(2*v+fas)-buk*max(0,math.cos(v))**2,-.6+math.cos(v)*r*k*.98)); U.append((math.sin(v)*.8,.62,math.cos(v)*.8))
    return C,U
C,U=varvet(10.1,45.6,-.5,.35,34,3.5,2.2,2.2); stick(C,3.6,2.1,U,G1,rand)
C,U=varvet(9.1,49.6,.9,-.5,32,3.1,2.,2.6); stick(C,3.2,2.,U,G1,lambda i:rand(i+5))
# ändarna: en lång och sned, en kort som är avriven. Fransar, några borta
def ande(L,bredd,fas,frans):
    n=16; K=kurva([(x,y,0) for x,y in L],n); C=[];U=[]
    for i,(x,y,_) in enumerate(K): z=max((GY.fram(x+q,y) or -9) for q in(-2.2,0,2.2)); C.append((x,y,z+1.35+(1.1 if i<2 else .25*math.sin(i*1.3+fas)))); U.append((x*.03,.05,1))
    R=stick(C,bredd,1.05,U,G1,lambda i:rand(i+int(fas)),16,7,smuts=.5); e=A(C[-1]); t=A(C[-1])-A(C[-2]); t/=np.linalg.norm(t)
    for k in range(9):
        if k in frans: continue
        x=(k/8*2-1)*bredd*.92; l=rng.uniform(2.6,5.2); p=e+A([x,0,0]); s_=rng.normal(0,.5); q=[(*(p-t*.6),.5),(*(p+t*l*.5+A([s_*.5,0,.35])),.46),(*(p+t*l+A([s_*1.3,0,.05])),.2)]; stycke(d,*ror(q,5,5),(G1,G2,G4)[k%3],0,s=rng.uniform(.6,1.))
    return C
L1=ande([(3.6,44.5),(4.6,37),(4.4,28),(5.9,19),(5.5,10.5)],3.5,3,(2,6)); L2=ande([(-2.6,44.5),(-4.2,38.5),(-5.2,31.5),(-4.6,26)],3.3,8,(0,1,5))
p,f=ell((.9,43.6,(GY.fram(.9,43.4) or 6)+3.4),(4.2,2.9,2.7),16,10,.25); q=np.arctan2(p[:,1]-43.6,p[:,0]-.9); stycke(d,p,f,G1,0,s=1-.34*(np.cos(q*9)<-.2))      # knuten
for C,i in((L1,9),(L2,8)):                                                                 # maskor som gått upp: hål med lösa trådar
    c=A(C[i]); stycke(d,*ell(c+A([.9,0,.95]),(1.15,1.5,.35),10,6),'#15110c',0)
    for s_ in(-.5,.35): stycke(d,*ror([(c[0]+.9+s_-.2,c[1]+1.4,c[2]+1.3,.16),(c[0]+.9+s_+.25,c[1],c[2]+1.5,.14),(c[0]+.9+s_,c[1]-1.4,c[2]+1.3,.16)],5,4),G4,0)
# ---------- lappar: slarvigt fastsydda ----------
def lapp(K,a,bak=0,tj=.45,sting='#a89a78'):
    K=A(K,float); m=K.mean(0); fr=(lambda x,y:GY.fram(x,y)) if not bak else (lambda x,y:(lambda h:-h[2] if h is not None else None)(GY.ra((x,y,-60),(0,0,1))))
    R=[]
    for i in range(len(K)):
        u,v=K[i],K[(i+1)%len(K)]; n=max(2,int(np.linalg.norm(v-u)/1.5)); R+=[u+(v-u)*j/n+rng.normal(0,.16,2) for j in range(n)]
    p,f=platta(R,fr,tj,.3,1.9); q=np.sin(p[:,0]*1.1+p[:,1]*.7)*np.sin(p[:,1]*.9-1); sk=1-.28*(q>.35); 
    def vand_(p,f): return (p*A([1,1,-1]),f[:,::-1]) if bak else (p,f)
    stycke(d,*vand_(p,f),a,0,s=sk)
    for i in range(0,len(R),2):                                                            # stygn: olika långa och sneda
        c=A(R[i]); u=(m-c)/np.linalg.norm(m-c); w=A([-u[1],u[0]])*rng.normal(0,.35); a_,b_=c-u*.85+w,c+u*rng.uniform(.9,1.6)-w; z=max(fr(*a_) or -9,fr(*b_) or -9)+.3+tj+.12
        if z>0 or bak: p,f=ror([(*a_,z-.25,.17),(*(a_+b_)/2,z+.12,.2),(*b_,z,.17)],0,4); stycke(d,*vand_(p,f),sting,0)
lapp([(-13.4,25.5),(-7.2,26.8),(-6.6,18.2),(-12.6,17.)],'lapp*1.15'); lapp([(8.9,16.5),(13.6,15.6),(13.9,8.8),(9.8,8.2),(8.6,11.5)],'#5b4634',sting='#c4b690'); lapp([(-9,31),(2.5,32.5),(4,21.5),(-7.5,19.5)],'#4b4a3c',1); lapp([(7.5,14),(12.5,13),(12,6.5),(7,7)],'lapp*1.2',1,sting='#c4b690')
# ---------- revor med vaddering ----------
for x,y,v in((12.6,34.5,.4),(-10.8,12.2,-.5)):
    z=GY.fram(x,y)
    if z is None: continue
    for i in range(7): t=(i-3)*.95; stycke(d,*ell((x+math.cos(v)*t,y+math.sin(v)*t+rng.normal(0,.3),z+.35),(.95,rng.uniform(.6,1.05),.75),7,5),'#c9bfa4',0,s=rng.uniform(.6,.95))
    for s_ in(1,-1): K=[(x+math.cos(v)*t-math.sin(v)*s_*(1.15-.09*t*t),y+math.sin(v)*t+math.cos(v)*s_*(1.15-.09*t*t)) for t in np.linspace(-3.5,3.5,8)]; stycke(d,*ror([(a_,b_,(GY.fram(a_,b_) or z)+.35,.42) for a_,b_ in K],0,5,.7),'coat*.6',0)
# ---------- repet om midjan ----------
n=72; rep=[]
for i in range(n+1): a=i/n*2*pi+.18; p=GY.runt((0,1),a,8.4+.7*math.sin(a*2+1)-.5*math.cos(a)); rep.append(p+A([math.sin(a),0,math.cos(a)])*.95)
def snott(C,r,varv_,a='#9a8254'):
    C=A(C,float); n=len(C); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); u=np.cross(T,[.02,1,.03]); u/=np.linalg.norm(u,axis=1,keepdims=True); v=np.cross(T,u); w=np.linspace(0,varv_*2*pi,n)
    for k in(0,pi): stycke(d,*ror(np.c_[C+(u*np.cos(w+k)[:,None]+v*np.sin(w+k)[:,None])*r*.55,np.full(n,r*.72)],0,5),a,0,s=1. if k else .72)
snott(rep,.95,15)
k0=A(rep[0]); stycke(d,*ell(k0+A([0,0,1.1]),(2.1,1.6,1.3),10,7,.3),'#9a8254',0,s=.9)
for L in([(0,0,1.4),(1.4,-3.4,1.6),(1.1,-7.2,.9),(2.2,-10.8,.7)],[(-.4,0,1.4),(-1.5,-2.6,1.7),(-1.2,-5.6,1.)]):
    C=kurva([k0+A(q) for q in L],14); snott(C,.8,3.4)
    for i in range(5): q=C[-1]; stycke(d,*ror([(*q,.28),(*(q+A([(i-2)*.5,-1.9+.2*abs(i-2),rng.normal(0,.25)])),.08)],0,4),'#b39a68',0)
# ---------- fållen som repat upp sig ----------
for i in range(40):
    a=i/40*2*pi+rng.uniform(-.06,.06); p=GY.runt((0,1),a,-1.)+A([math.sin(a),0,math.cos(a)])*.5; p[1]=-2.6; l=rng.uniform(1.2,2.6) if i%5 else rng.uniform(3.4,5.6); t=A([-math.cos(a),0,math.sin(a)])*rng.normal(0,.5); stycke(d,*ror([(*p,.55 if i%5 else .32),(*(p+t*.5-A([0,l*.55,0])),.42 if i%5 else .26),(*(p+t-A([0,l,0])),.05)],0,4,.5,(math.sin(a),0,math.cos(a)),(0,0)),'coat*.62' if i%3 else 'coat*.85',0)
# säkerhetsnålen som håller ihop det dragkedjan inte klarar
z=(GY.fram(0,17) or 9)+.8; stycke(d,*ror([(-2.6,17.3,z,.16),(0,16.7,z+.35,.16),(2.5,17.2,z,.16),(2.9,18,z,.2),(2.3,18.5,z+.1,.16),(0,18.1,z+.3,.14),(-2.5,18.2,z,.14)],16,5),'#b9bcc2',3)
# ================= mössan =================
# grovt stickad, uppvikt kant som sitter snett, och en topp som säckar bakåt. Skallen under är ett klot med radierna 8.5, 9.4, 9.8 kring (0, 3, -1.6)
d='mo_gubben'; FARG.update(hc=hx(BAS['sp']['gubben']['hc'])); rng=np.random.default_rng(11); nr=33; n=nr*3; AZ=np.arange(n)/n*2*pi
def mossrad(y,rx,rz,cx=0,cz=-1.5,lut=0,rib=.3,bukt=0,fas=0,vik=0):
    """en rad maskor: y kan luta, bukt är stora mjuka veck"""
    P=[];S=[]
    for j,a in enumerate(AZ):
        k=1+bukt*math.sin(3*a+fas)+bukt*.6*math.sin(5*a-fas*2); r=rib*(1,.9,-1)[j%3]; x,z=math.sin(a),math.cos(a); P.append((cx+x*(rx*k+r),y+lut*x*.6+lut*z+vik*math.sin(4*a+fas),cz+z*(rz*k+r))); S.append(.55 if j%3==2 else 1.)
    return P,S
def maska(L,a,kast=(),tät=1):
    p,f=vand(*varv([q[0] for q in L])); s=np.concatenate([A(q[1])*m for q,m in zip(L,kast or [1.]*len(L))]); s*=1-.22*(np.sin(p[:,0]*.5+p[:,1]*.8)*np.sin(p[:,2]*.45+1)>.45); stycke(d,p,f,a,0,s=s)
# kullen: buktar ut över kanten, säckar bakåt åt ena sidan och knycklar sig i toppen
K=[(6.6,9.6,10.4,0,-1.5,.012),(8.4,10.3,11.,0,-1.7,.02),(10.4,10.4,11.,.1,-2.2,.035),(12.3,9.7,10.3,.3,-3.1,.05),(13.9,8.2,9.,.7,-4.4,.065),(14.8,6.2,7.1,1.2,-5.8,.08),(14.9,4.,4.9,1.8,-7.2,.1),(14.2,2.1,2.7,2.3,-8.3,.1),(13.5,.7,.8,2.5,-8.8,.1)]
L=[mossrad(y,rx,rz,cx,cz,-.25-.1*i,.3*(1-i/10),b,1.3+i*.25,.05*i) for i,(y,rx,rz,cx,cz,b) in enumerate(K)]
maska(L[:3],'hc'); maska(L[2:5],'hc*1.5,1.38,1.2',(1.,.95,1.)); maska(L[4:],'hc',(1.,1.,.95,.85,.7))      # en urtvättad rand
stycke(d,*ell((2.5,13.6,-8.9),(1.1,.7,1.1),8,6),'hc*.6',0)
# uppvikt kant: tjock, ojämn och sned
E_=[(4.1,8.7,10.1),(3.2,9.6,10.9),(3.3,10.9,12.1),(5.2,11.3,12.5),(7.2,11.2,12.4),(8.6,10.8,12.),(8.9,10.1,11.3),(8.,9.6,10.6)]
maska([mossrad(y,rx,rz,0,-1.5,-.35,.36 if 0<i<7 else .1,.008,.6,.16) for i,(y,rx,rz) in enumerate(E_)],'hc*1.12',(.6,.8,1.,1.,1.02,1.,.9,.5))
# en stoppad fläck i fel färg, ett hål där det gråa håret sticker ut, och en tråd som repats upp
MY=Yta(*ihop([(q['P'],q['F']) for q in DEL[d]]))
def pa_(az,y,ut=.2): u=A([math.sin(az),0,math.cos(az)]); h=MY.ra(A([0,y,-1.5])+u*30,-u,30); return (h if h is not None else A([0,y,-1.5])+u*11)+u*ut
for i in range(6): stycke(d,*ror([(*pa_(.42+i*.055,y,.3+.14*((i+k)%2)),.24) for k,y in enumerate(np.linspace(4.,8.,6))],0,4),'#7a4a30',0,s=.8+.3*(i%2))
for k in range(4): stycke(d,*ror([(*pa_(.38+j*.075,4.5+k*.95,.34+.14*((j+k+1)%2)),.22) for j in range(6)],0,4),'#8c5a3a',0)
c=pa_(-.75,11.,.05); stycke(d,*ell(c,(1.5,1.2,1.2),10,6),'#0d0c0b',0)
for i in range(5): u=A([-.68+rng.normal(0,.25),.35+rng.normal(0,.3),.73]); stycke(d,*ror([(*(c-u*.4),.4),(*(c+u*1.5+A([0,.2,0])),.36),(*(c+u*rng.uniform(2.4,3.6)+A([0,-.7,0])),.06)],5,4),'hair',2.4,s=rng.uniform(.5,1.))
c=pa_(1.15,3.5,.1); stycke(d,*ror([(*c,.2),(*(c+A([.5,-1.8,.3])),.17),(*(c+A([-.1,-3.6,.6])),.16),(*(c+A([.7,-5.2,.2])),.1)],9,4),'hc*1.5',0)
