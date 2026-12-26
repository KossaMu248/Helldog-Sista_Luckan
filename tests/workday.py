"""Arbetsdagen: förtida stängning med återbetalning, avräkning en gång, omladdning mitt i kvällen, gamla sparfiler."""
from common import *
T='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},sum=o=>Object.values(o).reduce((a,b)=>a+b,0),till=f=>{for(let i=0;i<6000&&!f();i++)update(.05)};
 /* öppna, låt en kund betala i förskott, stäng */
 P.in=true;hatch();G.tl=[];run(cust("sture"));till(()=>{if(G.ask&&G.ask.res===null)choose(0);return G.order});if(G.order&&!(G.order.bet>0))forskott(G.order);
 const b=G.order&&G.order.bet;ok(b>0,"förskott");sparaDag();const q=load();ok(q.dag.skuld===b,"skulden sparas");
 ok(stangDagen(),"stänger");ok(S.dag.bok.aterbet===-b,"återbetalt");till(()=>mode!=="spel");const R=S.sista;ok(mode==="slut","avslut");ok(sum(R.bok)===R.res&&R.kassa===S.cash,"resultatet stämmer");ok(R.kunder===R.nojda+R.forlorade,"kunderna stämmer");
 const k=S.cash,n=S.night;endNight();ok(S.cash===k&&S.night===n&&n===2,"avräknas en gång");ok(load().cash===k,"sparat");
 /* ladda den halva kvällen två gånger */
 localStorage.sistaluckan=JSON.stringify(q);S=load();$("sheet").hidden=true;start();const k1=S.cash;ok(k1===q.cash-b,"skulden betalas");S=load();start();ok(S.cash===k1,"bara en gång");
 /* äldre sparfil */
 localStorage.sistaluckan=JSON.stringify({v:1,night:3,cash:812,up:{grill:1},stock:{korv:3}});const g=load();ok(g.kap===3&&g.night===3&&g.cash===812&&g.stock.brod===S0().stock.brod&&g.vagn===3,"gammal sparfil");
 return JSON.stringify(fel.length?fel:"ok")}'''
with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T));b.close()
