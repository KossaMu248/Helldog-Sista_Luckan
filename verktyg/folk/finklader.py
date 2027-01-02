# Kläderna till folket i slut A (src/slutfolk.js): det som bara en person har ovanpå plagget (pa_), kjolarna (kj_), pärlorna (pl_, går av när huvudet går), strumpbenen och pumpsen.
# Måtten är i var persons egen kropp (BAS['pa']), så inget töjs efteråt. Färgerna p1 och p2 är figurens egna.
# ---------- strumpben (th_strump, sh_strump) och pumps ----------
def lem(d,R,a='leg',mt=1,n=16):
    """ett ben av ringar: (y, mitt x, mitt z, radie x, fram, bak)"""
    L=[[(cx+math.sin(v)*rx,y,cz+math.cos(v)*(f if math.cos(v)>0 else b)) for v in np.arange(n)/n*2*pi] for y,cx,cz,rx,f,b in R]; stycke(d,*vand(*varv(L)),a,mt)
if 'sula' in globals():                                                                   # skons mått kommer ur kropp.py
    lem('th_strump',[(3,0,0,1,1,1),(1.5,0,0,6.6,6.4,6.6),(-3,0,0,6.9,6.8,6.9),(-9,0,.1,6.4,6.4,6.4),(-16,0,.3,5.5,5.7,5.5),(-22,0,.5,4.9,5.1,4.9),(-27,0,.6,4.5,4.9,4.5),(-29.5,0,.5,4.2,4.6,4.3)])
    lem('sh_strump',[(3.,0,.4,3.,3.4,3.),(.8,0,.6,4.4,5.,4.3),(-1.5,0,.7,4.4,5.,4.4),(-4.5,0,.2,4.3,4.3,4.9),(-8.5,.2,-.3,4.5,3.9,5.5),(-12.5,.1,-.5,4.1,3.5,5.),(-17,0,-.7,3.2,3.,3.7),(-21.5,0,-.9,2.6,2.6,2.8),(-25.5,0,-1.1,2.7,2.9,2.8),(-27.5,0,-1.1,2.7,3.2,2.8)])
    stycke('sh_strump',*ell((0,-1.2,4.9),(2.4,2.8,1.1),10,7),'leg*1.06',1)
    d='pump'; B3=[2.5,3.1,2.8,3.7,3.2,2.1]; lyft=lambda P:[(x,y+2.9*float(sm(5.5,-4,A(z))),z) for x,y,z in P]
    p,f=vand(*varv([lyft(sula(-5.3,-.5,B3,tt)),lyft(sula(-5.4,.2,B3,tt)),lyft(sula(-6.2,.2,B3,tt)),lyft(sula(-6.6,0,B3,tt))])); stycke(d,p,f,'sko*.5',3); q=sula(-6.6,0,B3,tt); stycke(d,*lock_(lyft(q),-5.6,False),'sko*.4',3)
    stycke(d,*vand(*varv([[(math.sin(a)*r,y,-4.2+math.cos(a)*r*1.05) for a in np.arange(12)/12*2*pi] for y,r in((-3.,2.7),(-5.,2.),(-7.2,1.75),(-7.25,.1))])),'sko*.6',3)
    p,f=voxel([ror([(0,-1.2,-2.6,2.9),(0,-2.4,-2.7,3.1)],6,14),ror([(0,-1.8,-1.,3.),(-.2,-3.3,4,2.8),(-.5,-4.7,9,2.7)],10,14,.72,(0,1,.35)),ell((-.6,-5.,10.4),(2.9,1.5,4.3))],.4,6); p[:,1]=np.maximum(p[:,1],-5.6+2.9*sm(5.5,-4,p[:,2])); p,f=glesa(p,f,420); c=p[f].mean(1)
    skurna=(np.abs(c[:,0]+.3)<2.5*(1-((c[:,2]-2.2)/5.6)**2*.6))&(c[:,2]>-2.6)&(c[:,2]<7.4)&(c[:,1]>-4.2); stycke(d,p,f[~skurna],'sko',3); stycke(d,p,f[skurna],'leg',1)
    FARG.setdefault('sula',hx('#2a2622')); FARG.setdefault('strumpa',hx('#8a857a'))      # sulans och strumpans färg: skoVal i src/sculpt.js
    # pumps med rem över vristen: samma sko, lägre ton på remmen och ett spänne
    DEL['rem']=[dict(q) for q in DEL['pump']]; d='rem'
    stycke(d,*ror([(math.sin(a)*3.5,1.1-.5*math.cos(a),-1.1+math.cos(a)*3.9,.42) for a in np.arange(21)/20*2*pi],0,6,.6,runda=(0,0)),'sko*.85',3); stycke(d,*ell((3.4,1.2,-.4),(.45,.75,.75),8,6),'#c9a14a',3)
    # gummistöveln: slät fot, grov sula och ett skaft som går utanpå byxbenet
    d='stovel'; B4=[4.2,4.9,4.6,5.3,5.,4.1]
    p,f=vand(*varv([sula(-4.6,-.6,B4,tt),sula(-4.7,.25,B4,tt),sula(-5.5,.5,B4,tt),sula(-7.,.45,B4,tt),sula(-7.3,0,B4,tt)])); stycke(d,p,f,'sula',3); stycke(d,*lock_(sula(-7.3,0,B4,tt),-7.2,False),'sula*.6',3)
    p,f=voxel([ror([(0,4.5,-1.,6.),(0,1.5,-1.2,5.7),(0,-2,-1.5,5.)],8,18),ell((-.1,-2.6,-2.3),(4.9,3.2,4.4)),ror([(0,-.2,1.6,4.7),(-.3,-2.2,6,4.4),(-.6,-3.4,10,4.3)],8,16,.84,(0,1,.35)),ell((-.7,-3.9,10.5),(4.7,2.7,4.4))],.55,6); p[:,1]=np.maximum(p[:,1],-5.); e=veck(p,[(-4.6,-1,6.4),(0,1.4,6.8),(4.6,-1,6.4)],.8,.5)+veck(p,[(-5.4,2.4,3),(0,2.9,5),(5.4,2.4,3)],.7,.35); p,f=glesa(p+normaler(p,f)*e[:,None],f,460)
    c=p[f].mean(1); stycke(d,p,f[c[:,1]<4.2],'sko',3)
    def skaft(y,r): return [(math.sin(a)*r,y+.5*math.cos(a),-.6+math.cos(a)*r*(1.03 if math.cos(a)>0 else .98)) for a in np.arange(24)/24*2*pi]
    stycke(d,*vand(*varv([skaft(y,r) for y,r in((2.6,5.9),(4.4,6.7),(6.4,7.2),(9.,7.35),(11.6,7.5),(12.6,7.55))])),'sko',3)
    stycke(d,*vand(*varv([skaft(y,r) for y,r in((11.4,7.5),(11.5,7.95),(13.,8.),(13.1,7.4),(10.5,7.1))])),'sula',3); stycke(d,*lock_(skaft(10.6,7.3),10.6,True),'sula*.3',3)   # kanten upptill, och mörkt inuti
    stycke(d,*ror([(math.sin(a)*4.9,-3.4-.25*math.cos(a),4.2+math.cos(a)*10.3,.42) for a in np.linspace(-1.5,1.5,13)],0,5),'sula',3)   # tåkappan
    # träskon: trä undertill, läder över foten, nitar längs kanten och hälen bar
    d='trasko'; B5=[3.6,4.3,4.1,5.1,4.9,3.7]; kl=lambda P:[(x,y+1.5*float(sm(6.5,3,A(z)))-1.5*float(sm(0,-2,A(z))) if y<-5.6 else y,z) for x,y,z in P]
    p,f=vand(*varv([sula(-3.5,-.7,B5,tt),sula(-3.5,.1,B5,tt),sula(-4.4,.35,B5,tt),kl(sula(-6.4,.2,B5,tt)),kl(sula(-7.3,-.1,B5,tt))])); stycke(d,p,f,'#b98d5a',3); stycke(d,*lock_(kl(sula(-7.3,-.1,B5,tt)),-6.6,False),'#8a6438',3); stycke(d,*lock_(sula(-3.5,-.7,B5,tt),-3.4,True),'#a87c4c',3)
    p,f=voxel([ror([(0,-1.3,2.6,4.6),(-.3,-2.5,6.4,4.5),(-.6,-3.4,10,4.3)],8,16,.86,(0,1,.35)),ell((-.7,-3.7,10.3),(4.7,2.9,4.5))],.5,6); p[:,1]=np.maximum(p[:,1],-3.9); p,f=glesa(p,f,300); c=p[f].mean(1); stycke(d,p,f[c[:,2]>1.2+.25*np.abs(c[:,0])],'sko',3)
    for a in np.linspace(-1.95,1.95,15): q=(lambda z:(-.45+math.sin(a)*4.95,-3.3,z))(6.4+math.cos(a)*8.2); stycke(d,*ell(q,(.42,.42,.42),6,5),'#c9b06a',3)
    p,f=voxel([ror([(0,4.2,-1.2,3.9),(0,1.,-1.4,3.9),(0,-1.5,-1.6,3.6)],8,14),ell((0,-1.8,-2.2),(3.5,2.5,3.7)),ror([(0,-.8,1,3.4),(-.3,-2.,6,3.2)],6,14,.8,(0,1,.35))],.55,6); p[:,1]=np.maximum(p[:,1],-3.4); p,f=glesa(p,f,220); stycke(d,p,f,'strumpa',1)
    # loafern: låg, utan snören, med en rem tvärs över
    d='loafer'; B6=[3.2,3.9,3.6,4.6,4.1,3.]
    p,f=vand(*varv([sula(-5.1,-.5,B6,tt),sula(-5.2,.3,B6,tt),sula(-6.2,.35,B6,tt),sula(-6.7,0,B6,tt)])); stycke(d,p,f,'sko*.45',3); stycke(d,*lock_(sula(-6.7,0,B6,tt),-6.6,False),'sko*.4',3)
    p,f=voxel([ror([(0,-.6,-1.9,3.8),(0,-3,-1.9,4.)],6,16),ell((-.1,-3.2,-2.5),(4.,2.9,4)),ror([(0,-1.6,1.6,3.7),(-.3,-3.1,6,3.7),(-.6,-4,10.,3.6)],8,16,.78,(0,1,.35)),ell((-.7,-4.3,10.6),(3.9,2.1,4.2))],.45,6); p[:,1]=np.maximum(p[:,1],-5.5); PY=Yta(p,f); p,f=glesa(p,f,420); c=p[f].mean(1); ner=(c[:,1]>-.9+.9*sm(0,-4,c[:,2])); stycke(d,p,f[~ner],'sko',3); stycke(d,p,f[ner],'strumpa',1)
    stycke(d,*ror([(0,3.6,-1.5,3.5),(0,1.,-1.6,3.5),(0,-1.4,-1.7,3.4)],6,14),'strumpa',1)
    K=[(*(h+A([0,.12,0])),.62) for h in(PY.ra((x,10,6.4),(0,-1,0)) for x in(-3.5,-2.2,-.3,1.6,2.9)) if h is not None]; stycke(d,*ror(K,8,6,.5,(0,1,.3)),'sko*.7',3); q=pa(PY,-.3,6.6); stycke(d,*ell(q+A([0,.5,0]),(1.,.35,.5),10,6),'#c9a14a',3)
# ---------- plaggen ----------
VITT='#efe9dc'; GULD='#c9a14a'; METALL='#b9bcc2'
class Plagg:
    def __init__(s,k):
        o=BAS['pa'][k]; sp=BAS['sp'][k]; s.k=k; s.d='pa_'+k; s.P,s.F=A(o['p'],float).reshape(-1,3),A(o['i']).reshape(-1,3); s.Y=Yta(s.P,s.F); s.w=sp.get('w',1); s.rng=np.random.default_rng(int(sp.get('v',9))+7)
        for n in('coat','skin','leg','p1','p2'): FARG[n]=hx(sp.get(n) or '#808080')
    def z(s,x,y): v=s.Y.fram(x,y); return v if v is not None else 7.
    def runtm(s,y,ut,n,d=1.6):
        """som runt, men det vidaste inom d upp och ner: tyget spänner över vecken i plagget under i stället för att sjunka ner i dem"""
        R=[A(s.runt(yy,ut,n)) for yy in(y-d,y-d/2,y,y+d/2,y+d)]; c=A([0,0,1]); k=np.max([np.linalg.norm((r-c)*A([1,0,1]),axis=1) for r in R],axis=0); q=(R[2]-c)*A([1,0,1]); return list(c*A([1,0,1])+q*(k/np.linalg.norm(q,axis=1))[:,None]+A([0,y,0]))
    def zb(s,x,y): h=s.Y.ra((x,y,-60),(0,0,1)); return h[2] if h is not None else -8.
    def st(jag,P,F,a,mt=0,**o): stycke(jag.d,P,F,a,mt,**o)
    def pa_ytan(s,K,n,ut):
        C=kurva(A(K,float),n); R=[];N=[]
        for c in C: q,m=s.Y.nara(c); R.append(q+m*ut); N.append(m)
        for _ in range(2): R=[R[0]]+[(R[i-1]+2*R[i]+R[i+1])/4 for i in range(1,len(R)-1)]+[R[-1]]
        return A(R),A(N)
    def band(s,K,b,a,ut=.45,n=18,platt=.26,mt=0,sid=6,**o):
        """ett band som ligger på kroppen. K: grova punkter i rummet"""
        R,N=s.pa_ytan(K,n,ut); s.st(*ror(np.c_[R,np.full(len(R),b)],0,sid,platt,N,(0,0)),a,mt,**o); return R,N
    def axel(s,x,y0=-4.,x0=None,bak=None,yb=-4.):
        """vägen från midjan fram, över axeln och ner bak"""
        x0=x if x0 is None else x0; bak=x if bak is None else bak; f=[(x0+(x-x0)*sm(y0,36,y),y,s.z(x0+(x-x0)*sm(y0,36,y),y)) for y in np.linspace(y0,42,8)]
        o=[]
        for z in(3.5,0,-3.5): h=s.Y.ra((x,90,z),(0,-1,0)); o.append(tuple(h) if h is not None else (x,47,z))
        return f+o+[(x+(bak-x)*sm(42,yb,y),y,s.zb(x+(bak-x)*sm(42,yb,y),y)) for y in np.linspace(41,yb,8)]
    def runt(s,y,ut,n=40,fram=0.):
        R=[]
        for v in np.arange(n)/n*2*pi: u=A([math.sin(v),0,math.cos(v)]); p=s.Y.runt((0,1),v,(y(v) if callable(y) else y)); R.append(p+u*ut)
        return R
    def nere(s,ut,n):
        """det vidaste varvet längst ner på plagget, så att kjol och byxor går utanpå mudden"""
        L=[s.runt(y,0,n) for y in(-3,-5,-7,-9,-11)]; R=[]
        for j in range(n): v=j/n*2*pi; u=A([math.sin(v),0,math.cos(v)]); c=A([0,0,1]); k=max((A(r[j])*A([1,0,1])-c)@u for r in L); R.append(c+u*(k+ut))
        return R
    def skarp(s,y,h,a,ut=.5,tj=.7,n=40,mt=0,**o):
        """bälte: ett band runt livet"""
        f=lambda yy,u:[q*A([1,0,1])+A([0,yy,0]) for q in s.runt(y,u,n)]; s.st(*vand(*varv([f(y-h,ut-.5),f(y-h,ut+tj),f(y+h,ut+tj),f(y+h,ut-.5)])),a,mt,**o)
    def platta(s,K,a,tj=.5,ut=.25,steg=2.4,mt=0,**o): p,f=platta(K,s.z,tj,ut,steg); s.st(p,f,a,mt,**o); return p
    def knapp(s,x,y,r=.8,a=GULD,mt=3,ut=.6,z=None): s.st(*ell((x,y,(s.z(x,y) if z is None else z)+ut),(r,r,r*.5),9,6),a,mt)
    def sparr(s,x,y,bx,by,a=METALL,ut=.8):
        z=s.z(x,y)+ut; s.st(*ror([(x-bx,y-by,z,.26),(x+bx,y-by,z,.26),(x+bx,y+by,z,.26),(x-bx,y+by,z,.26),(x-bx,y-by,z,.26)],17,5),a,3)
    # ---- arbetskläder ----
    def hangslen(s,a,bredd=1.15,x=7.2,y0=-3.):
        for q in(-1,1): s.band(s.axel(q*x,y0,q*(x-.6),q*2.2,-3),bredd,a,.95,40); s.st(*lada((q*(x-.6),y0+1.6,s.z(q*(x-.6),y0+1.6)+1.5),(1.3,1.9,.35),.3),METALL,3)
        s.st(*lada((0,19,s.zb(0,19)-.9),(2.,1.7,.35),.3),'p1*.5',3)
    def snickar(s,a='p1',topp=33.,b=8.6,ficka=1,bak=1):
        """snickarbyxor: bröstlapp, hängslen med spännen, midjan hel runt om"""
        w=s.w; n=44; f=lambda y,u:[q*A([1,0,1])+A([0,y,0]) for q in(s.runtm(y,u,n) if y>-2 else s.nere(u,n))]; s.st(*vand(*varv([f(-13.2,-1.6),f(-13.,.3),f(-9,.75),f(-3,1.1),f(1.,1.1),f(5.,1.1),f(10.5,.7),f(11.,.3),f(10.8,-.4)])),a,0)
        s.platta([(-b*w*1.06,9),(b*w*1.06,9),(b*w,18),(b*w*.86,topp),(-b*w*.86,topp),(-b*w,18)],a,.65,.3)
        for y in(topp-.9,topp-1.7): s.st(*ror([(x,y,s.z(x,y)+1.15,.14) for x in np.linspace(-b*w*.8,b*w*.8,9)],0,4),'#c9a566',0)
        if ficka: s.platta([(-4.4,topp-5),(4.4,topp-5),(4.4,topp-12),(0,topp-13.2),(-4.4,topp-12)],a+'*.86',.45,1.0); s.st(*ror([(0,topp-5.2,s.z(0,topp-5)+1.75,.16),(0,topp-12.6,s.z(0,topp-12)+1.75,.16)],4,4),'#c9a566',0)
        if bak: p,f_=platta([(-b*.8,9),(b*.8,9),(b*.7,20),(2.,29),(-2.,29),(-b*.7,20)],lambda x,y:-s.zb(x,y),.6,.3,2.6); s.st(p*A([1,1,-1]),f_[:,::-1],a,0)
        for q in(-1,1):
            x=q*b*w*.68; s.band(s.axel(x,topp-2.5,x,q*2.,24),1.25,a+'*.92',1.,30); s.sparr(x,topp-1.8,1.5,1.5,METALL,1.9); s.knapp(x,topp-3.4,.75,METALL,3,1.5)
            for y in(2,6): s.st(*ell((q*s.runt(y,0)[10][0]+q*1.,y,1.),(.35,.7,.7),8,5),METALL,3)
    def forkl(s,a,bredd=11,topp=34.,ned=-7.,prick=0,ficka=1,ram=None):
        """förkläde med bröstlapp, band runt halsen och midjan"""
        w=s.w; s.platta([(-bredd*w,ned),(bredd*w,ned),(bredd*w,13),(7.4*w,16),(6.6*w,topp),(-6.6*w,topp),(-7.4*w,16),(-bredd*w,13)],a,.5,.35); s.skarp(13.5,1.,a+'*.9',.5,.55)
        for q in(-1,1): s.band(s.axel(q*6.2*w,topp-1,q*6.*w,q*3,36)[:-3],.8,a+'*.9',.5,14)
        if ficka: s.platta([(-5.4,9.6),(5.4,9.6),(5.2,1.2),(-5.2,1.2)],a+'*.88',.5,.95); s.st(*ror([(x,9.3,s.z(x,9.3)+1.75,.3) for x in np.linspace(-5.2,5.2,7)],0,5),ram or a+'*.7',0)
        for q in(-1,1): s.st(*ror([(q*.6,13.5,s.zb(0,13.5)-1.4,.7),(q*3.6,15.4,s.zb(3,15)-2.4,1.5),(q*5.4,13.2,s.zb(5,13)-1.6,.9),(q*1.,13.3,s.zb(0,13)-1.6,.5)],9,6,.35,(0,0,-1)),a+'*.95',0); s.st(*ror([(q*.5,13.2,s.zb(0,13)-1.4,.7),(q*2.,7,s.zb(2,7)-1.2,1.1),(q*2.8,1,s.zb(2.8,1)-1.,1.2)],6,5,.3,(0,0,-1)),a+'*.85',0)
    def halsduk(s,a,snibb=1,y=45.8):
        """snusnäsduk knuten om halsen"""
        C=[(math.sin(v)*9.,y+1.2-2.*max(0,math.cos(v)),-.6+math.cos(v)*9.,1.5+.3*math.sin(3*v)) for v in np.linspace(0,2*pi,25)]; C[-1]=C[0]; s.st(*ror(C,0,8,.8,runda=(0,0)),a,0)
        if snibb: s.platta([(-7.4,y-.4),(7.4,y-.4),(3.6,y-5.6),(0,y-9.4),(-3.6,y-5.6)],a+'*.94',.5,.7,2.)
        for q in(-1,1): s.st(*ror([(q*.4,y-.8,10.4,.6),(q*2.4,y-2.,11.2,1.2),(q*3.9,y-4.2,10.8,.1)],6,6,.4),a+'*1.08',0)
        s.st(*ell((0,y-.8,10.6),(1.3,1.1,1.),8,6),a+'*1.1',0); r=s.rng
        for i in range(12): v=r.uniform(-1.4,1.4); c=A([math.sin(v)*10.3,y+1.-2.*math.cos(v),-.6+math.cos(v)*10.4]); s.st(*ell(c,(.42,.42,.3),6,4),VITT,0)
    def balte(s,y=-4.5,a='p1',spanne='p2'): s.skarp(y,1.25,a,.3,.55,mt=3); s.sparr(0,y,1.9,1.5,spanne,1.25); s.st(*ror([(-.2,y,s.z(0,y)+1.3,.2),(1.8,y,s.z(1,y)+1.4,.2)],4,4),spanne,3)
    # ---- finkläder ----
    def parlor(s,r0=9.6,ned=4.4,n=38,a='#efe6d6',r=.72,y=47.,tva=0):
        """halsbandet ligger i en egen del: det går av"""
        for k in range(1+tva):
            for i in range(n):
                v=i/n*2*pi; R_=r0+k*.9; u=A([math.sin(v),0,math.cos(v)]); yy=y-(ned+k*3.)*max(0,math.cos(v))**1.5; c=A([0,yy,-.6])+u*R_; q,m=s.Y.nara(c); c=q+m*(r*.8) if math.cos(v)>-.2 else c; stycke('pl_'+s.k,*ell(c,(r,r,r),7,5),a,3,s=1.-.1*(i%2))
    def krage(s,a='p2',b=4.6,udd=.5,n=60,hal=1):
        """spetskrage på axlarna med uddar och hål"""
        R=[]
        for i,t in enumerate((0,.3,.65,1.)):
            rad=[]
            for v in np.arange(n)/n*2*pi: u=A([math.sin(v),0,math.cos(v)]); rr=7.9+(b+udd*math.sin(v*n/4))*t*(1+.15*math.cos(v)); c=A([0,49.5-4.6*t-2.*t*max(0,math.cos(v)),-.6])+u*rr*A([1.12,1,.95]); q,m=s.Y.nara(c); rad.append(q+m*.6 if t>.15 else c)
            R.append(rad)
        s.st(*vand(*varv([*R,[p-A([0,.5,0]) for p in R[-1]]]),c=(0,42,-.6)),a,0)
        if hal:
            for j in range(0,n,4): p=(A(R[2][j])+A(R[3][j]))/2; q,m=s.Y.nara(p); s.st(*ell(p+m*.1,(.55,.55,.55),6,4),a+'*.55',0)
    def brosch(s,x=-7.,y=36.,a=GULD): z=s.z(x,y)+.7; s.st(*ell((x,y,z),(1.5,1.9,.5),12,6),a,3); s.st(*ell((x,y,z+.45),(.95,1.25,.45),10,5),'#8c2f38',3); [s.st(*ell((x+math.cos(v)*1.5,y+math.sin(v)*1.9,z+.15),(.32,.32,.32),6,4),'#efe6d6',3) for v in np.arange(10)/10*2*pi]
    def fluga(s,a='p1',y=46.4):
        z=max(s.z(0,y),8.)+1.; s.st(*ell((0,y,z+.4),(1.15,1.3,1.),9,6),a+'*.85',0)
        for q in(-1,1): s.st(*ror([(q*.5,y,z+.1,.9),(q*2.6,y+.2,z+.1,1.7),(q*4.6,y+.1,z-.5,2.3)],6,8,.4,(0,0,1),(0,1)),a,0); s.st(*ror([(q*1.,y,z+.95,.2),(q*3.4,y+.3,z+.7,.2)],4,4),a+'*.6',0)
    def skjortbrost(s,a=VITT,y0=30,knappar=1):
        s.platta([(-4.6,47),(4.6,47),(3.2,38),(.4,y0),(-.4,y0),(-3.2,38)],a,.25,.1,2.)
        if knappar: [s.knapp(0,y,.45,'#cfc6b4',3,.5) for y in(42,38.4,34.8)]
    def krage_skjorta(s,a=VITT,y=47.5):
        for q in(-1,1): s.st(*ror([(q*6.8,y+1.6,1.5,1.3),(q*4.6,y+1.,6.4,1.7),(q*2.2,y-1.6,8.9,1.9),(q*3.,y-4.4,9.6,.3)],9,6,.35,(q*.3,.5,1),(0,0)),a,0)
    def slips(s,a='p1',b=1.9,ned=8.):
        K=[(0,46),(0,40),(0,30),(0,18),(0,ned)]; s.st(*ror([(x,y,s.z(x,y)+.95,r) for (x,y),r in zip(K,(1.15,1.3,b*.9,b*1.15,b*1.25))],12,6,.3,(0,0,1),(0,1)),a,0); s.st(*ror([(0,47.4,s.z(0,46)+.9,1.),(0,46,s.z(0,46)+1.5,1.6),(0,44.5,s.z(0,45)+1.2,1.1)],6,8,.7,(0,0,1)),a+'*1.12',0)
        for i in range(8): y=42-i*4.; z=s.z(0,y)+1.5; s.st(*ror([(-b*.95,y-.9,z-.15,.24),(0,y,z+.05,.26),(b*.95,y+.9,z-.15,.24)],4,4),'p2',0)
    def nasduk(s,a='p2',x=7.6,y=34.):
        z=s.z(x,y)+.6
        for i,(dx,l) in enumerate(((-1.7,2.1),(-.2,2.9),(1.3,2.3))): s.st(*ror([(x+dx,y-1.,z,1.),(x+dx*1.1,y+l*.5,z+.35,1.05),(x+dx*1.3,y+l,z+.1,.08)],5,6,.4),a,0,s=1-.1*(i%2))
    def klocka(s,a='p1',y=17.):
        C=[(x,y-2.8*math.sin(pi*(x+7.5)/8.5)-.0*x,s.z(x,y-2)+.9) for x in np.linspace(-7.5,1,15)]
        for i,c in enumerate(C): s.st(*ell(c,(.5,.34,.34) if i%2 else (.34,.5,.34),6,4),a,3)
        s.knapp(1,y,.7,a); s.st(*ror([(-10.,y+.5,s.z(-10,y)+.5,.4),(-6.,y+.5,s.z(-6,y)+.6,.4)],5,5),'coat*.5',0)
    def blomma(s,x=-7.4,y=37.5,a='#f2ece0',r=2.,blad=7,grona=1):
        """knapphålsblomma"""
        z=s.z(x,y)+.9
        if grona: [s.st(*ror([(x,y-.5,z,.3),(x+dx,y-2.4,z+.1,.7),(x+dx*1.7,y-4,z-.1,.08)],5,5,.35),'#4f7040',0) for dx in(-.9,.8)]
        for lag,k in((0,1.),(1,.62)):
            for i in range(blad): v=(i+.5*lag)/blad*2*pi; c,e=math.cos(v),math.sin(v); s.st(*ror([(x+c*r*.2,y+e*r*.2,z+.3+lag*.4,r*.2),(x+c*r*.65*k,y+e*r*.65*k,z+.7+lag*.5,r*.4*k),(x+c*r*k,y+e*r*k,z+.4+lag*.6,r*.1)],4,5,.4,(0,0,1),(0,0)),a,0,s=1-.16*(i%2)+.1*lag)
        s.st(*ell((x,y,z+1.2),(r*.26,)*3,7,5),'#e0b84a',0)
    def axelsjal(s,a='p1',frans='p2',ned=22.,knut=1):
        """sjal över axlarna, korsad på bröstet, med fransar"""
        n=34; R=[]
        for i,t in enumerate(np.linspace(0,1,6)):
            rad=[]
            for v in np.linspace(-2.62+1.0*0,2.62,n):
                v2=pi-v; u=A([math.sin(v2),0,math.cos(v2)]); bk=max(0,-math.cos(v2)); rr=8.6+t*(10+2*bk); c=A([0,49.6-t*(9+17*bk**2),-.6])+u*rr*A([1.15,1,.9]); q,m=s.Y.nara(c); e=q+m*(.95+.35*math.sin(v*6+t*2)*t); rad.append(e if t>.1 else c)
            R.append(rad)
        p,f=varv(R,False); c_=p[f].mean(1)-A([0,30,-1]); nn=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]); f=np.where(np.einsum('ij,ij->i',nn,c_)[:,None]<0,f[:,::-1],f); s.st(p,f,a,0); s.st(p-A([0,.0,0]),f[:,::-1],a+'*.6',0)
        for j in range(0,n): e=A(R[-1][j]); s.st(*ror([(*e,.34),(*(e+A([s.rng.normal(0,.3),-1.8,.1*np.sign(e[2])])),.3),(*(e+A([s.rng.normal(0,.5),-3.6,.0])),.06)],4,4),frans,0,s=s.rng.uniform(.75,1.05))
        for q in(-1,1): K=[(q*8.,46.,s.z(q*8,45)+1.),(q*5.,40,s.z(q*5,40)+1.2),(q*1.,34,s.z(0,34)+1.6),(-q*3.,27.5,s.z(-q*3,27)+1.2),(-q*4.,ned,s.z(-q*4,ned)+1.)]; s.st(*ror([(*k,r) for k,r in zip(K,(3.2,3.6,2.,2.8,2.6))],14,7,.3,(0,.1,1),(0,0)),a+('*1.05' if q>0 else '*.93'),0); [s.st(*ror([(-q*4.+dx,ned+.3,s.z(-q*4,ned)+1.,.3),(-q*4.+dx*1.1,ned-3.4,s.z(-q*4,ned)+1.,.06)],4,4),frans,0) for dx in np.linspace(-2.2,2.2,6)]
    def knapprad(s,x,ys,r=.6,a=GULD): [s.knapp(x,y,r,a) for y in ys]
    # ---- kjolen ----
    def kjol(s,y0=12.5,y1=-34.,vid=7.,veck_=12,djup=.9,a='p1',a2=None,fall=None,skarp=None,form='klocka',n=48,kant=None,rut=None,ut=.55):
        """kjolen är en egen del (kj_) som följer benen (KJOL i gfx.js). y0 midjan, y1 fållen, vid hur mycket vidare nertill. Vänd inåt vid fållen så att den har insida"""
        d='kj_'+s.k; h0=-5.; B0=s.nere(ut+.45,n); R=[];S=[]; ys=[*np.linspace(y0,h0,5),*np.linspace(h0,y1,8)[1:]]
        for y in ys:
            rad=[]; Q_=s.runtm(y,ut+.15,n) if y>=h0+.01 else None
            for j,v in enumerate(np.arange(n)/n*2*pi):
                u=A([math.sin(v),0,math.cos(v)]); t=max(0,(h0-y)/(h0-y1)); g={'klocka':t**1.15,'rak':t*.55,'puff':math.sin(min(1,t*1.25)*pi/2)}[form]; p=A(Q_[j]) if y>=h0+.01 else A(B0[j])
                if y<h0+6: p=p*(1-sm(h0+6,h0,y))+A(B0[j])*sm(h0+6,h0,y) if y>=h0 else p
                w=math.cos(v*veck_); am=djup*(.25+.75*t)*(sm(y0,y0-7,y)); e=(w if form!='rak' else np.sign(w)*abs(w)**.5)*am; q=p*A([1,0,1])+u*(vid*g+e); q[1]=y; q[2]+=.0; rad.append(q); S.append(1.-.34*max(0,-w)*min(1,am/.5))
            R.append(rad)
        p,f=vand(*varv(R),c=(0,0,1)); S=A(S); m=len(ys)
        def del_(i0,i1,a_): r=[R[i] for i in range(i0,i1+1)]; p_,f_=varv(r); nn=np.cross(p_[f_[:,1]]-p_[f_[:,0]],p_[f_[:,2]]-p_[f_[:,0]]); c=p_[f_].mean(1)-A([0,0,1]); f_=f_ if (nn[:,[0,2]]*c[:,[0,2]]).sum()>0 else f_[:,::-1]; stycke(d,p_,f_,a_,0,s=S[i0*n:(i1+1)*n])
        if kant: del_(0,m-2,a); del_(m-2,m-1,kant)
        elif fall: del_(0,m-3,a); del_(m-3,m-2,fall); del_(m-2,m-1,a)
        else: del_(0,m-1,a)
        iN=[[q*A([.95,1,.95])+A([0,dy,0]) for q in R[i]] for i,dy in((m-1,.1),(m-3,0),(m-5,0))]; r=[R[m-1],*iN]; p_,f_=varv(r); nn=np.cross(p_[f_[:,1]]-p_[f_[:,0]],p_[f_[:,2]]-p_[f_[:,0]]); c=p_[f_].mean(1)-A([0,0,1]); f_=f_ if (nn[:,[0,2]]*c[:,[0,2]]).sum()<0 else f_[:,::-1]; stycke(d,p_,f_,a+'*.45',0)
        q=[(*x,.45) for x in R[m-1]]; stycke(d,*ror(q+[q[0]],0,5,runda=(0,0)),(kant or a)+'*.9',0); s.R=R; s.ys=ys
        if skarp: s.skarp(y0-.2,1.3,skarp,ut,.7)
        return R
    def kjolforkl(s,R,a='p2',bred=.95,fall='p1',rand=1):
        """förkläde framtill som hör till kjolen, rör sig med den"""
        d='kj_'+s.k; n=len(R[0]); J=[j for j in range(-int(n*bred/6),int(n*bred/6)+1)]; L=[[A(r[j%n])*A([1,1,1])+A([math.sin(j/n*2*pi),0,math.cos(j/n*2*pi)])*.75 for j in J] for r in R[:-2]]; p,f=varv(L,False); nn=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]])[:,2].sum(); stycke(d,p,f if nn>0 else f[:,::-1],a,0)
        for i,e in((len(L)-1,0),(len(L)-2,0)) if rand else (): stycke(d,*ror([(*(q+A([0,.6,.15])),.42) for q in L[i]],0,4),fall,0)
        for e in(0,-1): stycke(d,*ror([(*r[e],.3) for r in L],0,4),fall if rand else a+'*.8',0)
def g(k): return Plagg(k)
# ================= LANDSFOLKET =================
s=g('bAlvar'); s.snickar(); s.halsduk('#a8332a',0)
s=g('bKnut'); s.hangslen('p1'); s.balte(-5.2,'p1*.8','p2'); s.halsduk('#8c3a2a')
s=g('bStig'); s.halsduk('p1'); s.platta([(6.2,33),(10.6,33),(10.4,27),(6.4,27)],'coat*.8',.5,.3); s.st(*ror([(7.,33,s.z(7,33)+1.1,.3),(7.1,36.4,s.z(7,35)+1.3,.3)],4,5),'#c9a14a',3); s.st(*ror([(8.6,33,s.z(8,33)+1.1,.3),(8.6,35.6,s.z(8,35)+1.2,.3)],4,5),'#c43a2a',3)
s=g('bJim'); s.snickar(topp=30.,b=8.2)
s=g('bFolke'); s.hangslen('p1',1.5)
s=g('bGustaf'); s.halsduk('p1'); s.klocka('p2',14.)
s=g('bTage'); s.skarp(-2.,1.2,'p1',.5,.6,mt=3); [s.st(*lada((x,-3.4,s.z(x,-3)+2.4),(2.7,3.,1.7),.25),'p1*1.5',3) for x in(-8.,8.)]; s.band(s.axel(7.6,2,2.,-9,2),1.2,'p1',.5,24); s.sparr(4.6,20,1.5,1.5,'p2',1.3)
s=g('bAdam'); s.halsduk('p1')
s=g('bUlla'); s.snickar(topp=32.); s.halsduk('#e0c870',0)
s=g('bFrida'); s.balte(-4.8)
s=g('bMy'); s.snickar(topp=31.,b=8.); [s.st(*ell((q*9.6,46.,4.5),(2.2,3.,3.),10,8),'#c98a2a',3) for q in(-1,1)]; s.st(*ror([(math.sin(v)*9.8,46.6-.6*math.cos(v),-.6+math.cos(v)*9.4,.55) for v in np.linspace(pi*.38,pi*1.62,17)],0,6),'#22252a',3)       # hörselkåpor om halsen
s=g('bHanna'); s.snickar(topp=32.)
s=g('bKarin'); R=s.kjol(13,-31,6.,14,1.,'p1',skarp='p1*.8'); s.forkl('p2',9.5,34.,8.,ficka=0); s.kjolforkl(R,'p2',1.,'p2*.75')
s=g('bLova'); R=s.kjol(13,-32,6.5,11,1.,'p1',kant='p1*.7',skarp='p2'); s.halsduk('p2*1.2',0); s.sparr(0,12.8,1.9,1.6,GULD,1.7)
s=g('bBirgit'); R=s.kjol(14,-31,5.,0,0.,'p1',a2='p2'); s.forkl('p2',10.,35.,7.,ram='#c8506a'); s.kjolforkl(R,'p2',1.,'#c8506a'); [s.st(*ell((x,y,s.z(x,y)+.95),(.75,.75,.3),7,4),'#c8506a',0) for x,y in((-4,30),(3.6,29),(0,25),(-3.6,20.5),(4,19.5))]
# fler från landet
s=g('bElof'); [s.band(s.axel(q*8.,-3,q*7.4,q*6.,-3),1.5,'p1',1.,40) for q in(-1,1)]; s.band([(-9,24,s.z(-9,24)),(0,24,s.z(0,24)),(9,24,s.z(9,24))],1.3,'p1*.9',1.1,16); s.sparr(0,24,1.9,1.7,METALL,2.)
s=g('bNisse'); s.snickar(topp=30.); s.knapp(5.4,27.,1.4,'#e0c24a',3,1.7)
s=g('bAlbin'); s.halsduk('p1',0); s.klocka('p2',13.)
s=g('bGunne'); s.hangslen('p1',1.7); s.sparr(-6.,10,1.9,1.5,'p2',1.9); s.sparr(6.,10,1.9,1.5,'p2',1.9)
s=g('bHarald'); s.halsduk('p1',1); s.platta([(-10.4,33),(-5.6,33),(-5.8,25.4),(-10.2,25.4)],'coat*.8',.5,.4); [s.st(*ror([(x,32,s.z(x,32)+1.1,.3),(x+.1,36.,s.z(x,35)+1.3,.34)],4,5),a,3) for x,a in((-9.2,'#c9a14a'),(-7.9,'#3f6a8a'),(-6.7,'#c43a2a'))]
s=g('bOve'); s.balte(-4.8,'p1','p2'); s.slips('p1',.6,24.); s.sparr(0,43.,1.3,1.2,'p2',1.5)
s=g('bMalte'); s.fluga('p1'); s.klocka('p2',15.)
s=g('bKurt'); s.skarp(-2.2,1.5,'p1*.7',.5,.7,mt=3); [s.st(*lada((x,-4.4,s.z(x,-3)+2.5),(2.9,3.6,1.8),.3),'#7a5432',3) for x in(-9.,8.6)]; [s.st(*ror([(x,-1.6,s.z(x,-2)+3.,.45),(x,3.4,s.z(x,3)+2.9,.6)],4,6),a,3) for x,a in((-10.,'#c43a2a'),(-8.,'#d9a22b'),(8.6,'#8a8d92'))]; s.sparr(0,-2.2,1.9,1.7,'p2',1.5)
s=g('bRagna'); R=s.kjol(13,-34,5.,13,1.,'p1',a2='p2'); s.forkl('p2',10.5,33.,7.,ram='p1'); s.kjolforkl(R,'p2',1.,'p1'); s.halsduk('p1*1.2',0)
s=g('bTilda'); s.snickar(topp=32.,b=8.); s.halsduk('#c45a5a',0)
s=g('bNora'); s.axelsjal('p1','p2',26.)
s=g('bSaga'); s.kjol(13,-33,7.,12,1.2,'p1',fall='p2',skarp='p2'); s.krage('p2',2.8,.6); s.parlor(9.6,7.,34,'#c98a3a',.7)
s=g('bEllen'); s.snickar(topp=31.,b=8.2); s.platta([(-2.6,3),(2.6,3),(2.6,-2.6),(-2.6,-2.6)],'#c45a7a',.5,1.6)
s=g('bDagny'); R=s.kjol(13,-33,5.5,10,.9,'p1',kant='p1*.7'); s.forkl('p2',9.6,34.,7.,ram='p1'); s.kjolforkl(R,'p2',.9,'p1*.9'); s.brosch(0,41.)
s=g('bIvar'); s.hangslen('p1',1.5,8.4); s.halsduk('#3a3f48',0)
s=g('bOlle'); s.snickar(topp=34.,b=9.); s.st(*ror([(3.,29,s.z(3,29)+1.6,.35),(3.2,34.6,s.z(3,34)+1.9,.35)],4,5),'#d9b13a',3)
s=g('bTorbjorn'); s.balte(-4.,'p1','p2'); s.halsduk('p1*1.3',1)
s=g('bHansolov'); s.slips('p1',2.2); s.krage_skjorta(); s.klocka('p2',14.)
s=g('bJerker'); s.band(s.axel(8.2,-2,-6.,-8.,-2),1.5,'p1',.9,40); s.sparr(-1.4,20,1.7,1.7,'p2',1.8); s.balte(-3.4,'p1','p2')
s=g('bGreta'); R=s.kjol(13,-34,7.,14,1.1,'p1',fall='p2'); s.forkl('p2',9.8,34.,7.,ram='p1'); s.kjolforkl(R,'p2',.9,'p1'); [s.blomma(x,y,a,1.3,6,0) for x,y,a in((-3.6,29,'#c43a4a'),(3.4,25,'#e0b84a'),(-2.,20,'#c45a7a'))]
s=g('bAsta'); s.snickar(topp=31.,b=9.)
s=g('bJenny'); s.balte(-3.8,'p1','p2'); s.parlor(9.4,5.,30,'#c9a14a',.5)
s=g('bViola'); s.kjol(13.5,-35,7.5,11,1.3,'p1',kant='p2',skarp='p2'); s.parlor(9.6,5.,30,'#e0b84a',.9,tva=1)
s=g('bTora'); s.halsduk('p1',1); s.band(s.axel(7.6,0,-6.4,-8.,0),1.3,'p1*.7',.9,40)
# grannarna
s=g('lNils'); s.halsduk('p1',0); s.band(s.axel(-7.6,0,6.4,8.,0),1.3,'p1*.5',.9,40)
s=g('lSven'); s.snickar(topp=29.); s.knapp(-5.4,26.,1.4,'p2',3,1.7)
s=g('lHasse'); s.hangslen('p1',1.6); s.balte(-4.,'p1*.8','p2')
s=g('lBirger'); s.slips('p1',1.9); s.krage_skjorta(); s.klocka('p2',14.)
s=g('lGerd'); R=s.kjol(13,-33,6.,12,1.,'p1'); s.forkl('p2',10.,35.,7.,ram='p1'); s.kjolforkl(R,'p2',1.,'p1'); s.brosch(0,41.)
s=g('lArvid'); s.balte(-4.4,'p1','p2'); s.halsduk('#a8442a',0)
s=g('lInga'); s.kjol(13,-34,4.,10,.8,'p1',kant='p1*.7'); s.axelsjal('p2','p1',27.)
s=g('lKarl'); s.snickar(topp=32.); s.halsduk('#8a7a4a',0)
s=g('lSolveig'); R=s.kjol(13,-33,6.5,13,1.1,'p1',fall='p2'); s.forkl('p2',10.,33.,7.,ram='p1'); s.kjolforkl(R,'p2',1.,'p1*.9'); s.krage('p2',2.8,.6)
# ================= KYRKFOLKET =================
s=g('sAgda'); s.kjol(13,-31,4.,0,0.,'p1',kant='p1*1.25',skarp='p1*.75'); s.krage('p2',5.2,.7); s.brosch(0,40.6); s.parlor(9.,1.,40); s.knapprad(0,(34,29,24,19),.6,'#efe6d6')
s=g('sRut'); s.kjol(13,-36,2.5,0,0.,'p1',skarp='p1*1.6'); s.krage('p2',3.,.0,60,0); s.parlor(9.4,8.,46,tva=1); s.brosch(-7.4,35,METALL)
s=g('sElin'); s.kjol(14,-32,6.5,13,1.2,'p1',kant='p2',skarp='p2'); s.krage('p2',4.,.9); s.st(*ror([(0,13.8,s.z(0,13.8)+1.4,.8),(3.4,15.8,s.z(3,15)+2.,1.7),(5.4,13.4,s.z(5,13)+1.6,1.),(.6,13.6,s.z(0,13)+1.7,.5)],9,6,.35,(0,0,1)),'p2',0); s.st(*ror([(0,13.8,s.z(0,13.8)+1.4,.8),(-3.4,15.8,s.z(3,15)+2.,1.7),(-5.4,13.4,s.z(5,13)+1.6,1.),(-.6,13.6,s.z(0,13)+1.7,.5)],9,6,.35,(0,0,1)),'p2',0)
s=g('sMargit'); s.kjol(13,-30,5.,9,.8,'p1',skarp='p2'); s.sparr(0,12.8,2.2,1.8,GULD,1.7); s.parlor(9.6,6.,36,'#e8c66a',.85); s.blomma(-7.6,37.,'#e8c66a',2.5); s.krage('p1*1.3',3.6,0.,60,0)
s=g('sSara'); R=s.kjol(13,-32,6.,0,0.,'p1',fall='p2'); s.platta([(-7.,11),(7.,11),(6.,27),(3.6,31.5),(0,30),(-3.6,31.5),(-6.,27)],'p1',.6,.35); [s.band(s.axel(q*7.,26,q*5.,q*5.,14),1.5,'p1',1.,36) for q in(-1,1)]; [s.st(*ror([(-2.2,y,s.z(-2,y)+1.2,.22),(2.2,y+2.4,s.z(2,y+2)+1.2,.22)],5,4),'p2',0) for y in(14,17.5,21,24.5)]; [s.st(*ror([(2.2,y,s.z(2,y)+1.25,.22),(-2.2,y+2.4,s.z(-2,y+2)+1.25,.22)],5,4),'p2',0) for y in(14,17.5,21,24.5)]; s.krage('p2',2.6,.5); s.brosch(0,41.5)
s=g('sAmina'); s.kjol(14,-36,8.,10,1.3,'p1',kant='p2',fall=None,skarp='p2'); s.axelsjal('p2','p1'); s.parlor(9.6,4.,30,'#7a2f22',.95)
s=g('sGunvor'); s.kjol(-2.,-26,1.,0,0.,'p1',ut=-.9,form='rak'); s.parlor(9.4,3.,40); s.blomma(-8.,37.,'#f2e9dc',2.3); s.st(*lada((8.6,9.8,s.z(8.6,9.8)+.8),(3.,.45,.4),.3),'p2',0); s.st(*lada((-8.6,9.8,s.z(-8.6,9.8)+.8),(3.,.45,.4),.3),'p2',0)
s=g('sIngrid'); R=s.kjol(13,-34,8.,16,1.2,'p1',fall='#a83a30'); s.platta([(-7.4,12),(7.4,12),(8.,26),(6.4,35),(3.,29),(0,26.),(-3.,29),(-6.4,35),(-8.,26)],'#a83a30',.7,.35); [s.band(s.axel(q*7.6,30,q*7.,q*6.,14),1.9,'#a83a30',1.,36) for q in(-1,1)]; s.skarp(12.6,1.3,'p1',.9,.6); s.kjolforkl(R,'p2',.9,'#a83a30'); [s.knapp(q*2.6,y,.7,METALL,3,1.5) for q in(-1,1) for y in(15,19,23)]; [s.st(*ror([(-2.6,y,s.z(-2,y)+1.7,.16),(2.6,y+4,s.z(2,y+4)+1.7,.16)],5,4),METALL,3) for y in(15,19)]; s.brosch(0,42.,METALL)
s=g('sAlgot'); s.klocka('p1',16.); s.blomma(-7.6,37.5,'#f0e8d8',1.8); s.fluga('#5a2a30')
s=g('sTorsten'); s.klocka('p1',16.); s.nasduk('p2'); s.blomma(-8.2,37.5,'#b03a3a',2.)
s=g('sEskil'); s.fluga('p1'); s.nasduk('p2')
s=g('sBernt'); s.fluga('p1'); s.nasduk('p1'); s.platta([(-4.4,38),(0,30),(4.4,38),(3.6,24),(0,20.5),(-3.6,24)],'p1*.62',.3,.2); s.knapprad(0,(28,25,22),.55)
s=g('sHugo'); s.blomma(-8.,38.,'p1',2.2); s.nasduk('p1')
s=g('sJonas'); s.slips('p1'); s.krage_skjorta(); s.klocka(GULD,15.)
s=g('sOlof'); s.blomma(-7.8,38.,'p1',2.1); s.nasduk('p2')
