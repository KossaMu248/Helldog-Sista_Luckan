"""Vädret och ljuset: samma väder för samma dag, alla sorter förekommer, prognosen stämmer, snön lägger sig och smälter, dagspasset har rätt klocka, och alla lägen går att rita."""
import os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));fel=[]
JS=r"""()=>{window.VADERTEST=1;const F=[],ok=(v,t)=>{if(!v&&!F.includes(t))F.push(t)},ny=(n,pass)=>{S=S0();S.night=n;S.kap=2;S.cash=900;S.pass=pass||"natt";S.dag=nyDag();S.pub={sedd:1};start();G.iz=1;G.tl=[];G.spawnT=1e9;for(let i=0;i<10;i++)update(.05)};
 /* planen */const sedda={};for(let n=1;n<60;n++){const a=VAD.plan(n),b=VAD.plan(n);ok(JSON.stringify(a)===JSON.stringify(b),"planen är slumpad");a.forEach(([t,k],i)=>{sedda[k]=1;ok(VADER[k],"okänt väder "+k);ok(!i||t>a[i-1][0]&&k!==a[i-1][1],"fel ordning dag "+n)});ok(a.length>=2,"vädret växlar inte dag "+n);if(a.kall)ok(!a.some(x=>/regn|dugg|aska/.test(x[1])),"regn en kall dag")}for(const k in VADER)ok(sedda[k],"kommer aldrig: "+k);ok(VAD.plan(1)[0][1]==="regn","första dagen regnar det inte");
 /* växlar när det ska, och är likadant när man fortsätter ett sparat spel */ny(6);const pl=VAD.plan(6);for(const[t,k]of pl){G.time=EKO.oppnar+t+1;update(.05);ok(VAD.k===k,"väder "+k+" kom inte")}G.time=EKO.oppnar+150;VAD.reset();const k1=VAD.k,s1=VAD.nu.tacke;VAD.reset();ok(VAD.k===k1&&VAD.nu.tacke===s1,"annat väder efter omladdning");
 /* snön */ny(6);VAD.tvinga("sno");VAD.nu.tacke=0;for(let i=0;i<4000;i++)VAD.tick(.05);const sn=VAD.nu.tacke;ok(sn>.3,"snön lägger sig inte "+sn);VAD.tvinga("regn");VAD.nu.tacke=.8;for(let i=0;i<4000;i++)VAD.tick(.05);ok(VAD.nu.tacke<.2,"snön smälter inte "+VAD.nu.tacke);
 /* dagspasset */ny(3,"dag");G.time=EKO.oppnar+90;ok(sol().d>.85,"inte ljust mitt på dagen "+sol().d);G.time=EKO.oppnar+262;ok(sol().v>.2,"ingen solnedgång");ok(!PUB.oppet(),"puben öppen på dagen");const pd=ordPris({k:"korv",bread:true});ny(3,"natt");G.time=EKO.oppnar+60;ok(sol().d<.01,"ljust på natten");ok(ordPris({k:"korv",bread:true})>=pd,"dagspriset");
 /* alla lägen i båda områdena går att rita och spela */for(const o of["stad","skog"])for(const pass of["natt","dag"]){ny(4,pass);S.bil=1;if(o==="skog")testRes("skog");G.iz=1;G.tl=[];for(const k in VADER){VAD.tvinga(k);for(let i=0;i<20;i++)update(.05);render();for(const q in VAD.nu)ok(isFinite(VAD.nu[q]),"NaN "+q+" "+k)}}
 /* åskan och halkan */ny(5);VAD.tvinga("aska");let bl=0;for(let i=0;i<900;i++){VAD.tick(.05);bl=Math.max(bl,VAD.nu.blixt)}ok(bl>.5,"ingen blixt");
 /* prognosen är samma som planen */const pr=VAD.prognos(6);ok(pr.length===pl.length&&pr.every((p,i)=>p[2]===pl[i][1]),"prognosen stämmer inte");
 /* en hel dag i dagsljus */ny(7,"dag");S.stock={korv:60,burgare:60,brod:60};P.in=true;if(!G.open)hatch();G.spawnT=1;let max=0;for(let i=0;i<3000;i++){G.pat=100;if(G.ask)G.ask.res=0;update(.05);max=Math.max(max,G.queue.length);if(i%300===0)render()}ok(max>0,"inga kunder på dagen");window.VADERTEST=0;return F}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(280000);pg.on('pageerror',lambda e:fel.append((e.stack or str(e))[:400]))
    if os.path.exists(R+'/vendor/three.min.js'):pg.route('**/three.min.js',lambda r:r.fulfill(path=R+'/vendor/three.min.js',content_type='text/javascript'));pg.route('**fonts.g**',lambda r:r.abort())
    pg.goto('file://'+R+'/dist/index.html',wait_until='domcontentloaded');pg.evaluate("window.TEST=1");pg.wait_for_function('window.ALLA');pg.evaluate("requestAnimationFrame=()=>0")
    fel+=pg.evaluate(JS);b.close()
print('FEL:' if fel else 'OK',*fel,sep='\n' if fel else ' ');raise SystemExit(bool(fel))
