# Kroppen och kläderna: en form per plagg och byxa, gjord efter förebilderna i KITREF (folkform.js: bredd 1, mage 2). Spelet töjer den efter varje figurs mått.
# Måtten på slag, fickor, dragkedjor och muddar är desamma som i malaPlagg() i figur.js, så att den målade bilden hamnar rätt på formen.
FARG.update(coat=hx('#808080'),skin=hx('#d8a88c'),leg=hx('#404040'),hair=hx('#4a3a2c'),sko=hx('#3b2f28'),vest=hx('#b07c38'),vest2=hx('#55331a'),lapp=hx('#4a3626'))
VIT='#ddd5c7'; MORK='coat*.45'
BK={k:{n:(A(v['p'],float).reshape(-1,3),A(v['i']).reshape(-1,3)) for n,v in d.items()} for k,d in(('bal',BAS['bal']),*((('arm',n),d) for n,d in BAS['arm'].items()),*((('ben',n),d) for n,d in BAS['ben'].items()))}
# ================= Roffes händer och kängor, i allas färger =================
def ur_roffe(fran,till,par):
    """kör ett avsnitt ur verktyg/blender/roffe.py. Färgerna där är fasta: här letas den upp i paletten (par) som ligger närmast"""
    s=open(os.path.join(HAR,'../blender/roffe.py'),encoding='utf-8').read(); i=s.index(fran); j=s.index(till) if till else len(s); D2={}
    HUD=FARG['skin']; ns=dict(globals(),HUD=HUD,DEL=D2,SKO=FARG['sko'],TA=hx('#75604a'),SULA=hx('#5d4c3c'),SNORE=hx('#a58d68'),NAG=mix(HUD,A([1,.88,.8]),.38),JEANS=hx('#2d3038'),W=1)
    def st(d,P,F,farg,mt):
        P=A(P,float); c=A(np.broadcast_to(farg(P) if callable(farg) else A(farg,float),(len(P),3))); D2.setdefault(d,[]).append((P,A(F),c,mt))
    import re; kod=re.sub(r"(?m)^exec\(compile\(open\(f'\{HAR\}/monahand.*$","hand('ha','opp')",s[i:j])               # Roffes egen vilande hand (monahand.py) är bara hans
    ns['stycke']=st; exec(compile(kod,'blender/roffe.py','exec'),ns)
    for d,L in D2.items():
        if d not in('ha','fi','pe','kn','bo'): continue                                      # Roffes strumpa och annat som bara är hans
        for P,F,c,mt in L:
            bast=None
            for a,b in par:
                M=np.c_[farg_(a),farg_(b)] if a!=b else farg_(a)[:,None]; q=np.maximum(np.linalg.lstsq(M,c.T,rcond=None)[0].T,0); e=np.abs(q@M.T-c).max()+(.004 if a!=b else 0)
                if bast is None or e<bast[0]: bast=(e,a,b,q)
            e,a,b,q=bast; s_=q.sum(1); stycke(d,P,F,a,mt,b,q[:,1]/np.maximum(s_,1e-6) if a!=b else 0,s_)
            if e>.03: print('  färg som inte passar paletten',d,round(float(e),3))
ur_roffe('# ================= HÄNDERNA','# ================= JEANSEN',[('skin','skin*.97,.72,.66'),('skin','#ffe0cc')])
# tåhättan följer kängans färg (sko), bara lite mer nött: med en fast färg såg alla ut att ha samma skor
ur_roffe('# ================= KÄNGORNA',None,[('sko','sko'),('#75604a','#75604a'),('#5d4c3c','#5d4c3c'),('#a58d68','#a58d68'),('#807357','#807357')])
DEL['kanga']=DEL.pop('bo')
for s in DEL['kanga']:
    s['P']=s['P']*A([.9,1,.94])
    for k in 'ab':
        if s[k]=='#75604a': s[k]='sko*1.22,1.2,1.14'
# ================= BÅLEN =================
def ribb(d,ringar,a,n,djup=.3,mork=.62,mt=0,tagg=0):
    """ringar av (punkter, utåt, hur mycket ribba). n ribbor, tre punkter per ribba"""
    R=[];S=[];m=n*3
    for r in ringar:
        rad=[]
        for i in range(m): p,nn,am=r(i/m*2*pi); rad.append(p+nn*(djup*(1,1,-1)[i%3]*am)); S.append(mork if i%3==2 and am>.4 else 1.06)
        R.append(rad)
    p,f=vand(*varv(R)); stycke(d,p,f,a,mt,s=S,tagg=tagg)
def ring_(Y,c,y,ut,am=0,yy=None,lim=None):
    def r(a):
        n=A([math.sin(a),0,math.cos(a)]); p=Y.runt(c,a,y(a) if callable(y) else y); q=p+n*ut
        if yy is not None: q[1]=yy
        return q,n,am
    return r
def rad_(r,n=48): return [r(i/n*2*pi)[0] for i in range(n)]
def halsrad(r,y,a0,a1,n,c=(0,-.6),ox=1.):
    """en rad punkter runt halsen från vinkeln a0 till a1. r och y: tal eller funktion av vinkeln"""
    f=lambda v,a:v(a) if callable(v) else v
    return [(c[0]+math.sin(a)*f(r,a)*ox,f(y,a),c[1]+math.cos(a)*f(r,a)) for a in np.linspace(a0,a1,n)]
def pa_axeln(Y,rad,ut=.35):
    """lägger punkterna på kroppen: aldrig i den, och aldrig ut i luften bakom nacken"""
    R=[]
    for x,y,z in rad:
        for k in range(14):
            h=Y.ra((x,80,z),(0,-1,0))
            if z>2 or h is not None and h[1]>y-2.2: break
            x*=.965; z=-.6+(z+.6)*.965
        R.append((x,max(y,h[1]+ut) if h is not None else y,z))
    return R
def krage(d,rader,a,mt=0,s=1.,tagg=0):
    """en krage av rader (öppen fram). Raderna går insida, kant, utsida"""
    p,f=varv(rader,False); m=len(rader[0]); k=len(rader); mitt=A(rader).reshape(k,m,3)
    F2=[]                                                                                 # ändarna fylls
    for e in(0,m-1):
        q=[i*m+e for i in range(k)]; F2+=[[q[0],q[i],q[i+1]] if e else [q[0],q[i+1],q[i]] for i in range(1,k-1)]
    f=np.vstack([f,F2]); p,f=vand(p,f,None); stycke(d,p,f,a,mt,s=s,tagg=tagg)
def knapp(d,x,y,Y,r,a,tagg=0,mt=3):
    z=Y.fram(x,y)
    if z is not None: p,f=ell((x,y,z+.25),(r,r,.42),10,6); stycke(d,p,f,a,mt,tagg=tagg)
def hals_yta(Y,x,z): h=Y.ra((x,80,z),(0,-1,0)); return h[1] if h is not None else 40.
# ärmhål och rygg: veck som går från armhålan, in över bröstet och runt ryggen. (vinkel, höjd)
def V_(Y,L): return [Y.runt((0,1),v,y) for v,y in L]
ARMV=[([(1.2,39),(.95,34.5),(.62,31)],.95,.75),([(1.35,33),(1.1,28),(.8,24.5)],1.,.7),([(1.95,40),(2.3,35),(2.6,32)],1.,.8),([(1.85,32),(2.2,27),(2.6,25)],1.1,.8)]
MIDV=[([(1.8,20),(2.2,16),(2.7,15.5)],1.,.75),([(1.1,14),(1.4,10.5),(1.9,11)],.9,.7),([(1.75,9),(2.2,7.4),(2.8,8.6)],.95,.75),([(.75,9),(1.0,6.6),(1.35,7.2)],.8,.55)]
def bal(ty):
    d='bal_'+ty; P,F=BK['bal'][ty]; Y0=Yta(P,F); N=normaler(P,F); e=np.zeros(len(P)); sv,lng,su,gm=ty in('sweat','tee'),ty=='long',ty=='suit',ty in('sweat','tee','vest')
    k={'suit':.4,'dun':.35,'vest':.7,'long':.7}.get(ty,.8)
    for q in(-1,1):
        for L,b,dj in ARMV+MIDV: e+=veck(P,V_(Y0,[(q*v,y) for v,y in L]),b,dj*k)
        e+=bula(P,Y0.runt((0,1),q*2.55,36),(6,5,5),.5)+bula(P,Y0.runt((0,1),q*.5,33),(5,5,5),.35*(1 if not su else .4))
    e+=veck(P,V_(Y0,[(3.14,42),(3.1,33),(3.14,22),(3.18,14)]),1.4,.8*k)
    if lng:                                                                               # kjolen på rocken: långa veck nedåt
        for a in(.55,1.2,1.8,2.45,-.7,-1.3,-1.9,-2.6,3.14): e+=veck(P,V_(Y0,[(a,9),(a*1.03,-6),(a*1.02,-24)]),1.5,1.1)
    if ty=='dun':                                                                         # kanalerna: luften buktar ut mellan sömmarna
        y=P[:,1]; e+=np.where((y>3)&(y<46),np.sqrt(np.abs(np.sin((y-4)/6.4*pi)))*1.9-1.3,0)
    fram=(P[:,2]>4)&(np.abs(P[:,0])<9); e=np.where(fram,np.minimum(e,.15)*.5 if ty!='dun' else e,e)   # framsidan är målad: håll den jämn
    P=P+N*e[:,None]
    ned={'suit':-7.4,'long':-25.2,'blixt':.6,'huva':.6,'dun':-1.2,'shirt':-5.2,'vest':-4.2,'sweat':-.2,'tee':-5.4}[ty]
    if su or ty in('shirt','tee','vest'): u=sm(7,ned,P[:,1])*(1 if su else .55); P[:,0]*=1+.15*u; P[:,2]*=1+.26*u                           # kavajens skört
    if lng:                                                                               # rocken vidgar sig nedåt
        u=sm(10,-26,P[:,1]); P[:,0]*=1+.06*u; P[:,2]*=1+.1*u
    pk,fk=snitt(P,F,(0,ned,0),(0,1,0)); bar_=ty in('tee','vest')
    if not bar_: pk,fk=snitt(pk,fk,(0,46.2,0),(0,-1,0))
    Y=Yta(pk,fk)
    halsen=pk[:,1]>45.5
    def gles(p,f,n): return glesa(p,f,n,np.clip(.25+np.abs(mjuka(p,f,5)-p).max(1)*1.6,0,1))
    bar=lambda p:((p[:,1]>48.4)|((p[:,2]>1)&(p[:,1]>39.5)&(np.abs(p[:,0])<(p[:,1]-39)*.52))).astype(float)   # halsen är bar
    if ty=='vest':                                                                        # västen täcker skjortan: de är var sitt stycke, delade rakt
        mitt=snitt(*snitt(pk,fk,(13.9,0,0),(-1,0,0)),(-13.9,0,0),(1,0,0)); delar=[(mitt,'vest',900)]
        for q in(-1,1):
            sida=snitt(pk,fk,(q*13.9,0,0),(q,0,0)); delar+=[(snitt(*sida,(0,28.5,0),(0,-1,0)),'vest',260),(snitt(*sida,(0,28.5,0),(0,1,0)),'coat',200)]
        L=[]
        for(p,f),a,n in delar: p,f=gles(p,f,n); L.append((p,f)); stycke(d,p,f,a,0,'skin' if a=='vest' else None,bar(p) if a=='vest' else 0)
        p,f=ihop(L)
    else:
        p,f=gles(pk,fk,2000 if ty in('dun','long') else 1500)
        if ty=='tee': stycke(d,p,f,'coat',0,'skin',bar(p))
        else: stycke(d,p,f,'coat')
    if not bar_:
        Y=Yta(p,f); g=vand(*varv([halsrad(2.,45.,0,2*pi*23/24,24),halsrad(5.,44.9,0,2*pi*23/24,24),[Y.runt((0,-1),a,44.4)*A([.95,1,.93]) for a in np.arange(24)/24*2*pi]]),c=(0,0,0)); stycke(d,*g,VIT if su else 'coat',0,s=.55 if su else .4); p,f=ihop([(p,f),g])
    Y=Yta(p,f)                                                                            # allt som sitter på mäts mot den färdiga ytan
    # höfterna under plagget, i byxans färg
    if not lng:
        q,g=snitt(BK['bal'][ty][0]*A([.93,1,.93]),F,(0,ned+(.3 if ty in('blixt','huva','sweat') else 2.5),0),(0,-1,0)); q,g=glesa(q,g,240); stycke(d,q,g,'leg',4,s=.92)
    R=lambda y,ut,am=0,yy=None:ring_(Y,(0,1),y,ut,am,yy)
    # ---- nederkanten
    if ty in('blixt','huva','sweat'):
        y0=3.3 if ty!='sweat' else 2.4; ribb(d,[R(y0+.9,-.9),R(y0+.5,.75,.4),R(y0-.6,.6,1),R(max(y0-3.,ned+.2),.2,1,y0-3.4),R(max(y0-5.2,ned+.3),-.1,1,y0-5.6),R(max(y0-6,ned+.3),-.8,.4,y0-6.4),R(max(y0-6,ned+.3),-3.5,0,y0-6)],'coat*.72' if ty!='sweat' else 'coat*.9',30,.26)
    else:
        ut=.8 if ty!='dun' else 1.1; bo=ned-.5; rr=[rad_(R(ned+2.6,-.25)),rad_(R(ned+2.3,ut*.75)),rad_(R(ned+.9,ut,0)),rad_(R(ned+.2,ut,0,bo)),rad_(R(ned+.2,ut*.3,0,bo-.25)),rad_(R(ned+.2,-2.2,0,bo+.4))]
        if lng: rr=[rad_(R(ned+2.4,-.3)),rad_(R(ned+2.1,ut*.8)),rad_(R(ned+.2,ut,0,bo)),rad_(R(ned+.2,-.6,0,bo)),rad_(R(ned+.2,-3,0,bo+4))]
        p,f=vand(*varv(rr)); m=len(rr)*48; stycke(d,p,f,'vest*.8' if ty=='vest' else 'coat*.92',0,s=[.45 if i>=m-48 else 1. for i in range(m)])
    # ---- det som sitter fram och runt halsen
    fr=lambda x,y:Y.fram(x,y)
    if su:
        for q in(-1,1):
            p,f=platta([(q*7.3,49.4),(q*10,42.6),(q*7,41.4),(q*9.5,39.4),(q*5.2,30),(q*.5,20.4),(q*2.6,30),(q*5.2,42)],fr,.5); stycke(d,p,f,'coat*1.06')
            p,f=platta([(q*5.1,10),(q*10.9,10),(q*10.9,7.5),(q*5.1,7.5)],fr,.45,.1); stycke(d,p,f,'coat')
        kn=lambda a:min(a,2*pi-a)
        krage(d,[halsrad(7.0,lambda a:46,.75,2*pi-.75,26),halsrad(7.3,lambda a:49.9+.5*sm(1,2.4,kn(a)),.75,2*pi-.75,26),halsrad(8.1,lambda a:50.1+.5*sm(1,2.4,kn(a)),.75,2*pi-.75,26),pa_axeln(Y,halsrad(lambda a:9.5+.5*sm(1,2.6,kn(a)),lambda a:45.6-.6*sm(1,2.6,kn(a)),.75,2*pi-.75,26),.7),pa_axeln(Y,halsrad(8.4,44.6,.75,2*pi-.75,26),.1)],'coat*1.06')
        skjortkrage(Y,d,VIT,6.5,50.6)
        for y in(17.6,11.2): knapp(d,-1,y,Y,.85,'coat*.4')
        p,f=ror([(0,48.2,5.6,1.0),(0,46.9,7.1,1.75),(0,45.3,7.5,1.15)],6,8,.75,(0,0,1)); stycke(d,p,f,'slips*1.1')      # slipsknuten
    elif lng:
        for q in(-1,1):
            p,f=platta([(q*7.3,50.4),(q*10.8,42.6),(q*7.8,41.4),(q*10.3,39.4),(q*6,34),(q*.15,30),(q*1.2,35),(q*4.4,44)],fr,.6); stycke(d,p,f,'coat*1.06',tagg=1)
            p,f=platta([(q*.2,46.6),(q*8.4,50.4),(q*8.2,42.4),(q*3.6,41.6)],fr,.6); stycke(d,p,f,'coat*1.06',tagg=2)
            p,f=platta([(q*4.4,5),(q*11.2,5),(q*11.2,2.1),(q*4.4,2.1)],fr,.5,.1); stycke(d,p,f,'coat')
            for y in(27,20.5): knapp(d,q*3.7-.4,y,Y,1.,'coat*.35',1)
        for i in range(5): knapp(d,-.3,42-i*6.6,Y,1.05,'coat*.35',2)
        kn=lambda a:min(a,2*pi-a)
        krage(d,[halsrad(7.6,45,.62,2*pi-.62,28),halsrad(8.0,lambda a:51.2+.8*sm(1,2.4,kn(a)),.62,2*pi-.62,28),halsrad(9.0,lambda a:51.4+.8*sm(1,2.4,kn(a)),.62,2*pi-.62,28),pa_axeln(Y,halsrad(lambda a:11+.5*sm(1,2.6,kn(a)),lambda a:45.2-1.2*sm(1,2.6,kn(a)),.62,2*pi-.62,28),.7),pa_axeln(Y,halsrad(9.,44.2,.62,2*pi-.62,28),.1)],'coat*1.06')
        rr=[rad_(ring_(Y,(0,1),y,ut)) for y,ut in((13.2,-.3),(13.3,.75),(15.5,.95),(17.7,.75),(17.8,-.3))]; p,f=vand(*varv(rr)); stycke(d,p,f,'coat*.72')
        z=Y.fram(0,15.5)+1.2; S_=[(-2.3,13.1,z),(2.3,13.1,z),(2.3,17.9,z),(-2.3,17.9,z),(-2.3,13.1,z)]
        for a,b in zip(S_,S_[1:]): p,f=ror([(*a,.42),(*b,.42)],0,6); stycke(d,p,f,'#c2a15a',3)
    elif ty in('blixt','dun'):
        pu=ty=='dun'; op=lambda y:.55+(y-44)*.2; a0=.16; h=5.6 if not pu else 6.6; r0=8. if not pu else 8.3; kn=lambda a:min(a,2*pi-a); n=34
        def rd(r,y): return halsrad(lambda a:r*(1+.02*math.cos(a)),lambda a:y-1.3*math.exp(-(kn(a)/.7)**2)*(y>47),a0,2*pi-a0,n)
        if pu: L=[rd(7.2,45),rd(7.3,51.6),rd(8.,52.6),rd(9.3,52.3),rd(10.1,50.9),rd(9.6,49.5),rd(9.1,48.9),rd(10.3,47.6),rd(10.5,46),rd(9.2,44.3)]
        else: L=[rd(7.3,45),rd(7.5,50.3),rd(7.9,51),rd(8.6,50.8),rd(8.9,49.8),rd(9.1,46.5),rd(9.3,43.6)]
        L[-1]=pa_axeln(Y,L[-1],.2); L[-2]=pa_axeln(Y,L[-2],.6); krage(d,L,'coat*.95' if pu else 'coat*.62')
        for q in(-1,1):                                                                    # dragkedjans kanter och fickornas blixtlås
            K=[(q*1.2,y,(Y.fram(q*1.2,y) or 5)+.12,.3) for y in np.linspace(4,44.5,12)]; stycke(d,*ror(K,0,5),'coat*.5',tagg=4)
        z=Y.fram(0,44)+.5; p,f=ror([(0,45.2,z,.42),(0,43.4,z+.5,.5),(.1,41.4,z+.4,.34)],5,6,.5,(0,0,1)); stycke(d,p,f,'#c9c5ba',3,tagg=4)
    elif ty=='huva':
        K=[];U=[]
        for a in np.linspace(.3,2*pi-.3,21):
            b=min(a,2*pi-a); g=float(sm(.3,2.3,b)); K.append((math.sin(a)*(8.5+1.2*g),46.2+2.6*g,-.8+math.cos(a)*(8.6+1.6*g),1.35+1.9*g))
        p,f=ror(K,0,10,.8,(0,1,0)); stycke(d,p,f,'coat*.9')                              # huvans kant, tjockare bakåt
        p,f=voxel([ell((0,45.5,-10.2),(8.6,5.4,4.8)),ell((0,39.5,-10.4),(6.6,6.6,3.3)),ell((0,35.5,-9.6),(3.6,4.4,2.4))],.7,8); e=veck(p,[(-7,46,-13),(0,41,-14),(7,46,-13)],1.,.8)+veck(p,[(-5,41,-13),(0,36.5,-13.4),(5,41,-13)],.9,.6); p,f=glesa(p+normaler(p,f)*e[:,None],f,420); stycke(d,p,f,'coat*.9')
        for q in(-1,1):
            p,f=platta([(q*1.8,18.8),(q*7,18.8),(q*11.8,8.6),(q*11.8,4.6),(q*1.8,4.6)],fr,.45,.1); stycke(d,p,f,'coat*.9')
            K=[(q*x,y,(Y.fram(q*x,y) or 5)+.45,r) for x,y,r in((2.8,45.5,.4),(2.95,40,.4),(3.1,35,.42),(3.05,33,.6))]; stycke(d,*ror(K,8,6),'#ded6c6')
    elif ty=='sweat':
        K=halsrad(8.7,lambda a:47.6-2.2*math.exp(-(min(a,2*pi-a)/.9)**2),0,2*pi*35/36,36); p,f=ror([(*q,1.25) for q in K+[K[0],K[1]]],0,7,1.,runda=(0,0)); stycke(d,p,f,'coat*.75')
    elif ty=='tee':                                                                       # v-ringad: en vikt kant
        K=[(0,38.9,0,.62),(4.1,45.7,0,.62),(7.6,50.4,0,.62)]; L=[]
        for x,y,_,r in kurva(K,9): L.append((x,y,(Y.fram(x,y) or 4)+.1,r))
        B=[(8.5,51.,1,.7),(8.7,51.4,-2.5,.7),(6.3,50.9,-6.7,.7),(0,50.5,-8.6,.7)]; V1=L+B; V2=[(-x,y,z,r) for x,y,z,r in V1[::-1]][1:-1]; R_=[(*pa_axeln(Y,[q[:3]],.4)[0],q[3]) if q[2]<2 else q for q in V1+V2]
        C=kurva(R_+[R_[0]],46); NN=[Y.nara(c[:3]) for c in C]; C[:,:3]=[q+n*.5 for q,n in NN]; C[-1]=C[0]; p,f=ror(C,0,6,.7,A([n for _,n in NN]),runda=(0,0)); stycke(d,p,f,'coat*.78')
    elif ty=='shirt':
        skjortkrage(Y,d,'coat*1.05',7.3,50.2,oppen=1)
        p,f=platta([(-1.5,46.4),(1.5,46.4),(1.5,-4.8),(-1.5,-4.8)],fr,.35,.05,2.6); stycke(d,p,f,'coat*.95')
        for y in np.arange(40,-3,-7.2): knapp(d,0,y,Y,.72,'#d9d0bd')
        for q in(-1,1):
            p,f=platta([(q*4.6,34.5),(q*11,34.5),(q*11,27.6),(q*7.8,26.2),(q*4.6,27.6)],fr,.35,.05); stycke(d,p,f,'coat'); p,f=platta([(q*4.3,35.2),(q*11.3,35.2),(q*11.3,33),(q*7.8,31.8),(q*4.3,33)],fr,.45,.3); stycke(d,p,f,'coat*1.04'); knapp(d,q*7.8,32.9,Y,.55,'#d9d0bd')
    if ty=='vest':                                                                        # Börjes skjortkrage, västens kanter och knappar
        for q in(-1,1):
            p,f=platta([(q*.3,35),(q*6.,51),(q*10.4,48.4),(q*6.6,38.6)],fr,.55,.35); stycke(d,p,f,'coat*1.12')
            K=[(q*((y-25)*.36+.5),y,(Y.fram(q*((y-25)*.36+.5),y) or 4)+.25,.6) for y in np.linspace(24.2,48,11)]; stycke(d,*ror(K,0,6,.7,(0,0,1)),'vest2')
            for s_ in(1,-1):
                K=[]
                for y in np.linspace(28.6,47,10):
                    x=13.9+.3*math.sin((y-28)/19*pi)*-3; h=Y.ra((q*x,y,60*s_),(0,0,-s_),90); K.append((q*x,y,(h[2] if h is not None else 0)+.3*s_,.62))
                stycke(d,*ror(K,0,6,.7,(0,0,1)),'vest2')
            p,f=platta([(q*5.4,12.6),(q*12.6,12.6),(q*12.6,10.9),(q*5.4,10.9)],fr,.3,.05); stycke(d,p,f,'vest2')
        for y in(20.5,14,7.5): knapp(d,-.2,y,Y,1.1,'#2a1a10')
        kn=lambda a:min(a,2*pi-a); krage(d,[halsrad(7.4,45,.8,2*pi-.8,22),halsrad(7.7,lambda a:50.2+.6*sm(1,2.4,kn(a)),.8,2*pi-.8,22),halsrad(8.6,lambda a:50.3+.6*sm(1,2.4,kn(a)),.8,2*pi-.8,22),pa_axeln(Y,halsrad(10.2,45.6,.8,2*pi-.8,22),.7),pa_axeln(Y,halsrad(8.6,44.6,.8,2*pi-.8,22),.1)],'coat*1.12')
    return Y
def skjortkrage(Y,d,a,r,y,oppen=0):
    """stå och vikt krage med två snibbar"""
    kn=lambda v:min(v,2*pi-v); a0=.34+.2*oppen; n=30; f_=lambda v,a,b:float(a+(b-a)*sm(.35,1.5,kn(v)))
    krage(d,[halsrad(r-.3,44.5,a0,2*pi-a0,n),halsrad(r,lambda v:y-f_(v,1.7,0),a0,2*pi-a0,n),halsrad(r+.55,lambda v:y+.05-f_(v,1.7,0),a0,2*pi-a0,n),
      pa_axeln(Y,halsrad(lambda v:f_(v,r+4.1,r+(1.7 if oppen else .75)),lambda v:f_(v,43.9-.8*oppen,46.2),a0+.06,2*pi-a0-.06,n,ox=.92),.8),pa_axeln(Y,halsrad(lambda v:f_(v,r+3.3,r+(.8 if oppen else .1)),lambda v:f_(v,43.7-.8*oppen,45.6),a0+.06,2*pi-a0-.06,n,ox=.9),.15)],a)
for ty in BAS['bal']: bal(ty)
# ================= ÄRMARNA (överarm 24.6, underarm 21) =================
def cyl(Y,v,y): return Y.runt((0,0),v,y)
def rund(y,r,am=0): return lambda a:(A([math.sin(a)*r,y,math.cos(a)*r]),A([math.sin(a),0,math.cos(a)]),am)
UPV=[([(-1.5,-9),(-.6,-11.5),(.4,-12)],1.,.6),([(1.7,-13),(2.6,-15),(3.5,-14)],1.,.65),([(-1.2,-18),(-.2,-20),(1.1,-18.8)],.85,.95),([(-1.5,-22.6),(0,-23.4),(1.5,-21.9)],.85,1.),([(1.9,-20.5),(2.9,-22.5),(3.9,-21)],1.,.6)]
FOV=[([(-1.3,1),(-.1,.2),(1.2,1.2)],.8,.85),([(-1.5,-2.6),(0,-3.7),(1.4,-2.2)],.85,.95),([(-1.2,-8),(-.2,-7.3),(1,-8.6)],.9,.5),([(1.7,-3.4),(2.7,-5.6),(3.7,-4.5)],.9,.5),([(-1.2,-13),(.3,-13.9),(1.6,-12.8)],.8,.7),([(1.9,-14),(3.1,-14.8),(4.3,-13.8)],.8,.7)]
def arm(ty):
    k={'suit':.45,'dun':.25,'long':.65}.get(ty,.8); kap={'suit':-20.4,'long':-20.2,'tee':-99,'shirt':-18.4,'vest':-18.4}.get(ty,-18.8)
    for namn,VE,antal in(('up',UPV,620),('fo',FOV,560)):
        d=f'{namn}_{ty}'; P,F=BK['arm',ty][namn]; Y=Yta(P,F); N=normaler(P,F); e=np.zeros(len(P))
        if ty=='tee':
            if namn=='fo': p,f=glesa(P,F,420); stycke(d,p,f,'skin',1); continue
            p,f=snitt(P,F,(0,-15.2,0),(0,1,0)); Y=Yta(p,f); e=sum(veck(p,[cyl(Y,v,y) for v,y in L],b,dj*.8) for L,b,dj in UPV[:2]); p,f=glesa(p+normaler(p,f)*e[:,None],f,420); stycke(d,p,f,'coat')
            q=Y.runt((0,0),0,-14.5)[2]; p,f=vand(*varv([rad_(rund(y,r),26) for y,r in((-13.2,q-.2),(-13.4,q+.25),(-15.4,q+.4),(-15.8,q+.1),(-15.2,q-1.2))])); stycke(d,p,f,'coat*.8')
            p,f=snitt(P,F,(0,-16.4,0),(0,-1,0)); q=Yta(p,f).runt((0,0),0,-16.6)[2]; p,f=glesa(p,f,260); stycke(d,p,f,'skin',1); p,f=vand(*varv([rad_(rund(y,r),24) for y,r in((-16.8,q-.05),(-15.8,q-.1),(-12,q-.4))])); stycke(d,p,f,'skin',1,s=[1.]*24+[.75]*24+[.4]*24); continue
        for L,b,dj in VE: e+=veck(P,[cyl(Y,v,y) for v,y in L],b,dj*k)
        if ty=='dun': e+=np.where(P[:,1]<1,np.sqrt(np.abs(np.sin(P[:,1]/5.2*pi)))*1.7-1.1,0)*(1 if namn=='up' else sm(-18.8,-17,P[:,1]))
        P=P+N*e[:,None]
        if namn=='fo' and kap>-90: P,F=snitt(P,F,(0,kap,0),(0,1,0))
        p,f=glesa(P,F,antal,np.clip(.3+np.linalg.norm(P-mjuka(P,F,6),axis=1)*2,0,1)); stycke(d,p,f,'coat')
        # lappen på armbågen
        K=[]
        y0=-22.6 if namn=='up' else -2.2
        for r in(0,2.2,4.3,4.7):
            rad=[]
            for a in np.arange(14)/14*2*pi:
                y=y0+math.sin(a)*r*(1 if namn=='up' else .8); h=Yta(p,f).runt((0,0),pi+math.cos(a)*r/5.6,min(max(y,-24.4),1.5)); rad.append(h+A([0,0,-.38 if r<4.5 else .5]))
            K.append(rad)
        g=vand(*varv(K),c=(0,y0,0)); stycke(d,*g,'lapp',3,s=[1.]*42+[.5]*14,tagg=3)
    if ty=='tee': return
    d='fo_'+ty; R=Y.runt((0,0),1.57,-17)[0]
    if ty in('blixt','huva','dun','sweat'): ribb(d,[rund(-17.8,R-.6),rund(-18,R+.35),rund(-18.8,R+.3,.4),rund(-20.6,R-.1,1),rund(-22.6,R-.5,1),rund(-23.2,R-1,.4),rund(-22.6,R-1.7)],'coat*.72' if ty!='sweat' else 'coat*.9',16,.2)
    elif ty=='suit':
        p,f=vand(*varv([rad_(rund(y,r),26) for y,r in((-19,R-.5),(-19.2,R+.15),(-20.9,R+.25),(-21.2,R-.1),(-20.4,R-1.2))])); stycke(d,p,f,'coat')
        p,f=vand(*varv([rad_(rund(y,r),24) for y,r in((-19.5,R-1),(-20,R-.55),(-22.3,R-.6),(-22.6,R-.9),(-21.6,R-1.6))])); stycke(d,p,f,VIT)
        for i in range(3): p,f=ell((R*.72,-17.2-i*1.25,-R*.74),(.42,.42,.42),8,6); stycke(d,p,f,'coat*.4',3)
    elif ty=='long':
        p,f=vand(*varv([rad_(rund(y,r),26) for y,r in((-15.3,R-.2),(-15.2,R+.55),(-15.6,R+.8),(-20.6,R+.75),(-21.1,R+.35),(-20.6,R-1.2))])); stycke(d,p,f,'coat*.9')
        p,f=ell((R*.95,-17.8,-R*.6),(.7,.7,.7),8,6); stycke(d,p,f,'coat*.35',3)
    else:
        p,f=vand(*varv([rad_(rund(y,r),24) for y,r in((-17.4,R-.5),(-17.5,R+.3),(-18,R+.45),(-21.8,R+.2),(-22.2,R-.2),(-21.4,R-1.3))])); stycke(d,p,f,'coat*.9')
        p,f=ell((R*.9,-19.8,-R*.5),(.5,.55,.5),8,6); stycke(d,p,f,'#d9d0bd',3)
for ty in BAS['arm']: arm(ty)
# ================= BENEN (+x är utsidan. lår 28, smalben 25) =================
THV=[([(-.9,-3),(-.1,-6),(.8,-5.5)],1.1,.7),([(-1.2,-11),(-.3,-14),(.6,-14.6)],1.1,.6),([(-1.3,-22.8),(0,-21.4),(1.3,-23)],.95,.9),([(-1.2,-28),(.1,-29.2),(1.2,-27.8)],.95,.9),([(2.2,-7),(3.1,-9.5),(4.1,-8)],1.2,.7),([(2,-22),(3.14,-24),(4.3,-22)],1.,.95),([(2.1,-27),(3.14,-28.2),(4.2,-27)],.95,.9)]
SHV=[([(-1.2,-1.6),(0,-3.4),(1.2,-1.8)],.95,.8),([(2,-1),(3.14,-2.4),(4.2,-.9)],.95,.9),([(-1.4,-11),(-.3,-13.4),(.9,-12)],1.,.7),([(1.3,-8),(2.4,-11),(3.6,-10)],1.1,.7),([(-1.3,-17.4),(0,-18.8),(1.5,-17)],.9,.95),([(1.9,-16.4),(3.1,-18.2),(4.4,-16.6)],.9,.95),([(-1.2,-21.6),(.2,-22.8),(1.6,-21.4)],.85,.95),([(2,-21),(3.2,-22.2),(4.4,-20.8)],.85,.9)]
def som_(d,Y,v,y0,y1,a,n=10,r=.3,ut=.1): stycke(d,*ror([(*(cyl(Y,v,y)+A([math.sin(v),0,math.cos(v)])*ut),r) for y in np.linspace(y0,y1,n)],0,5),a,3.1)
def ben(ty):
    k=.5 if ty=='fin' else .8; je,ca,la=ty=='jeans',ty=='cargo',ty=='lapp'
    for namn,VE,antal in(('th',THV,640),('sh',SHV,600)):
        d=f'{namn}_{ty}'; P,F=BK['ben',ty][namn]; P=P.copy(); P[:,2]*=np.where(P[:,2]<0,1-.1*sm(-12,-4,P[:,1]),1) if namn=='th' else 1
        Y=Yta(P,F); N=normaler(P,F); e=sum(veck(P,[cyl(Y,v,y) for v,y in L],b,dj*k) for L,b,dj in VE)
        if ty=='fin': e+=.5*np.exp(-(P[:,0]/.55)**2)*(P[:,2]>2)*sm(-2,-8,P[:,1] if namn=='th' else P[:,1]-9)      # pressveck
        P=P+N*e[:,None]; kap=-99 if namn=='th' else -21. if je else -25.3
        if kap>-90: P,F=snitt(P,F,(0,kap,0),(0,1,0))
        p,f=glesa(P,F,antal,np.clip(.3+np.linalg.norm(P-mjuka(P,F,6),axis=1)*2,0,1)); sl=0
        if ty!='fin': sl=(.5 if je else .25)*sm(1.5,6,p[:,2])*sm(6.5,1.5,np.abs(p[:,0]))*(sm(-10,-26,p[:,1]) if namn=='th' else sm(-12,0,p[:,1]))
        stycke(d,p,f,'leg',4,'#b9bec2',sl); Y=Yta(p,f)
        if je: som_(d,Y,pi/2,1 if namn=='th' else 1,-27 if namn=='th' else -19.4,'#80603c')
        if la and namn=='th':                                                              # lappat knä
            rr=[]
            for r,ut in((0,.35),(2.4,.4),(4.4,.4),(4.8,-.4)): rr.append([(lambda q:cyl(Y,math.cos(a)*r/6.2,max(-28.4,-25+math.sin(a)*r*.95))+A([0,0,ut]))(a) for a in np.arange(16)/16*2*pi])
            stycke(d,*vand(*varv(rr),c=(0,-25,0)),'#6b4a3a',4,s=[1.]*48+[.5]*16)
            for a in np.arange(12)/12*2*pi: q=cyl(Y,math.cos(a)*4.3/6.2,max(-28.4,-25+math.sin(a)*4.1)); stycke(d,*ror([(q[0]-math.cos(a)*.7,q[1]-math.sin(a)*.7,q[2]+.6,.2),(q[0]+math.cos(a)*.6,q[1]+math.sin(a)*.6,q[2]+.4,.2)],0,4,runda=(0,0)),'#b59a6a',3.1)
        if ca and namn=='th':                                                              # benficka med lock
            x=cyl(Y,pi/2,-17)[0]; stycke(d,*lada((x+.6,-17.4,0),(1.5,5.4,5.),.2),'leg',4); stycke(d,*lada((x+1.2,-13,0),(1.5,1.9,5.4),.2),'leg*1.08',4)
            for z in(-3,3): stycke(d,*ell((x+2.8,-13.6,z),(.35,.6,.6),8,6),'leg*.4',3)
        if namn=='sh':
            R=lambda y,ut,yy=None:rad_(ring_(Y,(0,0),y,ut,0,yy),30)
            if je: # uppvikt kant
                stycke(d,*vand(*varv([R(-19.4,-.3),R(-19.5,.75),R(-20.2,1.05),R(-20.9,1.05,-23.2),R(-20.9,.8,-24.4),R(-20.9,0,-24.6),R(-20.9,-1.2,-21.5)])),'leg',4,'#b2bfcc',.42)
                for y in(-20.2,-23.5): q=R(-20.6,1.2,y); stycke(d,*ror([(*v,.17) for v in q+[q[0]]],0,4,runda=(0,0)),'#80603c',3.1)
            else: stycke(d,*vand(*varv([R(-23.2,-.3),R(-23.4,.35),R(-25,.55,-25.4),R(-25,.3,-26.),R(-25,-1.6,-25)])),'leg*.9',4)
for ty in BAS['ben']:
    if ty!='strump': ben(ty)                                                               # strumpbenen görs i finklader.py
# ================= SKORNA =================
def sula(y,ut,bredd,tt): return [(lambda z,x:(-.35-(.35*float(sm(4,12,A(z[0]))))+z[1]*x+np.sign(x)*ut*abs(x),y,z[0]))((4.4+10.7*np.sign(math.cos(t))*abs(math.cos(t))**.9+np.sign(math.cos(t))*ut*abs(math.cos(t)),float(np.interp(4.4+10.7*np.sign(math.cos(t))*abs(math.cos(t))**.9,[-6.5,-3,2.5,8.5,12.5,15.1],bredd))),abs(math.sin(t))**.8*np.sign(math.sin(t))) for t in tt]
def lock_(R,y,upp):
    m=len(R); return np.vstack([R,[np.mean(R,axis=0)*A([1,0,1])+A([0,y,0])]]),A([[i,(i+1)%m,m] if upp else [(i+1)%m,i,m] for i in range(m)])
tt=np.arange(36)/36*2*pi
B1=[3.9,4.6,4.3,5.2,4.9,4.]
def pa(Y,x,z): h=Y.ra((x,14,z+3),(0,-1,-.25)); return h if h is not None else A([x,0,z])
# gympaskon: tjock ljus sula, stoppad krage, snören och ränder
d='gympa'; p,f=vand(*varv([sula(-4.,-.6,B1,tt),sula(-4.1,.2,B1,tt),sula(-5.3,.45,B1,tt),sula(-6.9,.35,B1,tt),sula(-7.3,-.1,B1,tt)])); stycke(d,p,f,'#b9b2a4',3,s=np.where(p[:,1]<-6.6,.55,1.)); stycke(d,*lock_(sula(-7.3,-.1,B1,tt),-7.2,False),'#6e695f',3)
p,f=voxel([ror([(0,4.2,-1.4,4.),(0,1.5,-1.5,4.4),(0,-2,-1.5,4.7)],8,16),ell((-.1,-2.4,-2.2),(4.7,3.3,4.2)),ror([(0,-.4,1.8,4.2),(-.3,-2.2,6,4.2),(-.6,-3.4,10,4.2)],8,16,.82,(0,1,.35)),ell((-.7,-3.9,10.4),(4.5,2.5,4.3))],.5,6); p[:,1]=np.maximum(p[:,1],-4.5); PY=Yta(p,f)
e=veck(p,[(-5,-3,8),(-.5,.5,8.4),(4.6,-3,7.8)],.5,.35); p,f=glesa(p+normaler(p,f)*e[:,None],f,520); stycke(d,p,f,'sko',3,'#c9c1b2',sm(10.6,11.4,p[:,2])*.9)
stycke(d,*vand(*varv([[(math.sin(a)*r,y+.9*max(0,-math.cos(a)),-1.4+math.cos(a)*r) for a in np.arange(18)/18*2*pi] for y,r in((3,4.1),(3.2,4.9),(4.6,5.1),(5.5,4.7),(5.5,4.),(3.6,3.7))])),'sko*.8',0)
stycke(d,*ror([(0,5.6,2.6,1.6),(0,3.6,4.4,2.),(0,2,6.4,1.8)],6,8,.45,(0,.7,.7)),'#cfc6b6',0)
for i,(x,z) in enumerate(((1.9,5.6),(2.,7.1),(1.95,8.6),(1.8,10))):
    a,b,c=pa(PY,-x,z),pa(PY,x,z),pa(PY,0,z+.3); stycke(d,*ror([(*(a+A([0,.15,0])),.34),(*(c+A([0,.5,0])),.38),(*(b+A([0,.15,0])),.34)],5,5),'#ded6c6',3)
for s in(-1,1):
    a=pa(PY,s*1.2,6.6); stycke(d,*ror([(s*.3,a[1]+.9,5.2,.3),(s*2.4,a[1]+1.3,5,.34),(s*3.,a[1]-.2,6.2,.3),(s*1.,a[1]+.5,5.8,.25)],8,5),'#ded6c6',3)
    for i in range(3):
        K=[]
        for u in np.linspace(0,1,5):
            h=PY.ra((s*20,-.4-u*3.2,1.2+i*1.9+u*1.2),(-s,0,0)); K.append((*(h+A([s*.1,0,0])),.5) if h is not None else (s*4,-.4-u*3.2,1.2+i*1.9,.3))
        stycke(d,*ror(K,0,5,.5,(1,0,0)),'#c7bfad',3)
# lackskon: smal, klack, rand runt och spetsig tå
d='finsko'; B2=[3.3,4.,3.6,4.5,3.9,2.8]
p,f=vand(*varv([sula(-5.1,-.5,B2,tt),sula(-5.2,.25,B2,tt),sula(-5.9,.3,B2,tt),sula(-6.3,0,B2,tt)])); stycke(d,p,f,'#17120f',3); stycke(d,*lock_(sula(-6.3,0,B2,tt),-6.3,False),'#17120f',3)
H=[(math.sin(a)*3.9-.1,0,-3.2+math.cos(a)*(3.4 if math.cos(a)<0 else 2.2)) for a in np.arange(18)/18*2*pi]; hr=[[(x*k,y,z*k+(1-k)*-3.2) for x,_,z in H] for y,k in((-5.9,1.),(-7.2,.97))]; stycke(d,*vand(*varv(hr)),'#17120f',3); stycke(d,*lock_(hr[1],-7.2,False),'#17120f',3)
p,f=voxel([ror([(0,2.,-1.6,3.7),(0,-1,-1.7,4.),(0,-3,-1.7,4.)],8,16),ell((-.1,-3.2,-2.4),(4.,2.9,4)),ror([(0,-1.2,1.6,3.7),(-.3,-2.9,6,3.6),(-.6,-4,10.4,3.4)],8,16,.78,(0,1,.35)),ell((-.7,-4.5,10.9),(3.5,1.9,4.2))],.45,6); p[:,1]=np.maximum(p[:,1],-5.5); PY=Yta(p,f); p,f=glesa(p,f,480); stycke(d,p,f,'sko',3)
K=[(*(h+A([0,.06,0])),.26) for h in(PY.ra((x,10,z),(0,-1,0)) for x,z in((-4.2,8),(-2.6,10.2),(-.6,11),(1.6,10.2),(3.2,8))) if h is not None]; stycke(d,*ror(K,12,5),'sko*.55',3)
for z in(4,5.4,6.8): a,b=pa(PY,-1.5,z),pa(PY,1.5,z); m=pa(PY,0,z); stycke(d,*ror([(*(a+A([0,.1,0])),.26),(*(m+A([0,.3,0])),.3),(*(b+A([0,.1,0])),.26)],5,5),'#0f0c0b',3)
