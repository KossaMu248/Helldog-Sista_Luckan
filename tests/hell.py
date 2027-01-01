"""Gasmasken: filmscen i helskärm varje gång, dansen, efterspelet som trappas av, och att spelet går vidare."""
from common import *
T='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},ut={};
 S=S0();S.night=3;S.film={mask:1};start();G.tl=[];G.spawnT=1e9;G.nemCd=1e9;G.iz=1;P.in=true;if(!G.open)hatch();
 for(let v=0;v<2;v++){const c0=S.cash;S.dag.mask=0;G.heat=100;window.FILMTEST=1;update(.05);ok(mode==="scen"&&FILM&&FILM.L.length===4,"ingen helskärm "+v);ok(!(G.hell>0),"dansen börjar före filmen "+v);
  let i=0;while(FILM&&i++<400)filmTick(.05);window.FILMTEST=0;ok(mode==="spel"&&G.hell>0&&G.tona===1,"dansen börjar inte efter filmen "+v);
  let forr=1,hopp=0,b0=0,tid=0;const sent=G.time;for(i=0;i<1200&&!hellUt();i++){update(.05);hellHit()}ok(G.hK>0,"kast ger inget "+v);/* fingrarna syns stora i takten, och tangenttipsen nämner dem aldrig */if(!v){hud();ok(!/Fingret|Båda/.test($("keys").textContent),"fingret i tipsen")}const n=G.hN;
  while(G.hell>0&&i++<2400){update(.05);tid+=.05;hellHit();if(!(G.hell>0))break;const k=hellKvar(),b=beat();hopp=Math.max(hopp,forr-k);if(b<b0-1e-6)fel.push("takten går baklänges");forr=k;b0=b;ok(!(G.hell>0)||G.heat<=100,"hettan")}
  ok(tid>4&&tid<5.2,"efterspelet "+tid);ok(hopp<.1,"ljuset hoppar "+hopp);ok(forr<.01,"ljuset släcks inte");ok(G.hN===n,"kast räknas i efterspelet");ok(G.heat===0&&!G.fly.length&&G.time===sent&&S.cash===c0+G.hK,"städas inte upp "+v);
  const folk=()=>G.actors.filter(a=>!a.gone&&!a.amb).length;for(i=0;i<500;i++){update(.05);G.spawnT=1e9;G.heat=0}ok(G.time>sent,"klockan står");ok(!P.lock&&mode==="spel","låst");ut["fort"+v]=+hopp.toFixed(3)}
 return JSON.stringify({fel:fel.length?fel:"inga",ut})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T));b.close()
