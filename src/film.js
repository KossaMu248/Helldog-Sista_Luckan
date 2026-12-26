/* ===== FILMSCENER ===== */
/* En scen är en lista bilder. sc: riktiga gatan {at,vh,el}. w: figur i närbild (z = bildhöjd, mindre är närmare).
   t: undertext, r/r2: rubrik, bg: bakgrund, mood/arm/arm2/item/ry som i anim(), ro: lutning, push: zoom, w2: figur till */
let FILM=null;
/* hel=1: hela skärmen (kvällens slut). Annars en liten ruta medan spelet går vidare, och done körs direkt */
let PIP=null;
function pip(L,done){if(PIP)pipSlut();PIP={L,i:-1,t:0,u:0};document.body.classList.add("pip");pipNext();done&&done()}
function pipNext(){const F=PIP;if(!F)return;if(++F.i>=F.L.length)return pipSlut();F.t=0;bildStart(F,"pi",.85)}
function pipSlut(){PIP=null;document.body.classList.remove("pip")}
function pipTick(dt){if(G.slakt&&PIP)pipSlut();if(!PIP)return;PIP.t+=dt;PIP.u+=dt;if(PIP.t>PIP.d)pipNext()}
/* text, rubrik, ljud och röst när en bild börjar. Används av både rutan och helskärmen */
function bildStart(F,id,fart=1){const s=F.L[F.i],t=s.t||"";F.d=(s.d||cl(1.5+t.length*.062,2.1,6))*fart;$(id+"N").textContent=t&&s.w?SP_(s.w).n:id==="pi"&&s.r?s.r:"";$(id+"T").textContent=t||(id==="pi"&&s.r2)||"";
 if(s.smäll){tone(s.w==="hund"?85:62,1.1,"sawtooth",.2,34);noise(.7,s.w==="hund"?300:700,.35)}else if(F.i===0){tone(55,2.4,"triangle",.14,49);tone(82,2.4,"triangle",.07,73)}
 if(t&&s.w)voice(SP_(s.w),t,s.lv||1)}
/* introt: man kan inte röra sig förrän kameran är ute och alla figurer är laddade */
const last=()=>mode==="spel"&&G.iz<1;
function film(L,done,hel){if(!R3||!L.length||window.TEST&&!window.FILMTEST){done&&done();return}
 if(!hel)return pip(L,done);
 if(FILM)filmSlut();/* två filmer samtidigt låser annars spelet */
 FILM={L,i:-1,t:0,u:0,done,m:mode};mode="scen";for(const k in K)K[k]=false;G.sw=false;P.goal=null;document.body.classList.add("film");$("film").hidden=false;filmNext()}
function filmNext(){const F=FILM;if(!F)return;if(++F.i>=F.L.length)return filmSlut();const s=F.L[F.i];F.t=0;bildStart(F,"fi");$("fiR").hidden=!s.r;$("fiR").innerHTML=s.r?`<b>${s.r}</b><span>${s.r2||""}</span>`:""}
function filmSlut(){const F=FILM;if(!F)return;FILM=null;mode=F.m;document.body.classList.remove("film");$("film").hidden=true;F.done&&F.done()}
function filmTick(dt){T+=dt;FILM.t+=dt;FILM.u+=dt;if(FILM.t>FILM.d)filmNext()}
function filmTryck(){if(FILM&&FILM.u>.6&&FILM.t>.2)filmNext()}
const SP_=w=>SP[w]||TY[w].sp;
function*scen(L){film(L)}
$("film").addEventListener("pointerdown",e=>{e.stopPropagation();if(e.target.closest("#fiX"))filmSlut();else filmTryck()});

/* --- manus --- */
const DAG=["Fredag","Lördag","Söndag","Måndag","Tisdag","Onsdag","Torsdag"];
/* starten: ingen film. Kameran börjar nära Roffe i riktiga spelvärlden och glider ut till spelvyn (R3.draw läser G.iz, 0 nära, 1 klar) */
const INZ=6,INTAL=[["En kväll till.","Samma gata. Samma frågor."],["Det regnar. Skönt.","Då stannar de trevliga hemma."],["Lugnt än så länge.","Det brukar gå över."],["Då så. Korv.","Hur svårt kan det vara."]];
let inR=[],inN=0,izT=0;/* Roffes två repliker medan kameran glider ut */
function intro(){if(window.TEST&&!window.INTROTEST||RM&&window.ALLA)return;G.iz=RM?.74:0;izT=0;inN=0;inR=S.night===1?["Stockholm. Nästan en miljon människor.","Och ingen av dem kan läsa en meny."]:S.rep>40&&S.night%2?["De har börjat gilla mig.","Märkligt."]:INTAL[S.night%4];$("inT").textContent="";const b=document.body.classList;b.remove("intro","introut");void $("stage").offsetWidth;b.add("intro")}
function introTick(dt){if(!(G.iz<1))return;if(mode!=="spel"&&mode!=="paus")G.iz=1;else {const redo=window.ALLA||window.TEST||(izT+=dt)>30;G.iz=Math.min(redo?1:.75,G.iz+dt/INZ);if(!redo&&G.iz>=.75&&$("inT").textContent!=="Laddar…")$("inT").textContent="Laddar…"}const b=document.body.classList,t=inR[inN];if(t&&mode==="spel"&&G.iz>[.15,.44][inN]&&G.iz<.7){inN++;$("inT").textContent=t;P.say=t;P.sayT=1.4;P.lv=1;voice(SP.roffe,t,1)}if(G.iz>.76)b.add("introut");if(G.iz>=1)b.remove("intro","introut")}
function slutFilm(n,e){const h=G.sedd.hund,q=h?["ledsen","Jag höll mig lugn. Nästan hela kvällen."]:G.wN>2?["irr","Hälften fick fel mat. Ingen märkte det."]:e>=1200?["glad",e+" kronor. Nästan värt det."]:["lugn","Ingen dog. Det räknas."];
 return[{sc:{at:[20,70,-20],vh:360,el:.3},bg:"gryning",r:"Kväll "+n+" är över",r2:G.sN+" serverade. "+S.cash+" kr i kassan.",d:3.2},{w:"roffe",z:44,dy:-2.5,bg:"gryning",ry:-.3,mood:q[0],t:q[1]},{w:"roffe",z:86,dy:-17,bg:"gryning",ry:0,arm:"fuck",arm2:h?"fuck":"hips",mood:"irr",push:-1,t:"God natt, Stockholm."}]}
const gripenFilm=n=>[{w:"polis",z:44,dy:1,bg:"gata",ry:.25,t:"Namn?",d:1.8},{w:"roffe",z:44,dy:-2.5,bg:"gata",ry:-.25,mood:"ledsen",t:"Korv."},{w:"roffe",z:92,dy:-23,bg:"gryning",ry:0,arm:"boja",arm2:"boja",item:"boja",item2:"boja",mood:"irr",push:-1,r:"Kväll "+n+" är över",r2:"Den slutade i arresten.",d:3}];
const hundFilm=()=>[...(S.film.hund?[]:[{w:"roffe",z:40,dy:-1,bg:"ilska",mood:"arg",ro:-.06,t:"Jag är lugn."}]),{w:"roffe",z:35,dy:-.5,bg:"ilska",mood:"rasande",sk:1,push:5,lv:4,t:"JAG ÄR LUGN!",d:1.7},{w:"hund",z:74,dy:3,bg:"ilska",ry:-.3,sk:1,push:4,lv:5,smäll:1,t:"GRRRAAAH!",d:2}];
const maskFilm=()=>[...(S.film.mask?[]:[{w:"roffe",z:40,dy:-1,bg:"gift",mood:"irr",ry:-.25,t:"Håll i korven."}]),{w:"roffe",z:36,bg:"gift",mood:"arg",gm:1,dy:3,smäll:1,d:1.7},{w:"roffe",z:84,dy:-14,bg:"gift",gm:2,arm:"cheer",arm2:"cheer",mood:"rasande",sk:1,push:3,lv:4,t:"NU KÖR VI!",d:1.6}];
const borjeFilm=()=>[{w:"borje",z:78,dy:-17,bg:"ljus",ry:.25,arm:"hips",arm2:"hips",push:3,d:2.2,r:"Börje",r2:"Köper åt andra."},{w:"borje",z:31,bg:"ljus",ry:.2,t:"En burgare. Den är inte till mig."},{w:"roffe",z:38,bg:"gata",mood:"irr",dy:-1,t:"Det är aldrig till dig, Börje."}];
const kentFilm=()=>[{w:"kent",z:39,dy:2,bg:"ljus",ry:.25,ro:-.05,t:"Kommunen. Vi har fått ett tips."},{w:"roffe",z:38,bg:"gata",mood:"irr",dy:-1,t:"Ge tillbaka det."}];
const pantFilm=()=>[{w:"pant",z:80,dy:-15,bg:"gata",ry:1.15,arm:"peka",arm2:"down",push:3,t:"Den där.",d:2.2},{w:"pant",z:40,dy:-1,bg:"gata",ry:.3,t:"Nej. Den andra.",d:1.8},{w:"roffe",z:38,bg:"gata",mood:"irr",dy:-1,t:"Vilken jävla andra?"}];
const satanFilm=()=>[{w:"satan",z:42,dy:4,bg:"ilska",ry:.2,smäll:1,t:"God kväll, Roffe."},{w:"roffe",z:38,bg:"gata",mood:"irr",dy:-1,t:"Jaså. Du också."}];
/* alla scener i rad, i sin fulla längd */
function allaScener(){const f=S.film;S.film={};const L=[hundFilm,maskFilm,borjeFilm,kentFilm,pantFilm,satanFilm].flatMap(x=>x()).concat(slutFilm(S.night,S.cash-G.start));S.film=f;film(L)}
/* visa en scen högst en gång per kväll (varje=1) eller en gång per sparat spel */
function*engang(k,L,varje){if(varje?G.sedd[k]:S.film[k])return;G.sedd[k]=S.film[k]=1;yield*scen(L())}
