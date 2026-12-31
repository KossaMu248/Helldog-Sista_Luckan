"""Kapitel 2 till 5: bilen som mål, Ut ur stan (gården och Kyrkbacken utan att stå som mål), mannen vid vagnen och äldre sparfiler. Kör: python3 tests/utur.py"""
from common import *
T='''()=>{window.TEST=1;window.UTURTEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click();const fel=[],ok=(v,t)=>{if(!v)fel.push(t)};
 const steg=n=>{for(let i=0;i<n;i++){G.spawnT=1e9;G.nemCd=1e9;update(.05)}},ladda=o=>{S=Object.assign(S0(),{night:9,cash:5000},o);S.film={hund:1,pant:1,kast1:1,mask:1,borje:1};S.satan.firstEncounterCompleted=S.satan.presented=true;$('sheet').hidden=true;$('menu').hidden=true;document.body.classList.remove('bokslut')},ny=o=>{ladda(o);start();G.tl=[];G.iz=1;steg(4)},natt=()=>{endNight('ordinarie');ok(mode==='slut'&&!$('sheet').hidden,'inget dagsavslut')},nasta=()=>{$('nk').click();G.tl=[];G.iz=1;steg(4)};
 /* bilen är ett mål i kapitel 2 och räknas också när den köps vid dagsavslutet */
 ny({kap:2,mal:{servera:35,stold:1,ater:1}});ok(malKvar().map(m=>m[0]).join()==='bil','bilen är inget mål');natt();ok(S.kap===2,'klart utan bil');ok(/Köp bilen/.test($('ark').textContent),'målet syns inte');$('kBil').click();ok(S.bil&&!malKvar().length,'köpet räknas inte');nasta();ok(S.kap===2&&!iSkog(),'hoppade');natt();ok(S.kap===3,'kapitel 3 kom inte');
 /* kapitel 3 till 4: lappen, gården, sedan kyrkbacken. Bara kunderna står som mål */
 ny({kap:3,bil:1,mal:{servera:45,borje:1}});natt();ok(S.kap===4&&kapNu().n==='Ut ur stan'&&kapNu().mal.length===1,'kapitel 4');ok(/Lapp på vagnen/.test($('ark').textContent)&&!$('ark').querySelector('[data-omr]'),'ingen lapp');nasta();ok(iSkog()&&S.vad===1&&mode==='spel','inte på gården');
 ok(/uppgrävt/.test(kanResa())&&!res('stad'),'gatan är hel');{const o=S;S=JSON.parse(SNAP);$('sheet').hidden=true;start();ok(iSkog()&&S.utur.gard===S.night,'börja om');G.tl=[];steg(4)}G.time=UTURK.klar+1;ok(!/uppgrävt/.test(kanResa()),'gatan blir aldrig hel');
 {const n=S.mal.servera||0;BUSS.ut('CUSTOMER_SERVED',{});ok(S.mal.servera===n+1,'kunder på gården räknas inte')}
 G.time=UTURK.klar;natt();ok(!/Lapp på vagnen/.test($('ark').textContent),'lappen igen');S.omr='stad';const kr=S.cash;nasta();ok(iKB()&&S.kb.besok===1&&mode==='spel','inte vid kyrkbacken');ok(S.cash===kr,'biljetten kostade '+(kr-S.cash));steg(60);ok(iKB()&&!P.lock,'fast vid kyrkbacken');
 KYBL.hem();steg(20);ok(!iKB()&&!iSkog()&&mode==='spel','kom inte hem');P.in=true;renderCook();hatch();ok(G.open,'luckan går inte att öppna');
 S.mal.servera=50;natt();ok(S.kap===5&&S.sista.klart==='Ut ur stan','kapitel 5');ok(S.utur.man===1||S.utur.man===2,'mannen glömd');nasta();ok(!iKB()&&!iSkog()&&G.actors.some(a=>a.id==='sista'),'mannen står inte på gatan');ok(S.utur.man===2,'scenen visades inte');
 /* den som väljer gården får vara där en dag, sedan kommer bussen */
 ny({kap:4,bil:1,vad:1,omr:'skog',utur:{gard:5}});ok(iSkog(),'fick inte välja gården');natt();S.omr='skog';nasta();ok(iKB(),'bussen kom aldrig');
 /* den som redan varit på båda ställena, eller spelar efter slutet, lämnas i fred */
 ny({kap:4,bil:1,vad:1,kb:Object.assign(S0().kb||{},{besok:2})});ok(!iKB()&&!iSkog(),'skickas i väg igen');ny({kap:5,bil:1,epilog:1});ok(!iKB()&&!iSkog(),'efter slutet');ny({kap:3,bil:1});ok(!iKB()&&!iSkog(),'för tidigt');ny({kap:4});ok(iKB(),'utan bil: bussen');
 /* äldre sparfiler */
 const f=o=>{const r=JSON.parse(JSON.stringify(Object.assign(S0(),{v:2,night:9},o)));return flytta(Object.assign(S0(),r),r)};ok(f({kap:4,mal:{servera:70}}).kap===5&&f({kap:4}).v===3,'slutet flyttades inte');ok(f({kap:3}).kap===3,'kapitel 3 flyttades');{const a=f({kap:4});ok(f(Object.assign(a,{v:3})).kap===5,'två gånger')}ok(f({v:3,kap:4}).kap===4,'nytt kapitel 4 flyttades');
 return JSON.stringify({fel})}'''
with sync_playwright() as p:
    b,pg=page(p,{'width':640,'height':360},alla=True);print(pg.evaluate(T));b.close()
