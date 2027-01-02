"""Steg 3 av 3 för raggarna: lägger ihop det raggare.py gjort till src/raggarmodell.js.
   python raggarpack.py <mapp>   (kräver pillow och numpy)"""
import sys, json, zlib, base64, io, os, numpy as np
from PIL import Image
MAPP=sys.argv[1]; ROT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def vint(b,v):
    v=(v<<1)^(v>>31)
    while v>127: b.append(v&127|128); v>>=7
    b.append(v)
def ordna(F):
    """grannar efter varandra, så att filen blir liten"""
    K={}
    for i,t in enumerate(F):
        for a,b in((0,1),(1,2),(2,0)): K.setdefault((min(t[a],t[b]),max(t[a],t[b])),[]).append(i)
    sedd=np.zeros(len(F),bool); ut=[]
    for s in range(len(F)):
        if sedd[s]: continue
        st=[s]; sedd[s]=True
        while st:
            i=st.pop(); t=F[i]; ut.append(t)
            for a,b in((0,1),(1,2),(2,0)):
                for g in K[(min(t[a],t[b]),max(t[a],t[b]))]:
                    if not sedd[g]: sedd[g]=True; st.append(g)
    return ut
def packa(P,F,c,m):
    """samma format som i ut.py. c är heltal: färg 0-255, eller bildens läge 0-4096"""
    ny={};F2=[]
    for t in ordna(F):
        r=[]
        for i in t: i=int(i); ny.setdefault(i,len(ny)); r.append(ny[i])
        F2.append(r)
    o=np.array(list(ny)); P=np.round(P[o]*64).astype(int); c=c[o].astype(int); m=np.round(m[o]*10).astype(int); b=bytearray(); vint(b,len(P)); vint(b,len(F2)); h=0
    for t in F2:
        for i in t: vint(b,h-i); h=max(h,i+1)
    for X in(P,c):
        for k in range(3):
            l=0
            for v in X[:,k]: vint(b,int(v)-l); l=int(v)
    i=0
    while i<len(m):
        j=i
        while j<len(m) and m[j]==m[i]: j+=1
        b.append(int(m[i])); vint(b,j-i); i=j
    return base64.b64encode(zlib.compress(bytes(b),9)[2:-4]).decode()
def bild(a,q):
    f=io.BytesIO(); Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f,'WEBP',quality=q,method=6); return 'data:image/webp;base64,'+base64.b64encode(f.getvalue()).decode()
ut={}
for n in('conny','tompa','mona','skot','bil','tidning','uppslag'):
    if not os.path.exists(f'{MAPP}/atl_{n}.json'): continue
    o=json.load(open(f'{MAPP}/atl_{n}.json')); z=np.load(f'{MAPP}/atl_{n}.npz'); f=z['f'].astype(float)*(1-.5*(1-np.clip(z['s'].astype(float)*1.2,0,1))); D={}
    for d,L in o['del'].items():
        P=[];F=[];C=[];M=[];k=0
        for s in L: p=np.array(s['p'],float); P.append(p); F.append(np.array(s['f'])+k); u=np.array(s['uv']); C.append(np.c_[u,np.zeros(len(u),int)]); M.append(np.full(len(p),s['mt'])); k+=len(p)
        D[d]=packa(np.vstack(P),np.vstack(F),np.vstack(C),np.concatenate(M))
    r={'f':bild(f,84),'n':bild(z['n'].astype(float),82),'d':D}
    if 'huvud' in o: h=o['huvud']; r['h']=packa(np.array(h['p'],float),np.array(h['f']),np.round(np.array(h['c'])*255),np.array(h['m'],float))
    ut[n]=r; Image.fromarray((np.clip(f,0,1)*255).astype(np.uint8)).save(f'{MAPP}/atl_{n}.png'); print(n,'bilder',len(r['f'])//1024,len(r['n'])//1024,'kB, form',sum(map(len,D.values()))//1024,'kB')
open(f'{ROT}/src/raggarmodell.js','w',encoding='utf-8').write('/* Raggarna (och deras bil), gjorda i Blender: f är färgen, n är ytans riktning, d formerna med lägen i bilden, h huvudets skinn. Skrivs av verktyg/blender/raggarpack.py: ändra i raggare.py och ragg_<namn>.py, aldrig här */\nconst RAGGDEL={\n'+',\n'.join(' '+n+':{'+',\n  '.join([f'f:"{r["f"]}"',f'n:"{r["n"]}"']+([f'h:"{r["h"]}"'] if 'h' in r else [])+['d:{'+','.join(f'{k}:"{v}"' for k,v in r['d'].items())+'}'])+'}' for n,r in ut.items())+'};\n')
