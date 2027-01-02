# Skuggning i vecken och filen till spelet.
import base64, zlib
def ao(P,N,Y,n=22,l=4.5):
    """hur öppet det är runt varje punkt (0 i djupa veck, 1 fritt)"""
    g=(1+5**.5)/2; i=np.arange(n); z=1-(i+.5)/n*.92; r=np.sqrt(1-z*z); D=np.c_[r*np.cos(2*pi*i/g),r*np.sin(2*pi*i/g),z]
    a=np.cross(N,np.where((np.abs(N[:,0])<.8)[:,None],A([1.,0,0]),A([0,1.,0]))); a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9; b=np.cross(N,a); W=D[:,2].sum(); ut=np.zeros(len(P)); O=P+N*.1; rc=Y.t.ray_cast
    for x,y,zz in D:
        R=a*x+b*y+N*zz
        for q in range(len(P)):
            h=rc(O[q],R[q],l)[3]
            if h is not None: ut[q]+=zz*(1-h/l)
    return 1-ut/W
def sortera(F):
    """grannar efter varandra, så att skillnaderna blir små"""
    from collections import defaultdict
    E=defaultdict(list)
    for i,t in enumerate(F):
        for e in((t[0],t[1]),(t[1],t[2]),(t[2],t[0])): E[tuple(sorted(e))].append(i)
    sedd=np.zeros(len(F),bool); ut=[]
    for s in range(len(F)):
        if sedd[s]: continue
        st=[s]; sedd[s]=True
        while st:
            i=st.pop(); t=F[i]; ut.append(t)
            for e in((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):
                for g in E[tuple(sorted(e))]:
                    if not sedd[g]: sedd[g]=True; st.append(g)
    return ut
def vint(b,v):
    v=int(v); v=(v<<1)^(v>>31)
    while v>127: b.append(v&127|128); v>>=7
    b.append(v)
PAL=[]; GAMMAL={}
if '--delvis' in sys.argv:                                                                  # bara det som byggdes om byts: resten och paletten behålls ur filen
    import re; g_=open(ROT+'/src/folkmodell.js',encoding='utf-8').read(); PAL=json.loads(re.search(r'\},PA=(\[.*?\]);',g_).group(1)); GAMMAL=dict(re.findall(r'^ (\w+):"([^"]*)"',g_,re.M))
def pal(n):
    if n not in PAL: PAL.append(n)
    return PAL.index(n)
def packa(L,SK):
    hu,ix,X,tt_,ss=bytearray(),bytearray(),[bytearray() for _ in range(3)],bytearray(),bytearray(); vint(hu,SK); vint(hu,len(L)); l=[0,0,0]; ls=0
    for q in L:
        ny={};F2=[]
        for t in sortera(q['F']):
            r=[]
            for i in t:
                i=int(i)
                if i not in ny: ny[i]=len(ny)
                r.append(ny[i])
            F2.append(r)
        o=A(list(ny)); P=np.round(q['P'][o]*SK).astype(int); h=0
        for v in(len(o),len(F2),pal(q['a']),pal(q['b']),round(q['mt']*10),q['tagg']): vint(hu,v)
        for t in F2:
            for i in t: vint(ix,h-i); h=max(h,i+1)
        for k in range(3):
            for v in P[:,k]: vint(X[k],v-l[k]); l[k]=int(v)
        tt_+=bytes(np.clip(np.round(q['t'][o]*255),0,255).astype(np.uint8))
        for v in np.clip(np.round(q['s'][o]*120),0,255).astype(int): ss.append((v-ls)&255); ls=int(v)
    return bytes(hu+ix+X[0]+X[1]+X[2]+tt_+ss)
ut={}; tot=[0,0]
for d,L in DEL.items():
    fast=[q for q in L if not q['tagg']] or L; Y=Yta(*ihop([(q['P'],q['F']) for q in fast])); n=0
    for q in L:
        anv=np.unique(q['F']); ny=np.full(len(q['P']),-1); ny[anv]=np.arange(len(anv)); q.update(P=q['P'][anv],t=q['t'][anv],s=q['s'][anv],F=ny[q['F']]); N=normaler(q['P'],q['F']); n+=len(anv)
        q['s']=q['s']*(1-(.38 if q['mt']!=1 else .34)*(1-ao(q['P'],N,Y)))
    b=packa(L,64 if d[:3]=='hv_' or d in('ha','fi','pe','kn') else 40); c=zlib.compressobj(9,zlib.DEFLATED,-15); z=c.compress(b)+c.flush(); ut[d]=base64.b64encode(z).decode(); tot[0]+=n; tot[1]+=len(ut[d]); print(f'{d:12s} {n:6d} punkter {len(b):7d} byte {len(ut[d])//1024:4d} kB i filen')
print('totalt',tot[0],'punkter',tot[1]//1024,'kB',round(time.time()-T0,1),'s')
if not VAL.get('bara') or '--delvis' in sys.argv:
    mall=open(HAR+'/modell.mall.js',encoding='utf-8').read(); open(ROT+'/src/folkmodell.js','w',encoding='utf-8').write(mall.replace('/*DATA*/',',\n'.join(f' {d}:"{s}"' for d,s in {**GAMMAL,**ut}.items())).replace('/*PAL*/',json.dumps(PAL,separators=(',',':'))))
    print('src/folkmodell.js',os.path.getsize(ROT+'/src/folkmodell.js')//1024,'kB')
