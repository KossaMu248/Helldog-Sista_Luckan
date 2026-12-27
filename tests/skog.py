"""Gården i skogen: resan dit och hem, vad som finns var, hinder, priser, en hel kväll och att stan ser likadan ut efteråt."""
import os,json
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));fel=[]
JS=r"""()=>{const F=[],ok=(v,t)=>{if(!v&&!F.includes(t))F.push(t)},vant=s=>{for(let i=0;i<s/.05;i++)update(.05)},st=(X,Z)=>{P.in=false;P.x=WX+X;P.y=412+Z/KZ;update(.04);return near()},ut={};
 S=S0();S.night=3;S.kap=2;S.cash=900;S.dag=nyDag();S.pub={sedd:1};start();G.iz=1;G.tl=[];G.spawnT=1e9;vant(1);
 ok(!res("skog"),"reser utan bil");S.bil=1;ok(NEM.fri(190,-400),"gränden stängd i stan");const pris=ordPris({k:"korv",bread:true}),grossen=st(723,-200);ok(grossen&&/Grossen/.test(grossen.n),"Grossen saknas i stan");
 /* mitt i kvällen */const t0=G.time,k0=S.cash;P.in=false;ok(res("skog"),"kommer inte iväg");G.iz=1;G.tl=[];ok(iSkog()&&S.omr==="skog"&&mode==="spel","inte i skogen");ok(Math.abs(G.time-t0-RESTID)<2,"restiden "+(G.time-t0));ok(S.cash===k0,"pengar försvann");
 ok(ordPris({k:"korv",bread:true})>pris,"priset");ok(!NEM.fri(190,-400)&&!NEM.fri(0,-300),"går genom stängslet");ok(!NEM.fri(GARD.traktor.X,GARD.traktor.Z),"går genom traktorn");
 ok(!/Grossen|Benny|automaten|brunnen/.test((st(723,-200)||{n:""}).n),"Grossen finns i skogen");ok(/får/.test((st(250,-190)||{n:""}).n),"kan inte klappa får");near().f();ok(P.sayT>0,"säger inget");ok(/traktorn/.test((st(GARD.traktor.X,-10)||{n:""}).n),"traktorn");ok(/klockan/.test((st(-190,-190)||{n:""}).n),"klockan");ok(/Bilen/.test((st(DESO.X,0)||{n:""}).n),"bilen saknas");
 /* allt på marken går att nå, även tunnan */const gaTill=(m,p={X:-160,Z:60})=>{let n=0;while(Math.hypot(m.X-p.X,m.Z-p.Z)>6&&n++<5000){const w=NEM.hitta(p,m)[0]||m,l=Math.hypot(w.X-p.X,w.Z-p.Z)||1,s=Math.min(l,3),q={X:p.X+(w.X-p.X)/l*s,Z:p.Z+(w.Z-p.Z)/l*s};if(!NEM.fri(q.X,q.Z,6))return false;p=q}return n<5000};
 for(const[n,X,Z]of[["tunnan",TUNNA.X-36,TUNNA.Z],["fåren",250,-195],["klockan",-190,-195],["skylten",700,-140],["bortre änden",1400,200],["andra änden",-1300,100]])ok(gaTill({X,Z}),"ingen väg till "+n);
 /* en kväll med kunder, Rosa och polis */S.stock={korv:60,burgare:60,brod:60};P.in=true;CK[0]=LA.GX;renderCook();if(!G.open)hatch();G.spawnT=1;let max=0;for(let i=0;i<4000;i++){G.pat=100;if(G.ask)G.ask.res=0;update(.05);max=Math.max(max,G.queue.length);if(i%200===0)render();for(const a of G.actors)if(!isFinite(a.x)||!isFinite(a.y))ok(false,"NaN "+a.id)}ut.ko=max;ok(max>0,"inga kunder");ok(!G.actors.some(a=>a.pub||a.id==="grossen"||a.id==="benny"),"folk från stan");
 NEM.kalla("sabotage");for(let i=0;i<900;i++){G.pat=100;update(.05);const n=G.nem;if(n&&n.a&&!n.a.dold&&n.Z<-232)ok(false,"Rosa bakom stängslet "+(n.X|0)+","+(n.Z|0))}
 /* dagens slut: valet, och nästa dag */G.queue=[];endNight("ordinarie");ok(document.querySelectorAll("[data-omr]").length===2,"inget val i kassaboken");document.querySelector('[data-omr="stad"]').click();ok(S.omr==="stad","valet sparas inte");document.getElementById("nk").click();G.iz=1;ok(!iSkog()&&mode==="spel","kom inte hem");vant(1);render();ok(/Grossen/.test((st(723,-200)||{n:""}).n),"Grossen borta efter resan");ok(NEM.fri(190,-400),"gränden stängd efter resan");
 return{F,ut}}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(280000);pg.on('pageerror',lambda e:fel.append((e.stack or str(e))[:400]))
    if os.path.exists(R+'/vendor/three.min.js'):pg.route('**/three.min.js',lambda r:r.fulfill(path=R+'/vendor/three.min.js',content_type='text/javascript'));pg.route('**fonts.g**',lambda r:r.abort())
    pg.goto('file://'+R+'/dist/index.html',wait_until='domcontentloaded');pg.evaluate("window.TEST=1");pg.wait_for_function('window.ALLA');pg.evaluate("requestAnimationFrame=()=>0")
    r=pg.evaluate(JS);b.close()
fel+=r['F'];print(r['ut']);print('FEL:' if fel else 'OK',*fel,sep='\n' if fel else ' ');raise SystemExit(bool(fel))
