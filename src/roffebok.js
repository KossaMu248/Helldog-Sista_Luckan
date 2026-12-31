/* ===== BOKEN I SLUT A: samma bok om samma stuga, men den handlar om Roffe =====
   HUV.pa() är sant i slut A. Då är sidorna ROFFEBOK i stället för STYGGBOK (samma åtta kapitel, samma sorts meningar, bilderna i roffebilder.js, och ett nionde som bara finns här: den första kvällen i luckan) och gästboken bara hans egna anteckningar (roffeGast()).
   Så här hänger det ihop: gården är något Roffe har i huvudet. Han har aldrig varit där. Det sägs aldrig rakt ut varför, och aldrig någon diagnos. Före slut A får inget i spelet säga det, bara antyda (spegeln i källarboden).
   HUV.last() är det han säger när han har slagit igen boken */
const ROFFEBILD=(k,t)=>`<figure><img src="${ROFFEPL[k]}" alt="">${t?`<figcaption>${t}</figcaption>`:""}</figure>`;
const ROFFEBOK=[
 `<h3>Mannen</h3>${ROFFEBILD("man","Mannen, utanför det som är hans")}<p>Han hette något helt annat, men det har alla slutat bry sig om. Gatan kallade honom Korvgubben. En dag ställde han sin vagn mot ett vatten så stort att han slapp ha folk på alla sidor.</p><p>Det räckte inte. Så han byggde en stuga också. Den tog ingen plats.</p>`,
 `<h3>Marken</h3>${ROFFEBILD("mark","Gläntan. Han har klippt den själv")}<p>Det sägs att han bestämde att ingenting skulle växa runt honom. Inte en gran, inte en buske, inte en fråga.</p><p>Det gick bra. Det gick lite för bra. Nu går han ut ibland och ser efter om något har kommit upp.</p>`,
 `<h3>När allt skulle rivas</h3>${ROFFEBILD("tak","Mannen på taket. Alla gick hem")}<p>En dag kom de för att prata med honom. Han klättrade upp på taket och ropade att det skulle gå illa för den som först sa något snällt.</p><p>Det blev tyst. Alla tittade på varandra. Ingen ville vara först. Så de gick hem allihop.</p><p class="pen">Jag hade kommit ner om någon frågat en gång till.</p>`,
 `<h3>Prästen</h3>${ROFFEBILD("prast","Prästen. Titta en gång till")}<p>Någon talade illa om honom från predikstolen, varje dag, i elva år. Han sa att han var tjock, arg och ensam och att korven var torr.</p><p>Han lät hälsa att det var sista gången den där mannen stod där. Sedan gick han upp och ställde sig där igen.</p>`,
 `<h3>Hunden</h3>${ROFFEBILD("hund","Mannen och magen")}<p>Han hade en hund. Den fick bo under rocken, så att ingen skulle se den.</p><p>Kunderna undrade ofta varför han morrade. Han svarade att det var magen.</p>`,
 `<h3>Grytan</h3>${ROFFEBILD("gryta","Ingen har bett honom sitta där")}<p>På bordet står en järngryta. Folk har lagt saker i den i alla år: ett tack, en ursäkt, en jacka, två hamburgare.</p><p>Han har aldrig lyft på locket när någon såg på.</p>`,
 `<h3>Elden</h3>${ROFFEBILD("elden","Den slocknar inte. Han har provat")}<p>Allt brann ner en gång. Han stod kvar.</p><p>Sedan byggde han upp det igen, stock för stock, på samma ställe och mot samma sten. Fem får. En sjö. Ett ljus på bordet som aldrig tar slut.</p><p>Det finns ingen väg hit. Därför hittar han alltid.</p>`,
 `<h3>För den som hälsar på</h3>${ROFFEBILD("dorr","")}<ol><li>Stäng dörren efter dig.</li><li>Elda försiktigt.</li><li>Skriv i gästboken.</li><li>Ta ingenting med dig. Du hade det med dig hit.</li></ol><p class="pen">Du får gå hem när du vill.<br>Dörren går inåt.</p>`,
 `<h3>Luckan</h3>${ROFFEBILD("lucka","Första kvällen. Den i kostym stod först")}<p>Det var en bra kväll. Lampan lyste, korven var varm och folk sa tack och menade det. Han skrattade två gånger. Det finns vittnen.</p><p>Den som stod först i kön hade kostym. Han tog en med allt. När det var dags att betala sa han att det inte var någon brådska.</p><p class="pen">Han sa att vi kunde göra upp sen.</p>`];
const HUV=(()=>{
 const pa=()=>!!(G&&G.final&&G.final.k==="A"),bok=()=>pa()?ROFFEBOK:STYGGBOK;
 /* pärmen. Undertiteln är densamma */const parm=()=>pa()?`<b>ROFFES<br>STUGA</b><img src="${ROFFEPL.man}" alt=""><span>En liten bok om en svår man</span>`:`<b>STYGGENS<br>STUGA</b><img src="${STYGGPL.stuga}" alt=""><span>En liten bok om en svår man</span>`;
 /* gästboken: samma datum, samma händelser, en enda handstil */
 function gast(){const L=[["12 juni","Hittade hit till slut. Ville inte gå in. Sedan ville jag inte gå ut."],["3 juli","Satte mig på vita stolen. Sa att jag stannar. Ingen sa emot."],["4 juli","Väntar fortfarande."],
   ["19 juli","Tog en kotte med mig hem. Den låg i fickan i morse. Jag har inte varit ute på hela veckan."],["8 augusti","Finaste dasset i skogen. Siv säger att det var hon som skrev det. Siv säger bara sådant jag redan har tänkt."],["9 augusti","Räknade fåren. Fem. Räknade en gång till. Somnade."],
   ["2 september","En person från kommunen var här. Han höll mig om handleden och tittade på sin klocka. Sedan skrev han något."],["14 september","Hörde en rock som skällde. Det var min."],["31 oktober","Sov över. Det gör jag visst varje natt."]];
  if(S.satan&&S.satan.presented)L.push(["Någon gång","Han i kostymen satt här och bläddrade. Han sa att det var ovanligt att folk hade det så här fint."]);
  if(S.rejv)L.push(["En natt","Dansade med folk jag inte känner. Alla kunde mina steg."]);
  const h=([d,t])=>`<div class="h6"><small>${d}</small>${t}<i>/ Roffe</i></div>`,s=[];for(let i=0;i<L.length;i+=2)s.push(L.slice(i,i+2).map(h).join(""));
  s.push(`<div class="kort"><img src="${ROFFEPL.foto}" alt="En person utanför stugan"></div><div class="h6">Tog ett kort. Bara jag var här.</div><div class="h6">Vem höll i kameran?</div>`);
  s.push(h(["I kväll",S.gast!=null?GASTRAD[S.gast]:"Tack för att jag fick komma in."])+`<p class="tom">Det stod där redan när du kom.</p>`);return s}
 /* det han säger när han slår igen. En gång per bok */
 function last(k){if(!pa()||!SLUT.ny(SLUT.E.sagt,"bok_"+k))return;const E=SLUT.E,L=k==="saga"?[[P,"Det där är jag.",2.2],[P,"På varenda bild.",2.4],[P,"Vem fan har suttit här och ritat av mig?",3]]:[[P,"Det är min handstil.",2.4],[P,"På allihop.",2.2],[P,"Familjen med det blå tältet. Det var jag det också.",3.6]];
  if(E.sagt.includes("bok_saga")&&E.sagt.includes("bok_gast"))L.push([P,"...",1.6],[P,"Det finns ingen stuga.",2.6],[P,"Det finns ingen stuga, och jag vet var spiken i byrån ligger.",4.2]);const F=G.final;if(F.dlg)F.dlg.L.push(...L);else SLUT.prata(L)}
 return{pa,bok,parm,gast,last}})();
