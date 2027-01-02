"""Mäter vad Roffe går igenom i kyrkan, byn och de andra rummen och skriver src/byhinder.js: extra hinder, en ruta var.
   Kör: python3 verktyg/byhinder.py   (bygg spelet först, kräver playwright). Kör om när ett hus, en möbel eller en sak har flyttats."""
import sys,os,json
ROT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,ROT+'/tests')
from common import *
from playwright.sync_api import sync_playwright
C=8
RUTOR={'ute':[(-3300,-1660,-960,930),(-1668,-60,-960,930),(-60,3180,-760,240)],'kyrka':[(-296,296,-800,-44)],'hem':[(-368,368,-460,-44)],'sjuk':[(-668,668,-480,-44)],'handel':[(-278,278,-420,-44)],'hus':[(-196,196,-316,-44)]}
JS=open(ROT+'/verktyg/byhinder.js',encoding='utf-8').read()
with sync_playwright() as p:
    b,pg=page(p,{'width':300,'height':240},alla=True);pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click();for(const h in BYHIN)BYHIN[h].length=0")
    ALLT={}
    for natt,tid,kap in((4,22.2,1),(9,14,5)): # två kvällar: det som flyttar sig och det som hör till ett enda kapitel räknas inte
        pg.evaluate("""([n,t,k])=>{S.night=n;S.kap=k;S.dag=nyDag();start();G.iz=1;P.in=false;G.time=t*60;G.nemCd=1e9;G.spawnT=1e9;S.by=byNy_();if(!iKB())KYBL.ak();BYL.reset&&0;S.by.oppen=1;S.by.grav=3;NEM.nyHin();P.lock=false}""",[natt,tid,kap])
        for v,L in RUTOR.items():
            pg.evaluate("v=>{const n=KYBL.var_();if(n!==v){if(n!=='ute')KYBL.dorr(n,1);if(v!=='ute')KYBL.dorr(v)}for(let i=0;i<20;i++)update(.05)}",v)
            for r in L:
                if v=='ute':pg.evaluate("r=>{P.x=WX+KYB.X+(r[0]+r[1])/2;P.y=412+40/KZ;for(let i=0;i<4;i++){update(.02);render()}}",r)
                else:pg.evaluate("()=>{for(let i=0;i<3;i++){update(.02);render()}}")
                q=pg.evaluate("([v,r])=>{"+JS+";return fasta_(v,...r)}",[v,list(r)]);k=(v,r);ALLT[k]=set(q) if k not in ALLT else ALLT[k]&set(q);print(v,r,len(q),len(ALLT[k]),flush=True)
    b.close()
UT={}
for(v,r),S in ALLT.items():
    nx=-(-(r[1]-r[0])//C);S=set(S);L=UT.setdefault(v,[])
    while S:
        e=min(S);i,j=e%nx,e//nx;w=1
        while i+w<nx and j*nx+i+w in S:w+=1
        h=1
        while all((j+h)*nx+i+a in S for a in range(w)):h+=1
        for a in range(w):
            for c in range(h):S.discard((j+c)*nx+i+a)
        L.append([round(r[0]+(i+w/2)*C),round(r[2]+(j+h/2)*C),w*C//2,h*C//2])
t="/* Skrivs av verktyg/byhinder.py: ändra aldrig i filen. Det fasta i kyrkan och byn som inget annat hinder täcker: mitten (x, z), halva bredden och halva djupet */\nconst BYHIN="+json.dumps(UT,separators=(',',':'))+""";
{for(const k in BYHIN)if(k!=="ute")KYB.HR[k].push(...BYHIN[k]);for(const h of BYHIN.ute||[])(h[0]<BY.xo?BY.H_:KYB.H).push(h);BY.nyttHinder()}
"""
open(ROT+'/src/byhinder.js','w',encoding='utf-8').write(t);print({k:len(v) for k,v in UT.items()},len(t))
