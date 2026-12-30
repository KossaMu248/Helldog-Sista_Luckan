"""Portarna: inget står framför en dörr, och de som går ut och in går aldrig genom något."""
import os,sys
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));fel=[]
JS=r"""()=>{const F=[],ok=(v,t)=>{if(!v&&!F.includes(t))F.push(t)},ut={};S=S0();S.night=5;S.kap=2;S.bil=1;S.gubben.talat=1;S.dag=nyDag();start();G.iz=1;G.tl=[];G.spawnT=1e9;G.time=23*60;P.in=false;
 const L=FOLK.portar();ut.portar=L.length;ok(L.length>=22,"för få portar går att nå: "+L.length);
 /* rakt ut från dörren, en kropp bred, ut på trottoaren (DeSoton står med sidan vid kantstenen) */for(const d of L)for(const X of[-13,0,13])for(let Z=-198;Z<=-158;Z+=5)ok(NEM.fri(d.X+X,Z,7),"något står framför dörren vid "+Math.round(d.X)+(d.butik?" ("+d.butik+")":""));
 for(const d of L)for(const l of NEM.LOS)ok(Math.hypot(l.X-d.X,l.Z+175)>30,"en "+l.k+" står framför dörren vid "+Math.round(d.X));
 /* containrarna och lyktorna håller sig ifrån dörrarna */for(const d of L){for(const x of KONT)ok(Math.abs(x-d.X)>74,"containern vid dörren "+Math.round(d.X));for(const x of LAMPS)ok(Math.abs(x-WX-d.X)>26,"lyktan vid dörren "+Math.round(d.X))}
 /* folk på riktigt: ut och in genom portarna intill Roffe, och aldrig inne i ett hinder */let steg=0,inuti=0,varst="";const h=[...NEM.HINDER].filter(h=>h[1]>-260&&h[1]<0);for(const X0 of[-950,-450,500,1500,2350]){for(let i=0;i<900;i++){P.in=false;P.x=WX+X0;P.y=412+120/KZ;G.time=23*60;update(.05);for(const p of FOLK.L){if(!p.a||p.a.pos3||p.sitt||p.han||p.Z>-60||p.Z<-200||p.st==="in")continue;steg++;for(const q of h)if(Math.abs(p.X-q[0])<q[2]-3&&Math.abs(p.Z-q[1])<q[3]-3){inuti++;varst=[Math.round(p.X),Math.round(p.Z),p.nu&&p.nu.k,q.slice(0,2)].join(" ")}}}}
 ut.steg=steg;ut.inuti=inuti;ok(steg>200,"ingen gick på trottoaren: "+steg);ok(inuti<=steg*.004,"går genom saker "+inuti+" av "+steg+": "+varst);
 return{F,ut}}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=b.new_page(viewport={"width":600,"height":420});pg.set_default_timeout(280000);pg.on("pageerror",lambda e:fel.append(str(e)))
    pg.goto("file://"+R+"/dist/index.html");pg.evaluate("window.TEST=1");pg.wait_for_function("window.ALLA");pg.evaluate("requestAnimationFrame=()=>0");r=pg.evaluate(JS);fel+=r["F"];b.close()
print(r["ut"]);print("DÖRRAR:","UNDERKÄNT "+str(fel) if fel else "OK");sys.exit(1 if fel else 0)
