/* ===== LIVESTREAM: köpt utrustning, publik, chatt och donationer ===== */
/* Utan streamingmobil finns inget av detta. S.live är det som sparas, G.live sändningen just nu, S.dag.live kvällens siffror.
   Allt annat i spelet anropar bara viral(värde, sak) och chat(sak): de gör ingenting när det inte sänds. Ändra balansen här */
const SAND={pris:900,/* streamingmobilen, köps på dagsavslutet. Räcker till efter ungefär tre bra kvällar. En ny hos Grossen efter en stöld: SAK.strom.p i nemesis.js */
 start:2.6,slut:3.6,/* sekunder för att gå live och för att avsluta */
 bas:4,andel:.03,topp:4.2,het:.25,/* lugn publik = bas + följare*andel. Full stämning (100) ger topp gånger så många */
 ramp:70,upp:.05,ner:.03,lugn:26,/* sekunder tills publiken hittat dit, hur fort den kommer och går, hur fort stämningen lägger sig */
 van:.7,/* samma sorts händelse är värd så här mycket mindre för varje gång på en kväll */
 folj:.8,rot:5,/* nya följare per poäng, och hur mycket publikens storlek hjälper */
 don:{chans:.04,per:.035,max:.5,paus:12,tak:[90,.08,600]},/* högst tak[0]+följare*tak[1] kronor per kväll, aldrig över tak[2] */
 bonus:.15,/* extra följare när en sändning avslutas ordentligt */
 straff:{folj:[.05,.10],rykte:-20,tidigt:-4},/* stänga mitt i ett bråk, från lindrigt till värst. Tidigt utan bråk kostar bara lite internetrykte */
 bruten:75,/* så länge väntar publiken när mobilen är borta */
 kand:{per:.05,max:.22,dag:4}};/* chans att en kund känner igen Roffe, per nivå, och högst så många per kväll */
const NIVA=[[0,"Vem fan är det här?"],[50,"Lokal korvgubbe"],[200,"Gamla stans argaste man"],[1000,"Existenz-material"],[5000,"Flashbackprofil"],[15000,"Svenskt kulturarv"]];
/* det som kan bli kvällens höjdpunkt, i rubrikform */
const TITEL={sark:"Kund frågar en gång för mycket.",tyst:"Man svarar inte. I elva sekunder.",konf:"Korvgubbe säger precis vad han tycker.",agd:"Kund vinner diskussion. Vittnen finns.",neka:"Portad från en korvvagn.",finger:"Internationell handsignal över disk.",gral:"Kund och korvgubbe är oense.",strid:"Man kastar senap över halva Gamla stan.",undvek:"Femtio plus, men snabb.",perfekt:"Inte en droppe på tröjan.",traff:"Senap i ansiktet. I realtid.",hund:"Något hände med korvgubben. Bilden skakar.",max:"Man i rutig väst når högsta volym.",borje:"Man vägrar ta emot gratis hamburgare.",ko:"Två män, en kö.",tel:"Telefonsamtal om korv.",reklam:"Affisch med ett enda ord.",hemma:"Korvgubbe jagar tjuv. Vinner.",small:"Rosa tröja får en smäll.",undan:"Rosa tröja springer fortast.",borjes:"Man i rutig väst springer.",klinch:"Två vuxna män i dragkamp.",slakt:"Klippet är borttaget.",kapad:"Tjuven tog över sändningen.",mask:"Hel gata dansar vid korvvagn.",mat:"Man grillar korv. Under tystnad.",lost:"Bråk löst med ord.",goran:"Göran är tillbaka."};
Object.assign(CHAT,{
kapad:["NY ADMIN","HAHAHAHA VEM STREAMAR NU","HELLDOG JAGAR OSS","GE TILLBAKA TELEFONEN","BÄSTA SÄNDNINGEN HITTILLS","jag blir åksjuk","vems tumme är det där","rosa har bättre kameraföring"],
svart:["är det bara jag eller är det svart","hallå?","ljudet funkar iaf","jag ser asfalt","filmar vi en sko","kommer det tillbaka"],
ater2:["VI ÄR TILLBAKA","bilden är tillbaka","trodde det var slut","linsen är full av ketchup"],
gral:["nu börjar det","vad har han gjort nu","låt människan beställa","jag håller på kunden","jag håller på Roffe","popcorn","titta på ådran i pannan"],
lugn:["han löste det??","vem är den här mannen","de vuxna pratade klart","besviken men imponerad"],
kast:["DUCKA FÖR HELVETE","UNDAN","den där var nära","flyga eller fäkta","han har arm iaf","vem kastar mat i den här ekonomin"],
senap:["HAN TOG SENAPEN","INTE SENAPEN","senap i luften"],
undvek:["VILKEN RÄDDNING","HAHA MISS","han är SNABB","som en katt. en äldre katt."],
blockad:["HAN BLOCKADE DEN HAHAHA","VILKEN RÄDDNING","fingrarna bort"],
grill:["RIP GRILLEN","grillen klarar sig inte","det där går inte på garantin"],
sakrad:["KETCHUPEN ÄR SÄKRAD","ketchupen är hemma","en nation andas ut"],
stada:["han torkar. jag går och lägger mig","sista minuten är alltid bäst"],
forrad:["VAD FAN GÖR DU","HAN GAV UPP","PRECIS NÄR DET BLEV BRA","godnatt då antar jag","avföljer","ÖPPNA LUCKAN","fegis","jag satte på kaffe för det här"],
betalat:["JAG HAR JU BETALAT","kan man swisha tillbaka"],
tidigt:["redan?","jaha, det var det","han orkar inte heller","det var ju lugnt ikväll"],
natt:["godnatt Roffe","bra sändning","samma tid imorgon?","tack för ikväll","nu blir det kebab"],
viral:["DEN HÄR ÄR ÖVERALLT NU","min chef skickade klippet till mig","är det här killen från klippet","vi är många ikväll"],
forst:["första"],
satan:["Vem fan pratar han med?","Han har stått där i tre minuter och pratat med luft.","Mod_Pelle: Vi kanske ska avsluta för ikväll.","Är det någon mer som hör två röster?","det är ingen där","han nickade åt nån","är det en övning","ljudet är konstigt. som om någon andas närmare","min hund morrar åt skärmen","kameran flimrar bara när han tittar åt höger"],
tom:["säg nåt då","var är alla","jag tittar på en man som torkar en disk","sämsta avsnittet hittills","lugnt ikväll"],
klar:["vänd korven","VÄND KORVEN","den till vänster är klar"],
brand2:["den där börjar bli svart","det ryker om den där","det där är kol snart"],
ko2:["vad händer med kön","jag hade gått för länge sen","den sista i kön har gett upp inombords"],
vanl:["vad kostar en kokt","hej från Borlänge","ljudet släpar","han ser trött ut","varför regnar det alltid","klassiskt","ingen säger tack längre","jag blir hungrig"],
sent:["jag har skola imorgon","varför är jag vaken","vem äter korv vid den här tiden. jag."],
slutk:["är ketchupen slut igen","fyll på ketchupen"]});
CHAT.rosa.push("ROSA ALERT","KOLLA BAKOM DIG");CHAT.jakt.push("spring för helvete");
/* vem som helst ur USERS, men helst den som bryr sig om saken */
const VEM={ket:"KetchupTanten",sakrad:"KetchupTanten",slutk:"KetchupTanten",senap:"SwishPåMåndag",rosa:"PinkAlert",jakt:"PinkAlert",kapad:"PinkAlert",undan:"PinkAlert",borje:"BörjeFan",offer:"VästWatch",vol:"VästWatch",spring:"BörjeFan",slakt:"FlashbackFrank",polis:"FlashbackFrank",vanl:"KoktMedBröd",sark:"ExistenzVeteran",tyst:"ExistenzVeteran",natt:"Mod_Jesper",svart:"Mod_Jesper",forst:"KorvKungen92"};
const DON={alla:["Köp en ny senapsflaska.","Till hyran.","För underhållningen.","Köp dig en kaffe.","Min mamma undrar om du mår bra."],
 sark:["Säg åt honom att läsa menyn.","En till sån.","Den ska jag ha på en mugg."],tyst:["För tystnaden.","Säg inget. Perfekt."],gral:["Ge inte med dig.","Han har rätt. Kunden alltså."],konf:["För ärligheten."],
 strid:["Köp ett paraply.","DUCKA."],undvek:["För reflexerna."],traff:["Till kemtvätten."],perfekt:["Boka honom till landslaget."],hemma:["Till nya skor."],undan:["Spring fortare nästa gång."],klinch:["SPRING."],kapad:["Rosa får dela på den här."],
 borje:["Hälsa Börje.","Ta burgaren."],max:["Till mina hörlurar."],borjes:["Hälsa Börje."],mask:["SKRUVA UPP."],hund:["Ring en veterinär."],mat:["Den såg god ut.","Snyggt vänt."],lost:["Till terapin. Den funkar."],finger:["Samma till dig."]};
let chQ=[],chT=0;const recent=[],UC=["#a3bf80","#8fb0c4","#cf9a6a","#c98a8a","#b8a8cc","#c9b684"];
/* det som sparas. En vanlig funktion, eftersom main.js behöver den innan den här filen har körts */
function liveNy(){return{ag:0,folj:0,rykte:0,don:0,ganger:0,rekord:0,virala:[],citat:[]}}
const LIVE=(()=>{
const N0=liveNy,D0=()=>({min:0,minB:0,max:0,nya:0,nyaB:0,tapp:0,don:0,nov:{},hojd:"",hojdV:0,vir:0,frac:0,pa:0,slut:""});
const L=()=>G.live||(G.live=ny()),ny=()=>({st:"OWNED_OFFLINE",t:0,tid:0,pub:0,en:0,gt:0,cd:{},amb:2,dcd:0,forst:0,bekr:-9}),dag=()=>S.dag&&(S.dag.live=S.dag.live||D0());
/* UNOWNED, OWNED_OFFLINE, STARTING, LIVE, INTERRUPTED, DEVICE_STOLEN eller ENDING */
const status=()=>!S.live.ag?"UNOWNED":L().st==="OWNED_OFFLINE"&&!NEM.finns("strom")?"DEVICE_STOLEN":L().st;
/* pågår en sändning, även kapad eller avbruten */
const pa=()=>S.live.ag&&mode!=="meny"&&!/OFFLINE|STARTING/.test(L().st),sands=()=>pa()&&/^(LIVE|DEVICE_STOLEN)$/.test(L().st);
const byt=st=>{const l=L();l.st=st;l.t=0};
const grad=(f=S.live.folj)=>{let i=0;while(NIVA[i+1]&&f>=NIVA[i+1][0])i++;return i},niva=()=>NIVA[grad()][1];
const tal=n=>String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g,"\u00a0");
/* --- köpet: en gång, med pengar som finns --- */
function kop(){if(S.live.ag||KOM.sparrat()||S.cash<SAND.pris)return false;bokfor("utrustning",-SAND.pris);S.live.ag=1;NEM.sk("strom").st="AVAILABLE";BUSS.ut("EQUIPMENT_PURCHASED",{id:"strom",kr:SAND.pris});kassa();save();return true}
/* --- av och på --- */
const kan=()=>mode==="spel"&&P.in&&NEM.finns("strom")&&!G.closing&&!G.slutar&&!G.over&&!G.strid&&!G.lag&&!G.slakt&&!P.lock;
function starta(){if(status()!=="OWNED_OFFLINE")return false;if(!kan()){toast(P.in?"Det går inte att starta sändningen just nu.":"Mobilen sitter på vagnen. Gå in först.");return false}
 G.live=ny();byt("STARTING");chQ=[];recent.length=0;CHATT.ny();$("log").replaceChildren();tone(520,.08,"triangle",.07);if(!G.ask&&!(P.sayT>0))roffe(S.live.ganger?pick(["Då kör vi. Tyvärr.","Är den på? Den är på.","Hej igen, ni som inte har något bättre för er."]):"Är den på? Lampan lyser. Hallå?");return true}
function igang(){const l=L(),D=dag();byt("LIVE");l.gt=G.time;l.tid=0;D.pa=1;S.live.ganger++;tone(660,.1,"triangle",.08);tone(990,.18,"triangle",.08,undefined,.1);toast("Sändning startad. 0 tittare.");BUSS.ut("STREAM_STARTED",{n:S.night})}
/* typ: normal (Roffe trycker av eller dagen tar slut), tidigt, konflikt eller avbrott (stöld, polis, tekniskt). allv 0–1 gäller konflikt */
function sluta(typ,allv=0){const l=L(),D=dag();if(l.st==="STARTING"){byt("OWNED_OFFLINE");return}if(!pa()||l.st==="ENDING")return;const O={typ,folj:0,rykte:0,bonus:0};
 if(typ==="normal"){O.bonus=Math.round((D.nya-D.nyaB)*SAND.bonus);S.live.folj+=O.bonus;D.nya+=O.bonus;D.nyaB=D.nya;const h=Math.floor((D.min-D.minB)/60);if(h>0){O.rykte=Math.min(4,h);D.minB+=h*60}}
 else if(typ==="tidigt")O.rykte=SAND.straff.tidigt;
 else if(typ==="konflikt"){const[a,b]=SAND.straff.folj;O.folj=-Math.min(S.live.folj,Math.ceil(S.live.folj*(a+(b-a)*allv)));O.rykte=Math.round(SAND.straff.rykte*(.5+.5*allv));S.live.folj+=O.folj;D.tapp-=O.folj;D.nyaB=D.nya}
 S.live.rykte=cl(S.live.rykte+O.rykte,-100,100);D.slut=typ;D.pa=0;
 chQ=[];l.cd={};if(typ==="konflikt"){chat("forrad",4);if(D.don)chat("betalat",1)}else if(typ==="tidigt")chat("tidigt",2);else if(typ==="normal")chat("natt",2);
 chQ.forEach((q,i)=>q.t=T+.2+i*.55);byt("ENDING");tone(typ==="konflikt"?180:520,.25,typ==="konflikt"?"sawtooth":"triangle",.07,typ==="konflikt"?70:330);BUSS.ut("STREAM_ENDED",O);return O}
/* L eller knappen. Två tryck för att avsluta, så att det aldrig sker av misstag */
function vaxla(){const s=status(),l=L();if(s==="UNOWNED")return;if(s==="OWNED_OFFLINE")return starta();if(s==="STARTING")return sluta();if(s==="DEVICE_STOLEN")return toast(pa()?"Rosa Pantern har mobilen. Det är hans sändning nu.":"Streamingmobilen är borta. Leta på kartan eller köp en ny hos Grossen.");if(s==="INTERRUPTED")return toast("Bilden är borta. Hämta tillbaka mobilen.");
 if(s==="LIVE"){if(T-l.bekr<4&&T>=l.bekr){sluta("normal");if(!G.ask)roffe(pick(["Tack för ikväll. Gå och lägg er.","Nu stänger jag av er.","Hej då, internet."]))}else{l.bekr=T;toast("Tryck en gång till för att avsluta sändningen.")}}}
/* --- det händer något: n är hur stort (1–20), k vilken sort --- */
function hand(n,k="annat"){if(!sands())return;const l=L(),D=dag(),g=D.nov[k]=(D.nov[k]||0)+1,v=n*Math.max(.03,Math.pow(SAND.van,g-1)),pub=l.pub/SAT.pub()|0;/* lånad publik ger inga följare */l.en=cl(l.en+v*6,0,100);if(pub<1)return;
 const f0=grad();D.frac+=v*SAND.folj*(1+Math.sqrt(pub)/SAND.rot);
 if(TITEL[k]&&v>D.hojdV){D.hojdV=v;D.hojd=TITEL[k]}
 /* ett klipp kan sprida sig. En torr replik eller en obekväm tystnad räcker långt */
 if(pub>7&&D.vir<2&&TITEL[k]&&Math.random()<(cl(v*.012,0,.14)+(/sark|tyst|lost/.test(k)&&v>.5?.035:0))*(kAktiv("favorit")?NERK.favorit.klipp:1)){D.vir++;D.frac+=10+Math.sqrt(S.live.folj)*2+pub*.15;l.en=100;S.live.rykte=cl(S.live.rykte+2,-100,100);D.hojd=TITEL[k];D.hojdV=Math.max(v,12);S.live.virala.push({n:S.night,k});if(S.live.virala.length>12)S.live.virala.shift();toast(`Klippet sprider sig: ”${TITEL[k]}”`);chat("viral",2);BUSS.ut("STREAM_VIRAL",{k})}
 const h=Math.floor(D.frac);if(h>0){D.frac-=h;D.nya+=h;S.live.folj+=h}if(grad()>f0)setTimeout(()=>toast(`${tal(NIVA[grad()][0])} följare: ”${niva()}”`),1800);donera(v,k)}
/* pengarna bokförs här, en gång. Raden i chatten är bara text */
function donera(v,k){const l=L(),D=dag(),d=SAND.don;if(l.dcd>T||l.pub<2||Math.random()>cl(d.chans+v*d.per,0,d.max)*(kAktiv("favorit")?NERK.favorit.don:1)*Math.min(1,l.pub/SAT.pub()/14))return;const tak=Math.min(d.tak[2],d.tak[0]+S.live.folj*d.tak[1]);
 let kr=v>=8&&l.pub/SAT.pub()>120&&Math.random()<.25?pick([200,500]):pick(l.pub/SAT.pub()>60||v>=6?[10,20,20,50,50,100]:[5,5,10,10,20,20,50]);if(S.up.mick)kr*=2;if(D.don+kr>tak)kr=5;if(D.don+kr>tak)return;kr=bokfor("donationer",kr);D.don+=kr;S.live.don+=kr;l.dcd=T+d.paus;
 const m=nyRep("don_"+(DON[k]?k:"alla"),DON[k]&&Math.random()<.75?DON[k]:DON.alla);chQ.push({u:`${kr} kr – ${vem()}`,m:`”${m}”`,t:T+.7,d:1});tone(1180,.07,"square",.03,undefined,.7)}
/* --- chatten --- */
/* namn som hör ihop med någon syns först när tittarna har sett honom */
const kand_=k=>u=>/Börje|Väst/.test(u)?S.met.borje||/borje|offer|vol|spring/.test(k):u==="PinkAlert"?S.ach.rosa||minneRosa()||/rosa|kapad|jakt/.test(k):true,vem=(k="")=>CHATT.vem(k,kand_(k)),minneRosa=()=>S.nem&&S.nem.mot>0;
function skriv(k,n=1,u){const l=L();if(!pa()||l.pub<1||l.st==="ENDING"&&!/forrad|betalat|tidigt|natt/.test(k)||l.cd[k]>T)return;l.cd[k]=T+7;const P_=CHAT[k]||[k];n=l.st==="ENDING"?Math.min(n,4):Math.min(Math.round(n*(1+Math.min(1,l.pub/150))),8,1+(l.pub/7|0));let t=T+rnd(.5,1.5);/* först något om just det här, sedan det vanliga */const E_=u?[]:CHATT.egna(k),TK=CHATT.EGNA[k]&&!CHAT[k];
 for(let i=0;i<n&&chQ.length<(l.pub>60?14:9);i++){const V1=E_.filter(m=>!recent.includes(m)),V=V1.length&&(TK||Math.random()<CHATK.egna/(i+1))?V1:TK?[]:P_.filter(m=>!recent.includes(m));if(!V.length)return;const m=pick(V);CHATT.minns(m);chQ.push({u:u||vem(k),m,t});t+=rnd(.35,1.1)}}
/* småprat efter det som faktiskt syns i bild */
function smaprat(){const l=L(),V=[["vanl",2]];if(l.st==="INTERRUPTED")return skriv("svart",1);if(Math.random()<.88&&CHATT.prata(kand_("")))return;if(G.ket<=0&&NEM.finns("ketchup"))V.push(["slutk",3]);
 let r=Math.random()*V.reduce((a,b)=>a+b[1],0);for(const[k,w]of V)if((r-=w)<=0)return skriv(k,1)}
function tick(dt){const l=L();if(!S.live.ag||l.st==="OWNED_OFFLINE")return;l.t+=dt;const D=dag();if(!D)return;
 if(l.st==="STARTING"){if(l.t>SAND.start)igang();return}
 if(l.st==="ENDING"){l.pub*=Math.exp(-dt*.9);if(l.t>SAND.slut&&!chQ.length||l.t>8){byt("OWNED_OFFLINE");l.pub=0}}
 else{/* mobilen: på plats, i Rosas hand eller på marken */const k=NEM.finns("strom"),b=NEM.sk("strom").st==="CARRIED";
  if(l.st!=="LIVE"&&k){byt("LIVE");l.gt=G.time;l.en=Math.max(l.en,60);skriv("ater2",3);toast("Sändningen är din igen.")}else if(b&&l.st!=="DEVICE_STOLEN"){byt("DEVICE_STOLEN");l.en=100}else if(!k&&!b&&l.st!=="INTERRUPTED"){byt("INTERRUPTED");l.gt=G.time;skriv("svart",3)}
  if(l.st==="INTERRUPTED"){l.gt=G.time;if(l.t>SAND.bruten&&!P.bar.includes("strom")){sluta("avbrott");toast("Sändningen bröts. Ingen klandrar dig för det.")}}
  else{D.min+=Math.max(0,G.time-l.gt);l.gt=G.time;l.tid+=dt}
  l.en*=Math.exp(-dt/SAND.lugn);if(G.hell>0)l.en=100;
  const mal=l.st==="INTERRUPTED"?l.pub*.2:((SAND.bas+S.live.folj*SAND.andel)*(1+S.live.rykte/200)*(.5+l.en/100*SAND.topp)+l.en*SAND.het)*Math.min(1,l.tid/SAND.ramp)*(l.st==="DEVICE_STOLEN"?1.6:1)*SAT.pub();
  l.pub+=(mal-l.pub)*dt*(mal>l.pub?SAND.upp:SAND.ner);D.max=Math.max(D.max,l.pub|0);S.live.rekord=Math.max(S.live.rekord,l.pub/SAT.pub()|0);
  if(l.pub>=1&&!l.forst){l.forst=1;skriv("forst",1,"KorvKungen92")}
  l.amb-=dt;if(l.amb<0){l.amb=CHATT.paus(l.pub)*rnd(.7,1.3);if(!G.hush&&!G.slutscen&&chQ.length<7)smaprat()}}
 /* svar som blivit gamla visas inte. Donationer visas alltid */
 chT-=dt;if(chT<0&&chQ.length){chQ=chQ.filter(q=>(q.d||T-q.t<9)&&!(q.sant&&q.t<=T&&!q.sant()));const i=chQ.findIndex(q=>q.t<=T);if(i>=0){const q=chQ.splice(i,1)[0];chT=l.pub>150?.35:l.pub>30?.6:1;line(q.u,q.m,q.d)}}}
/* dagen är slut: körs av endNight() före avräkningen */
function natt(gripen){if(pa())sluta(gripen?"avbrott":"normal");const D=S.dag&&S.dag.live;if(D)D.pa=0;G.live=ny();chQ=[]}
const rapport=()=>{const D=S.dag&&S.dag.live;return D&&D.min>=1?{max:D.max,nya:D.nya,tapp:D.tapp,don:D.don,min:Math.round(D.min),hojd:D.hojd,slut:D.slut,folj:S.live.folj,niva:niva()}:null};
/* --- det som syns --- */
let r0="";function rita(){const s=mode==="spel"?status():"UNOWNED",l=G.live,on=mode==="spel"&&pa()||s==="STARTING",bv=s==="OWNED_OFFLINE"&&P.in&&!G.closing&&!G.slutar&&!G.strid&&!(G.hell>0),r=[s,on,bv,on&&l.pub|0].join();if(r===r0)return;r0=r;
 document.body.classList.toggle("sander",!!on);$("chat").hidden=!on;$("sand").hidden=!bv;if(!on)return;$("chat").dataset.st=s;$("liv").textContent={STARTING:"Startar",LIVE:"Live",DEVICE_STOLEN:"Live: Rosa",INTERRUPTED:"Avbruten",ENDING:"Avslutas"}[s]||"";$("vw").textContent=s==="STARTING"?"":tal(l.pub|0)+" tittare";$("bSlut").hidden=s!=="LIVE"&&s!=="STARTING"}
const butik=()=>`<h3>Sälja sig</h3><div class="kop"><span><b>Begagnad streamingmobil</b><br>Begagnad smartphone med kamerafäste. Fullt fungerande trots en mindre ketchupincident.</span><button id="kLive" ${S.live.ag||S.cash<SAND.pris?"disabled":""}>${S.live.ag?"Köpt":tal(SAND.pris)+" kr"}</button></div>`+(S.live.ag&&!S.live.ganger?`<p>Den sitter på disken nästa gång du öppnar. Inne i vagnen startar du sändningen med <b>Sänd live</b> (tangenten L), och samma knapp två gånger avslutar. Du väljer själv varje kväll. Det som är roligt att se på ger tittare, följare och ibland pengar. Smäller du igen luckan mitt i ett bråk blir publiken förbannad.</p>`:"");
const dagHtml=R=>!R?"":`<section class="lvs"><h3>Livestream</h3><dl><dt>Högsta tittarantal</dt><dd>${tal(R.max)}</dd><dt>Nya följare</dt><dd>+${tal(R.nya)}</dd>${R.tapp?`<dt>Förlorade följare</dt><dd>−${tal(R.tapp)}</dd>`:""}<dt>Donationer</dt><dd>+${tal(R.don)} kr</dd><dt>Sändningstid</dt><dd>${R.min/60|0} h ${R.min%60} min</dd><dt>Följare</dt><dd>${tal(R.folj)}</dd></dl>${R.slut==="konflikt"?"<p>Sändningen bröts mitt i bråket. Publiken har skrivit om det.</p>":""}${R.hojd?`<p>Kvällens höjdpunkt: ”${R.hojd}”</p>`:""}<p>Internet kallar dig: ”${R.niva}”</p></section>`;
const teleHtml=()=>S.live.ag?`<h3>Livestream</h3><p>${tal(S.live.folj)} följare: ”${niva()}”. Internetrykte ${S.live.rykte>0?"+":""}${S.live.rykte}. Donationer totalt ${tal(S.live.don)} kr. Tittarrekord ${tal(S.live.rekord)}.</p><p><button id="teLive">${status()==="LIVE"?"Avsluta sändningen":"Sänd live"}</button></p>`:"";
/* --- kunder som känner igen honom --- */
function kand(c){const g=grad(),n=S.dag.kand||0;if(!g||!c.psy||n>=SAND.kand.dag||Math.random()>Math.min(SAND.kand.max,g*SAND.kand.per)+(sands()?.04:0))return false;S.dag.kand=n+1;return true}
const KAND={
 kanner:[["Är det inte du som är han?",[["Nej. Han är snyggare.","sark","Rösten stämmer ju."],["Jo. Vad ska du ha?","snall","Åh. Du är trevligare på riktigt."],["Han är död.","sark","Då beklagar jag. En korv."]],"Du är ännu tystare på riktigt."],["Min bror har dig som bakgrundsbild.",[["Då känner jag redan med honom.","sark","Det gör vi alla."],["Hälsa honom. Vad får det vara?","snall","Han kommer inte att tro mig."],["Då ska han få en räkning.","sark","Han har inga pengar. Han donerar allt."]],"Exakt den blicken har han valt."],["Får man ta en bild?",[["Du får ta en korv.","sark","Kan jag få båda?"],["En. Sedan beställer du.","snall","Du blundade. Det passar."],["Korven först. Sen räknas det som reklam.","sark","Smart."]],"Jag tar den ändå. Så. Klart."]],
 provo:[["Säg något elakt. Jag filmar.",[["Du har beställt.","sark","Det var… nej. Jo. Aj."],["Vad vill du ha att äta?","snall","Tråkigt. En korv då."],["Stäng av den där.","konf","JA! Där är den!"]],"Tystnad funkar också. Den lägger jag musik på."],["Jag har slagit vad om att du flippar inom en minut.",[["Då har du femtio sekunder till på dig att beställa.","sark","Fan. Han är bra."],["Vad gällde vadet? Jag delar gärna.","snall","En korv, faktiskt."],["Då vann du. Grattis.","konf","SJU SEKUNDER!"]],"Han säger inget. Jag förlorade."],["Kan du bli arg? Min kompis har inte sett det live.",[["Han kan ju titta på dig när du får notan.","sark","Haha! Hörde du?"],["Inte på beställning. Mat går bra.","snall","Okej. Respekt."],["Gå och ställ dig sist.","konf","TACK! Tack. Det räcker så."]],"Det där är nog det närmaste vi kommer."]]};
function*fan(c){const cit=S.live.citat,typ=cit.length&&Math.random()<.35?"citat":Math.random()<.55?"kanner":"provo",i0=c.item,a0=c.arm;if(typ==="provo"&&!c.item){c.arm="phone";c.item="phone"}
 let r;if(typ==="citat"){const q=pick(cit);r=yield*banter(c,`”${q}” Det var du, va?`,[["Det låter som någon klok.","sark","Jag har den på en tröja."],["Ja. Nu beställer vi.","snall","Kan du säga den igen? Nej? Okej."],["Jag tar betalt per citat.","sark","Rimligt. Jag swishar."]],"Han förnekar det inte.")}else{const A=nyRep("kand_"+typ,KAND[typ]);r=yield*banter(c,A[0],A[1],A[2])}
 if(typ==="provo"&&!c.gone){c.item=i0;c.arm=a0}return r}
const citera=s=>{if(sands())CHATT.eko(s);const C=S.live.citat;if(!sands()||C.includes(s)||s.length>60)return;C.push(s);if(C.length>8)C.shift()};
/* --- det andra system berättar --- */
BUSS.on("CONFLICT_STARTED",d=>{CHATT.om("gral",d,2);viral(2,"gral")});BUSS.on("CONFLICT_RESOLVED",d=>{if(d.ut==="lugn"||d.ut==="lugnar"){CHATT.om("lugn",d,2);viral(3,"lost")}});
BUSS.on("CUSTOMER_SERVED",()=>viral(1,"mat"));BUSS.on("WORKSTATION_CLEANED",()=>chat("stada",1));
BUSS.on("OBJECT_THROWN",d=>{if(/stor|senap/.test(d.sak))chat("senap",2);else CHATT.om("kast",d,1)});BUSS.on("OBJECT_DODGED",d=>{CHATT.om("undvek",d,1);viral(1.5,"undvek")});
BUSS.on("PROPERTY_DAMAGED",d=>{if(d.sak==="grill")chat("grill",2)});
BUSS.on("OBJECT_STOLEN",d=>{if(d.live){chat("kapad",4);viral(10,"kapad")}else if(NEM.SAK[d.sak])chat(`HAN HAR TAGIT ${NEM.SAK[d.sak].n.toUpperCase()}`,1)});
BUSS.on("OBJECT_RETURNED",d=>{if(d.sak==="ketchup")chat("sakrad",2)});
BUSS.on("EARLY_CLOSURE",d=>{if(!pa()&&L().st!=="STARTING")return;sluta(d.typ==="konflikt"?"konflikt":"tidigt",cl(.6*({strid:1,gral:.6}[d.under]||.25)+.4*d.kvar/300,0,1))});
BUSS.on("WORKDAY_STARTED",d=>{const D=S.dag&&S.dag.live;if(d.ater&&D&&D.pa){D.pa=0;setTimeout(()=>toast("Sändningen bröts. Starta den igen om du vill."),2500)}else if(S.live.ag&&!S.live.ganger)setTimeout(()=>toast("Streamingmobilen sitter på disken. Tryck på Sänd live när du vill."),4500)});
return{status,pa,sands,kop,kan,starta,sluta,vaxla,hand,skriv,tick,natt,rapport,rita,butik,dagHtml,teleHtml,kand,fan,citera,grad,niva,ny,N0,vem,tal}})();
function viral(n,k){LIVE.hand(n,k)}
function chat(k,n=1,u){LIVE.skriv(k,n,u)}
/* en rad direkt i chatten. d ger guldfärg */
function line(u,m,d){if(!LIVE.pa())return;if(!d)[u,m]=CHATT.form(u,m);const e=document.createElement("div");if(d)e.className="d";const b=document.createElement("b");b.textContent=u+(d?" ":": ");if(!d)b.style.color=UC[(u.length*7+u.charCodeAt(0))%6];e.append(b,m);$("log").append(e);chattPlats();setTimeout(()=>e.classList.add("bort"),11000);setTimeout(()=>e.remove(),12400)}
$("bChat").onclick=()=>{const m=$("chat").classList.toggle("min");$("bChat").textContent=m?"+":"–"};$("bSlut").onclick=()=>mode==="spel"&&LIVE.vaxla();$("sand").onclick=()=>mode==="spel"&&LIVE.vaxla();
