"""Vagnarna: mått, byte med inbyte, gamla sparningar, en hel kväll på varje vagn. Affischerna och hur många som hittar dit."""
from common import *
T='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},ut={};window.TEST=1;
 const ny=(v,o={})=>{S=Object.assign(S0(),{vagn:v,night:2,stock:{korv:30,burgare:20,brod:30}},o);S.film={pant:1,kast1:1,mask:1,hund:1};document.getElementById("sheet").hidden=true;document.body.classList.remove("bokslut");start();G.tl=[];G.nemCd=1e9;G.spawnT=1e9;G.iz=1;P.in=true;if(!G.open)hatch()};
 ok(S0().vagn===(window.VAGN0||1),"nytt spel börjar inte på första vagnen");
 for(let v=1;v<5;v++){ny(v);const L=VAGN[v];ok(LA===L&&WMAX===L.varm&&G.slots.length===L.slots&&G.warm.length===L.kall,"fel mått "+v);
  ok(CK[0]>=L.r0&&CK[0]<=L.r1,"Roffe utanför "+v);for(const k in ST)ok(ST[k][0]>=L.r0-1&&ST[k][0]<=L.r1,"når inte "+k+" "+v);
  for(let i=0;i<L.varm;i++){const p=varmPos(L,i);ok(Math.abs(p[0]-L.klart[0])<L.klart[1]/2+5,"mat utanför brickan "+v+" "+i)}
  for(const k in DISK)ok(DISK[k][0]>L.x0-1&&DISK[k][0]<L.x1,"utanför disken "+k+" "+v);
  if(window.R3)for(let i=0;i<L.slots;i++){const p=R3.slotPos(i,L.slots);ok(isFinite(p.x!==undefined?p.x:p[0]),"grillplats "+v)}
  for(let i=0;i<L.slots+2;i++)lay("korv");ok(G.slots.every(Boolean),"grillen går inte att fylla "+v);
  let i=0;while(i++<1200&&G.slots.some(s=>s&&!s.f&&s.a<.95))update(.05);ut["tid"+v]=+(i*.05).toFixed(1);
  K.right=true;for(i=0;i<200;i++)update(.05);K.right=false;ok(CK[0]<=L.r1+.01,"går ut till höger "+v);K.left=true;for(i=0;i<200;i++)update(.05);K.left=false;ok(CK[0]>=L.r0-.01,"går ut till vänster "+v)}
 /* en färdig bit går alltid att rädda, även när det är fullt bland det färdiga */
 for(let v=1;v<5;v++)for(const g of[0,1]){ny(v,{up:g?{grill:1}:{}});const n=G.slots.length;ok(WMAX>=n,"varmhållaren rymmer inte grillen "+v+" "+g);G.warm=[];G.order=null;G.tray=null;CK[0]=ST.grill[0];for(let i=0;i<n;i++)G.slots[i]={k:"korv",a:1,b:1,f:true};
  for(let i=0;i<n;i++)slot(i);ok(!G.slots.some(Boolean)&&G.warm.length===n,"alla gick inte att ta upp "+v+" "+g);
  while(G.warm.length<WMAX)G.warm.push({k:"korv",a:1,b:1,f:true});const s=G.slots[n-1]={k:"korv",a:1,b:1,f:true};slot(n-1);for(let i=0;i<600;i++)update(.05);ok(G.slots[n-1]===s&&s.b===1,"brann fast den räddats "+v+" "+s.b);G.warm.pop();slot(n-1);ok(!G.slots[n-1]&&G.warm.length===WMAX,"kom inte upp när det blev plats "+v)}
 ok(ut.tid1>ut.tid3&&ut.tid3>ut.tid4,"grillarna är lika snabba");
 /* byta */
 ny(1);S.cash=0;ok(!kopVagn(2)&&S.vagn===1,"köp utan pengar");S.cash=VAGN[2].pris-VAGN[1].varde;ok(kopVagn(2)&&S.vagn===2&&S.cash===0,"köpet stämmer inte");const c0=S.cash;ok(kopVagn(1)&&S.cash===c0+VAGN[2].varde-VAGN[1].pris,"försäljningen stämmer inte");
 let ring=0;for(let a=1;a<5;a++)for(let b=1;b<5;b++)if(a!==b){S.vagn=a;S.cash=9999;kopVagn(b);kopVagn(a);ring=Math.max(ring,S.cash-9999)}ok(ring<=0,"går att tjäna på att byta fram och tillbaka");
 S.up.grill=1;S.vagn=3;satVagn();ok(platserN()===8,"större grill på trean");S.vagn=1;satVagn();ok(platserN()===LA.max,"större grill på ettan");
 /* gamla sparningar får behålla sin vagn */
 const g=JSON.parse(JSON.stringify(S0()));delete g.vagn;delete g.aff;const m=flytta(Object.assign(S0(),g),g);ok(m.vagn===3&&m.aff,"gammal sparning");
 /* affischer */
 ny(1);S.rep=0;const d0=dragning();S.cash=1000;for(const a of AFF)affischera(a);ok(affN()===AFF.length,"affischer fattas");ok(S.cash===1000-AFF.reduce((s,a)=>s+a.p,0),"affischkostnad");const kr=S.cash;affischera(AFF[0]);ok(S.cash===kr,"betalar två gånger");
 ok(dragning()>d0+.3,"affischer drar inte");ut.drag=[+d0.toFixed(2),+dragning().toFixed(2)];S.night+=3;ok(affN()===0,"affischer sitter för länge");S.night-=3;
 S.aff={};P.in=false;for(const a of AFF){const p=PL.find(q=>q.aff===a);let nadd=0;for(let v=0;v<16&&!nadd;v++)for(const r of[20,30,40,50,60,70]){const X=a.X+Math.sin(v*.3927)*r,Z=a.Z+Math.cos(v*.3927)*r;if(r<a.r&&NEM.fri(X,Z)){P.x=WX+X;P.y=412+Z/KZ;const n=near();if(n&&n.aff===a){nadd=1;break}}}ok(nadd,"når inte affisch "+a.id)}P.in=true;
 return JSON.stringify({fel:fel.length?fel:"inga",ut})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T));b.close()
