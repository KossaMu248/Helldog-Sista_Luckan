"""Såserna tar slut, köps hos Grossen och sparas mellan kvällarna. Köpta tillbehör står i vägen där de syns."""
from common import *
T='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},ut={};window.TEST=1;
 const dag=(o={})=>{S=Object.assign(S0(),{night:2,cash:500},o);S.film={pant:1,kast1:1,mask:1,hund:1};document.getElementById("sheet").hidden=true;document.body.classList.remove("bokslut");start();G.actors=[];G.tl=[];G.spawnT=1e9;G.nemCd=1e9;G.iz=1;P.in=true;if(!G.open)hatch()};
 const pa=k=>{G.tray=null;addT(k);return!!(G.tray&&G.tray.s.includes(k))};
 dag();for(const k of["senap","stark"]){let n=0;const tot=sasKvar(k);while(pa(k)&&n<99)n++;ok(n===tot&&sasSlut(k),k+" räckte till "+n+" av "+tot);ok(!pa(k),k+" utan sås")}
 {let n=0;while(pa("ketchup"))n++;ok(n===8&&S.sas.ketchup[1]===1,"ketchupflaskan "+n);G.sw=true;CK[0]=LA.sas;for(let i=0;i<200&&G.ket<1;i++){G.sw=true;update(.05)}G.sw=false;ok(G.ket===8&&S.sas.ketchup[1]===0,"bytet "+G.ket);while(pa("ketchup"));G.sw=true;for(let i=0;i<100;i++){update(.05)}ok(G.ket===0&&!G.sw,"byter utan reserv")}
 /* kunden får avdrag i stället för att fastna */
 {const O={k:"korv",bread:true,s:["ketchup","senap","stark"],n:1};NEM.justera(O);ok(!O.s.length&&O.rab===30,"avdrag "+O.rab)}
 /* följer med till nästa kväll, även genom sparning */
 save();S=load();S.dag=null;S.night++;start();ok(Object.keys(SAS).every(sasSlut),"fylldes på av sig själv");
 /* Grossen */
 S.cash=100;const k0=S.cash;P.in=false;P.x=WX+640+GDX;P.y=412-374/KZ;GRO.reset();update(.05);ok(near()&&/senap/.test(near().n),"senapshyllan "+(near()&&near().n));near().f();ok(S.cash===k0&&GRO.korg.length===1,"betalt i förtid");GRO.gaUt();ok(!P.dorr,"gick utan att betala");GRO.betala();ok(S.sas.senap[0]===8&&S.cash===k0-SAS.senap.p&&!GRO.korg.length,"köp av senap");GRO.ta("senap");GRO.betala();ok(S.sas.senap[1]===1,"reserv");
 S.cash=0;GRO.ta("stark");GRO.betala();ok(GRO.korg.length===1&&S.cash===0,"köp utan pengar");GRO.lagg();ok(!GRO.korg.length&&!P.item,"ställa tillbaka");S.cash=500;const st0=S.stock.korv;GRO.ta("korv");GRO.betala();ok(S.stock.korv===st0+5&&S.cash===440,"korv");P.in=true;
 /* industriketchup och gamla sparningar */
 dag({up:{flaska:1}});S.sas.ketchup=[0,1];sasByt("ketchup");ok(G.ket===16,"stor flaska");const g=JSON.parse(JSON.stringify(S0()));delete g.sas;const m=flytta(Object.assign(S0(),g),g);ok(m.sas.senap[0]===8,"gammal sparning");g.sas={senap:"x"};ok(flytta(Object.assign(S0(),g),g).sas.senap[0]===8,"trasig sparning");
 /* ketchuptanten fastnar aldrig */
 dag();S.sas.ketchup=[3,0];run(EV.ket());for(let i=0;i<1200&&!G.ketEv;i++)update(.05);ok(S.sas.ketchup[1]===1,"tanten tar sista flaskan");
 /* tillbehören står på gatan bara när de är köpta */
 for(let v=1;v<5;v++){dag({vagn:v,up:{}});const X=koX(LA),Y=LA.x1+15;ok(NEM.fri(X,-26,2),"hinder utan skylt "+v);dag({vagn:v,up:{skylt:1,grill:1}});ok(!NEM.fri(X,-26,2)&&!NEM.fri(Y,-22,2),"går igenom tillbehören "+v)}
 return JSON.stringify({fel:fel.length?fel:"inga",ut})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T));b.close()
