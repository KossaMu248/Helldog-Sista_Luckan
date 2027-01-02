/* ===== ARBETSDAG, KASSABOK OCH KAPITEL ===== */
/* Alla belopp är kronor, alla tider minuter från midnatt samma arbetsdag (30*60 = 06.00 morgonen efter). Ändra balansen här */
const EKO={startkassa:250,oppnar:21*60,stanger:30*60,
 pris:{korv:12,burgare:26,brod:4},/* vad en ny enhet kostar hos Grossen vid dagsavslutet */
 takt:[14,25],/* sekunder mellan kunderna, delas med dragning() i vagn.js */
 minst:{korv:13,burgare:8,brod:17},/* så mycket finns alltid när dagen börjar, även med tom kassa */
 drift:{timme:22},/* gas och el. Platshyran beror på vagnen, se VAGN */
 forskott:.35,/* så många av kunderna betalar när de beställer */
 lagning:35,/* per sak som ligger omkull vid stängning */
 nodkassa:60,/* har man mindre än så efter avslutet skjuter Börje till mellanskillnaden. Det betalas inte tillbaka */
 andrum:[50,45,45,45,35],/* lugna sekunder efter en strid, jakt eller polis, per kapitel, innan nästa får börja */
 hall:1.5,/* sekunder man håller F */
 straff:{ordinarie:{rep:0,sav:0,svinn:0},tidigt:{rep:-5,sav:-10,svinn:.5},konflikt:{rep:-15,sav:-25,svinn:1},gripen:{rep:0,sav:0,svinn:.5},fyllan:{rep:-6,sav:0,svinn:1},saga:{rep:0,sav:0,svinn:.5},svamp:{rep:-2,sav:0,svinn:1},vaka:{rep:0,sav:0,svinn:.5},inlagd:{rep:0,sav:0,svinn:.5},hemma:{rep:0,sav:0,svinn:.5}}};
/* --- händelser som andra system kan lyssna på: BUSS.on("CUSTOMER_SERVED",d=>…) ---
   WORKDAY_STARTED WORKDAY_ENDED EARLY_CLOSURE CUSTOMER_SERVED CUSTOMER_LOST ORDER_REFUNDED PROPERTY_DAMAGED WORKSTATION_CLEANED HATCH_CLOSED EQUIPMENT_PURCHASED DAILY_SUMMARY_CREATED CHAPTER_STARTED */
const BUSS={L:{},on(n,f){(this.L[n]=this.L[n]||[]).push(f);return()=>{this.L[n]=this.L[n].filter(g=>g!==f)}},ut(n,d={}){for(const f of this.L[n]||[])try{f(d)}catch(e){console.error(n,e)}}};
/* --- kalendern --- */
const VD=["Fredag","Lördag","Söndag","Måndag","Tisdag","Onsdag","Torsdag"],veckodag=(n=S.night)=>VD[(n-1)%7],
 kl=(m,p=".")=>String((m/60|0)%24).padStart(2,"0")+p+String((m|0)%60).padStart(2,"0"),
 /* arbetsdagen heter samma sak hela natten, men klockan visar riktig veckodag efter midnatt */
 kalenderdag=()=>veckodag(S.night+(G.time>=24*60&&!iDag()?1:0)),tidKvar=()=>Math.max(0,EKO.stanger-G.time);
/* --- kassaboken: S.cash ändras bara här --- */
const KAT={forsaljning:"Försäljning",donationer:"Donationer",dricks:"Dricks",avtal:"Enligt avtal",bidrag:"Bidrag från Börje",ravaror:"Råvaror",drift:"Driftkostnader",aterbet:"Återbetalningar",forstord:"Förstörd mat",reparationer:"Reparationer",utrustning:"Utrustning",skadestand:"Skadestånd",boter:"Böter och avgifter",kommun:"Kommunala avgifter",skulder:"Betalda skulder",stold:"Stulet ur kassan",fylla:"Runda till hela baren",ovrigt:"Övrigt"},ALLTID=["forsaljning","ravaror","drift","aterbet","forstord","reparationer"];
const nyDag=()=>({n:S.night,kap:S.kap,fas:"PREPARATION",tid:EKO.oppnar,oppnad:0,kassa0:S.cash,rep0:S.rep,bok:{},kunder:0,nojda:0,forlorade:0,konflikter:0,skador:0,svinn:{korv:0,burgare:0,brod:0},kopt:0,ev:[],skuld:0,avr:0});
/* positivt = in, negativt = ut. Kassan går aldrig under noll. Ger tillbaka det som verkligen bokfördes */
function bokfor(kat,b){b=Math.round(b)||0;if(b<0)b=-Math.min(-b,Math.max(0,S.cash));if(!b)return 0;S.cash+=b;const D=S.dag;if(D&&!D.avr){D.bok[kat]=(D.bok[kat]||0)+b;S.tot[kat]=(S.tot[kat]||0)+b}return b}
const summa=(o,f)=>Object.entries(o).reduce((s,[k,v])=>s+(f(v,k)?v:0),0);
function svinn(k,brod){const D=S.dag;if(!D||mode==="meny")return;if(k)D.svinn[k]++;if(brod)D.svinn.brod++}
const slang=s=>{if(s&&!s.hk)svinn(s.k)};/* människokött kostar ingenting */
/* --- kunder: var och en räknas en gång, antingen nöjd eller förlorad --- */
function nyKund(c){if(c.kund||!S.dag||mode!=="spel")return;c.kund=1;S.dag.kunder++;(G.kunder=G.kunder||[]).push(c)}
function mattKund(c,kr){if(c.fick)return;c.fick=1;if(c.psy){kmin(c.id).nojd++;relat(c.id,c.dalig?-3:9)}nyKund(c);S.dag.nojda++;BUSS.ut("CUSTOMER_SERVED",{id:c.id,kr})}
function tappadKund(c,skal){if(!c.kund||c.fick||c.tapp)return;c.tapp=1;S.dag.forlorade++;BUSS.ut("CUSTOMER_LOST",{id:c.id,skal})}
function konflikt(c){if(!S.dag||c&&c.brk)return;if(c)c.brk=1;S.dag.konflikter++;G.konfT=T}
/* --- förskott och återbetalning --- */
const ordPris=O=>Math.max(5,Math.round((PRIS[O.k]+(O.bread?5:0))*omrPris()*passPris())+(S.recept?3:0)+BENNY.extra()-(O.rab||0));
function forskott(O){O.bet=bokfor("forsaljning",ordPris(O));kassa()}
/* kunden får p kr sammanlagt på notan. Det som redan är betalt dras av, blir det för mycket betalas det tillbaka */
function slutbetala(O,p){const d=p-(O.bet||0);O.bet=0;if(d)bokfor(d>0?"forsaljning":"aterbet",d)}
function aterbetala(O,skal){if(!O||!(O.bet>0))return 0;const b=-bokfor("aterbet",-O.bet);O.bet=0;if(b){BUSS.ut("ORDER_REFUNDED",{id:O.c.id,kr:b,skal});toast(`Återbetalt: −${b} kr`)}return b}
/* ===== KAPITEL ===== */
/* [mål, antal, text]. Ett kapitel tar så många arbetsdagar det tar. Målen följer med till nästa dag, och timeline() lägger ouppklarade händelser först */
const KAPITEL=[
 {n:"Korv med bröd och personangrepp",mal:[["servera",35,"Servera 35 kunder"],["ket",1,"Överlev frågan om ketchup"],["kent",1,"Ta emot Kommun-Kent"]]},
 {n:"The Pink Menace",mal:[["servera",35,"Servera 35 kunder"],["stold",1,"Bli bestulen av Rosa Pantern"],["ater",1,"Få tillbaka eller ersätt det stulna"],["bil",1,"Köp bilen i garaget"]]},
 {n:"Mannen i den rutiga västen",mal:[["servera",45,"Servera 45 kunder"],["borje",1,"Möt mannen i den rutiga västen"]]},
 /* gården och Kyrkbacken står inte som mål: han hamnar där ändå (utur.js) */{n:"Ut ur stan",mal:[["servera",50,"Servera 50 kunder"]]},
 {n:"Folkhemmets undergång",mal:[["servera",70,"Servera 70 kunder"],["satan",1,"Servera mannen i mörk kostym"],["kent",1,"Överlev ännu en inspektion"],["sista",1,"Servera den som är kvar vid stängning"]]}],
 MALEV={ket:"ket",kent:"kent",borje:"borje1",satan:"satan"};
const SISTAKAP=KAPITEL.length;
const kapNu=()=>KAPITEL[S.kap-1],malV=id=>id==="bil"?S.bil?1:0:S.mal[id]||0,malKvar=()=>kapNu().mal.filter(m=>malV(m[0])<m[1]);
function delmal(id){const m=kapNu().mal.find(m=>m[0]===id);if(!m||mode!=="spel")return;const v=S.mal[id]||0;if(v>=m[1])return;S.mal[id]=v+1;if(v+1===m[1])setTimeout(()=>toast("Delmål klart: "+m[2]),900)}
BUSS.on("CUSTOMER_SERVED",()=>delmal("servera"));
const kapHtml=()=>`<ul class="mal">${kapNu().mal.map(([k,n,t])=>{const v=Math.min(n,malV(k));return`<li class="${v>=n?"ok":""}">${t}${n>1?` (${v} av ${n})`:""}</li>`}).join("")}</ul>`;
/* ===== LÄGEN ===== */
const FASER={PREPARATION:["OPENING","CLOSING","DAY_SUMMARY"],OPENING:["OPEN","CLOSING","INCIDENT","DAY_SUMMARY"],OPEN:["INCIDENT","CLOSING","DAY_SUMMARY"],INCIDENT:["OPEN","CLOSING","DAY_SUMMARY"],CLOSING:["DAY_SUMMARY"],DAY_SUMMARY:["NEXT_DAY"],NEXT_DAY:["PREPARATION"]};
function fas(n){const D=S.dag;if(!D||D.fas===n)return true;if(!FASER[D.fas].includes(n)){console.warn("fas",D.fas,"till",n);return false}D.fas=n;D.fasT=0;return true}
/* det har nyss hänt något stort: då väntar nästa stora sak */
const andrum=()=>T-G.storT<EKO.andrum[S.kap-1];
const incident=()=>!!(G.borjeEv||G.lag||G.slakt||G.kok||G.combo||G.vild||G.vittne||G.strid||G.kl||G.smack||G.meter||G.gral||G.pvag||NEM.akt()||P.bar.length);
function dagTick(dt){const D=S.dag;if(!D||D.avr||G.klar)return;D.tid=G.time;if(G.strid||G.slakt||G.lag||G.kl||G.bscen||G.vild||G.nem&&G.nem.jag)G.storT=T;D.fasT=(D.fasT||0)+dt;
 if(D.fas==="PREPARATION"&&G.open){D.oppnad=G.time;fas("OPENING")}else if(D.fas==="OPENING"&&D.fasT>.6)fas("OPEN");
 if(G.closing)fas("CLOSING");else if(D.fas==="OPEN"&&incident())fas("INCIDENT");else if(D.fas==="INCIDENT"&&!incident())fas("OPEN");
 if(D.fas==="OPEN"&&G.time-(G.sparT||EKO.oppnar)>=30&&sparaDag())G.sparT=G.time;stangTick(dt)}
/* ===== SPARA MITT I KVÄLLEN ===== */
const NYCKEL0="sistaluckan.start";/* läget när dagen började, för "Börja om" */
/* kopian får tillbaka mat som ligger framme. Betalda men olevererade beställningar blir en skuld som betalas tillbaka vid laddning */
function sparaDag(){const D=S.dag;if(BIO.prov||RUSPROV||!D||D.avr||G.closing||G.slutar||G.over||incident()||!/spel|paus/.test(mode)||G.hell>0)return false;const C=JSON.parse(JSON.stringify(S)),O=G.order;
 for(const s of[...G.warm,...G.slots,G.tray&&G.tray.it])if(s){C.stock[s.k]++;if(s.hk)C.mk=(C.mk||0)+1}if(G.tray&&G.tray.bread)C.stock.brod++;
 C.dag.tid=G.time;C.dag.folk=FOLK.ut();C.dag.skuld=O&&O.bet>0?O.bet:0;C.dag.forlorade+=(G.kunder||[]).filter(c=>!c.fick&&!c.tapp).length;C.dag.g={sN:G.sN,wN:G.wN,heads:G.heads,revs:G.revs,pat:G.pat,ket:G.ket,cups:G.cups,heat:G.heat,bN:G.bN,stN:G.stN};C.dag.rus=RUS.ut();C.dag.grupp=GRUPP.ut();
 try{localStorage.setItem("sistaluckan",JSON.stringify(C));return true}catch(e){return false}}
function aterstall(){const D=S.dag,g=D.g;G.time=D.tid;G.sparT=D.tid;if(g)Object.assign(G,g);delete D.g;if(D.folk)FOLK.in_(D.folk);delete D.folk;GRUPP.in_(D.grupp);delete D.grupp;RUS.in_(D.rus);delete D.rus;D.fas="PREPARATION";G.tl=timeline(S.kap).filter(e=>!D.ev.includes(e[1]))}
/* äldre sparfiler: kvällsnumret var också kapitlet */
function flytta(s,ra){if(!(ra.v>=2)){s.kap=cl(s.night|0||1,1,4);s.v=2}/* "Ut ur stan" kom in före det sista kapitlet: den som var i slutet är kvar i slutet */if(!(ra.v>=3)){if(s.kap===4)s.kap=SISTAKAP;if(s.kapSedd===4)s.kapSedd=SISTAKAP;s.v=3}const D0=S0();s.stock=Object.assign(D0.stock,s.stock);for(const k of["night","cash","xp","rep","kap"])if(!Number.isFinite(s[k]))s[k]=D0[k];if(ra.vad===undefined)s.vad=s.omr==="skog"||s.pass==="dag"||s.recept?1:0;if(!s.vad)s.pass="natt";s.night=Math.max(1,s.night|0);s.cash=Math.max(0,Math.round(s.cash));s.kap=cl(s.kap|0,1,KAPITEL.length);s.live=Object.assign(D0.live,s.live);s.rus=rusFlytta(s.rus);s.grupp=grFlytta(ra.grupp);s.minns=minnsFlytta(ra.minns);s.gubben=gubbFlytta(ra.gubben,s);s.hos=hosFlytta(ra.hos,s);s.ingen=ingenFlytta(ra.ingen);s.nerv=nervFlytta(ra.nerv);s.kb=kbFlytta(ra.kb);s.tak=takFlytta(ra.tak);s.by=byFlytta(ra.by);s.hus=husFlytta(ra.hus);delete s.follow;{const n=sasNy();for(const k in n)if(!s.sas||!Array.isArray(s.sas[k])||!s.sas[k].every(Number.isFinite))(s.sas=s.sas||{})[k]=n[k]}/* den vagn som fanns före vagnhandeln */if(!ra.vagn)s.vagn=3;if(!VAGN[s.vagn|0])s.vagn=1;/* Börjes scen och slutet: den som redan passerat kapitel 3 har sett den gamla */if(!s.flagg||typeof s.flagg!=="object")s.flagg={};if(!ra.flagg&&(s.kap>3||s.mal&&s.mal.borje))s.flagg[BORJE_KLAR]=1;if(!ra.flagg&&s.epilog){/* slutet fanns inte då */s.epilog=0;s.mal={servera:KAPITEL[SISTAKAP-1].mal[0][1],satan:1,kent:1}}s.moral=moralFlytta(ra.moral,s);s.satan=satanFlytta(ra.satan,s);s.kommun=kommunFlytta(ra.kommun,s);s.bio=bioFlytta(ra.bio);if(s.dag&&(s.dag.n!==s.night||s.dag.avr||!s.dag.bok))s.dag=null;return s}
/* ===== STÄNGA I FÖRTID: håll F i vagnen ===== */
const kanStanga=()=>mode==="spel"&&!G.bscen&&P.in&&!P.lock&&!(G.strid&&G.strid.fas!=="kamp")&&!G.over&&!G.slutar&&!G.lag&&!G.slakt&&!G.combo&&!G.kok&&!G.smack&&!(G.hell>0)&&!G.bil&&!G.kl&&!(P.beast>0)&&!last();
const slutTyp=()=>G.closing||G.time>=EKO.stanger?"ordinarie":G.hold>0||G.strid||G.gral||G.meter||G.vittne||G.pvag||NEM.akt()||G.konfT&&T-G.konfT<20?"konflikt":"tidigt";
function fNer(){if(!kanStanga())return G.strid?0:rage();if(G.hf)G.hf.ner=1;else G.hf={t:0,ner:1,visa:0}}
function fUpp(){const H=G.hf;if(!H)return;H.ner=0;if(H.t<.3&&!H.visa){G.hf=null;if(G.pat<=35&&!G.strid)rage()}}
function visaStang(){if(kanStanga())G.hf={t:0,ner:0,visa:10};else toast("Det går inte att stänga just nu.")}
function stangTick(dt){const H=G.hf;if(H){if(!kanStanga())G.hf=null;else if(H.ner){H.t+=dt;if(H.t>.3)H.visa=4;if(H.t>=EKO.hall){G.hf=null;stangDagen()}}else{H.t=Math.max(0,H.t-dt*3);H.visa-=dt;if(H.visa<=0)G.hf=null}}stangRita()}
let stR="";function stangRita(){const H=G.hf,v=H&&H.visa>0,e=$("stang"),r=v?slutTyp():"";if(r!==stR){stR=r;e.hidden=!v;if(v){const s=EKO.straff[r];$("stH").textContent=G.strid?"Stäng luckan?":"Avsluta arbetsdagen?";$("stT").innerHTML=G.strid?"Arbetsdagen avslutas.<br>Väntande kunder försvinner.<br>Ekonomiska förluster tillkommer."+(LIVE.pa()?"<br>Livestreamen avbryts. Publiken blir förbannad.":""):r==="ordinarie"?"Kvällen är slut. Inga avdrag.":`Samtliga väntande kunder lämnar platsen.<br>Dagens återstående försäljning går förlorad.${LIVE.pa()?r==="konflikt"?"<br>Livestreamen avbryts. Du tappar följare.":"<br>Livestreamen avslutas.":""}<br>Ska du bara iväg en sväng? ${document.body.classList.contains("touch")?"Tryck på skylten i stället":"Tryck V i stället"}, så väntar kön.<br><b>${r==="konflikt"?"Mitt i en konflikt: rykte":"Rykte"} ${s.rep}, Popularitet ${s.sav}</b>`}}if(v)$("stF").style.width=cl(H.t/EKO.hall*100,0,100)+"%"}
const GAR=["Jaha. Tack för ingenting.","Men jag stod ju här!","Stänger du? Nu?","Jag går till kebaben.","Det här hamnar på nätet."];
function stangDagen(){if(!kanStanga())return false;const typ=slutTyp(),O=G.order,under=G.strid?"strid":G.gral||G.meter||G.vittne?"gral":"";G.slutar=typ;
 /* allt som pågår avbryts. Bara folk på gatan går vidare som vanligt */
 G.tasks=G.tasks.filter(t=>t.amb);if(O){aterbetala(O,"stängt");O.done="stangt"}if(G.tray){slang(G.tray.it);if(G.tray.bread)svinn(null,1)}
 Object.assign(G,{closing:true,tl:[],order:null,ask:null,tray:null,hold:0,evB:false,hush:false,ring:0,meter:null,ketEv:null,gral:null,mote:null,borjeEv:0,vittne:null,pvag:0,tint:0,sw:false,hf:null});P.phone=0;P.goal=null;drawAsk();fas("CLOSING");
 if(typ!=="ordinarie"){const s=EKO.straff[typ];S.rep+=s.rep;S.xp=Math.max(0,S.xp+s.sav);BUSS.ut("EARLY_CLOSURE",{typ,tid:G.time,ko:G.queue.length,kvar:tidKvar(),under})}
 G.mis="Stänger för kvällen";G.open=false;P.lock=true;pact("stang",1.5);roffe(typ==="konflikt"?"Nej. Nej. Hej då.":typ==="tidigt"?"Vi har stängt. Sedan nu.":"Stängt.");for(let i=0;i<7;i++)noise(.08,420+i*60,.3,i*.17);noise(.2,240,.6,1.3);renderCook();
 const rop=[...GAR].sort(()=>Math.random()-.5),ut=G.actors.filter(a=>!a.amb&&!a.gone&&a!==(G.nem&&G.nem.a));ut.forEach((a,i)=>run((function*(){yield .3+i*.35;if(TY[a.id]&&i<3)say(a,rop[i],{lv:typ==="konflikt"?3:1});a.item=a.sp.phone?"phone":null;yield*bye(a)})()));if(G.strid)stridStang();
 run((function*(){yield 1.6;P.lock=false;yield Math.min(4,1.6+ut.length*.5);G.over=true;yield .4;endNight(typ)})());return true}
/* ===== DAGSAVSLUT ===== */
const SLUTORD={ordinarie:["Verksamheten överlevde. Knappt.","Stängt enligt plan. Ingen är mer förvånad än Roffe.","Kvällen tog slut av sig själv."],tidigt:["Senapsrelaterad kapitulation.","Kundservice har tillfälligt upphört.","Stängt på grund av inre skäl."],konflikt:["Stängt på grund av mänsklig närvaro.","Dialogen avslutades med en plåtlucka.","Kunden hade rätt. Det gick inte att ha öppet."],fyllan:["Verksamheten hittades inte. Ägaren hittades liggande.","Stängt på grund av runda.","Kassan åkte på fest. Ägaren följde med."],svamp:["Verksamheten stod still. Skogen gjorde det inte.","Stängt på grund av en gran."],saga:["Verksamheten vilade. Ägaren också.","Stängt på grund av läsning."],vaka:["Verksamheten uteblev. Ägaren satt någon annanstans.","Stängt på grund av sällskap."],inlagd:["Ägaren observerades. Resultatet är inte klart.","Stängt på grund av bulle."],hemma:["Verksamheten stod ensam. Det gjorde inte ägaren.","Stängt på grund av säng."],gripen:["Ägaren fick skjuts hem. Sedan ut igen.","Stängt av en tredje part."]},
 SKAL={ordinarie:"Ordinarie stängning",tidigt:"Stängt i förtid",konflikt:"Stängt mitt i en konflikt",gripen:"Ägaren greps",fyllan:"Ägaren söp bort sig",saga:"Ägaren somnade",svamp:"Ägaren dansade bort",vaka:"Ägaren satt kvar hos någon",inlagd:"Ägaren lades in",hemma:"Ägaren gick och la sig"};
/* körs exakt en gång per arbetsdag. Resultatet är alltid kassan efter minus kassan före */
function avrakna(typ){const D=S.dag;if(D.avr)return S.sista;aterbetala(G.order,"stängt");for(const c of G.kunder||[])tappadKund(c,"stängt");
 /* mat som blev kvar: grillen slängs alltid, varmhållaren beroende på hur kvällen slutade */
 const sv=EKO.straff[typ].svinn;G.slots.forEach(slang);if(G.tray){slang(G.tray.it);if(G.tray.bread)svinn(null,1)}G.slots.fill(null);G.tray=null;G.warm.forEach((s,i)=>{if(i<Math.round(G.warm.length*sv))slang(s);else{S.stock[s.k]++;if(s.hk)S.mk=(S.mk||0)+1}});G.warm=[];
 const lag=G.los.filter(l=>l.ne).length;if(lag)bokfor("reparationer",-lag*EKO.lagning);stadkostnad();
 const tim=D.oppnad?Math.max(0,G.time-D.oppnad)/60:0;bokfor("drift",-(LA.hyra+omrHyra()+EKO.drift.timme*tim));
 /* Grossen fyller på det som gått åt. Slängd mat hamnar på egen rad. Har man redan köpt nytt för den flyttas kostnaden dit */
 let kopt_=0;for(const k in LA.lager){const p=EKO.pris[k];let n=Math.max(0,LA.lager[k]-S.stock[k]);n=Math.min(n,S.cash/p|0);const w=Math.min(n,D.svinn[k]);S.stock[k]+=n;bokfor("forstord",-w*p);bokfor("ravaror",-(n-w)*p);kopt_+=n*p;const m=Math.min((D.svinn[k]-w)*p,-(D.bok.ravaror||0),D.kopt);if(m>0){D.kopt-=m;for(const b of[D.bok,S.tot]){b.ravaror+=m;b.forstord=(b.forstord||0)-m}}}
 SAT.paslag(kopt_);if(S.cash<EKO.nodkassa)bokfor("bidrag",EKO.nodkassa-S.cash);
 S.rep=cl(S.rep,-99,99);const res=S.cash-D.kassa0,R={n:D.n,kap:D.kap,dag:veckodag(D.n),pass:S.pass,vader:VAD.nam,tid:G.time,typ,ord:pick(SLUTORD[typ]),bok:D.bok,res,intakt:summa(D.bok,v=>v>0),kostnad:-summa(D.bok,v=>v<0),kunder:D.kunder,nojda:D.nojda,forlorade:D.forlorade,konflikter:D.konflikter,skador:D.skador,rep:S.rep-D.rep0,kassa:S.cash,fel:G.wN,heads:G.heads,revs:G.revs,gripen:G.gripen,fylla:typ==="fyllan"?{kr:G.supKr||0,ol:G.olN||0,dans:G.dansN||0}:null,live:LIVE.rapport(),visad:0};
 fas("DAY_SUMMARY");D.avr=1;
 /* kapitlet går vidare när målen är klara, högst ett per dag */
 if(!malKvar().length&&!S.epilog){R.klart=kapNu().n;if(S.kap===UTURK.kap)UTUR.klart();if(S.kap<KAPITEL.length){S.kap++;S.mal={}}else S.epilog=1}
 S.tot.dagar=(S.tot.dagar||0)+1;S.tot.kunder=(S.tot.kunder||0)+D.kunder;S.tot.nojda=(S.tot.nojda||0)+D.nojda;S.hist.push({n:R.n,kap:R.kap,typ,res,intakt:R.intakt,kostnad:R.kostnad,kunder:R.kunder,nojda:R.nojda,kassa:R.kassa,bok:D.bok});if(S.hist.length>30)S.hist.shift();
 S.sista=R;S.night++;S.dag=nyDag();BUSS.ut("WORKDAY_ENDED",{n:R.n,typ,tid:R.tid});BUSS.ut("DAILY_SUMMARY_CREATED",R);return R}
const kr=v=>(v<0?"−":v>0?"+":"")+String(Math.abs(v)).replace(/\B(?=(\d{3})+$)/g,"\u00a0")+" kr";
function visaDag(){const R=S.sista,rad=(t,v,c="")=>`<div class="${c||(v<0?"ut":v>0?"in":"")}"><span>${t}</span><b>${kr(v)}</b></div>`;mode="slut";document.body.classList.add("bokslut");
 sheet(`<div class="bok"><header><h2>${R.dag} – ${kl(visTid(R.tid,R.pass==="dag"),":")}</h2><p>${R.ord}</p></header><div class="tvb"><div class="rader">${Object.keys(KAT).filter(k=>ALLTID.includes(k)||R.bok[k]).map(k=>rad(KAT[k],R.bok[k]||0)).join("")}${rad("Dagens resultat",R.res,"res "+(R.res<0?"ut":"in"))}</div>
 <dl><dt>Kunder serverade</dt><dd>${R.nojda} av ${R.kunder}</dd><dt>Förlorade kunder</dt><dd>${R.forlorade}</dd><dt>Konflikter</dt><dd>${R.konflikter}</dd><dt>Rykte</dt><dd>${R.rep>0?"+":R.rep<0?"−":""}${Math.abs(R.rep)}</dd><dt>Stängning</dt><dd>${SKAL[R.typ]}</dd><dt class="sm">Kassa</dt><dd class="sm">${kr(S.cash).replace("+","")}</dd></dl></div>
 ${R.gripen?`<p>Böter: ${R.gripen.b} kr.${R.gripen.n?` ${R.gripen.n} bitar kött togs som bevis.`:""} Du släpptes i gryningen. Ingen ville sitta i samma cell.</p>`:""}
 ${R.fylla?`<p>${R.fylla.ol} stor stark${R.fylla.dans?`, ${R.fylla.dans} danser`:""} och en runda till hela baren för ${R.fylla.kr} kr. Vagnen stod ensam. Du vaknar någon annanstans.</p>`:""}${R.typ==="vaka"?"<p>Du satt hos Evert hela natten. Vagnen stod mörk. Han slapp vara ensam.</p>":""}${R.typ==="hemma"?"<p>Du sov i huset vid bäcken. Vagnen stod ensam hela natten. Du vaknar där du somnade.</p>":""}${R.typ==="inlagd"?"<p>Du svimmade och fick ligga kvar. Vagnen stod ensam hela natten. Blodet hamnade hos någon annan. Han har börjat tycka om lök.</p>":""}${R.typ==="svamp"?"<p>Du tackade ja till en svamp. Vagnen stod ensam hela natten. Du vaknar på gården, var du än hade tänkt dig.</p>":""}${R.typ==="saga"?"<p>Du somnade över boken i Styggens stuga. Vagnen stod ensam hela natten. Ingenting är stulet.</p>":""}${LIVE.dagHtml(R.live)}<section><h3>${R.klart?`Kapitlet ”${R.klart}” är klart`:`Kapitel ${S.kap}: ${kapNu().n}`}</h3>${R.klart&&!S.epilog?`<p>Nästa: kapitel ${S.kap}, ${kapNu().n}.</p>`:""}${S.epilog?"<p>Folkhemmet har fallit. Vagnen står kvar.</p>":kapHtml()}</section>${KOM.dagHtml()}
 <p class="kn2"><button class="stor" id="nk">Nästa arbetsdag</button><button class="stor b" id="hm">Huvudmeny</button></p></div>
 <div class="tva"><div><h3>Rubriker</h3><ul>${R.heads.map(h=>`<li>${h}</li>`).join("")}</ul></div><div><h3>Recensioner</h3><ul>${R.revs.map(r=>`<li>${r[0]}/5. ${r[1]}</li>`).join("")}</ul></div></div>
 ${passHtml()}${bilHtml()}${sasHtml()}${vagnHtml()}${synasHtml()}${LIVE.butik()}<h3>Rusta vagnen</h3>${Object.entries(UPS).filter(([k])=>(k!=="mick"||S.live.ag||S.up.mick)&&(k!=="parasoll"||S.up.bord||S.up.parasoll)&&(k!=="grill"||S.up.grill||VAGN[vagnT()].max>VAGN[vagnT()].slots+1)).map(([k,u])=>`<div class="kop"><span><b>${u[0]}</b><br>${u[1]}</span><button data-u="${k}" ${S.up[k]||S.cash<u[2]?"disabled":""}>${S.up[k]?"Köpt":u[2]+" kr"}</button></div>`).join("")}`);
 const ut=()=>{document.body.classList.remove("bokslut");$("sheet").hidden=true};
 $("ark").querySelectorAll("[data-u]").forEach(b=>b.onclick=()=>{const k=b.dataset.u,u=UPS[k];if(S.up[k]||S.cash<u[2]||KOM.sparrat())return;bokfor("utrustning",-u[2]);S.up[k]=1;BUSS.ut("EQUIPMENT_PURCHASED",{id:k,kr:u[2]});kassa();save();const y=$("sheet").scrollTop;visaDag();$("sheet").scrollTop=y});
 $("ark").querySelectorAll("[data-vk]").forEach(b=>b.onclick=()=>{const k=+b.dataset.vk;if(k<vagnT()&&!b.dataset.ok){b.dataset.ok=1;b.textContent="Säker? Tryck igen";return}if(!kopVagn(k))return;kassa();noise(.4,500,.3);save();const y=$("sheet").scrollTop;visaDag();$("sheet").scrollTop=y});
 if(R3&&R3.vagnbild)for(const c of $("ark").querySelectorAll("[data-vb]"))try{R3.vagnbild(+c.dataset.vb,c)}catch(e){console.error(e)}
 $("ark").querySelectorAll("[data-pass]").forEach(b=>b.onclick=()=>{S.pass=b.dataset.pass;save();$("ark").querySelectorAll("[data-pass]").forEach(x=>x.classList.toggle("vald",x===b));if($("prog"))$("prog").innerHTML=progHtml(S.night,S.pass==="dag")});
 $("ark").querySelectorAll("[data-omr]").forEach(b=>b.onclick=()=>{const r=resPlan();flytta_(b.dataset.omr,r.fran,r.vagn,r.med);save();const y=$("sheet").scrollTop;visaDag();$("sheet").scrollTop=y});resKoppla();if($("kBil"))$("kBil").onclick=()=>{if(!kopBil())return;noise(.4,300,.3);const y=$("sheet").scrollTop;visaDag();$("sheet").scrollTop=y};
 $("kLive").onclick=()=>{if(!LIVE.kop())return;const y=$("sheet").scrollTop;visaDag();$("sheet").scrollTop=y};
 KOM.dagKoppla();$("nk").onclick=()=>{if(R.visad)return;R.visad=1;ut();start()};$("hm").onclick=()=>{ut();menu()}}
