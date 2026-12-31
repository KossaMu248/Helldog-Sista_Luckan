"""Grossens butik, Benny, panten, fyllan och uppvaknandet, och pausmenyn med testmenyns hemliga väg."""
from common import *
T='''()=>{const fel=[],ut={},ok=(v,t)=>{if(!v)fel.push(t)},vant=s=>{for(let i=0;i<s/.04;i++)update(.04)};
 const dag=(o={})=>{S=Object.assign(S0(),{night:2,cash:900},o);S.film={pant:1,kast1:1,mask:1,hund:1};S.pub={sedd:1};$("sheet").hidden=true;document.body.classList.remove("bokslut");mode="spel";start();G.tl=[];G.spawnT=1e9;G.nemCd=1e9;G.iz=1;P.in=true;if(!G.open)hatch();vant(1)};
 const st=(X,Z)=>{P.in=false;P.sitt=null;P.x=WX+X;P.y=412+Z/KZ;update(.04)},E=(re,t)=>{const q=near();if(!q||!re.test(q.n)){fel.push((t||"")+" väntade "+re+" fick "+(q&&q.n)+" vid "+[P.x-WX|0,Z0(P.y)|0]);return}q.f()};
 const ga=(X,Z,max=30)=>{let t=0;while(t<max){const p={X:P.x-WX,Z:Z0(P.y)};if(Math.hypot(X-p.X,Z-p.Z)<12)return true;const w=NEM.hitta(p,{X,Z})[0]||{X,Z},dx=w.X-p.X,dz=w.Z-p.Z,l=Math.hypot(dx,dz)||1;K.ax=(dx*Math.cos(AZ)-dz*Math.sin(AZ))/l;K.ay=(dx*Math.sin(AZ)+dz*Math.cos(AZ))/l;update(.04);t+=.04}K.ax=K.ay=0;fel.push("kom inte till "+[X,Z]+" utan "+[P.x-WX|0,Z0(P.y)|0]);return false};
 /* 1. Grossen: gå från vagnen, in, handla allt, försök smita, betala, ut */
 dag();P.in=false;leave();ga(170,110);ga(560,110);ga(1200,110);ga(1590,-166);K.ax=K.ay=0;E(/Gå in till Grossen/);vant(2);ok(GRO.inne(P),"inte inne hos Grossen");const t0=G.time,kr0=S.cash,lag=S.stock.korv;
 for(const[v,X,Z]of GRO.HYLLA){ga(X+GDX,Z);K.ax=K.ay=0;E(new RegExp("^Ta "),v)}ok(GRO.korg.length===6,"famnen "+GRO.korg.length);ok(S.cash===kr0,"betalt i förtid");ok(G.time>t0,"klockan står");
 ga(723+GDX,-276);K.ax=K.ay=0;E(/Gå ut/);vant(1);ok(GRO.inne(P),"smet utan att betala");const sum=GRO.sum();ga(776+GDX,-325);K.ax=K.ay=0;E(/Betala/);ok(S.cash===kr0-sum,"fel summa "+(kr0-S.cash)+" mot "+sum);ok(S.stock.korv===lag+5,"korven kom inte fram");ga(723+GDX,-276);K.ax=K.ay=0;E(/Gå ut/);vant(2);ok(!GRO.inne(P)&&!P.dorr,"kom inte ut");ok(NEM.fri(P.x-WX,Z0(P.y)),"fast i dörren");
 /* 2. burkar: inga pengar förrän i automaten */
 {const c=G.cans[0],k=S.cash;st(c.x-WX+16,Z0(c.y));E(/burken/);ok(S.cash===k&&S.pase===1,"pengar för burk på gatan");S.pase=7;st(PLATSER.pant.X,-168);E(/Panta 7/);ok(S.cash===k+14&&S.pase===0,"panten "+(S.cash-k))}
 /* 3. Benny: alla fyra valen, och att de påverkar kvällen */
 {G.ask=null;const d0=dragning();for(const v of[[2,0],[2,1],[1,0],[3]]){if(BENNY.B){BENNY.satt("kors");vant(4)}st(BENNY.B.x-WX,Z0(BENNY.B.y)+42);vant(1);E(/Benny/);vant(1);ok(G.ask&&G.ask.who==="Benny","ingen dialog");for(const w of v){if(G.ask)G.ask.res=w;vant(1.5)}vant(7);if(G.ask){G.ask.res=-1;vant(.5)}}ok(dragning()>d0+.2,"skylten drar inte "+(dragning()-d0));ok(S.keb.fred===S.night&&S.keb.at===1,"vapenvila eller kebab")}
 /* 4. öl och dans, sedan golvet */
 dag({cash:1000});G.tl=[];st(560,-1172-PUBD);{/* ölen känns först när glaset är tomt. Dricker han fort tar kvällen slut, annars säger Maggan nej, och då är det dansen som avgör */for(let i=0;i<16&&!G.supt&&!RUS.R.nek;i++){const q=near();if(q&&/stor stark|en till/.test(q.n)){q.f();ut.disk=1}else FYL.ol();/* en gäst kan stå i vägen vid disken */(ut.f=ut.f||[]).push(+G.full.toFixed(2));vant(3.6);st(560,-1172-PUBD)}const n=G.olN;ut.ol=n;ut.nek=RUS.R.nek;ok(n>=4&&n<=6,"antal öl "+n);ok(S.cash<1000-n*49+1,"ölen kostade inget");for(let i=0;i<14&&!G.supt;i++){st(650,-1268);FYL.dansa();vant(9)}ok(G.supt,"kvällen tar aldrig slut");vant(24);ok(S.vak!=null,"ingen plats att vakna på");ok(mode==="slut","dagen tog inte slut "+mode);ok(S.sista&&S.sista.typ==="fyllan"&&S.sista.bok.fylla<0,"dagsavslutet "+(S.sista&&S.sista.typ));ut.runda=S.sista&&S.sista.bok.fylla}
 const plats=S.vak;$("nk").click();ok(!P.in&&P.fall>0,"ligger inte");ok(S.vak===null,"vaknar varje dag");const v=VAKNA[plats];ok(Math.abs(P.x-WX-v.X)<2,"fel plats");vant(8);ok(!(P.fall>0),"reser sig inte");
 for(const v of VAKNA)ok(NEM.fri(v.X,v.Z),"vaknar i ett hinder "+[v.X,v.Z]);/* därifrån till vagnen */for(const v of VAKNA){st(v.X,v.Z);G.actors=[];if(v.Z<-300)ga(v.X>1000?1200:190,-640);if(v.Z<-300)ga(v.X>1000?1200:190,-150);ga(cl(v.X,-300,560),110,60);ga(170,110);ga(LA.x1+27,18,60);K.ax=K.ay=0;G.cans=[];ok(near()&&near().n==="Gå in i vagnen","når inte vagnen från "+[v.X,v.Z])}
 /* 5. för mycket dans räcker också */
 dag({cash:600});G.olN=2;G.full=.7;let d=0;while(!G.supt&&d<15){st(650,-1268);G.actors=G.actors.filter(a=>PUB.F.maggan&&a===PUB.F.maggan.a);const q=near();if(q&&/^Dansa/.test(q.n)){q.f();d++}else{fel.push("ingen dans: "+(q&&q.n));break}vant(8)}ut.dans=d;ok(G.supt,"dansen tar aldrig slut");
 return JSON.stringify({fel:fel.length?fel:"inga",ut})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.wait_for_function('window.ALLA');pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T))
    # kaffefläcken: tio tryck första gången, sedan ett
    pg.evaluate("()=>{document.getElementById('sheet').hidden=true;document.body.classList.remove('bokslut','svimma');mode='spel';G.over=false;paus()}")
    h="document.querySelector('#ark h2').textContent"
    for i in range(9): pg.click('#flack')
    a=pg.evaluate(h);pg.click('#flack');c=pg.evaluate(h);pg.evaluate("unsheet();paus()");pg.click('#flack');print('fläcken',a=="Meny" and c=="Testmeny" and pg.evaluate(h)=="Testmeny");b.close()
