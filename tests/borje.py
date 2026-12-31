"""Börjes scen i kapitel 3, andrum, sista kunden, slutet och de tre kedjorna i spec 0.2 (strid, stöld, sändning)."""
from common import *
T='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)};
 /* tillagar och serverar det som beställts, svarar 0 på allt */
 const mata=()=>{const O=G.order;if(!O||O.done||!P.in||G.gral)return;G.tray={bread:O.bread,s:[...O.s],it:{k:O.k,a:1,b:1,f:true}};S.stock.brod=Math.max(S.stock.brod,2);give()};
 const till=(f,max=9000,o={})=>{let i=0;for(;i<max&&!f();i++){update(.05);if(!o.folk)G.spawnT=1e9;if(o.varje)o.varje();if(G.ask&&G.ask.res===null&&G.ask.t<G.ask.d-1)G.ask.res=o.svar||0;if(!o.svalt&&i%12===0)mata()}return !!f()};
 const dag=(kap,o={})=>{S=Object.assign(S0(),{kap,night:kap*2},o);S.film={pant:1,pstrid:1,hund:1,mask:1,kast1:1,borje:1};$("sheet").hidden=true;$("menu").hidden=true;start();G.iz=1;G.tl=[];G.spawnT=1e9;G.nemCd=1e9;P.in=true;if(!G.open)hatch()};
 const sant=()=>S.flagg[BORJE_KLAR],ev=()=>{G.tl=[[G.time,"borje1"]]};
 /* scenen utan mobil, med mobil avstängd, i sändning */
 for(const lage of["ingen","av","pa"]){dag(3);if(lage!=="ingen")S.live.ag=1;if(lage==="pa"){LIVE.starta();till(()=>G.live.st==="LIVE",400);G.live.pub=40;S.live.folj=300}
  const sagt=[],s0=say,f0=bildStart;let strid=0,fb=0;const av=BUSS.on("PROJECTILE_ENCOUNTER_REQUESTED",()=>strid++);ev();const d0=S.live.folj;$("log").replaceChildren();
  let mest=0,bur=0;const okd=till(()=>sant()&&!G.borjeEv,9000,{varje(){const s=PIP&&PIP.hel&&PIP.L[PIP.i];if(s&&s.t&&sagt[sagt.length-1]!==s.w+":"+s.t)sagt.push(s.w+":"+s.t);const b=G.actors.find(a=>a.id==="borje");if(b&&b.item&&b.item2)bur=1;if(G.bscen)ok(P.lock,"låst under scenen");mest=Math.max(mest,$("log").children.length)}});av();
  ok(okd,lage+": scenen blev klar");const B=sagt.filter(s=>s.startsWith("borje:")).map(s=>s.slice(6));ok(B.join("|")==="Ta det här å ät.|TA DET HÄR Å ÄT!|TA DET HÄR Å ÄÄÄT!",lage+" repliker "+B);ok(bur,"två hamburgare");ok(!strid&&!G.strid,"ingen kaststrid");ok(!P.lock&&!G.hush&&!G.bscen&&!PIP&&G.hold===0,lage+": allt släppt");ok(S.mal.borje===1,"målet");
  if(lage==="pa"){ok(mest>2,"chatten reagerar "+mest);ok(S.live.folj>d0,"fler följare")}else{ok(mest===0&&S.live.folj===0&&!S.dag.bok.donationer,lage+": inget internet")}}
 /* kommer aldrig igen */
 {till(()=>!G.actors.some(a=>a.id==="borje"||a.id==="krister"),2000);save();const q=load();ok(q.flagg[BORJE_KLAR],"flaggan sparas");ok(!timeline(3).some(e=>e[1]==="borje1"),"inte i tidslinjen");let b=0;run(EV.borje1());till(()=>{if(G.actors.some(a=>a.id==="borje"))b=1;return false},700);ok(!b,"körs inte igen")}
 /* avbruten: samma kväll, nästa dag */
 dag(3);ev();till(()=>G.bscen,9000);ok(G.bscen&&!kanStanga(),"kan inte stängas mitt i");{const b=G.bscen.b;b.gone=true}till(()=>!G.borjeEv,3000);ok(!sant()&&!P.lock&&G.hold===0,"avbruten släpper");ok(G.tl.some(e=>e[1]==="borje1")&&!S.dag.ev.includes("borje1"),"kommer igen samma kväll");
 G.tl=[];ev();ok(till(()=>sant()&&!G.borjeEv,9000),"andra försöket");
 dag(3);ev();till(()=>G.borjeEv&&G.order,4000,{svalt:1});stangDagen();till(()=>mode==="slut",3000);ok(S.sista.typ==="konflikt"&&!sant(),"stängd under scenen "+S.sista.typ);$("sheet").hidden=true;start();ok(G.tl[0]&&G.tl[0][1]==="borje1","först nästa dag");
 /* ingen räddning någon annanstans */
 for(const k of[1,2,4]){dag(k);let b=0;ev();till(()=>{if(G.actors.some(a=>a.id==="borje"))b=1;return false},900);ok(!b,"kapitel "+k+" utan Börje")}
 dag(4);S.flagg[BORJE_KLAR]=1;run(EV.borje2());{let of=0;till(()=>{const b=G.actors.find(a=>a.id==="borje");if(b&&b.arm==="offer")of=1;return false},2400);ok(!of&&!G.actors.some(a=>a.id==="borje"&&!a.gone),"besöket: handlar, äter, går")}
 /* äldre sparfiler */
 {const f=o=>{const r=Object.assign({v:2,night:5,cash:9},o);return flytta(Object.assign(S0(),r),r)};ok(f({kap:4}).flagg[BORJE_KLAR],"gammal fil i kapitel 4");ok(!f({kap:3}).flagg[BORJE_KLAR],"gammal fil i kapitel 3");const e=f({kap:4,epilog:1,flagg:undefined});ok(!e.epilog,"gammal epilog får sitt slut")}
 /* andrum */
 dag(4);G.storT=T;G.nemCd=0;till(()=>G.nem,200);ok(!G.nem,"Rosa väntar efter något stort");G.nemCd=0;ok(till(()=>G.nem,900),"och kommer sedan");
 ok(!vikter({id:"sture",psy:{sjalv:80,tem:80,hum:20,ber:10,agg:90,a:"konfront"},irr:99},1).kast===(T-G.storT<EKO.andrum[3]),"strid väntar");
 /* sista kunden */
 dag(5,{mal:{servera:KAPITEL[4].mal[0][1],satan:1,kent:1}});ok(G.actors.some(a=>a.id==="sista"),"han står där från början");G.time=EKO.stanger;const q=[];ok(till(()=>mode==="slut",12000,{varje(){for(const a of[P,...G.actors])if(a.sayT>0&&(a===P||a.id==="sista")&&q[q.length-1]!==a.say)q.push(a.say)}}),"sista kvällen tar slut");const rad=["Kan jag få en kokt med bröd nu?","Har du stått här hela tiden?","Ja.","Varför?","Jag är hungrig."];ok(rad.every((r,i)=>q.indexOf(r)>=0&&(!i||q.indexOf(r)>q.indexOf(rad[i-1]))),"samtalet "+q.join("|"));
 ok(S.epilog===1&&S.flagg[SLUT_KLAR]&&S.sista.klart==="Folkhemmets undergång"&&!$("sheet").hidden,"slutet och dagsavslutet");$("hm").click();ok(mode==="meny"&&!$("menu").hidden,"till huvudmenyn");S=load();$("sheet").hidden=true;S.sista.visad=1;start();ok(mode==="spel"&&!sistaDax()&&!G.actors.some(a=>a.id==="sista"),"spelet går vidare efteråt");
 /* stänger spelaren i förtid sista kvällen kommer han igen */
 dag(5,{mal:{servera:KAPITEL[4].mal[0][1],satan:1,kent:1}});stangDagen();till(()=>mode==="slut",2000);ok(!S.epilog&&malKvar().length===1,"inget slut vid tidig stängning");
 {const L=finalFilm();ok(L.find(s=>s.w==="borje"&&s.t).t==="Ta det här å ät."&&L[L.length-2].r==="BÖRJE WILL RETURN."&&/PINK PANTHER/.test(L[L.length-1].r),"slutfilmens texter")}
 /* den allra första striden är kortare och långsammare, sedan aldrig mer */
 dag(1);delete S.film.kast1;testStrid(null,60);till(()=>G.strid,600);ok(G.strid.lar&&G.strid.max<=18,"första striden kort "+G.strid.max);till(()=>G.strid.fas==="kamp",600);dag(1);testStrid(null,60);till(()=>G.strid,600);ok(!G.strid.lar&&G.strid.max>=26,"nästa full längd");
 /* kedja 1: gräl, strid, senap, städning, tillbaka */
 dag(2);G.warm=[{k:"korv",a:1,b:1,f:true},{k:"korv",a:1,b:1,f:true}];smu().stor=0;const kr0=S.cash;testStrid("stor",60);till(()=>G.strid&&G.strid.fas==="kamp",600);{const D=G.strid;for(let i=0;i<25;i++){const x=rnd(0,100),z=rnd(-60,-12);klick(x,yta(x,z)+.3,z,0,12,0)}G.warm.forEach(b=>b.kl=1);till(()=>!G.strid&&!G.slakt,9000)}till(()=>!(P.beast>0)&&!G.kok&&!G.combo,3000);const fl=vagnFl().length;ok(fl>10,"fläckar kvar "+fl);P.in=true;if(!G.open)hatch();P.lock=false;G.queue=[];G.tasks=G.tasks.filter(t=>t.amb);G.order=G.ask=G.gral=null;G.hold=0;G.lag=null;stada();till(()=>!vagnFl().length&&!(P.stad>0),900);ok(!vagnFl().length,"rent efter städning");const n0=S.dag.nojda;G.queue=[];G.hold=0;G.lag=null;G.order=G.ask=null;run(cust("trev"));ok(till(()=>S.dag.nojda>n0,3000),"vanlig service igen");
 /* kedja 2: stöld, jakt, dragkamp, tillbaka */
 dag(2);lay("korv");const a0=G.slots.find(Boolean);run(cust("trev"));till(()=>G.order,1500,{svalt:1});testRosa("stold","ketchup");const n=G.nem;n.g=(function*(){yield 1e9})();NEM.stjal(n,"ketchup");ok(!NEM.finns("ketchup"),"flaskan borta");P.in=false;P.x=n.a.x+30;P.y=n.a.y;const v0=a0.a;till(()=>false,60,{svalt:1});ok(a0.a>v0,"maten lagas vidare");n.X=P.x-WX-30;n.Z=(P.y-412)*KZ;n.a.x=n.X+WX;n.a.y=P.y;n.st="ESCAPING";NEM.ta();ok(!!G.kl,"dragkamp");till(()=>false,2,{svalt:1});NEM.slutKl("vinst");ok(P.bar.includes("ketchup"),"tillbaka i handen");P.in=true;till(()=>NEM.finns("ketchup"),60,{svalt:1});ok(NEM.finns("ketchup")&&!P.bar.length,"på sin plats");const m0=S.dag.nojda;till(()=>S.dag.nojda>m0||!G.order,2500);ok(G.storT>0,"andrum efter jakten");
 /* kedja 3: köp, sänd, konflikt, stäng */
 dag(2,{cash:2000});LIVE.kop();S.live.folj=400;ok(S.live.ag,"köpt");LIVE.starta();till(()=>G.live.st==="LIVE",400);G.konfT=T;let sl=0;const a1=BUSS.on("STREAM_ENDED",()=>sl++),a2=BUSS.on("WORKDAY_ENDED",()=>sl+=10);stangDagen();till(()=>mode==="slut",3000);a1();a2();ok(sl===11,"avräknat en gång "+sl);const F=S.live.folj;ok(F<400&&F>=360,"följare "+F);ok(Object.values(S.sista.bok).reduce((a,b)=>a+b,0)===S.sista.res,"summan");$("sheet").hidden=true;S=load();start();ok(S.live.ag&&S.live.folj===F,"kvar nästa dag");
 return JSON.stringify(fel.length?fel:"inga")}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T));b.close()
