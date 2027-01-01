"""Kylan: stiger i snö, bromsas av kläderna, sjunker i värmen, gör honom långsam och stelnar honom till slut, och kvällen går alltid vidare."""
from common import *
T='''()=>{const F=[],ut={},ok=(v,t)=>{if(!v&&F.length<30)F.push(t)};window.TEST=1;window.VADERTEST=1;window.KYLTEST=1;
 const borja=(v="sno",o={})=>{S=Object.assign(S0(),{night:5,kap:2,cash:900,vad:1},o);S.film={hund:1,kent:1,pant:1};S.met={kent:1};S.pub={sedd:1};S.dag=nyDag();start();G.iz=1;G.tl=[];G.spawnT=1e9;G.nemCd=1e9;G.time=22*60;VAD.tvinga(v);P.in=false;st(0,300)},st=(X,Z)=>{P.in=false;P.x=WX+X;P.y=412+Z/KZ},
  vant=(s,f)=>{for(let i=0;i<s/.05;i++){G.spawnT=1e9;G.nemCd=1e9;G.pat=80;update(.05);if(f&&f())return true}return !f},kla=(j,d,s)=>{const k=KLAD.s();k.jack=j?"pa":"av";k.har=["kanga","duk"];k.duk=d;k.sko=s};
 const tid=(v,...k)=>{borja(v);kla(...k);let n=0;vant(900,()=>{n+=.05;return KYLA.v>=100||KYLA.stel});return KYLA.v>=100||KYLA.stel?Math.round(n):null};
 ut.utan=tid("sno",0,0,0);ut.jacka=tid("sno",1,0,0);ut.allt=tid("sno",1,1,1);ut.stormUtan=tid("storm",0,0,0);ut.stormAllt=tid("storm",1,1,1);ut.klart=tid("mulet",0,0,0);
 ok(ut.utan>70&&ut.utan<220,"utan jacka "+ut.utan);ok(ut.jacka===null||ut.jacka>ut.utan*2.5,"jackan hjälper inte "+ut.jacka);ok(ut.allt===null&&ut.stormAllt===null,"fryser med allt på "+[ut.allt,ut.stormAllt]);ok(ut.stormUtan<ut.utan,"stormen är inte kallare");ok(ut.klart===null,"fryser utan snö");
 /* värmen: vagnen, Bennys parasoll, puben */
 const ned=(n,f)=>{borja();kla(0,0,0);S.dag.kyla=60;f();vant(4);ok(KYLA.v<50,n+" värmer inte "+KYLA.v)};ned("vagnen",()=>{P.in=true;if(!G.open)hatch()});ned("Bennys parasoll",()=>st(551,-130));ned("puben",()=>st(560,-1172-PUBD));
 /* stegen: saktare, och tålamodet */
 borja();kla(0,0,0);S.dag.kyla=80;vant(.1);ok(KYLA.steg()===3&&KYLA.fart()<.8&&KYLA.rad()>=80,"steget "+KYLA.steg());hud();ok(!$("hKy").hidden&&+$("hKv").textContent>=80,"syns inte i panelen");S.dag.kyla=0;hud();ok($("hKy").hidden,"syns när det är varmt");
 /* stelfrusen: kvällen går vidare, han sitter i värmen, och det kostar lite */
 borja();kla(0,0,0);const t0=G.time,k0=S.cash;S.dag.kyla=99.5;vant(1);ok(KYLA.stel&&P.lock,"stelnar inte");ok(vant(12,()=>!KYLA.stel),"tinar aldrig");ok(mode==="spel"&&!P.lock&&KYLA.v<50,"fast efteråt "+[mode,P.lock,KYLA.v]);ok(G.time>=t0+KYLK.min,"klockan");ok(S.cash===k0-KYLK.te,"teet kostade "+(k0-S.cash));ok(P.gor&&P.gor.p.q,"sitter inte hos Benny");K.left=true;vant(1.5);K.left=false;vant(.2);ok(!P.gor&&NEM.fri(P.x-WX,Z0(P.y)),"kommer inte upp");ok(!document.body.classList.contains("svimma"),"skärmen är svart");
 /* filmen syns: mörkret ligger inte kvar över den */
 borja();kla(0,0,0);window.FILMTEST=1;S.dag.kyla=99.5;ok(vant(8,()=>!!FILM),"ingen film");ok(!document.body.classList.contains("svimma"),"filmen är svart");for(let i=0;i<2000&&FILM;i++)filmTick(.05);window.FILMTEST=0;ok(!FILM&&mode==="spel"&&!KYLA.stel,"filmen tar inte slut");
 /* pank, och samma kväll igen */
 borja();kla(0,0,0);S.dag.frusen=1;S.cash=12;S.dag.kyla=99.5;vant(1);ok(KYLA.stel,"stelnar inte andra gången");ok(vant(12,()=>!KYLA.stel),"tinar inte andra gången");ok(S.cash===0,"kassan "+S.cash);
 /* mitt i något annat väntar det */
 borja();kla(0,0,0);S.dag.kyla=100;G.lag="forhor";G.fh=null;KYLA.tick(.05);ok(!KYLA.stel,"stelnar mitt i förhöret");G.lag=null;
 /* gården: hundarna */
 borja("sno",{omr:"skog",bil:1});kla(0,0,0);st(300,120);S.dag.kyla=99.5;vant(1);ok(KYLA.stel,"stelnar inte på gården");ok(vant(12,()=>!KYLA.stel),"tinar inte på gården");ok(NEM.fri(P.x-WX,Z0(P.y))&&Math.hypot(P.x-WX-SYD.eld.X,Z0(P.y)-SYD.eld.Z)<160,"fel plats "+[P.x-WX|0,Z0(P.y)|0]);
 /* sparas, och i början av nästa dag är han varm */
 borja();S.dag.kyla=44;ok(JSON.parse(JSON.stringify(S)).dag.kyla===44,"sparas inte");ok(!nyDag().kyla,"kall när dagen börjar");
 for(let i=0;i<3;i++){KYLA.v=90;render()}ok(!!$("kylV"),"ingen is i bild")
 if(ERR.length)F.push(ERR.join().slice(0,300));return JSON.stringify({fel:F.length?F:"inga",ut})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':640,'height':360});pg.wait_for_function('window.ALLA');pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");r=pg.evaluate(T);print(r);b.close();raise SystemExit('"fel":"inga"' not in r)
