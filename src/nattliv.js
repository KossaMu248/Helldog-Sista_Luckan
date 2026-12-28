/* ===== NATTLIVET: berusade gäster, vänner, gräl, ordningsvakten Micke och stängningen =====
   Bygger på folket i pub.js: samma personer, samma vägar, inga nya figurer. `fyll` (0-1) är hur full en gäst är. PUB anropar steg(), hem(), nekas(), micke() och prat().
   Lägen i f.mal utöver pubens egna: "brak" (gräl), "samlas" (står kvar utanför vid stängning), "taxiko" (väntar på taxi). f.nl är personens eget minne här.
   Alla väntetider har ett slut. Ingen blir kvar liggande: de reser sig själva om ingen hjälper till */
const NATK={start:[.12,.42],stam:[.25,.5],drick:.0034,/* per sekund vid ett glas, gånger hur mycket personen tål */tung:.12,/* så ofta kommer någon redan för full */
 svaj:.3,/* härifrån syns det */ramla:.015,/* risk per sekund till fots */ligg:[9,14],illa:.68,illaRisk:.42,nekas:.72,ut:.95,
 brak:[70,150],brakMax:48,samlas:[7,20],rusch:1.7,flackar:4,torkar:150};
const NL=(()=>{
 let brT=0,br=null,utT=0,ru=0,sn=0;
 const X_=a=>a.x-WX,Z_=a=>Z0(a.y),av=(a,X,Z)=>Math.hypot(X_(a)-X,Z_(a)-Z),n_=f=>f.nl||(f.nl={tal:rnd(.6,1.6)}),fri=f=>f.a&&f.mal==="plats"&&!f.vag.length&&!f.res&&f.plats&&(!f.plats.sitt||f.sit>=1)&&f.plats.kat!=="TOILET",namn=f=>f.a.sp.n,k_=f=>cl((f.fyll-NATK.svaj)/(1-NATK.svaj),0,1);
 /* ställen där det kan ta emot: var han står, åt vilket håll. Alla ligger intill vägen hem */
 const STALLEN=[[742,-806,1.2],[126,-452,-1.57],[222,-385,-2.6],[262,-196,3.14],[1188,-420,1.57]];
 const SAML=[[610,-772],[648,-762],[735,-770],[786,-776],[838,-768],[566,-764]];
 const PRAT={glad:["Jag älskar den här puben. Jag älskar dig med.","Vet du vad du är? Du är en bra människa.","Vi borde åka till Åland. Nu.","Det här är min låt. Alla är min låt."],full:["Jag är inte full. Golvet är fullt.","Var satt jag? Vem satt jag?","Jag ska bara vila ögonen. Och benen.","Säg till Micke att jag är nykter. Säg det långsamt."]};
 const ILLA=["Inte skorna. Inte skorna.","Det var nog korven. Det var inte korven.","Ingen såg det där."],LIGG=["Marken är jätteskön.","Jag ligger här frivilligt.","Kan någon stänga av gatan?"],VAN=["Upp med dig. Vi går hem.","Så ja. En fot i taget.","Jag har dig. Tyvärr."];
 const GRAL=[["Du sitter på min plats.","Det är en stol.","Det är MIN stol. Sedan 2009."],["Du sa att du skulle bjuda.","Jag sa att jag skulle KUNNA bjuda.","Det är samma sak!"],["Det var min jacka.","Alla jackor är svarta.","Min luktar dill!"],["Du skrattade åt min dans.","Var det en dans?","Säg om det där."]];
 function reset(){brT=rnd(35,80);br=null;utT=0;ru=0;G.spy=[]}
 /* par: stammisarna hör ihop två och två, resten också. De tar hand om varandra */
 function borja(folk){sn=S.night;const st=folk.filter(f=>f.stam),ov=folk.filter(f=>!f.stam);for(const L of[st,ov])L.forEach((f,i)=>f.grupp=(f.stam?"stam":"par")+(i/2|0));for(const f of folk){f.nl=null;n_(f);f.fyll=rnd(...(f.stam?NATK.stam:NATK.start))}}
 const van=f=>PUB.folk.find(g=>g!==f&&g.grupp===f.grupp);
 /* någon kommer till puben. Några få är redan för fulla, och en paus gör en nyktrare */
 function kom(f){const n=n_(f);f.fyll=Math.random()<NATK.tung?rnd(.74,.86):Math.max(rnd(.08,.3),f.fyll-.3);n.ok=n.vom=0;n.led=null}
 const sag=(f,L,o={})=>{if(f.a&&!(f.a.sayT>0))say(f.a,pick(L),{d:2.8,...o})};
 const nara=(X,Z)=>P.in?0:cl(1.15-Math.hypot(P.x-WX-X,Z0(P.y)-Z)/520,0,1);
 function flack(X,Z){G.spy.push({X,Z,s:.35,t:0,r:Math.random()*6.28,id:Math.random()});while(G.spy.length>NATK.flackar)G.spy.shift()}
 function fall(f,d){const a=f.a,n=n_(f);if(n.ner>0||!a||a.pos3)return;const vx=(a.tx-a.x),vz=(a.ty-a.y)*KZ,l=Math.hypot(vx,vz)||1;n.F=NEM.fallplan(X_(a),Z_(a),Math.atan2(vx,vz),vx/l*60,vz/l*60,a);n.ner=n.ner0=d||rnd(...NATK.ligg);n.hj=0;n.sa=0;a.rock=a.lean=0;a.item=null;a.ry3=n.F.ry;const h=nara(X_(a),Z_(a));if(h>0){noise(.16,190,.5*h);tone(95,.22,"square",.1*h,40)}BUSS.ut("NPC_FELL",{id:f.id,a})}
 /* --- varje gäst, varje bildruta. Sant betyder att puben inte ska röra personen nu --- */
 function steg(f,dt){const a=f.a,n=n_(f);
  /* ligger. Den som får hjälp är uppe fortare */if(n.ner>0){n.ner-=dt;a.tx=a.x;a.ty=a.y;a.ry3=n.F.ry;n.F.X=X_(a);n.F.Z=Z_(a);NEM.fallpos(a,n.F,n.ner0-n.ner,n.ner,a.sp);if(!n.sa&&n.ner0-n.ner>1.6){n.sa=1;sag(f,LIGG)}if(n.ner<=0){NEM.fallslut(a);a.ry3=null;a.arm=a.arm2="down";f.fast=0}return true}
  if(n.vom)return kraks(f,n,dt);
  /* vännen stannar och hjälper */if(n.led){const g=n.led,m=g.nl;if(!g.a||g.mal!==f.mal)n.led=null;else{const d=av(a,X_(g.a),Z_(g.a));if((m.ner>0||m.vom)&&d<74){a.tx=a.x;a.ty=a.y;a.ry3=Math.atan2(g.a.x-a.x,Z_(g.a)-Z_(a));a.arm=m.ner>0?"offer":"klapp";a.arm2="down";a.lean=m.ner>0?.3:.1;n.hjT=(n.hjT||0)+dt;if(!m.vs){m.vs=1;sag(f,VAN)}if(m.ner>1.3&&n.hjT>1.8)m.ner=1.3;n.sv=1;return true}if(n.hjT){n.hjT=0;m.vs=0;a.ry3=null;a.arm="down";a.lean=0}if(d<40&&!f.vag[0]?.d){a.tx=a.x;a.ty=a.y;return true}a.sd=d>95?92:Math.max(48,g.a.sd)}}
  if(f.vag.length){const w=f.vag[0],k=k_(f);
   /* vakten släpper inte in den som är för full */if(f.mal==="plats"&&f.plats&&f.plats.inne&&!w.d&&!n.ok&&!PUB.inne(a)&&av(a,700,-905)<64){n.ok=1;const M=PUB.F.micke;if(f.fyll>NATK.nekas&&M&&M.a&&!M.hem&&!M.jobb){say(M.a,pick(["Inte ikväll. Gå hem och drick vatten.","Nej. Du vet varför. Eller så vet du inte, och då är det därför.","Kom tillbaka när du bara är en."]),{d:3});sag(f,["Jag är jättenykter. Fråga honom. Fråga vem som helst.","Men min jacka är där inne. Tror jag."]);BUSS.ut("BOUNCER_ACTION",{typ:"nekad",id:f.id,a});PUB.v.hemUte(f);return true}}
   if(k>0&&!w.d&&!PUB.inne(a)&&!f.res&&!a.sitt){/* svajar och går inte rakt */const v=(a.sp.v||0),dx=a.tx-a.x,dz=(a.ty-a.y)*KZ,l=Math.hypot(dx,dz);n.sd0=n.sd0||a.sd||70;if(!n.led)a.sd=n.sd0*(1-.34*k);a.rock=Math.sin(T*2.2+v)*.17*k;a.lean=.05+.1*k*(1+Math.sin(T*1.3+v));n.sv=1;if(l>40){const s=Math.sin(T*1.15+v)*30*k*dt,X=X_(a)-dz/l*s,Z=Z_(a)+dx/l*s;if(NEM.fri(X,Z,12)){a.x=WX+X;a.y=412+Z/KZ}}
    if(f.mal!=="vagn"){if(k>.25&&!PUB.folk.some(g=>g.nl&&g.nl.ner>0)&&Math.random()<NATK.ramla*k*dt)fall(f);
     /* det tar emot */if(f.fyll>NATK.illa&&!n.vomT)for(const s of STALLEN)if(av(a,s[0],s[1])<110){n.vomT=1;if(Math.random()<NATK.illaRisk&&NEM.fri(s[0],s[1],10)){n.vom={s,t:0,g:0};a.rock=0}break}}}
   else if(n.sv)lugn(a,n);return false}
  if(n.sv)lugn(a,n);
  /* dricker */if(f.mal==="plats"&&f.plats&&(a.item==="ol"||f.plats.kat==="PUB_BAR"))f.fyll=Math.min(1,f.fyll+NATK.drick*n.tal*dt);
  /* på toaletten går det åt */if(f.plats&&f.plats.kat==="TOILET"&&f.fyll>NATK.illa&&!n.tT&&f.sit>=1){n.tT=1;f.fyll-=.22;const h=nara(300,-1240);if(h>0)ulk(h)}
  if(f.mal==="samlas"){n.t-=dt;if(!n.stod){n.stod=1;a.ry3=rnd(-.8,.8);a.arm=pick(["hips","cross","shrug"]);a.arm2="down";if(Math.random()<.5)sag(f,["Ska vi ta korv?","Vart går vi nu? Hem? Hem.","Någon har min jacka.","Klockan kan inte vara så mycket."])}a.look3=Math.sin(T*.6+(a.sp.v||0))*.5;if(n.t<0||PUB.pavag()>3){n.stod=0;PUB.v.stall(a);if(n.taxi)PUB.v.ga(f,[{X:1180,Z:-712},{X:1262+rnd(-20,20),Z:-650+rnd(-14,14),h:"NPC_REACHED_TAXI_AREA"}],"taxiko"),n.t=70;else PUB.v.hemUte(f)}return true}
  if(f.mal==="taxiko"){n.t-=dt;a.arm=a.arm2="ficka";a.ry3=.4;const x=PUB.taxi();if(x&&x.st==="vantar"&&!x.f){x.f=f;f.vantar=0;PUB.v.stall(a);PUB.v.ga(f,[{X:1360,Z:-706}],"taxi")}else if(n.t<0){PUB.v.stall(a);PUB.v.ga(f,[{X:1200,Z:-690},{X:1200,Z:-150},{X:1215,Z:130},{X:2100,Z:150}],"hem")}return true}
  return f.mal==="brak"}
 const lugn=(a,n)=>{n.sv=0;a.rock=0;a.lean=0;if(n.sd0){a.sd=n.sd0;n.sd0=0}};
 const ulk=h=>{noise(.42,260,.2*h);tone(120,.4,"sawtooth",.03*h,70);noise(.5,900,.12*h,.32)};
 function kraks(f,n,dt){const a=f.a,q=n.vom,[X,Z,ry]=q.s;q.t+=dt;if(!q.fr){a.tx=WX+X;a.ty=412+Z/KZ;if(av(a,X,Z)<13||q.t>7){q.fr=1;q.t=0}return true}
  a.tx=a.x;a.ty=a.y;a.ry3=ry;a.arm="belly";a.arm2="belly";a.item=null;const s=Math.max(0,Math.sin(q.t*2.3));a.lean=Math.min(.5,q.t*.5)+s*.16;a.rock=0;
  if(q.g<2&&q.t>1.3+q.g*2.1){if(!q.g)flack(X_(a)+Math.sin(ry)*32,Z_(a)+Math.cos(ry)*26);else if(G.spy.length)G.spy[G.spy.length-1].s=.62;q.g++;const h=nara(X,Z);if(h>0)ulk(h);if(q.g===1)BUSS.ut("NPC_SICK",{id:f.id,a})}
  if(q.t>6.2){n.vom=0;f.fyll=Math.max(.4,f.fyll-.24);a.lean=0;a.ry3=null;a.arm=a.arm2="down";f.fast=0;sag(f,ILLA)}return true}
 /* --- går hem: en full gäst får sällskap av sin vän --- */
 function hem(f,v){n_(f).vomT=0;if(f.fyll<.42)return;const g=van(f);if(g&&fri(g)&&Math.random()<.85)g.nl.ga={t:T+1.5,v,f}}
 const vill=f=>{/* för full: toaletten eller hem i stället för en till */const n=n_(f);n.tT=0;return f.fyll>.84&&Math.random()<.7};
 /* --- stängningen: folk blir stående utanför, sedan korv, taxi eller hem --- */
 function rusa(){ru=1;BUSS.ut("NIGHTLIFE_RUSH",{});if(G.open&&P.in)toast("Puben stänger. Nu blir det folk.")}
 function samlas(f){if(Math.random()>.7)return false;const L=SAML.filter(s=>!PUB.folk.some(g=>g.a&&g.nl.sp===s&&(g.mal==="samlas")));if(!L.length)return false;const n=n_(f),s=pick(L);n.sp=s;n.t=rnd(...NATK.samlas);n.taxi=Math.random()<.35;n.stod=0;PUB.v.ga(f,[{X:690,Z:-775},{X:s[0],Z:s[1]}],"samlas");return true}
 const rusch=()=>ru&&/CLOSING|CLEARING|CLOSED_FOR/.test(PUB.lage)&&G.time<EKO.stanger-8?NATK.rusch:1;
 /* --- grälet utanför: två gäster, Micke går emellan om det drar ut på tiden --- */
 function brak(){const L=PUB.folk.filter(f=>fri(f)&&f.fyll>.28&&!f.nl.ga),a=pick(L),b=a&&pick(L.filter(f=>f.grupp!==a.grupp));if(!b)return false;br={a,b,t:0,i:0,rt:0,L:pick(GRAL),fas:"ut",s:0};for(const[f,X]of[[a,592],[b,646]]){f.gp=f.plats;PUB.v.ga(f,[{X:690,Z:-775},{X,Z:-768}],"brak")}return true}
 const micke=()=>{const M=PUB.F.micke;return M&&M.a&&!M.a.gone&&!M.hem?M:null};
 function slutBrak(){const q=br;br=null;for(const f of[q.a,q.b]){if(!f.a||f.mal!=="brak")continue;const n=n_(f);if(n.ner>0){NEM.fallslut(f.a);n.ner=0}PUB.v.stall(f.a);const p=f===q.b&&PUB.oppet()&&PUB.v.plats(f);if(p)PUB.v.in_(f,p);else PUB.v.hemUte(f)}const M=micke();if(M&&M.jobb==="brak")M.jobb="hem"}
 function brakTick(dt){const q=br,{a,b}=q;q.t+=dt;if(!a.a||!b.a||a.mal!=="brak"||b.mal!=="brak"||q.t>NATK.brakMax)return slutBrak();if(q.fas==="ut"){if(!a.vag.length&&!b.vag.length){q.fas="gral";q.rt=0;BUSS.ut("NPC_ARGUMENT",{a:a.id,b:b.id})}return}
  if(!(a.nl.ner>0))a.a.ry3=Math.PI/2;if(!(b.nl.ner>0))b.a.ry3=-Math.PI/2;q.rt-=dt;const M=micke();
  if(q.fas==="gral"){for(const f of[a,b])if(!(f.nl.ner>0))f.a.lean=.06+.05*Math.max(0,Math.sin(T*3+(f===a?0:2)));if(q.rt<0){if(q.i>=3){if(q.lugn||Math.random()<.35){q.fas="slut";q.rt=2.6;say(a.a,pick(["Äh. Det är inte värt det.","Du har rätt. Jag vet inte ens vad vi grälar om."]),{d:2.4});return}/* knuffen */q.fas="knuff";q.rt=2.4;a.a.arm=a.a.arm2="offer";say(a.a,"MEN FLYTTA PÅ DIG DÅ!",{d:1.8,lv:3});fall(b,6);viral(3,"brak");if(M&&!M.jobb)M.jobb="brak";return}const f=q.i%2?b:a;f.a.arm=pick(["point","shrug","hips"]);f.a.arm2="hips";say(f.a,q.L[q.i],{d:2.2,lv:q.i>1?2:1});q.i++;q.rt=2.5;if(q.i===3&&M&&!M.jobb)M.jobb="brak"}}
  else if(q.fas==="knuff"){if(q.rt<0&&(M&&M.framme||q.t>NATK.brakMax-12||!M)){q.fas="slut";q.rt=3.4;a.a.arm=a.a.arm2="down";a.a.lean=0;if(M&&M.framme)say(M.a,pick(["Nu räcker det. Åt varsitt håll.","Du går hem. Du går in. Så var det klart.","Jag har stått här i elva år. Det är aldrig värt det."]),{d:3,lv:2});BUSS.ut("BOUNCER_ACTION",{typ:"brak",id:a.id,a:a.a})}}
  else if(q.rt<0&&!(b.nl.ner>0))slutBrak()}
 /* --- Micke lämnar sin plats: "brak" ute eller "ut" (hämtar en gäst som fått nog) --- */
 const POST=[744,-944],UTVAG=[[700,-905],[704,-766]];
 function gaM(k,dt){const a=k.a,w=k.v[0];if(!w)return true;if(w.d){const d=PUB.D.fram;d.oppen=Math.max(d.oppen,1.1);if(d.o<.7){a.tx=a.x;a.ty=a.y;return false}}a.tx=WX+w.X;a.ty=412+w.Z/KZ;a.ry3=null;a.arm=a.arm2="down";a.sd=96;const d=av(a,w.X,w.Z);k.vt=(k.vt||0)+dt;if(d<(w.d?9:14)){k.v.shift();k.vt=0}else if(k.vt>3){const l=Math.min(d,90*dt)/d;a.x+=(a.tx-a.x)*l;a.y+=(a.ty-a.y)*l}return!k.v.length}
 function mickeJobb(k,dt){if(!k.jobb||!k.a||k.a.gone){k.jobb=null;return false}const a=k.a,p=(X,Z,d)=>({X,Z,d});if(PUB.lage==="CLOSED_FOR_NIGHT"&&k.jobb!=="hem"&&!PUB.inne(a))k.jobb="hem";
  if(k.jobb!==k.jv){k.jv=k.jobb;k.framme=0;const inne=PUB.inne(a),ut=inne?PUB.v.ut():[];k.v=k.jobb==="brak"?UTVAG.map(q=>p(...q)):k.jobb==="ut"?[...PUB.v.in(),p(655,-1068)]:[...ut,...(av(a,...POST)>60?[p(700,-905)]:[]),p(...POST)]}
  if(k.jobb==="ut"&&(!k.mal||!k.mal.a||k.mal.mal!=="plats"))k.jobb="hem";
  if(gaM(k,dt)){if(k.jobb==="hem"){k.jobb=k.jv=k.mal=null;k.framme=0;return false}a.tx=a.x;a.ty=a.y;a.arm=a.arm2="hips";if(k.jobb==="brak"){a.ry3=-Math.PI/2;k.framme=1}else if(!k.framme){k.framme=1;k.pt=2.6;const f=k.mal;a.ry3=Math.atan2(f.a.x-a.x,Z_(f.a)-Z_(a));say(a,pick(["Du är klar för idag. Kom.","Jackan. Dörren. I den ordningen.","Sista varningen var för en timme sedan."]),{d:2.6,lv:2})}else if((k.pt-=dt)<0){const f=k.mal;sag(f,["Jag var ändå på väg.","Hälsa Maggan att hon är bäst."]);BUSS.ut("BOUNCER_ACTION",{typ:"ut",id:f.id,a:f.a});if(fri(f)){f.gp=f.plats;PUB.v.hemInne(f)}k.jobb="hem"}}
  return true}
 function tick(dt){if(!G.spy)G.spy=[];/* regnet sköljer bort fläckarna */for(const s of G.spy){s.t+=dt;if(s.t>NATK.torkar*(VAD.nu.regn>.2?.6:1.4))s.s-=dt*.05}if(G.spy.some(s=>s.s<=.05))G.spy=G.spy.filter(s=>s.s>.05);
  for(const f of PUB.folk){const g=f.nl&&f.nl.ga;if(g&&T>g.t){f.nl.ga=null;if(fri(f)&&g.f.a&&g.f.mal==="hem"){f.gp=f.plats;PUB.v.ga(f,g.v.map(w=>({...w,h:undefined})),"hem");f.nl.led=g.f}}}
  if(br)brakTick(dt);else if(PUB.lage==="OPEN"||PUB.lage==="LAST_CALL"){if((brT-=dt)<0){brT=brak()?rnd(...NATK.brak):12}}
  /* den som fått alldeles nog */utT-=dt;if(utT<0){utT=5;const M=micke(),f=PUB.oppet()&&PUB.folk.find(f=>f.fyll>=NATK.ut&&fri(f)&&f.plats.inne);if(f&&M&&!M.jobb&&!br){M.jobb="ut";M.mal=f;utT=60}}}
 /* --- det Roffe kan göra --- */
 const hjalp=()=>P.in?null:PUB.folk.find(f=>f.a&&f.nl&&(f.nl.ner>1.7&&f.nl.ner0-f.nl.ner>.8||f.nl.vom&&f.nl.vom.fr)&&!f.nl.hj&&!PUB.inne(P)&&av(f.a,P.x-WX,Z0(P.y))<66);
 function naraE(){if(P.in||iSkog()||iDag()||P.beast>0||P.sitt||P.dorr)return null;const f=hjalp();if(f){const v=!!f.nl.vom;return{n:v?`Stötta ${namn(f)}`:`Hjälp upp ${namn(f)}`,f(){const n=f.nl;n.hj=1;if(n.ner>0)n.ner=Math.min(n.ner,1.5);P.dir=f.a.x>P.x?1:-1;noise(.12,500,.2);roffe(pick(v?["Få ut det. Inte åt mitt håll.","Andas. Genom näsan. Nej, inte så.","Det går över. Det gör det alltid."]:["Upp med dig. Marken är kall.","Så. Benen under dig. Båda.","Jag har lyft tyngre korvar."]));MORAL.handla("hjalptFull",{c:f.a});S.rep++;pat(6);const a=f.a;run((function*(){yield 2.6;if(f.a===a)say(a,pick(["Tack. Du är en bra människa. Eller två.","Du luktar korv. Det är tryggt.","Det här glömmer jag aldrig. Vad heter du?"]),{d:2.8})})())}}}
  const X=P.x-WX,Z=Z0(P.y),s=(G.spy||[]).find(s=>Math.hypot(s.X-X,s.Z-Z)<46);if(s)return{n:"Spola bort det",f(){G.spy.splice(G.spy.indexOf(s),1);noise(1,1900,.22);noise(.7,700,.16,.2);if(Math.abs(s.X)<460&&s.Z>-240)S.rep++;roffe(pick(["Borta. Det har aldrig hänt.","Tio års erfarenhet av sås. Det här är samma sak.","Någon måste. Det är alltid jag."]))}};
  if(br&&br.fas==="gral"&&!br.lugn&&Math.hypot(X-625,Z+768)<105)return{n:"Säg åt dem",f(){br.lugn=1;br.rt=Math.max(br.rt,2.4);roffe(pick(["Hörni. Ta en korv i stället.","Två vuxna människor. Och så ni.","Jag blir arg på jobbet. Ni gör det gratis."]));S.rep++}};
  return null}
 const prat=f=>f.fyll>.68?PRAT.full:f.fyll>.42&&Math.random()<.6?PRAT.glad:null;
 return{reset,borja,kom,steg,hem,vill,samlas,rusa,rusch,micke:mickeJobb,tick,nara:naraE,hjalp,prat,brak,fall,flack,illa:f=>{n_(f).vom={s:STALLEN[0],t:0,g:0}},get br(){return br},STALLEN,SAML}})();
