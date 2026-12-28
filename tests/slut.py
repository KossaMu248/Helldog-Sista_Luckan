"""Sluten (sluten.js): vilket som väljs, att vart och ett går att spela till slut, att de spelbara delarna aldrig låser sig, och att testmenyn inte rör det riktiga spelet."""
from common import *
T='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)};window.SLUTTEST=1;
 const dag=(o={})=>{FILM=null;filmStang();$("sheet").hidden=true;$("menu").hidden=true;document.body.classList.remove("bokslut");S=Object.assign(S0(),{night:9,kap:4,cash:300},o);S.kommun.sist=S.night;start();G.iz=1;G.tl=[];G.spawnT=1e9;G.nemCd=1e9;for(let i=0;i<4;i++)update(.05)};
 /* spelar vidare tills klar är sann. val: svaret på frågorna. lat: spelaren rör ingenting */
 const kor=(klar,val=0,lat=0)=>{const L=[],fas=new Set();let n=0,ft=0,si=null;while(!klar()&&n++<40000){if(FILM){const F=FILM,s=F.L[F.i];if(s&&s!==si){si=s;s.klar=true;if(s.t)L.push(s.t);if(s.r)L.push(s.r)}if(s&&s.val&&F.t>.4){L.push("? "+s.val.map(v=>v[0]).join(" | "));filmVal(Math.min(val,s.val.length-1));continue}filmTick(.15)}else if(G.final){const F=G.final;fas.add(F.k+F.fas);ft+=.05;if(!lat){F.skjut=1;const m=F.ny||(F.fi.slice().sort((a,b)=>Math.hypot(a.a.x-P.x,a.a.y-P.y)-Math.hypot(b.a.x-P.x,b.a.y-P.y))[0]||{}).a;if(m&&(F.k==="B"||P.sp.dog)){const x=m.x-P.x,z=(m.y-P.y)*KZ;K.ax=x*Math.cos(AZ)-z*Math.sin(AZ);K.ay=x*Math.sin(AZ)+z*Math.cos(AZ);K.shift=true}else K.ax=K.ay=0}SLUT.tick(.05)}else break}K.ax=K.ay=0;K.shift=false;ok(n<40000,"tar aldrig slut "+[...fas]);return{L,fas,ft}};
 const rent=t=>{ok(!FILM&&!G.final&&$("slH").hidden&&$("slP").hidden&&!document.body.classList.contains("final")&&!document.body.classList.contains("film"),"rester efter "+t);ok(P.sp===SP.roffe,"fel figur efter "+t)};
 try{
 /* vad man gjort avgör, och bara i kapitel 4 */
 const val=(ond,god,o)=>{dag();S.moral.corruption=ond;S.moral.compassion=god;o&&o();return MORAL.borjaSista()};
 ok(val(0,0)==="E","vanlig");ok(val(300,0)==="A","ond");ok(val(300,300)==="A","trehundra låser");ok(val(0,300)==="B","god");ok(val(150,150)==="D"||val(260,260)==="D","blandad");ok(val(0,0,()=>{S.satan.hasPurchasedSoul=true;S.satan.soul.state="SOLD";S.moral.flags.hasSoldSoul=true})==="C","såld själ");dag({kap:3});ok(MORAL.borjaSista()===null,"före kapitel 4");
 ok(["A","B","C","D","E"].every(SLUT.finns)&&!SLUT.finns("F"),"vilka som är byggda");
 /* hela vägen, som efter sista kunden */
 const m={A:["AB?",300,0],B:["",0,300],C:["",0,0],D:["",260,260],E:["",0,0]};
 for(const id in m){for(const v of[0,1]){if(v&&id==="A")continue;dag({epilog:1});S.moral.corruption=m[id][1];S.moral.compassion=m[id][2];if(id==="C"){S.satan.hasPurchasedSoul=true;S.satan.soul.state="SOLD";S.moral.flags.hasSoldSoul=true}let k=0;const c0=S.cash;spelaSlut(()=>{k++;mode="slut"});const R=kor(()=>k>0,v);const txt=R.L.join("|");
   ok(k===1&&S.flagg[SLUT_KLAR]===1&&S.moral.flags.endingCompleted&&S.moral.ending===id,id+" klart "+k+S.moral.ending);ok(R.L.length>8&&!/undefined|NaN|\\[object|null/.test(txt),id+" text "+(txt.match(/.{20}(undefined|NaN|object|null).{10}/)||""));ok(!/schizo|psyko|diagnos/i.test(txt),id+" ställer diagnos");ok(S.cash===c0,id+" ändrar kassan");rent(id+v);
   if(id==="A")ok(["Avag","Ahund","Aboss","Akna","Acut"].every(f=>R.fas.has(f)),"A saknar något "+[...R.fas]);if(id==="B")ok(["Balla","Ben","Bge"].every(f=>R.fas.has(f)),"B saknar något "+[...R.fas]);if("CDE".includes(id))ok(!R.fas.size,id+" är inte film")}}
 /* den som inte gör något fastnar inte */
 for(const k of["A","B"]){dag();SLUT.prov(k,1);ok(mode==="final","startar inte "+k);const R=kor(()=>mode==="spel",0,1);ok(R.ft<420,k+" tar för lång tid "+R.ft);rent("lat "+k)}
 /* paus och hoppa över */
 dag();SLUT.prov("A",1);{const e=c=>dispatchEvent(new KeyboardEvent("keydown",{code:c}));for(let i=0;i<20;i++)SLUT.tick(.05);const t=G.time;e("Escape");ok(G.final.paus&&!$("slP").hidden,"paus");const t0=G.final.t;for(let i=0;i<20;i++)SLUT.tick(.05);ok(G.final.t===t0,"går under paus");$("slF").click();ok(!G.final.paus,"fortsätt");ok(G.time===t,"klockan går");e("Escape");$("slX").click();ok(!G.final&&FILM,"hoppa över");kor(()=>mode==="spel");rent("hoppa")}
 /* testmenyn: allt på en kopia */
 for(const[id,del]of[["A",1],["B",1],["C"],["D"],["E"]]){dag();S.moral.corruption=7;const f=()=>JSON.stringify([S.moral,S.satan,S.cash,S.flagg,S.epilog]),a=f(),l=localStorage.getItem("sistaluckan"),x=P.x,g=G.time,n=G.actors.length;SLUT.prov(id,del);kor(()=>mode==="spel"&&!FILM);ok(f()===a,"provet av "+id+" ändrar spelet");ok(localStorage.getItem("sistaluckan")===l,"provet av "+id+" sparar");ok(P.x===x&&G.time===g&&G.actors.length===n,"provet av "+id+" flyttar något");rent("prov "+id);for(let i=0;i<20;i++)update(.05)}
 {const g=TEST().find(g=>g[0]==="Sluten");ok(g&&g[1].length===8,"fliken")}
 }catch(e){fel.push(String(e.stack).slice(0,600))}window.SLUTTEST=0;return JSON.stringify({fel:fel.length?fel:"inga"})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720},alla=True);pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T));b.close()
