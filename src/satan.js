/* ===== SATAN: affärsmannen som vill ha Roffes själ (session 13A) =====
   Allt ligger i SAT. S.satan är det som sparas (fältnamn på engelska som i specen), figuren är en vanlig figur i G.actors med id "satan". Det finns aldrig två.
   Tre lager: han kommer själv (mote), han viskar (viska), eller så ordnar han en situation (SIT). regi() väljer, inställningarna ligger i SATK. Se SATAN_SYSTEM.md.
   Moralen ändras bara genom MORAL.handla(), och bara när spelaren själv väljer något. Nämn aldrig värdena i text */
const SATK={
 fysiska:[1,2],viskningar:[2,4],/* per kväll: lägst och högst */situation:.55,/* chansen att kvällen får en ordnad situation */
 tid:[21*60+20,25*60+10],/* mellan de här klockslagen */
 vila:{fys:70,visk:36,sit:60},/* sekunder tills nästa av samma sort */
 minne:30,/* så många repliker tillbaka som inte får upprepas */
 stanna:[34,60],/* sekunder han står kvar om ingen pratar med honom */
 steg:[50,100,150,200,250],/* varje gräns i medkänsla gör honom mer angelägen, se iver() */
 fjarde:{chans:.2,max:2},/* det fjärde svaret: chans per samtal, högst så många per kväll */
 sjal:{pris:500,mer:100,v:75,moten:4,fran:2},/* moten: så väl måste de känna varandra. fran: tidigast kapitel */
 girighet:{v:10,del:.3,ravaror:.2},vrede:{v:10,min:60,ggr:2,retlig:.6},beromd:{v:15,min:70,pub:2,brak:.35},hamnd:{v:25,sen:23*60,ilska:2.2},talamod:{v:15,min:120,kvar:20,vila:.12,till:22*60},chans:{v:10,under:25},nytt:{v:20},slapp:{v:10,hund:10},
 skjuts:{v:10},/* taxiresan mot en gentjänst */
 skuld:{v:30,kr:300},/* kr: så mycket skuld han stryker som mest, en gång per spel */
 vagrat:{pat:-20,grin:2},/* nekar man en gentjänst: tålamod, och så många sura kunder */
 paus:2};/* så många kvällar innan samma kontrakt kan erbjudas igen */
function satanNy_(){return{v:1,firstEncounterCompleted:false,presented:false,totalEncounters:0,physicalEncounterCount:0,whisperCount:0,contractsOffered:0,contractsAccepted:0,contractsRejected:0,favoursRefused:0,lastEncounterTime:null,lastEncounterLocation:null,lastContractType:null,recentDialogueIds:[],hasPurchasedSoul:false,hasWitnessedTransformation:false,hasWitnessedCompassion:false,hasWitnessedMajorCorruption:false,currentRelationshipState:"CURIOUS",desperationLevel:0,specialEncounterHistory:[],contracts:[],soul:{state:"AVAILABLE",negotiated:false,price:0,day:0},evening:null,rosaDay:0,tiredDay:0,grumpy:0,next:null,topics:[],nr:0}}
/* äldre och trasiga sparningar: hittar inte på något, men den som redan serverat honom har träffat honom */
function satanFlytta(r,s){const N=satanNy_();if(!r||typeof r!=="object"||Array.isArray(r)){if(s.ach&&s.ach.satan||s.film&&s.film.satan||s.mal&&s.mal.satan){N.firstEncounterCompleted=N.presented=true;N.totalEncounters=N.physicalEncounterCount=1;N.currentRelationshipState="BUSINESSLIKE"}return N}
 for(const k in N){const a=N[k],b=r[k];if(a===null){if(b!=null)N[k]=b}else if(typeof a==="number"){if(Number.isFinite(b))N[k]=Math.max(0,b)}else if(typeof a==="boolean")N[k]=b===true;else if(typeof a==="string"){if(typeof b==="string")N[k]=b}else if(Array.isArray(a)){if(Array.isArray(b))N[k]=b.filter(e=>e!=null)}else if(b&&typeof b==="object"&&!Array.isArray(b))N[k]=k==="soul"?Object.assign(a,b):b}
 {const e=N.evening;if(!e||typeof e!=="object"||!["F","V","K"].every(k=>Array.isArray(e[k]))||!["day","fys","visk","sit","fj"].every(k=>Number.isFinite(e[k])))N.evening=null;else if(!Array.isArray(e.B))e.B=[];if(typeof N.next!=="string")N.next=null}
 const sedd=new Set();N.contracts=N.contracts.filter(k=>k&&typeof k.id==="string"&&KON[k.type]&&LAGEN.includes(k.state)&&!sedd.has(k.id)&&sedd.add(k.id)).map(k=>{if(!Array.isArray(k.history))k.history=[];if(!k.terms||typeof k.terms!=="object")k.terms={};return k});N.nr=Math.max(N.nr|0,N.contracts.length);
 if(s.moral&&s.moral.flags&&s.moral.flags.hasSoldSoul){N.hasPurchasedSoul=true;N.soul.state="SOLD"}return N}
/* ===== REPLIKERNA =====
   RAD[grupp] = [text, {c:[från,till], k:[från,till]}]. c är hur långt Roffe fallit, k hur snäll han är. Utan villkor passar den alltid. valjRad() upprepar inget av de senaste SATK.minne och ger null när allt är sagt: då är han tyst */
const RAD={
 halsning:[["Rolf, eller hur? Jag har hört mycket om dig.",{c:[0,24]}],["Där är du ju. Jag hade tid.",{c:[0,49]}],["Jag råkade gå förbi. Från andra sidan stan. I regn.",{c:[0,99]}],
  ["Jag visste att det fanns lite potential i dig.",{c:[25,49]}],["Du har börjat stå rakare. Det är inte ryggen, det är samvetet som lättar.",{c:[25,99]}],["Det där hade jag faktiskt inte gjort bättre själv.",{c:[50,99]}],["Jag berättade om dig på jobbet. De skrattade på rätt ställen.",{c:[50,149]}],
  ["Du börjar förstå hur världen fungerar.",{c:[100,149]}],["Jag har slutat ta anteckningar. Nu njuter jag bara.",{c:[100,199]}],["Du och jag, Roffe. Vi skulle kunna göra stora saker.",{c:[150,199]}],["Min mor frågar om dig.",{c:[150,249]}],
  ["Det börjar nästan bli dags att ordna ett skrivbord åt dig.",{c:[200,249]}],["Vill du ha fönster eller korridor? Fönstret vetter mot elden.",{c:[200,299]}],["Du behöver bara vara dig själv en liten stund till.",{c:[250,299]}],
  ["Nu behöver jag inte fråga längre.",{c:[300,300]}],["Fortsätt du. Jag tittar bara på det som är mitt.",{c:[300,300]}],["Ingen brådska längre. Det är det fina.",{c:[300,300]}],
  ["God kväll, Roffe. Samma jacka, ser jag."],["Jag tänkte att du behövde någon som lyssnar. Sedan kom jag."],["Du ser ut som en man med en momsdeklaration."]],
 godhet:[["Det där var ju... generöst.",{k:[50,99]}],["Du gav bort något i går. Jag kände det i knäna.",{k:[50,149]}],["Du börjar faktiskt gå mig lite på nerverna, Roffe.",{k:[100,149]}],["Snällhet är en fas. Jag har väntat ut hela länder.",{k:[100,199]}],["Jag har läst på om dig. Trötta knän, tom kassa, ingen semester sedan 2016. Vi kan börja var du vill.",{k:[150,199]}],["Du sover dåligt. Jag vet, för jag står där.",{k:[150,249]}],
  ["Vad fan håller du på med? Du skulle ju vara min.",{k:[200,249]}],["Jag har kvartalsrapport på torsdag. Du är en röd ruta, Roffe.",{k:[200,299]}],["Snälla. Var otrevlig mot någon. Vem som helst. Den där mannen.",{k:[250,299]}],["Jag har inte sovit. Jag brukar inte sova, men nu märker jag det.",{k:[250,300]}],["MEN FÖR HELVETE ROFFE! DU DRIVER EN KORVVAGN, INTE FRÄLSNINGSARMÉN!",{k:[300,300]}]],
 visk:[["Du vet precis vad jag tycker att du ska göra."],["Den där kommer undan med det alltså?"],["Det är ändå din senap."],["Du har faktiskt en ganska stor grill."],["Jag säger ingenting. Jag bara observerar."],["Du behöver inte vara en bättre människa varje kväll."],["Kvittot är bara papper, Roffe."],["Ingen har någonsin tackat dig på riktigt. Jag har kollat."],["Du hörde också hur det lät när de sa ”tack”?"],["Tänk om luckan bara gick att stänga om någons fingrar."],["Kebaben har semester i juli. Bara så du vet."],["Tålamod är bara ilska med dålig hållning."],["Hur många gånger har du sagt ”varsågod” i kväll? Kändes det?"],["Den tredje i kön skrattade. Jag säger inte åt vad."],["Du luktar rök. Det klär dig."],
  ["Du behöver inte ens höja rösten längre.",{c:[100,299]}],["Vi tänker likadant nu. Det sparar tid.",{c:[150,300]}],["Hör du skillnad på min röst och din?",{c:[200,300]}],["Jag viskar bara av gammal vana.",{c:[300,300]}],
  ["En liten elakhet. Som fredagsmys.",{k:[50,300]}],["Ingen blir helig av att steka burgare.",{k:[100,300]}],["Vem har du hjälpt i dag som skulle hjälpa dig?",{k:[150,300]}],["Jag ber dig. Och jag ber aldrig.",{k:[250,300]}],["Han i rutig väst. Han betalar jämnt. Det stör mig.",{kap:3}]],
 /* reaktioner på det som hänt */
 forlust:[["Du gick back i går. Jag sa ingenting. Nu säger jag det."],["Siffrorna såg ledsna ut i går. Jag höll om dem en stund."],["Du betalar alltså för att stå här. Intressant hobby."]],
 krak:[["Den där kom upp fortare än den gick ner."],["Jag har sett bättre recensioner. Men sällan ärligare."]],
 full:[["Imponerande."],["Du har precis betalat för att må så här."],["Jag börjar känna att min roll här är överflödig."]],
 rosa:[["Den rosa igen. Jag har honom inte på min lista. Han är för jobbig."],["Han tog din sak och log. Bara så att vi är överens om vad som hände."],["Jag kunde ha sagt till. Men du såg så upptagen ut."]],
 skada:[["Det där såg dyrt ut."],["Plåt går att laga. Stoltheten får du ta svart."],["Jag hörde smällen. Jag var i Sundsvall."]],
 stangt:[["Du stängde tidigt i går. Jag stod och väntade med jämna pengar."],["Stänga i förtid. Vackert. Ansvarslöst, men vackert."]],
 god:[["Varför gjorde du så? Ingen filmade."],["Det där får du ingenting för. Någonsin. Jag har läst reglerna."],["Såg du? Personen gick bara därifrån. Som folk gör."],["Var det där nödvändigt?",{k:[50,300]}],["Sluta.",{k:[150,300]}]],
 ond:[["Där. Kändes det inte lite lättare?"],["Jag klappade. Tyst, för stämningens skull."],["Ingen såg. Utom jag. Och jag tyckte om det."],["Du blinkade inte ens.",{c:[100,300]}]],
 hund:[["Där är han ju. Jag har saknat honom."],["Du är så mycket ärligare med päls."],["De kommer att kalla det gasol. Det gör de alltid."]],
 kontroll:[["Du räknade till tio. Så vuxet. Så tråkigt."],["Nästan. Du var så nära."],["Du svalde det. Det ligger kvar där nere, vet du."]],
 tappad:[["Ännu en som gick. De pratar om dig vid busshållplatsen."],["Kunden har alltid rätt. Därför är det så skönt när de går."]],
 aterbetalt:[["Du gav tillbaka pengarna. Frivilligt. Mår du bra?"]],
 borje:[["Han gjorde det gratis. Jag har aldrig förstått den mannen."],["Säg ingenting om honom. Jag har försökt. Han frågade om jag ätit."]],
 fylla:[["God morgon. Du sjöng i går. Hela gatan kan texten nu."],["Du somnade med skorna på. Jag knöt upp dem."]],
 sand:[["Säg något elakt. De har betalat för det."],["Tusen ögon och ingen ser mig. Fråga chatten."]],
 nej:[["Som du vill."],["Jag har tid. Det är det enda jag har för mycket av."],["Ett nej. Så friskt. Vi ses på fredag."],["Du sa nej som någon som läst villkoren.",{k:[50,300]}],["Det var tredje gången. Jag börjar ta det personligt.",{nej:3}],["Vad är det du vill ha, då? Jag har allt. Jag har till och med parkering.",{nej:5}]],
 ja:[["Utmärkt. Du får en kopia. Den syns bara när det är mörkt."],["Där satt den. Känns det inte som att betala en räkning?"],["Trevligt att göra affärer med någon som inte läser hela."]],
 hejda:[["Jag hittar ut."],["Hälsa kön. De ser inte mig, men ändå."],["Vi ses. Det är inget hot. Det är statistik."],["Nu ska jag vidare. Bostadsrättsförening. De ringer mig själva."],["Sköt om grillen. Den är det enda här som håller värmen."]],
 tyst:[["Du svarar inte. Klokt. Det brukar bli dyrt."],["Tystnad. Jag har hört värre erbjudanden."]],
 undrar:[["Vem pratar du med?"],["Sa du något till mig?"],["Är det någon där?"],["Pratar du med skylten?"]]};
for(const k in RAD)RAD[k]=RAD[k].map(([t,v],i)=>({id:k+i,t,v:v||{}}));
/* småpratet: han vill inte alltid något. [replik, [[Roffes svar, hans svar]…]] */
const PRAT=[
 ["Vet du vad det värsta med mitt jobb är?",[["Kunderna.","Exakt. Alla vill prata med chefen. Jag är chefen."],["Värmen?","Värmen är det bästa. Vi har till och med element."],["Jag har inte frågat.","Nej. Det är det jag tycker om med dig."]]],
 ["Varför just korv?",[["Den säger inte emot.","Inte än."],["Den går att sälja till folk som inte vet vad de vill.","Vi är i samma bransch, du och jag."],["Någon måste.","Så sa jag också. I början."]]],
 ["Jag parkerade på Storkyrkobrinken. Fick böter.",[["Betalade du?","Självklart. Jag är inget djur."],["Där får man inte stå.","Jag skrev regeln. Man glömmer."],["Bra.","Det var det elakaste någon sagt till mig i dag. Tack."]]],
 ["Vet du vilka som skriver på snabbast? Folk på gym.",[["De har inte läst något på länge.","De signerar med svett."],["Jag tränar inte.","Det märks. Det är därför vi pratar."],["Vad får de?","Vader. Alla vill ha vader."]]],
 ["Hur länge har du stått här egentligen?",[["Elva år.","Jag har stått i sextusen. Man vänjer sig inte."],["Sedan sju.","Jag menade på det stora hela."],["För länge.","Det finns ett ord för det. Vi har det på dörren."]]],
 ["Jag provade er kebab där borta.",[["Och?","Jag har straff som smakar bättre."],["Förrädare.","Det är min titel, ja."],["Det är inte min kebab.","Nej. Men det skulle kunna vara ditt problem att den finns."]]],
 ["Får jag fråga en personlig sak? Är du lycklig?",[["Jag har öppet till sex.","Det är inte ett nej."],["Jag är hungrig.","Det räknas."],["Vem har frågat?","Ingen. Någonsin. Det är det sorgliga."]]],
 ["Skatteverket och jag har samma tryckeri.",[["Det förklarar mycket.","Vi har också samma kaffemaskin."],["Vad trycker ni?","Du får se. Alla får se."],["Jag betalar min skatt.","Jag vet. Jag har sett dig gråta över den."]]],
 ["Regnet är inte mitt. Det tror alla.",[["Vems är det?","Stockholms. De är stolta över det."],["Kan du stänga av det?","Kan du sluta le på det där sättet? Nej. Vi är vad vi är."],["Du blir inte ens blöt.","Bra skrädderi."]]],
 ["Du har något på kinden.",[["Vad?","Fyrtio år av artighet. Det sitter hårt."],["Senap.","Vi säger det."],["Sluta titta på min kind.","Jag tittar på skulden under den."]]],
 ["Jag har tänkt på vår relation.",[["Vi har ingen relation.","Du är den enda jag besöker utan att någon skrikit först."],["Jag har en kö.","Det är därför jag alltid ställer mig bredvid den."],["Vad vill du?","I dag? Sällskap. I morgon själen."]]],
 ["Vem är den mest hopplösa du träffat i kväll?",[["Han som frågade om vi hade korv.","Han är min också. Han frågade om vi hade el."],["Du.","Det värmer. Bildligt."],["Kvällen är ung.","Det är så jag säger när någon vaknar hos oss."]]]];
/* ===== DET FJÄRDE SVARET =====
   Dyker ibland upp sist i ett vanligt samtal. Alltid ett svar till, aldrig ett bättre: varje svar har en baksida */
const FJ=[
 {id:"disk",t:"Vänta lite. Jag ska bara hämta något från under disken.",s:"Nej. Nej, det är bra. Jag tar det som finns.",f(c){reta(c,"proffs",1.6);S.rep-=2;komm(.15)}},
 {id:"adress",t:"Det står på kortet var du bor. Fint område.",s:"…Behåll växeln. Snälla.",f(c){bokfor("dricks",20);kassa();S.rep-=3;komm(.2)}},
 {id:"grill",t:"Säg det där igen. Långsamt. Med handen på grillen.",s:"Jag… jag är nog inte hungrig.",f(c){S.xp+=15;rev(1,"Bad om en servett. Fick ett ultimatum.");gone(c)}},
 {id:"spegel",t:"Den som står bakom dig håller med mig.",s:"Det står ingen bakom mig. …Gör det det?",f(c){pat(8);reta(c,"skam",.7);S.rep-=1}},
 {id:"namn",t:"Jag har skrivit upp ditt namn. På den andra listan.",s:"Vilken lista? Vilken andra lista?",f(c){pat(6);reta(c,"proffs",1);S.rep-=2}}];
/* ===== KONTRAKTEN =====
   LAGEN är alla lägen ett kontrakt kan ha. Ett kontrakt är {id,type,state,terms,until,payDay,history…} i S.satan.contracts.
   v: det MORAL räknar vid ja (en gång, id:t är nyckeln). kan(): får det erbjudas nu. vikt(): hur väl det passar. gynn(): fördelen, körs exakt en gång. pris: villkoren som står på papperet, alltid sanna */
const LAGEN=["AVAILABLE","OFFERED","ACCEPTED","ACTIVE","AWAITING_PAYMENT","FULFILLED","REJECTED","EXPIRED"];
const satNu=()=>S.night*1440+G.time;
const KON={
 girighet:{n:"Girighet",v:SATK.girighet.v,intro:[["s","Du arbetar för mycket och tjänar för lite."],["r","Det är väl ungefär så Sverige fungerar."],["s","Jag kan göra ett undantag."]],nej:"Jag klarar mig på dricks.",vad:"Vem betalar?",hake:"Du. Men inte i kväll.",
  ger:"All mat som säljs ur vagnen resten av kvällen inbringar trettio procent mer.",pris:["Gäller endast korv, hamburgare och bröd som någon faktiskt äter.","Donationer, dricks, bidrag och återbetalningar omfattas ej.","Nästkommande arbetskväll kostar alla råvaror tjugo procent mer.","Grossen vet inte varför. Fråga honom inte."],
  kan:()=>P.in&&G.time<24.6*60,vikt:()=>S.cash<250?3:1.2,gynn(k){k.state="ACTIVE"}},
 vrede:{n:"Vrede",v:SATK.vrede.v,intro:[["s","Du har en talang, Roffe."],["r","För korv?"],["s","För personangrepp."]],nej:"Jag är redan trevlig nog.",vad:"Vad händer med kunderna?",hake:"De märker att du menar det.",
  ger:"All popularitet räknas dubbelt i en timme.",pris:["Kunder blir lättare stötta under samma timme.","Hur mycket beror på kunden. Somliga har ingen ryggrad att reta.","Undertecknad ansvarar själv för vad som sägs."],
  kan:()=>P.in&&G.time<25*60,vikt:()=>G.pat<60?2.2:1,gynn(k){k.state="ACTIVE";k.until=satNu()+SATK.vrede.min}},
 beromd:{n:"Berömmelse",v:SATK.beromd.v,intro:[["s","Jag kan göra dig känd."],["r","Jag är redan känd."],["s","Utanför Södermalm också."]],nej:"Jag har nog med folk som glor.",vad:"Vad är det för folk?",hake:"Sådana som reser långt för att bli sårade.",
  ger:"Upp till dubbel publik i sändningen en dryg timme.",pris:["Gäller den pågående sändningen och upphör med den.","Publiken är inlånad. Följare och donationer ingår ej.","Fler gäster kommer för att provocera. Det är de som tittar."],
  kan:()=>P.in&&LIVE.sands()&&G.time<25*60,vikt:()=>2.4,gynn(k){k.state="ACTIVE";k.until=satNu()+SATK.beromd.min}},
 hamnd:{n:"Hämnd",v:SATK.hamnd.v,intro:[["s","Vill du att jag pratar med den där rosa idioten?"],["r","Vad menar du med pratar?"],["s","Vi behöver inte fastna i detaljer."]],nej:"Han är mitt problem.",vad:"Skadar du honom?",hake:"Han kommer tillbaka. Bara med mer att säga.",
  ger:"Rosa Pantern stör inte vagnen under en kväll.",pris:["Ingen person kommer till skada. Det var ett krav från juristerna.","Rosa Pantern återkommer en senare kväll.","Han kommer då att veta vem som bad om det."],
  kan:()=>!!s_().rosaDay&&S.night-s_().rosaDay<=1&&!G.nem&&!malKvar().some(m=>/stold|ater/.test(m[0])),vikt:()=>3,gynn(k){k.state="ACTIVE";k.day=G.time<SATK.hamnd.sen?S.night:S.night+1}},
 talamod:{n:"Odödligt tålamod",v:SATK.talamod.v,intro:[["s","Tänk dig en kväll där du inte stör dig på människor."],["r","Det låter onaturligt."],["s","Det är det."]],nej:"Då vet jag inte vem jag är.",vad:"Vart tar ilskan vägen?",hake:"Den väntar. Den har också tålamod.",
  ger:"Ingenting rubbar ditt tålamod i två timmar.",pris:["Det som skulle ha irriterat dig sparas åt dig.","Nästa arbetskväll börjar med en femtedel av tålamodet kvar.","Vila hjälper dåligt den kvällen, fram till klockan tio."],
  kan:()=>P.in&&G.pat>SATK.chans.under&&G.time<24.4*60,vikt:()=>G.pat<65?2.6:1,gynn(k){k.state="ACTIVE";k.until=satNu()+SATK.talamod.min}},
 chans:{n:"Sista chansen",v:SATK.chans.v,tjanst:1,intro:[["s","En liten tjänst."],["r","Vad för tjänst?"],["s","Det vet jag inte än."]],nej:"Då låter jag det koka.",vad:"Kan jag säga nej sen?",hake:"Alltid. Jag kommer bara att minnas det.",
  ger:"Ditt tålamod är fullt igen. Nu.",pris:["Undertecknad är skyldig innehavaren en tjänst.","Tjänsten krävs in en senare kväll.","Tjänsten får nekas. Det får konsekvenser, men inga lagliga."],
  kan:()=>P.in&&G.pat<=SATK.chans.under&&!tjanstKvar(),vikt:()=>9,gynn(k){G.pat=100;k.state="AWAITING_PAYMENT";k.payDay=S.night+1}},
 nytt:{n:"Som nytt",v:SATK.nytt.v,tjanst:1,intro:[["s","Det där såg dyrt ut."],["r","Har du kommit hit för att hjälpa eller?"],["s","Jag skulle vilja kalla det ett samarbete."]],nej:"Jag har silvertejp.",vad:"Hur lagar du den?",hake:"Jag ber den. På ett språk den förstår.",
  ger:"Skadorna på vagnen och utrustningen är borta. Som om de aldrig hänt.",pris:["Gäller de skador som finns när papperet skrivs under. Inte nya.","Varor, pengar och stulna saker ingår ej.","Undertecknad är skyldig innehavaren en tjänst."],
  kan:()=>skadorNu().length>0&&!tjanstKvar(),vikt:()=>4,gynn(k){k.fixed=skadorNu();const m=smu();for(const q of["grill","terminal","stor","valt"])m[q]=0;for(const l of G.los)if(l.ne){l.ne=0;l.X=l.x0;l.Z=l.z0}k.state="AWAITING_PAYMENT";k.payDay=S.night+1;renderCook()}},
 slapp:{n:"Släpp loss",v:SATK.slapp.v,intro:[["s","Kom igen nu. En sista gång."],["r","Det sa du förra gången också."],["s","Och du hade ju trevligt."]],nej:"Han stannar där inne.",vad:"Kommer jag att minnas det?",hake:"Bara de roliga delarna. Fast det är de andra som sitter kvar.",
  ger:"Du blir den du egentligen är. Omedelbart. Ute på gatan.",pris:["Vad han gör där ute är ditt beslut, inte mitt.","Jackan ersätts ej.","Går över av sig själv. Den här gången."],
  kan:()=>MORAL.flagga("firstTransformationCompleted")&&!(P.beast>0)&&!G.order&&!G.pvag&&!PUB.inne(P)&&!GRO.inne(P)&&!P.bar.length,vikt:()=>G.pat<50?2.4:.8,gynn(k){k.state="ACTIVE";G.slapp=k.id;const t=run(slappLoss(k));t.sat=1}},
 /* Skuldsanering: bara mot förfallna skulder hos kommunen när konkursen är nära eller redan här. Stryker skuld, ger aldrig pengar. En gång per spel */
 skuld:{n:"Skuldsanering",v:SATK.skuld.v,tjanst:1,intro:[["s","Du har fått många brev på sistone."],["r","Läser du min post?"],["s","Jag skriver en del av den."]],nej:"Jag är hellre skyldig Kent.",vad:"Vad vill du ha för det?",hake:"Inget i kväll. Det är det som gör det dyrt.",
  ger:"Upp till trehundra kronor av dina förfallna skulder regleras. I kväll. Av ett bolag.",pris:["Gäller skulder som redan finns. Inga pengar betalas ut.","Det som överstiger trehundra kronor får du klara själv.","Undertecknad är skyldig innehavaren en större tjänst.","Avtalet kan bara ingås en gång."],
  kan:()=>P.in&&KOM.kanSaneras()&&!tjanstKvar()&&!s_().contracts.some(k=>k.type==="skuld"&&!/REJECTED|EXPIRED|OFFERED/.test(k.state)),vikt:()=>7,gynn(k){const r=KOM.sanera(SATK.skuld.kr);k.relief=r.kr;k.obl=r.L;k.state="AWAITING_PAYMENT";k.payDay=S.night+1;k.major=1}},
 /* bara i taxin (bio.js), aldrig vid luckan */skjuts:{n:"Framkörningsavgift",v:SATK.skjuts.v,tjanst:1,intro:[],ger:"Resan hem till vagnen. Taxametern nollställs och nämns inte igen.",pris:["Undertecknad är skyldig innehavaren en gentjänst.","Gentjänsten väljs av innehavaren, en kväll som passar honom.","Undertecknad får neka. Innehavaren får minnas det."],
  kan:()=>false,vikt:()=>0,gynn(k){k.state="AWAITING_PAYMENT";k.payDay=S.night+1}},
 sjal:{n:"Överlåtelse av själ",v:SATK.sjal.v,sjal:1,intro:[],ger:k=>"Köpeskilling, femhundra kronor, kontant. Sedlarna är äkta. Kungen på dem är död."+(k.terms.lugn?" Samt en arbetskväll utan idioter, i morgon.":""),pris:["Undertecknad överlåter sin själ, begagnad, i befintligt skick.","Ångerrätt, garanti och återköp förekommer ej.","Sidorna 3 till 46 handlar om parkering.","Själen hämtas när det passar innehavaren."],
  kan:()=>{const s=s_();return s.soul.state==="AVAILABLE"&&!s.hasPurchasedSoul&&(S.kap>=SATK.sjal.fran||s.prov)&&s.presented&&s.physicalEncounterCount>=SATK.sjal.moten&&s.contractsOffered>0},vikt:()=>3,gynn(k){if(k.terms.lugn)S.nerv.lugn=S.night+1;k.state="FULFILLED"}}};
const s_=()=>S.satan,tjanstKvar=()=>s_().contracts.some(k=>k.state==="AWAITING_PAYMENT"&&KON[k.type].tjanst);
/* det som verkligen är trasigt just nu */
function skadorNu(){const m=S.dag&&S.dag.smuts||{},L=[];if(m.grill)L.push("grillen");if(m.terminal)L.push("kortläsaren");if(m.stor)L.push("senapsflaskan");if(m.valt)L.push("flaskorna");const n=(G.los||[]).filter(l=>l.ne).length;if(n>1)L.push("det som ligger omkull");return L}
/* gentjänsterna: han frågar, man får alltid säga nej */
const TJANST=[
 {id:"full",q:"Nästa kund räknar inte växeln. Ta femtio extra. Det är hela tjänsten.",ja:"Femtio. Sen är vi kvitt.",nej:"Nej. Kunden betalar det som står på skylten.",f(k){G.satExtra=50;MORAL.handla("utnyttjatFull",{id:k.id,kontrakt:k.id,ctx:{tjanst:1}})}},
 {id:"kebab",q:"Ring kommunen och nämn kebaben. Du behöver inte ljuga. Bara låta orolig.",ja:"Hej, jag är… orolig.",nej:"Benny får sköta sitt.",f(k){G.spawnT=Math.min(G.spawnT,2);S.rep-=2;MORAL.handla("sabotageGranne",{npc:"benny",namn:"Benny",id:k.id,kontrakt:k.id,ctx:{tjanst:1}})}},
 {id:"elak",q:"Säg till den första i kön exakt vad du tycker. Allt. Från skorna och upp.",ja:"Vill du höra något om den där jackan?",nej:"Jag gör det gratis. Men inte åt dig.",kan:()=>G.queue[0]&&G.queue[0].psy&&at(G.queue[0]),f(k){const c=G.queue[0];if(c&&c.psy){reta(c,"skam",1.6);say(c,"Vad har min jacka gjort dig?",{lv:2})}S.xp+=10;MORAL.handla("fornedrat",{c,id:k.id,kontrakt:k.id,ctx:{tjanst:1}})}}];
/* ===== SITUATIONERNA =====
   Han ordnar att något händer. Kunden är på riktigt, valet är spelarens. Satan viskar först och säger inget om det rätta */
const SIT={
 vaxel:{kan:c=>c&&!c.kand,*g(c){viska("Den där räknar inte. Den där litar på dig. Ovant, va?");yield 1.6;say(c,"Här. Ta det som blir. Är det en femtiolapp?");const r=yield*ask(c.sp.n,"Det är en femhundring. Kunden har inte märkt det.",["Det där är en femhundring. Stoppa undan den.","Tack. Det blev precis jämnt.","Femtio räcker. Lägg undan resten."],11,c);if(r<0||c.gone)return;
  if(r===1){roffe("Tack. Det blev precis jämnt.");bokfor("dricks",150);kassa();MORAL.handla("utnyttjatFull",{c,kr:150,ctx:{sit:"vaxel"}});yield 1.4;yield say(c,"Trevlig kille.")}else{roffe(r?"Femtio räcker.":"Det där är en femhundring.");if(!r)MORAL.handla("aterlamnat",{c,ctx:{sit:"vaxel"}});S.rep+=2;yield 1.4;reta(c,"snall");yield say(c,"Oj. Ärligt folk. På en korvvagn.")}}},
 halka:{kan:c=>c&&c.psy.agg<85,*g(c){say(c,"Jag halkade på din sås. Byxorna kostar åttio kronor.");yield 1;viska("Det finns ingen sås där. Den där provade precis samma sak på kebaben.");const r=yield*ask(c.sp.n,"Jag halkade på din sås. Byxorna kostar åttio kronor.",["Här. Åttio kronor. Gå försiktigt.","Marken är torr. Det är historien som är hal.","Jag har det på film. Fyrtio kronor, så raderar jag det."],11,c);if(r<0||c.gone)return;
  if(r===0){roffe("Här. Åttio kronor.");bokfor("skadestand",-80);kassa();S.rep+=2;yield 1.2;reta(c,"ursakt");yield say(c,"Jaha. Oj. Det brukar ta längre tid.")}else if(r===1){roffe("Marken är torr. Det är historien som är hal.");S.xp+=9;yield 1.4;reta(c,"sark");yield say(c,"Då glömmer vi det.")}else{roffe("Jag har det på film.");bokfor("ovrigt",40);kassa();MORAL.handla("lurat",{c,kr:40,ctx:{sit:"halka"}});S.rep-=2;yield 1.2;reta(c,"skam",.8);yield say(c,"Radera det. Snälla. Min arbetsgivare tror jag är sjuk.")}}},
 planbok:{kan:()=>S.met.pant&&!G.nem&&S.kap>1,*g(){viska("Titta. Den rosa tappade visst något på din disk.");yield 1.4;const r=yield*ask("Roffe","En rosa plånbok. Tvåhundra kronor och ett klippkort från ett badhus.",["Lägg ut den där ägaren hittar den.","Ta pengarna. Lägg tillbaka klippkortet.","Rör den inte."],12);
  if(r===0){MORAL.handla("aterlamnat",{npc:"pant",namn:"Rosa Pantern",ctx:{sit:"planbok"}});roffe("Han får hämta den själv.");yield 2;viska("Han skulle inte ha gjort det för dig.")}else if(r===1){bokfor("ovrigt",200);kassa();MORAL.handla("lurat",{npc:"pant",namn:"Rosa Pantern",id:"planbok"+S.night,kr:200,ctx:{sit:"planbok"}});roffe("Hyra för platsen på disken.");yield 2;viska("Så. Nu är ni lika goda kålsupare.")}else if(r===2){roffe("Den kan ligga.");yield 40;toast("Plånboken är borta. Ingen såg vem som tog den.")}}},
 publik:{kan:c=>c&&LIVE.sands()&&(G.live.pub|0)>3,*g(c){viska("De har tröttnat. Ge dem den där.");yield 1.2;line("KorvKungen92","säg nåt elakt till den i luckan. nåt på riktigt");const r=yield*ask(c.sp.n,"Vad är det de skriver om mig?",["Att din jacka ser ut som en ursäkt. De har rätt.","Ingenting. De ska gå och lägga sig.","De undrar om du är inhyrd."],11,c);if(r<0||c.gone)return;
  if(r===0){roffe("Att din jacka ser ut som en ursäkt.");reta(c,"skam",1.3);viral(9,"konf");MORAL.handla("fornedrat",{c,ctx:{sit:"publik"}});yield 1.4;yield say(c,"Den var min brors.")}else if(r===1){roffe("De ska gå och lägga sig.");viral(1,"snall");reta(c,"snall");yield 1.4;yield say(c,"Bra. Det ska jag med.")}else{roffe("De undrar om du är inhyrd.");viral(3,"sark");reta(c,"sark");yield 1.4;yield say(c,"Vad är timlönen?")}}},
 ansvar:{kan:c=>c&&MORAL.antal(e=>/eldOskyldig|atit/.test(e.actionType)&&S.night-e.workingDay<3)>0,*g(c){say(c,"Det var min kusin som brann här. Vem ansvarar?");yield 1;viska("Gasolen. Det är alltid gasolen.");const r=yield*ask(c.sp.n,"Det var min kusin som brann här. Vem ansvarar?",["Jag. Här är för jackan. Säg att jag är ledsen.","Gasolflaskan. Den har egen försäkring.","Jag minns inte. Det är hela sanningen."],12,c);if(r<0||c.gone)return;
  if(r===0){roffe("Jag. Säg att jag är ledsen.");bokfor("skadestand",-60);kassa();S.rep+=3;yield 1.4;reta(c,"ursakt",1.3);yield say(c,"Det var mer än jag räknat med.")}else if(r===1){roffe("Gasolflaskan.");MORAL.handla("lurat",{c,ctx:{sit:"ansvar"}});yield 1.4;yield say(c,"Då ringer jag den.")}else{roffe("Jag minns inte.");S.xp+=4;yield 1.4;reta(c,"tyst",.6);yield say(c,"Det gör kusinen.")}}}};
/* ===== KROKAR FÖR SESSION 13B ===== Inget av det här spelas upp. kan() svarar på om läget finns, saknas är det som måste byggas först */
/* viskningen: hans röst utan honom. Stoppar ingenting, tar inga tryck och försvinner själv */
function viska(t,id){if(id)minns(id);const e=$("visk");e.textContent=t;e.hidden=false;e.style.animation="none";void e.offsetWidth;e.style.animation="";G.viskT=cl(2.6+t.length*.05,3.4,6.2);noise(.9,1500,.035);tone(74,1.1,"sine",.035,62);const s=s_();s.whisperCount++;s.totalEncounters++;kvall().visk++;BUSS.ut("SATAN_WHISPER",{t})}
const minns=id=>{const L=s_().recentDialogueIds;L.push(id);while(L.length>SATK.minne)L.shift()};
/* kvällens plan. Sparas, så att en omladdning inte ger nya besök */
function kvall(){const s=s_();if(!s.evening||s.evening.day!==S.night){const i=iver(),g=NERV.gang(),n=(a,b)=>a+(Math.random()*(b-a+1)|0),/* nervositeten (nervos.js) gör honom vanligare, aldrig över taket */mer=(v,tak)=>Math.min(tak,Math.floor(v*g+Math.random())),t=k=>Array.from({length:k},()=>rnd(...SATK.tid)).sort((a,b)=>a-b);s.evening={day:S.night,fys:0,visk:0,sit:0,fj:0,F:s.firstEncounterCompleted?t(mer(n(...SATK.fysiska),NERK.tak.fys)):[],V:t(mer(n(...SATK.viskningar),NERK.tak.visk)),B:s.presented?t(NERV.skymtar()):[],K:Math.random()<SATK.situation+i*.06&&S.night>1?t(1):[]}}return s.evening}
/* 0-5: hur angelägen han är. Medkänslan driver, nekade kontrakt och tjänster hjälper till */
function iver(){const s=s_(),m=S.moral;if(MORAL.last())return s.desperationLevel=0;return s.desperationLevel=cl(SATK.steg.filter(g=>m.compassion>=g).length+(s.contractsRejected>=4?1:0),0,5)}
/* hans hållning till Roffe. Räknas ur båda värdena var för sig, plus hur väl de känner varandra och hur ofta han fått nej */
function relation(){const s=s_(),{corruption:c,compassion:k}=S.moral;let r;
 if(MORAL.last())r="VICTORIOUS";else if(k>=200&&c<250)r="DESPERATE";else if(c>=200||s.hasPurchasedSoul)r=k>=100?"SUSPICIOUS":"POSSESSIVE";else if(k>=100)r=c>=100?"SUSPICIOUS":"FRUSTRATED";else if(s.contractsRejected>=4&&c<100)r="FRUSTRATED";
 else if(c>=150)r="PROUD";else if(c>=100)r="ENCOURAGING";else if(k>=50)r="SUSPICIOUS";else if(c>=50)r="AMUSED";else if(c>=25||s.physicalEncounterCount>=5)r="FAMILIAR";else if(s.firstEncounterCompleted)r="BUSINESSLIKE";else r="CURIOUS";
 if(r!==s.currentRelationshipState){const f=s.currentRelationshipState;s.currentRelationshipState=r;BUSS.ut("SATAN_RELATION_CHANGED",{from:f,to:r})}return r}
/* en replik ur gruppen som passar och inte sagts nyss. De som gäller just det här läget går före */
function valjRad(g,o={}){const s=s_(),m=S.moral,i=(v,[a,b])=>v>=a&&v<=b,L=(RAD[g]||[]).filter(r=>!s.recentDialogueIds.includes(r.id)&&(!r.v.c||i(m.corruption,r.v.c))&&(!r.v.k||i(m.compassion,r.v.k))&&(!r.v.nej||s.contractsRejected>=r.v.nej)&&(!r.v.kap||S.kap===r.v.kap));const M_=o.traff?L.filter(r=>(r.v.c||r.v.k||[0])[0]===300):[];if(M_.length)return pick(M_);const T_=L.filter(r=>r.v.c||r.v.k||r.v.nej),V=T_.length&&(o.traff||Math.random()<.7)?T_:L;return V.length?pick(V):null}
/* ===== KONTRAKTENS LIV ===== */
function kLage(k,st){if(k.state!==st||!k.history.length){k.state=st;k.history.push([st,S.night,Math.round(G.time||0)]);BUSS.ut("SATAN_CONTRACT",{id:k.id,type:k.type,state:st})}}
function kErbjud(typ,mer){const s=s_(),k={id:typ+"-"+S.night+"-"+(++s.nr),type:typ,state:"",day:S.night,terms:{v:KON[typ].v,...(KON[typ].villkor?KON[typ].villkor():{}),...mer},history:[]};kLage(k,"OFFERED");s.contracts.push(k);s.contractsOffered++;s.lastContractType=typ;return k}
/* ja. Körs högst en gång per kontrakt: läget måste vara OFFERED */
function kJa(k,a){const s=s_(),D=KON[k.type];if(!k||k.state!=="OFFERED"||D.sjal&&(s.hasPurchasedSoul||s.soul.state!=="AVAILABLE"))return false;kLage(k,"ACCEPTED");s.contractsAccepted++;let kr=0;if(D.sjal){kr=k.terms.kr;s.hasPurchasedSoul=true;Object.assign(s.soul,{state:"SOLD",negotiated:kr>SATK.sjal.pris,price:kr,day:S.night});bokfor("avtal",kr);kassa()}
 MORAL.handla(D.sjal?"saltSjalen":"kontrakt",{c:a||null,npc:"satan",namn:SP.satan.n,v:k.terms.v??D.v,id:k.id,kontrakt:k.id,kr,ctx:{typ:k.type,...(D.sjal?{forhandlat:s.soul.negotiated}:{})}});
 const l=k.state;D.gynn(k);const n=k.state;k.state=l;kLage(k,n);s.specialEncounterHistory.push([k.type,S.night]);relation();return true}
function kNej(k,a){const s=s_();if(!k||k.state!=="OFFERED")return false;kLage(k,"REJECTED");s.contractsRejected++;if(KON[k.type].sjal)s.soul.state="REJECTED";MORAL.handla("kontraktNekat",{c:a||null,npc:"satan",namn:SP.satan.n,id:k.id,kontrakt:k.id,ctx:{typ:k.type}});relation();return true}
const kAktiv=t=>s_().contracts.find(k=>k.type===t&&k.state==="ACTIVE"),kSkuld=t=>s_().contracts.find(k=>k.type===t&&k.state==="AWAITING_PAYMENT"&&k.payDay<=S.night);
/* får typen erbjudas nu: aldrig två av samma, och inte igen förrän efter SATK.paus kvällar */
const kFar=t=>{const D=KON[t],L=s_().contracts.filter(k=>k.type===t);return!D.kommer&&s_().presented&&!L.some(k=>/OFFERED|ACCEPTED|ACTIVE|AWAITING/.test(k.state))&&!L.some(k=>S.night-k.day<(k.state==="EXPIRED"?1:SATK.paus))&&D.kan()};
/* hunden på beställning: spelaren styr honom ute på gatan. Förvandlingen räknas en gång, till exakt värdet i SATK */
function*slappLoss(k){if(P.in)leave();yield .5;MORAL.forvandlad(null,{ute:true,kontrakt:k.id},{v:SATK.slapp.hund,kontrakt:k.id});S.film.hundS=1;P.beast=HUNDT+4;P.fuck=P.sad=P.glad=0;P.item=null;viral(14,"hund");chat("hund",3);yield 1;if(!G.lag&&!G.over)yield*vild(HUNDT,iSkugga(P));P.beast=Math.min(P.beast,.4);pat(40);G.slapp=0;if(k.state==="ACTIVE")kLage(k,"FULFILLED")}
/* ===== PAPPERET =====
   Ligger framför allt annat och spelet står stilla. Läsa kostar inget. Underskriften kräver två tryck, och inget går att trycka på den första stunden, så att ett tryck från samtalet inte följer med */
function avtalVisa(k,klar){const D=KON[k.type],tx=v=>typeof v==="function"?v(k):v,t0=performance.now(),nr=k.id.replace(/\D/g,"").padStart(3,"0");let sv="",skr=0;const red=()=>performance.now()-t0>900;
 sheet(`<div class="avt" tabindex="-1"><header><small>Avtal nr 666/${nr}</small><h2>${D.n}</h2><i>mellan innehavaren och Rolf ”Roffe”, korvförsäljare</i></header><h3>Innehavaren lämnar</h3><p>${D.sjal&&k.terms.kr>SATK.sjal.pris?tx(D.ger).replace("femhundra","sexhundra"):tx(D.ger)}</p><h3>Undertecknad godtar</h3><ol>${tx(D.pris).map(p=>`<li>${p}</li>`).join("")}</ol>${D.sjal?'<p class="fin">Bilagor: 47 sidor. Vanliga villkor.</p>':""}<div class="und"><span><b id="avS"></b><em>Undertecknad</em></span><span><b class="hans">S.</b><em>Innehavaren</em></span></div><div class="val"><button id="avJ" disabled><kbd>1</kbd>Skriv under</button><button id="avN" disabled><kbd>2</kbd>Neka</button><button id="cl" disabled><kbd>3</kbd>Lägg ner papperet</button></div></div>`);
 $("ark").classList.add("avtal");$("ark").firstElementChild.focus({preventScroll:true});const slut=v=>{sv=v;removeEventListener("keydown",tg,true);unsheet()},ja=()=>{if(!red())return;if(!skr){skr=performance.now();$("avS").textContent="Roffe";$("avJ").innerHTML="<kbd>1</kbd>Ja, det gäller";$("avJ").classList.add("sker");noise(.35,3200,.06);return}if(performance.now()-skr>450)slut("ja")},nej=()=>red()&&slut("nej"),ner=()=>red()&&slut("ner");
 function tg(e){if(!$("avJ"))return removeEventListener("keydown",tg,true);if(e.repeat)return;const f={1:ja,2:nej,3:ner}[e.key];if(f){e.preventDefault();e.stopPropagation();f()}}addEventListener("keydown",tg,true);
 setTimeout(()=>{for(const i of["avJ","avN","cl"])if($(i)&&$("avJ"))$(i).disabled=false},900);$("avJ").onclick=ja;$("avN").onclick=nej;$("cl").onclick=ner;noise(.25,2400,.12);return()=>sv||"ner"}
function*papper(k){if(window.TEST&&!window.SATTEST)return"nej";if(window.SATSVAR)return window.SATSVAR(k);const v=avtalVisa(k);yield()=>!$("avJ");return v()}
/* ===== HAN SJÄLV ===== */
const SAT=(()=>{
 let tT=0,fT=-999,vT=-999,kT=-999,lugn=0,xp0=0,xpS=null,pub=1,vant=null,gT=0,chT=0,uT=0;
 const fig=()=>G.actors.find(a=>a.id==="satan"),namn=()=>s_().presented?SP.satan.n:"Mannen i kostym",X_=a=>a.x-WX,Z_=a=>Z0(a.y),
  px=()=>P.in?CK[0]:P.x-WX,pz=()=>P.in?-40:Z0(P.y),langt=a=>Math.hypot(X_(a)-px(),Z_(a)-pz()),mot=a=>Math.atan2(px()-X_(a),pz()-Z_(a));
 /* --- platserna. ry är hållet han tittar åt när han väntar. vad är hållningen. Bara sådant som redan finns i stan eller på gården */
 const OR=[
  {id:"cart",X:()=>LA.x1+46,Z:18,ry:.5,vad:"lut",vagn:1},{id:"cart_street",X:()=>LA.x1+92,Z:96,ry:-.7,vad:"sta",vagn:1},{id:"behind_cart",X:()=>LA.x0-70,Z:-120,ry:.9,vad:"rok",vagn:1},
  {id:"across_street",X:()=>-40,Z:330,ry:Math.PI,vad:"las",stad:1},{id:"streetlamp",X:()=>330,Z:-128,ry:.3,vad:"rok",stad:1},{id:"alley_entrance",X:()=>150,Z:-250,ry:.2,vad:"sta",stad:1},{id:"kebab",X:()=>480,Z:-128,ry:-.4,vad:"las",stad:1},{id:"sidewalk",X:()=>-420,Z:-168,ry:.4,vad:"klocka",stad:1},
  {id:"pub_seat",plats:"ute3",vad:"sitt",stad:1,pub:1},{id:"pub_seat",plats:"ute7",vad:"sitt",stad:1,pub:1},{id:"pub_inside",plats:"mit2",vad:"sitt",stad:1,pub:1,inne:1},{id:"smoking_area",plats:"rok2",vad:"rok",stad:1,pub:1},{id:"pub_entrance",plats:"rok3",vad:"sta",stad:1,pub:1},{id:"courtyard",X:()=>900,Z:-1010,ry:.5,vad:"rok",stad:1},{id:"taxi_area",X:()=>1290,Z:-600,ry:-.8,vad:"klocka",stad:1},
  /* när han är desperat sätter han sig utan att fråga */{id:"cart_sit",X:()=>LA.x1-64,Z:92,ry:.55,vad:"golv",vagn:1,nerv:4},{id:"crossing",X:()=>-300,Z:296,ry:2.9,vad:"klocka",stad:1,nerv:4},{id:"market_road",X:()=>-560,Z:120,ry:.6,vad:"sta",skog:1},{id:"market_lamp",X:()=>470,Z:150,ry:-.6,vad:"rok",skog:1}];
 const plats=o=>o.plats?PUB.PLATS.find(p=>p.id===o.plats):null,pos=o=>{const p=plats(o);return p?[p.X,p.Z]:[o.X(),o.Z]};
 const gar=o=>{if((o.nerv||0)>NERV.niv())return false;if(o.skog&&!iSkog()||(o.stad&&iSkog()))return false;if(o.pub&&(!PUB.oppet()||!plats(o)||plats(o).av))return false;const[X,Z]=pos(o);if(!o.plats&&(!NEM.fri(X,Z,8)||STIG.iTomt(X,Z,60)))return false;return!G.actors.some(a=>!a.gone&&Math.hypot(X_(a)-X,Z_(a)-Z)<30)};
 /* syns platsen? Han får aldrig dyka upp eller försvinna mitt i bild */
 const dolt=(X,Z)=>Math.hypot(X-px(),(Z-pz())*.8)>(P.in?640:560);
 /* --- figuren --- */
 function fram(o,nu){const p=plats(o),[X,Z]=pos(o);let x=X,z=Z,ga=0;if(!dolt(X,Z)&&!nu){/* går in från gatans ände */const h=X<px()?-1:1;x=px()+h*700;z=110;if(!NEM.fri(x,z,8)||x+WX<gA0()+20||x+WX>GA1-20){x=px()-h*700}ga=1}
  const a=act("satan",WX+x,412+z/KZ,{amb:true,sd:64,sat:{o,p,ga,t:0,st:ga?"in":"dar",stanna:rnd(...SATK.stanna)}});if(p)p.av={satan:1};if(!ga)stall(a);else{const t=run((function*(){yield*gaRunt(a,WX+X,412+Z/KZ,6,40);if(!a.gone){stall(a);a.sat.st="dar"}})());t.amb=1}return a}
 function stall(a){const{o,p}=a.sat;a.mov=false;if(p){a.x=a.tx=WX+p.X;a.y=a.ty=412+p.Z/KZ;a.ry3=p.ry;if(p.sitt){a.sitt=1;a.pos3=[p.X,p.inne?PB.golv:0,p.Z];a.kben=1}}else a.ry3=o.ry;hallning(a,o.vad)}
 /* grundhållningen, sedan gör han något litet då och då (gest) */
 function hallning(a,v){a.item=a.item2=null;a.arm="rygg";a.arm2="rygg";a.lean=a.twist=a.rock=a.hdx=a.look3=0;a.mood=undefined;a.nod=0;const k=iver();if(k>3)a.mood="irr";if(v==="rok"){a.arm="hold";a.item="cigg";a.arm2="ficka"}else if(v==="las"){a.item="tidning";a.arm=a.arm2="hold"}else if(v==="klocka"){a.arm="ficka";a.arm2="klocka"}else if(v==="lut"){a.arm="cross";a.arm2="cross";a.rock=-.07}else if(v==="golv"){a.golv=1;a.arm=a.arm2="belly";a.hdx=.18;a.mood="ledsen"}else if(v==="sitt"){a.item=Math.random()<.5?"tidning":"cigg";a.arm="hold";a.arm2=a.item==="tidning"?"hold":"belly"}a.vad=v}
 const GEST={
  klocka:a=>{a.item=a.item2=null;a.arm="down";a.arm2="klocka";a.hdx=.22;a.look3=-.3},slips:a=>{a.item=null;a.arm="slips";a.arm2="down"},skratt:a=>{a.mood="glad";a.hdx=-.12;a.fnitt=1},klapp:a=>{a.item=null;a.arm=a.arm2="klapp";a.mood="glad"},pengar:a=>{a.item="sedlar";a.arm=a.arm2="hold";a.hdx=.2},
  tinning:a=>{a.item=null;a.arm="tinning";a.arm2="hips";a.mood="arg";a.hdx=.16},ogon:a=>{a.hdx=-.24;a.look3=.35;a.mood="irr"},suck:a=>{a.sigh=1;a.mood="ledsen";a.hdx=.18},utslag:a=>{a.item=null;a.arm=a.arm2="shrug";a.mood="irr"},glimt:a=>{a.glimt=1.1}};
 const gest=(a,g,t=2.6)=>{if(!a||a.gone)return;if(a.gg)return;const f={arm:a.arm,arm2:a.arm2,item:a.item,item2:a.item2,mood:a.mood,hdx:a.hdx,look3:a.look3};GEST[g](a);a.gg={t,f}};
 const slutGest=a=>{if(a.gg){Object.assign(a,a.gg.f);a.gg=null;a.fnitt=a.sigh=0}};
 const valjGest=()=>{const k=iver(),r=relation(),L=["klocka","slips","glimt"];if(k>1)L.push("tinning","ogon","suck");if(k>3)L.push("tinning","utslag");if(/AMUSED|ENCOUR|PROUD|VICTOR/.test(r))L.push("skratt","klapp");if(/BUSINESS|POSSESS|VICTOR/.test(r))L.push("pengar");return pick(L)};
 /* går sin väg. Den som sitter reser sig vid platsen han kom från */
 function ut(a){if(!a||a.gone||a.sat.st==="ut")return;slutGest(a);a.sat.st="ut";a.golv=0;a.item=a.item2=null;a.arm=a.arm2="down";a.mood=undefined;a.hdx=a.look3=a.rock=0;const p=a.sat.p;if(p){p.av=null;if(p.sitt){const q=p.fr[p.fr.length-1];a.sitt=0;a.kben=0;a.pos3=null;a.x=a.tx=WX+q[0];a.y=a.ty=412+q[1]/KZ}}a.ry3=null;ting(a);
  const t=run((function*(){const h=X_(a)<px()?-1:1;let X=cl(X_(a)+h*760,gA0()-WX+30,GA1-WX-30);if(Math.abs(X-X_(a))<300)X=cl(X_(a)-h*1100,gA0()-WX+30,GA1-WX-30);yield*gaRunt(a,WX+X,412+rnd(70,120)/KZ,10,60);bort(a)})());t.amb=1}
 function bort(a){if(a.sat&&a.sat.p&&a.sat.p.av&&a.sat.p.av.satan)a.sat.p.av=null;a.gone=true;kill(a)}
 /* det han lämnar efter sig: ett kort på marken */
 const KORT=["Ett visitkort. Framsidan är tom. På baksidan står ditt namn.","Ett kvitto på en korv. Det är daterat i morgon.","En kölapp. Nummer 666. Du har nummer 665.","Ett visitkort. ”Personliga lösningar. Öppet alltid.” Det är varmt."];
 function ting(a){if(G.satTing||Math.random()>.4||a.sat.p||!NEM.fri(X_(a),Z_(a),6)||P.in&&a.sat.o.vagn)return;G.satTing={X:X_(a),Z:Z_(a),t:pick(KORT)}}
 /* --- samtalet --- */
 const prat=()=>!!(G.satPrat&&G.tasks.includes(G.satPrat)&&fig()&&!fig().gone);
 const sag=(a,t,o={})=>{if(o.id)minns(o.id);return say(a,t,o)};
 const rad=(g,o)=>{const r=valjRad(g,o);if(r)minns(r.id);return r&&r.t};
 function borja(a,g){if(prat())return false;slutGest(a);G.satPrat=run(g);G.satPrat.sat=1;return true}
 function*presentera(){const s=s_();if(s.presented)return;yield*engang("satan",satanFilm);s.presented=true}
 function met(a){const s=s_();if(a.met)return;a.met=1;s.totalEncounters++;s.physicalEncounterCount++;s.lastEncounterTime=[S.night,Math.round(G.time)];s.lastEncounterLocation=a.sat?a.sat.o.id:"cart";kvall().fys++;MORAL.handla("mottDjavulen",{c:a});relation()}
 /* hela mötet: hälsning, ärendet, hej då. arende: "prat", "sjal", "tjanst" eller ett kontrakt */
 function*mote(a,arende){met(a);if(a.golv){/* sitter kvar medan han pratar */a.golv=1;a.arm=a.arm2="belly"}else{a.arm="rygg";a.arm2="rygg"}a.item=a.item2=null;a.ry3=a.sitt||a.golv?a.ry3:mot(a);yield*presentera();a.sat&&(a.sat.stanna=1e9);
  /* samtalen som följer hur nervös han är: de börjar utan den vanliga hälsningen */const mn=arende==="prat"?NERV.manus():null;if(mn){undra();yield*NERV.spela(mn,a);if(a.gone)return;const e=mn.tyst?null:rad("hejda");if(e&&!(P.beast>0))yield sag(a,e)*.8;return ut(a)}
  const m=S.moral,k=iver(),g=k>0&&(k>2||m.compassion>m.corruption||Math.random()<.4)&&!MORAL.last()?rad("godhet",{traff:1}):null,h=g||rad("halsning",{traff:1});if(h){if(m.compassion>=300)gest(a,"tinning",3);yield sag(a,h,{lv:/!$/.test(h)&&m.compassion>=300?4:1,d:cl(1.6+h.length*.055,2.2,6)})+.2}
  undra();if(arende==="tjanst")yield*tjanst(a);else if(arende==="sjal")yield*sjal(a);else if(KON[arende])yield*affar(a,arende);else yield*samtal(a);
  if(a.gone)return;const e=rad("hejda");if(e&&!(P.beast>0))yield sag(a,e)*.8;ut(a)}
 function*samtal(a){if(yield*HOS.fraga(a))return;if(yield*GUBBE.satan(a))return;const s=s_();let L=PRAT.map((_,i)=>i).filter(i=>!s.topics.includes(i));if(!L.length){s.topics=s.topics.slice(-4);L=PRAT.map((_,i)=>i).filter(i=>!s.topics.includes(i))}const i=pick(L),[q,o]=PRAT[i];s.topics.push(i);say(a,q);const r=yield*ask(namn(),q,o.map(e=>e[0]),12,a);if(a.gone)return;if(r<0){const t=rad("tyst");if(t)yield sag(a,t);return}roffe(o[r][0]);S.xp+=4;yield 1.2+o[r][0].length*.03;if(Math.random()<.5)gest(a,pick(["skratt","slips"]),2.4);yield say(a,o[r][1])}
 function*affar(a,typ){const D=KON[typ];if(!kFar(typ))return yield*samtal(a);for(const[v,t]of typeof D.intro==="function"?D.intro():D.intro){if(v==="s")yield say(a,t);else{roffe(t);yield 1.2+t.length*.035}if(a.gone)return}if(!kFar(typ))return;const k=kErbjud(typ);a.item="kontrakt";a.arm=a.arm2="hold";
  for(let n=0;n<4;n++){const r=yield*ask(namn(),n?"Papperet ligger kvar.":D.fraga||"Allt står på papperet.",["Visa papperet.",D.nej,D.vad],14,a);if(a.gone||r<0){kLage(k,"EXPIRED");break}
   if(r===2){roffe(D.vad);yield 1.3;yield say(a,D.hake);continue}if(r===1){roffe(D.nej);kNej(k,a);yield 1.4;break}
   const v=yield*papper(k);if(v==="nej"){kNej(k,a);break}if(v==="ja"){if(!kGar(k)){kLage(k,"EXPIRED");yield say(a,"Nej, nu är det för sent. Tajming, Roffe.");break}kJa(k,a);break}if(n===3)kLage(k,"EXPIRED")}
  if(k.state==="OFFERED")kLage(k,"EXPIRED");if(a.gone)return;a.item=null;a.arm=a.arm2="rygg";if(k.state==="REJECTED"){if(iver()>1)gest(a,pick(["tinning","ogon"]));const t=rad("nej");if(t)yield sag(a,t)}else if(k.state==="EXPIRED")yield say(a,"Fundera på det. Jag gör inget annat.");else{if(P.beast>0||k.type==="slapp")return;gest(a,"skratt");const t=rad("ja");if(t)yield sag(a,t);sparaDag()}}
 /* läget kan ha ändrats medan papperet låg framme */
 const kGar=k=>KON[k.type].kan();
 /* --- själen: en enda gång. Sedeln ligger på disken --- */
 function*sjal(a){if(!kFar("sjal"))return yield*samtal(a);G.satSedel=1;yield say(a,"Femhundra kronor.");roffe("För hela själen?");yield 1.8;yield say(a,"Jag har sett hur du använder den.");const k=kErbjud("sjal",{kr:SATK.sjal.pris,...NERV.sjalMer()}),nej=function*(){roffe("Glöm det.");kNej(k,a);yield 1.4;yield say(a,"Som du vill.")};
  for(let n=0;n<8&&k.state==="OFFERED"&&!a.gone;n++){const r=yield*ask(namn(),n?"Femhundra. Det är en gammal sedel, men den gäller. Hos mig.":"Femhundra kronor. För hela själen.",["Glöm det.","Vad är det finstilta?","Vi har en deal.","Sexhundra, annars kan du dra åt helvete."],16,a);if(a.gone||r<0)break;
   if(r===0){yield*nej();break}
   if(r===1){roffe("Vad är det finstilta?");yield 1.4;yield say(a,"Vanliga villkor.");roffe("Det är ju fyrtiosju sidor.");yield 1.8;yield say(a,"Du skulle se vad banken kräver.");const v=yield*papper(k);if(v==="nej"){yield*nej();break}if(v!=="ja")continue;kJa(k,a)}
   else if(r===2){roffe("Vi har en deal.");yield 1.3;const v=yield*papper(k);if(v==="nej"){yield*nej();break}if(v!=="ja")continue;kJa(k,a)}
   else{roffe("Sexhundra, annars kan du dra åt helvete.");yield 1.9;yield say(a,"Jag ska ändå åt det hållet.");a.item="sedlar";a.arm=a.arm2="hold";yield 1;const q=yield*ask(namn(),"Sexhundra kronor. Sista budet, från båda håll.",["Då säger vi så.","Nej. Glöm det."],14,a);if(a.gone||q<0)break;if(q===1){yield*nej();break}k.terms.kr=SATK.sjal.pris+SATK.sjal.mer;const v=yield*papper(k);if(v==="nej"){yield*nej();break}if(v!=="ja"){k.terms.kr=SATK.sjal.pris;a.item=null;continue}kJa(k,a)}
   if(k.state==="FULFILLED"){G.satSedel=0;a.item=null;a.arm=a.arm2="rygg";tone(55,2.4,"sine",.12,38);noise(1.6,300,.08);G.tint=1;yield 2;G.tint=0;toast(`${k.terms.kr} kr i kassan.`);yield say(a,"Du märker ingen skillnad. Det är det som är det sorgliga.");sparaDag()}}
  G.satSedel=0;if(k.state==="OFFERED")kLage(k,"EXPIRED")}
 /* --- gentjänsten --- */
 function*tjanst(a){const k=s_().contracts.find(k=>k.state==="AWAITING_PAYMENT"&&KON[k.type].tjanst&&k.payDay<=S.night);if(!k)return yield*samtal(a);const Q=pick(TJANST.filter(t=>!t.kan||t.kan()));yield say(a,k.type==="nytt"?"Vagnen ser fin ut. Då var det det där andra.":"Du minns att du är skyldig mig en tjänst.");say(a,Q.q);const r=yield*ask(namn(),Q.q,[Q.ja,Q.nej],14,a);if(a.gone)return;k.favour={id:Q.id,done:r===0};
  if(r===0){roffe(Q.ja);kLage(k,"FULFILLED");Q.f(k);yield 1.8;yield say(a,"Så. Kvitt. Det gick ju fort.")}else{if(r>0)roffe(Q.nej);kLage(k,"FULFILLED");const s=s_();s.favoursRefused++;s.grumpy+=SATK.vagrat.grin;pat(SATK.vagrat.pat);yield 1.6;gest(a,"utslag");yield say(a,"Du får neka. Det står där. Men de två nästa i kön har också haft en dålig dag.")}relation()}
 /* --- första gången: en udda gäst i kön. Inget erbjudande, inga pengar, inget namn --- */
 function*forsta(){if(fig()||s_().firstEncounterCompleted)return;const s=s_(),a=enter("satan",{sat:{o:OR[0],st:"ko",stanna:1e9}});a.sd=58;a.arm=a.arm2="rygg";G.queue.push(a);yield front(a);if(a.gone)return bort(a);say(a,"God kväll. Jag tar det starkaste du har.");const r=yield*ask(namn(),"God kväll. Jag tar det starkaste du har.",["Starka såsen. Folk har gråtit.","Hur stark vill du ha den?","Det finns mjölk på kebaben."],11,a);if(a.gone)return;if(r===1){yield say(a,"Så stark att det känns som hemma.")}else if(r>=0)yield say(a,"Det låter lovande.");
  const ok=yield*serve(a,{k:"korv",bread:true,s:["stark"],n:1},{t:150});if(a.gone)return;met(a);s.firstEncounterCompleted=true;if(ok){a.arm="hold";yield 1.6;a.nod=1;yield 1.4;a.nod=0;yield say(a,"Lite tam. Men jag gillar din inställning.");roffe("Du har precis ätit det starkaste jag har.");yield 2.4;yield say(a,"Jag är ganska van vid värmen.");toast("Kvittot: köp nummer 666. Rullen börjar på 1.")}else yield say(a,"Ingen brådska. Jag kommer tillbaka. Det gör jag alltid.");BUSS.ut("SATAN_FIRST_ENCOUNTER",{});a.item=ok?"dogN":null;yield*bye(a,1)}
 /* --- han ställer sig i kön igen: delmålet i kapitel 4 --- */
 function*kund(){const g=fig();if(g){if(g.sat)ut(g);yield()=>!fig()}const s=s_();if(!s.firstEncounterCompleted)return yield*forsta();const a=enter("satan",{sat:{o:OR[0],st:"ko",stanna:1e9}});a.sd=60;a.arm=a.arm2="rygg";G.queue.push(a);yield 2;roffe("Ställ dig sist.");yield 2;say(a,"Jag har väntat i sextusen år. Jag kan vänta på en burgare till.");yield front(a);if(a.gone)return;met(a);yield*presentera();
  yield*banter(a,"Er korv var inte stark nog. Förra gången heller.",[["Du är inte min målgrupp.","sark","Jag är allas målgrupp."],["Vill du prata med ansvarig?","sark","Han och jag pratar inte."],["Vad saknades?","snall","Lidande. Och lite mer senap."]],"Du säger inget. Jag känner igen mig.");const ok=yield*serve(a,{k:"korv",bread:true,s:["senap","stark"],n:1},{t:120});if(a.gone)return;if(ok){ach("satan");delmal("satan");yield say(a,"Nu börjar vi komma någonstans. Behåll kvittot. Titta inte på numret.");head("Stamkund från underjorden ger fyra av fem");S.xp+=20}yield*bye(a,1)}
 /* folk runt omkring ser bara Roffe */
 function undra(){const c=G.queue.find(c=>c.psy&&!c.gone&&at(c));if(c&&Math.random()<.4&&!(c.sayT>0)){const r=rad("undrar");if(r){const t=run((function*(){yield 3;if(!c.gone&&!G.gral)say(c,r)})());t.amb=1}}}
 /* --- vad han vill just nu --- */
 function arende(){if(tjanstKvar()&&s_().contracts.some(k=>k.state==="AWAITING_PAYMENT"&&KON[k.type].tjanst&&k.payDay<=S.night))return"tjanst";if(MORAL.last())return"prat";if(!s_().presented||S.night<2)return"prat";
  const L=Object.keys(KON).filter(kFar),chans=.5+iver()*.09;if(L.includes("chans"))return"chans";if(!L.length||Math.random()>chans)return"prat";const s=s_().lastContractType,w=L.map(k=>KON[k].vikt()*(k===s?.3:1));let r=Math.random()*w.reduce((a,b)=>a+b,0);for(let i=0;i<L.length;i++)if((r-=w[i])<=0)return L[i];return"prat"}
 /* var han dyker upp: vid vagnen om Roffe står där, annars nära men inte framför näsan */
 function valjPlats(){const L=OR.filter(gar);if(P.in){const v=L.filter(o=>o.vagn&&o.id!=="behind_cart");return v.length?pick(v):null}const N=L.map(o=>{const[X,Z]=pos(o);return[Math.hypot(X-px(),Z-pz()),o]}).filter(([d,o])=>d>150&&d<900&&(!o.inne||PUB.inne(P))).sort((a,b)=>a[0]-b[0]).slice(0,3);return N.length?pick(N)[1]:null}
 const stilla=()=>mode==="spel"&&!HOS.inne()&&!iKB()&&G.iz>=1&&!last()&&!FILM&&!incident()&&!G.ask&&!(G.hell>0)&&!G.bscen&&!G.borjeEv&&!NEM.skydd()&&!G.closing&&!G.over&&!G.slutar&&!G.supt&&!G.hold&&!G.ring&&!P.lock&&!P.gor&&!P.dorr&&!P.gomd&&!(P.fall>0)&&!(P.beast>0)&&!(P.dans>0)&&!G.dopp&&!G.vild&&!(G.vaknat&&G.time<21.3*60),
  lugntNu=()=>stilla()&&!G.evB&&!andrum();
 function kom(o,vad,nu){if(fig()||!o)return null;const a=fram(o,nu);a.sat.vill=vad||arende();fT=T;return a}
 /* en gång i sekunden: är det dags för något? Högst en sak åt gången */
 function regi(){const E=kvall(),t=G.time,f=fig();/* den gamle är här: Satan väntar. Inget stryks, det skjuts upp */if(!f&&GUBBE.har()){for(const k of["F","K","V"])E[k]=E[k].map(x=>Math.max(x,t+5));return}
  /* de som väntat för länge faller bort hellre än att komma på rad */while(E.F.length&&t-E.F[0]>75)E.F.shift();
  if(!f&&lugntNu()&&(P.in?G.open:1)&&T-fT>SATK.vila.fys){if(P.in&&G.pat<=SATK.chans.under&&kFar("chans")&&S.night>1&&!E.akut){const o=OR.find(o=>o.id==="cart");if(gar(o)){E.akut=1;if(E.F.length)E.F.shift();return kom(o,"chans")}}
   if(E.F.length&&t>=E.F[0]){const o=valjPlats();if(o){E.F.shift();return kom(o,s_().next==="seger"?"prat":KON.sjal.kan()&&P.in&&Math.random()<.5?"sjal":null)}}}
  if(f||prat())return;
  /* bara en skymt: han står en bit bort, tittar och går */while(E.B&&E.B.length&&t-E.B[0]>60)E.B.shift();if(E.B&&E.B.length&&t>=E.B[0]&&lugntNu()&&T-fT>SATK.vila.fys*.5){const L=OR.filter(o=>!o.vagn&&!o.plats&&gar(o)&&dolt(...pos(o))===false&&Math.hypot(pos(o)[0]-px(),pos(o)[1]-pz())>250);if(L.length){E.B.shift();const a=kom(pick(L),"prat");if(a)a.sat.skymt=1;return}}
  if(E.K.length&&t>=E.K[0]&&lugntNu()&&P.in&&G.open&&T-kT>SATK.vila.sit){const c=G.queue[0],k=c&&c.psy&&at(c)&&!c.gone&&!c.gralat&&(!G.order||G.order.t>30)?c:null,L=Object.keys(SIT).filter(q=>SIT[q].kan(k)&&(k||q==="planbok"));if(L.length){E.K.shift();const id=pick(L);return situation(id,k)}}
  if(T-vT>SATK.vila.visk&&!G.hush){if(vant&&T<vant.till){const r=valjRad(vant.k);vant=null;if(r){vT=T;if(E.V.length)E.V.pop();return viska(r.t,r.id)}}else if(E.V.length&&t>=E.V[0]&&s_().firstEncounterCompleted){E.V.shift();if(Math.random()<.12)return;/* ibland säger han ingenting */const r=valjRad(LIVE.sands()&&Math.random()<.25?"sand":"visk");if(r){vT=T;viska(r.t,r.id)}}}}
 function situation(id,c){const E=kvall();E.sit++;kT=vT=T;s_().specialEncounterHistory.push(["situation:"+id,S.night]);const t=run(SIT[id].g(c));t.sat=1;G.satSit=t;return t}
 /* --- reaktioner: sparas en stund och sägs när det är lugnt. p är chansen, allt ska inte kommenteras --- */
 const reagera=(k,p,till=50)=>{if(mode!=="spel"||!s_().firstEncounterCompleted||kvall().visk>=6||Math.random()>p)return;vant={k,till:T+till}};
 const pa=()=>!window.TEST||window.SATTEST;
 BUSS.on("MORAL_EVENT_RECORDED",e=>{const s=S.satan;if(!s||e.npcId==="gubben")return;/* det han vet om Gubben tar han upp senare, i GUBBE.SATL */if(e.compassionChange>0&&e.actionType!=="styggenGava"){/* det som läggs i grytan ser ingen */s.hasWitnessedCompassion=true;reagera("god",.6)}if(e.corruptionChange>=20)s.hasWitnessedMajorCorruption=true;if(e.actionType==="forvandling"){s.hasWitnessedTransformation=true;reagera("hund",.6,90)}else if(e.corruptionChange>0&&e.category!=="kontrakt")reagera("ond",.5);if(e.actionType==="sjalvkontroll")reagera("kontroll",.6);relation()});
 BUSS.on("NPC_SICK",()=>reagera("krak",.18,120));BUSS.on("DRINK_CONSUMED",d=>{if(d.id==="roffe"&&G.full+RUS.R.p>.5)reagera("full",.3,120)});BUSS.on("OBJECT_STOLEN",()=>{s_().rosaDay=S.night;reagera("rosa",.6,90)});BUSS.on("PROPERTY_DAMAGED",()=>{if(G.nem)s_().rosaDay=S.night;reagera("skada",.4,90)});
 BUSS.on("ORDER_REFUNDED",()=>reagera("aterbetalt",.3));BUSS.on("CUSTOMER_LOST",()=>{if(S.dag&&S.dag.forlorade>2)reagera("tappad",.25)});BUSS.on("EARLY_CLOSURE",()=>{s_().next="stangt"});
 BUSS.on("ABSOLUTE_CORRUPTION_REACHED",()=>{s_().next="seger"});
 BUSS.on("CUSTOMER_SERVED",d=>{if(!S.dag||!(d.kr>0))return;/* Girighet: bara betald mat */if(kAktiv("girighet")){const b=bokfor("avtal",Math.round(d.kr*SATK.girighet.del));if(b)kassa()}if(G.satExtra){bokfor("dricks",G.satExtra);G.satExtra=0;kassa()}});
 BUSS.on("WORKDAY_STARTED",({ater})=>{const s=s_();tT=2;fT=vT=kT=T-30;lugn=0;vant=null;xpS=null;pub=1;G.satPrat=G.satSit=null;G.satTing=null;G.satSedel=G.slapp=G.satExtra=G.viskT=0;for(const k of s.contracts)if(k.state==="OFFERED")kLage(k,"EXPIRED");else if(k.type==="slapp"&&k.state==="ACTIVE")kLage(k,"FULFILLED");$("visk").hidden=true;relation();
  if(ater)return;/* Odödligt tålamod: räkningen kommer en gång, i början av kvällen */const k=kSkuld("talamod");if(k){G.pat=SATK.talamod.kvar;s.tiredDay=S.night;kLage(k,"FULFILLED")}
  const h=kSkuld("hamnd");if(h)G.nemCd=Math.min(G.nemCd,14);const F=S.hist[S.hist.length-1];if(s.next==="stangt"){s.next=null;vant={k:"stangt",till:T+200}}else if(S.vakS!=null&&F&&F.typ==="fyllan")vant={k:"fylla",till:T+200};else if(F&&F.res<0&&Math.random()<.5)vant={k:"forlust",till:T+200}});
 BUSS.on("WORKDAY_ENDED",d=>{const s=s_();for(const k of s.contracts){if(k.state==="OFFERED")kLage(k,"EXPIRED");else if(k.state==="ACTIVE"){/* gäller en kväll som inte har varit än */if(k.day>d.n)continue;if(k.type==="girighet"||k.type==="talamod"){k.payDay=d.n+1;kLage(k,"AWAITING_PAYMENT")}else if(k.type==="hamnd"){if(k.day<=d.n){k.payDay=d.n+1;kLage(k,"AWAITING_PAYMENT")}}else kLage(k,"FULFILLED")}else if(k.state==="AWAITING_PAYMENT"&&k.payDay<=d.n&&(k.type==="girighet"||k.type==="hamnd"))kLage(k,"FULFILLED")}});
 /* --- varje bildruta --- */
 let borje0=null;
 function tick(dt){const e=$("visk");if(G.viskT>0){G.viskT-=dt;if(G.viskT<=0)e.hidden=true}if(mode!=="spel")return;const s=s_(),a=fig();
  if(G.satPrat&&!prat())G.satPrat=null;
  /* Vrede: kaxigheten dubblas där den redan delas ut */if(xpS!==S){xpS=S;xp0=S.xp}const vr=kAktiv("vrede");if(vr&&S.xp>xp0)S.xp+=(S.xp-xp0)*(SATK.vrede.ggr-1);xp0=S.xp;
  const nu=satNu();for(const k of s.contracts)if(k.state==="ACTIVE"&&k.until&&nu>=k.until){if(k.type==="talamod"){k.payDay=S.night+1;kLage(k,"AWAITING_PAYMENT");toast("Något inom dig börjar bry sig igen.")}else kLage(k,"FULFILLED")}
  const be=kAktiv("beromd"),fa=kAktiv("favorit");for(const q of[be,fa])if(q&&!LIVE.pa())kLage(q,"FULFILLED");pub+=((be?SATK.beromd.pub:fa?NERK.favorit.pub:1)-pub)*Math.min(1,dt*(be||fa?.12:.035));
  /* kunder som dras hit för att bråka, eller som någon annan gjort sura */if(be||s.grumpy>0)for(const c of G.queue)if(c.psy&&!c.satM&&at(c)&&!c.gone&&!G.ask){c.satM=1;if(s.grumpy>0){s.grumpy--;reta(c,"ignorera",1.3)}else if(Math.random()<SATK.beromd.brak){reta(c,"konf",.7);say(c,pick(["Är det du från internet? Säg något elakt.","Jag åkte från Västerås för att bli förolämpad.","Filmar du? Bra. Din mage är bredare i verkligheten."]))}}
  if(borje0===null||borje0.S!==S)borje0={S,v:borjeKlar()};else if(!borje0.v&&borjeKlar()){borje0.v=true;vant={k:"borje",till:T+240}}
  if(a)leva(a,dt);
  if(!pa())return;if(!stilla()){lugn=0;return}lugn+=dt;if(lugn<3||(tT-=dt)>0)return;tT=1;regi()}
 /* figuren: gester, vänder sig, tar kontakt, går */
 function leva(a,dt){if(a.gone)return;if(a.glimt>0)a.glimt-=dt;a.cfx=(a.cfx||0)+dt;const q=a.sat;if(a.gg){a.gg.t-=dt;if(a.fnitt)a.rock=Math.sin(T*14)*.02;if(a.gg.t<=0){slutGest(a);a.rock=0}}if(!q||q.st==="ko")return;
  if((G.lag||G.slakt||G.strid||G.over||G.closing||G.slutar||G.borjeEv||G.bscen||P.beast>0&&!prat())&&q.st!=="ut"){if(prat()){G.tasks=G.tasks.filter(t=>t!==G.satPrat);if(G.ask&&G.ask.who===namn()){G.ask=null;drawAsk()}G.satPrat=null;G.satSedel=0;for(const k of s_().contracts)if(k.state==="OFFERED")kLage(k,"EXPIRED")}return ut(a)}
  if(q.st==="ut"){if(dolt(X_(a),Z_(a)))bort(a);return}if(q.st!=="dar")return;
  if(prat()){if(!a.sitt&&!a.golv)a.ry3=mot(a);return}q.t+=dt;const d=langt(a);if(q.skymt){a.ry3=mot(a);if(q.t>NERK.skymt.t||d<NERK.skymt.d)ut(a);return}if((gT-=dt)<0){gT=rnd(5,10);gest(a,valjGest(),rnd(2,3.2))}if(d<260&&!a.sitt&&!a.gg)a.look3=cl(Math.atan2(Math.sin(mot(a)-a.ry3),Math.cos(mot(a)-a.ry3)),-.7,.7);
  /* vid vagnen börjar han själv prata, ute väntar han på att man kommer fram */if(q.o.vagn&&P.in&&q.t>1.6&&stilla()&&G.open)return void borja(a,mote(a,q.vill));if(d<120&&!P.in&&!q.hej&&!(a.sayT>0)){q.hej=1;say(a,pick(["God kväll.","Där är du.","Fin kväll för dåliga beslut.","Sätt dig inte. Eller gör det."]))}
  if(q.t>q.stanna&&!(d<140&&!P.in)){if(!a.met){a.met=1;const s=s_();s.totalEncounters++;s.lastEncounterLocation=q.o.id}ut(a)}
  /* i sändningen syns han inte. Det märker chatten */if(LIVE.sands()&&d<420&&(chT-=dt)<0){chT=rnd(22,34);chat("satan",2)}}
 function nara(){if(P.in)return;const t=G.satTing;if(t&&Math.hypot(t.X-px(),t.Z-pz())<44)return{n:"Ta upp kortet",f(){toast(t.t);G.satTing=null;s_().specialEncounterHistory.push(["kort",S.night]);tone(110,.5,"sine",.06,70)}};const a=fig();if(!a||a.gone||!a.sat||a.sat.st!=="dar"||prat()||langt(a)>90||!stilla())return;return{n:"Prata med "+(s_().presented?SP.satan.n:"mannen i kostym"),f(){borja(a,mote(a,a.sat.vill))}}}
 /* --- det andra system frågar efter --- */
 const tal=n=>{if(n>=0)return n;if(kAktiv("talamod"))return 0;return prat()?Math.max(n,Math.min(0,6-G.pat)):n},/* medan han pratar kokar det inte över */
  vila=v=>v>0&&s_().tiredDay===S.night&&G.time<SATK.talamod.till?v*SATK.talamod.vila:v,
  retlig=p=>(kAktiv("vrede")?1+SATK.vrede.retlig*(p.tem+p.agg)/200:1)*(NERV.lugn()?NERK.lugn.retlig:1),ravaror=()=>kSkuld("girighet")?1+SATK.girighet.ravaror:1,paslag=k=>{const n=Math.round(k*(ravaror()-1));if(n>0)bokfor("ravaror",-n)},
  rosaBorta=()=>{const k=kAktiv("hamnd");return!!k&&S.night<=k.day},rosaArg=()=>!!kSkuld("hamnd");
 /* det fjärde svaret till ett vanligt samtal, eller null */
 function fjarde(c,n){if(!pa()||!c||!c.psy||n>3||!s_().firstEncounterCompleted||/krister/.test(c.id))return null;const E=kvall();if(E.fj>=SATK.fjarde.max||Math.random()>SATK.fjarde.chans*(1+iver()*.15+(S.moral.corruption>=50?.4:0)))return null;const L=FJ.filter(f=>!s_().recentDialogueIds.includes("fj"+f.id));if(!L.length)return null;const f=pick(L);E.fj++;minns("fj"+f.id);return Object.assign(new String(f.t),{vk:1,f})}
 function*fjardeKor(c,o){const f=o.f;roffe(f.t);MORAL.handla("viskning",{c,ctx:{sa:f.id}});yield 2.2;if(c.gone)return;chat("sark",1);yield say(c,f.s)*.9;if(!c.gone){f.f(c);hud()}}
 /* --- provläge i testmenyn: samma sak som MORAL.prov() --- */
 function prov(){const s=S.satan;if(s.prov)return;S.satan=Object.assign(Object.create({prov:1,akta:s,toJSON(){return s}}),JSON.parse(JSON.stringify(s)))}const slutProv=()=>{if(S.satan.prov)S.satan=S.satan.akta};
 return{affar,fig,met,forsta,kund,tick,nara,prat,kom,ut,bort,mote,borja,arende,situation,regi,stilla,lugntNu,reagera,tal,vila,retlig,ravaror,paslag,rosaBorta,rosaArg,pub:()=>pub,fjarde,fjardeKor,prov,slutProv,gest,GEST,OR,gar,valjPlats,namn,get vant(){return vant}}})();
