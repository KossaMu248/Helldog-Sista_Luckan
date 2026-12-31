"""Roffes bil: står på en fri plats, går att gå runt och titta på, drar alla fyra vagnarna in och ut, och allt står rätt efteråt."""
import os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));fel=[]
JS=r"""()=>{const F=[],ok=(v,t)=>{if(!v&&!F.includes(t))F.push(t)};S=S0();S.night=2;S.kap=2;S.bil=1;S.dag=nyDag();start();G.iz=1;G.tl=[];G.spawnT=1e9;
 const Z=DESO.Z,X=DESO.X;ok(!NEM.fri(X,Z),"man kan gå genom bilen");for(const x of[X-120,X,X+120])ok(NEM.fri(x,Z+DESO.B+20),"trångt på gatusidan");
 /* från vagnen till gränden bakom bilen, och runt till trottoaren */for(const m of[{X:-780,Z:-400},{X:X,Z:-180},{X:-1000,Z:0}]){let p={X:-160,Z:60},n=0;while(Math.hypot(m.X-p.X,m.Z-p.Z)>6&&n++<4000){const w=NEM.hitta(p,m)[0]||m,l=Math.hypot(w.X-p.X,w.Z-p.Z)||1,s=Math.min(l,3);p={X:p.X+(w.X-p.X)/l*s,Z:p.Z+(w.Z-p.Z)/l*s}}ok(n<4000,"ingen väg till "+m.X+","+m.Z)}
 P.in=false;P.x=WX+X;P.y=412+(Z+DESO.B+25)/KZ;update(.04);const q=near();ok(q&&/bilen/i.test(q.n),"kan inte titta på bilen: "+(q&&q.n));if(q){q.f();ok(P.sayT>0,"säger inget");unsheet()}
 P.y=412+(Z+DESO.B+90)/KZ;update(.04);const q2=near();ok(!q2||!/bilen/i.test(q2.n),"går att titta på håll");
 /* ekipaget: börjar respektive slutar vid vagnens plats, åt rätt håll */ok(DESO.lage("ut",0).x===0&&DESO.lage("ut",5).x<-700,"kör inte iväg");ok(DESO.lage("in",0).x>600&&DESO.lage("in",4).x===0,"kommer inte fram");
 for(let v=1;v<5;v++){S.vagn=v;satVagn();for(const s of[DESO.inFilm()[0],DESO.utFilm("Test")[0]])for(const t of[0,1.5,3.9])R3.scen(s,t,.05,1.6,1);render()}
 window.FILMTEST=1;film(DESO.inFilm(),()=>window.KLAR=1,1);ok(mode==="scen","ingen film");for(let i=0;i<120&&FILM;i++)filmTick(.05);ok(window.KLAR&&mode==="spel","filmen släpper inte");
 /* garaget: bilen står där innan den är köpt, priset syns, och gatan vid vagnen är tom */S=S0();S.dag=nyDag();start();G.iz=1;ok(NEM.fri(X,Z),"något står kvar till vänster om vagnen");S.film.desoto=1;P.in=false;P.x=WX+GARAGE.X;P.y=412-190/KZ;update(.04);{const g=near();ok(g&&/till salu/.test(g.n),"garaget: "+(g&&g.n));if(g){g.f();ok(/3500 kr/.test($("ark").textContent)&&/DeSoto/.test($("ark").textContent),"priset saknas");ok($("kBil").disabled,"går att köpa utan pengar");ok(/Rak sexa/.test($("ark").textContent)&&$("ark").querySelector(".bpenna"),"uppgifterna om bilen");unsheet()}/* från gatan i kapitel 1, bara pengarna avgör */S.cash=9999;g.f();ok($("kBil")&&!$("kBil").disabled,"går inte att köpa i kapitel 1");$("kBil").click();ok(S.bil===1,"köpet i garaget");ok(!NEM.fri(X,Z),"bilen står inte vid vagnen");const h=near();ok(!h||!/till salu/.test(h.n),"fortfarande till salu")}
 /* köpet: bara med pengar, och bilen syns inte i scenerna innan */S=S0();S.dag=nyDag();start();S.cash=BILPRIS-1;ok(!kopBil()&&!S.bil,"köpt utan pengar");ok(!/rigg/.test(JSON.stringify(slutFilm("x",1))),"bilen är med innan den är köpt");S.cash=BILPRIS+50;ok(kopBil()&&S.bil&&S.cash===50,"köpet "+S.cash);ok(/rigg/.test(JSON.stringify(slutFilm("x",1))),"bilen saknas i slutet");return F}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(240000);pg.on('pageerror',lambda e:fel.append(str(e)))
    if os.path.exists(R+'/vendor/three.min.js'):pg.route('**/three.min.js',lambda r:r.fulfill(path=R+'/vendor/three.min.js',content_type='text/javascript'));pg.route('**fonts.g**',lambda r:r.abort())
    pg.goto('file://'+R+'/dist/index.html',wait_until='domcontentloaded');pg.evaluate("window.TEST=1");pg.wait_for_function('window.ALLA');pg.evaluate("requestAnimationFrame=()=>0")
    fel+=pg.evaluate(JS);b.close()
print('FEL:' if fel else 'OK',*fel,sep='\n' if fel else ' ');raise SystemExit(bool(fel))
