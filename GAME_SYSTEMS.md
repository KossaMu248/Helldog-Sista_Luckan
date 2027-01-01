# Spelets system

## Arbetsdagen (`src/dag.js`)

En arbetsdag är inte ett kapitel. `S.night` är dagens nummer (1 är en fredag), `S.kap` är kapitlet.

**Lägen** (`S.dag.fas`, byts med `fas()`): PREPARATION → OPENING → OPEN ⇄ INCIDENT → CLOSING → DAY_SUMMARY → nästa dag. INCIDENT gäller medan `incident()` är sant (polis, dragkamp, ilska och liknande). NEXT_DAY finns i tabellen `FASER`, men används inte: nästa dag skapas direkt av `nyDag()`.

**Tid:** `EKO.oppnar` (21.00) och `EKO.stanger` (06.00), minuter från midnatt samma arbetsdag. 30*60 är alltså 06.00. Dagpasset är lika långt och visas som 11.00 till 20.00 (`visTid`). Dagen behåller sitt namn efter midnatt på dagsavslutet, men klockan i spelet visar rätt veckodag.

**`S.dag`** är dagens uppgifter: `bok` (kronor per kategori), `kunder`, `nojda`, `forlorade`, `konflikter`, `skador`, `svinn`, `ev` (händelser som redan varit), `tid`, `kassa0`, `rep0`, `skuld`.

## Kassaboken

`bokfor(kategori, belopp)` är det enda stället som ändrar `S.cash`. Kategorierna finns i `KAT`. Kassan går aldrig under noll, och det som bokförs är det som verkligen drogs. Livstidssummor ligger i `S.tot`, de senaste 30 dagarna i `S.hist`.

- **Försäljning:** kunden betalar vid servering, eller i förskott (`EKO.forskott`, 35 %, ”Betald” på lappen). `slutbetala()` drar av det som redan är betalt.
- **Återbetalning:** `aterbetala(O)` nollar `O.bet`, så samma order kan inte betalas tillbaka två gånger.
- **Avräkning:** `avrakna(typ)` körs en gång per dag (`D.avr`, `G.klar`). Ordning: återbetalning, svinn, reparationer, drift, påfyllning av lagret, bidrag.
- **Råvaror:** lagret fylls till vagnens `LA.lager` så långt pengarna räcker. Slängd mat får egen rad.
- **Skydd mot att fastna:** under `EKO.nodkassa` (60 kr) skjuter Börje till resten, och dagen börjar alltid med minst `EKO.minst` i lager.

## Stänga i förtid

Håll F i vagnen i `EKO.hall` sekunder, eller välj ”Avsluta arbetsdagen” i pausmenyn. Ett kort tryck på F lugnar Roffe som förut. `slutTyp()` avgör avdraget (`EKO.straff`):

| Typ | När | Rykte | Popularitet | Färdig mat som slängs |
|---|---|---|---|---|
| ordinarie | efter 06.00 | 0 | 0 | ingen |
| tidigt | lugnt | −5 | −10 | hälften |
| konflikt | pågående händelse eller bråk de senaste 20 sekunderna | −15 | −25 | allt |
| gripen | polisen tar Roffe | 0 här | 0 | hälften |

Det går inte att stänga under förhör, jakt, gasmask, när han är hund eller medan polisbilen är framme (`kanStanga()`).

## Kapitel

`KAPITEL` har namn och mål. `delmal(id)` räknar upp. Är alla mål klara vid dagsavslutet börjar nästa kapitel, högst ett per dag, hur dagen än slutade. `timeline(kapitel)` lägger ouppklarade händelser först på kvällen. Efter kapitel 4 sätts `S.epilog`, slutet visas och spelet fortsätter.

| Kapitel | Inför |
|---|---|
| 1 Korv med bröd och personangrepp | servering, ekonomi, kundernas humör, gräl, den första kaststriden (`STRID.lar`: hälften så många kast, 30 procent långsammare, Krister första kvällen, går att prata bort), köp av streamingmobil |
| 2 The Pink Menace | Rosa Pantern: sabotage, stöld, jakt, dragkamp |
| 3 Mannen i den rutiga västen | Börjes scen |
| 4 Folkhemmets undergång | allt, även Rosas kaststrid, och sist kunden som väntat hela kvällen |

**Andrum:** `andrum()` är sant `EKO.andrum[kapitel]` sekunder efter en strid, jakt, dragkamp, polis eller eld (`G.storT`). Då börjar ingen ny kundstrid (`vikter()`) och Rosa dyker inte upp.

**Sista kunden (`src/borje.js`):** `vantare()` ställer honom på gatan varje kväll i sista kapitlet (5). Är allt annat klart vid stängning (`sistaDax()`) kommer `sistaKund()` i stället för Stefan. Målet `sista` klaras när han fått sin kokta med bröd. Stänger man i förtid står han kvar nästa dag.

**Slutet:** `spelaSlut()` spelar ett av fem slut en gång (`HELLDOG_FINAL_COMPLETED`), efter hur man spelat, se `MORALITY_SYSTEM.md`. `finalFilm()` med Börje hör till slut E. Sedan kommer dagsavslutet med knapp till huvudmenyn. Avbryts filmen visas den nästa gång. Regn, regnljud och musik är borta under den.

## Händelser för andra system

`BUSS.on(namn, funktion)` ger tillbaka en funktion som slutar lyssna. `BUSS.ut(namn, data)` skickar.

| Händelse | Data |
|---|---|
| WORKDAY_STARTED | n, kap, ater (sant om en påbörjad kväll laddats) |
| WORKDAY_ENDED | n, typ, tid |
| EARLY_CLOSURE | typ, tid, ko, kvar |
| CUSTOMER_SERVED | id, kr |
| CUSTOMER_LOST | id, skal |
| ORDER_REFUNDED | id, kr, skal |
| PROPERTY_DAMAGED | sak, kr |
| EQUIPMENT_PURCHASED | id, kr |
| DAILY_SUMMARY_CREATED | hela dagsavslutet (`S.sista`) |
| CHAPTER_STARTED | kap |

EARLY_CLOSURE har även `under` (`strid`, `gral` eller tomt). Livestreamen skickar STREAM_STARTED (n), STREAM_ENDED (typ, folj, rykte, bonus) och STREAM_VIRAL (k).

## Sparning

`sistaluckan` i localStorage. `sparaDag()` sparar mitt i kvällen när inget pågår. Mat som ligger framme räknas tillbaka till lagret, och en betald men olevererad order blir `dag.skuld`, som betalas tillbaka en gång vid laddning. Stängs fliken på dagsavslutet kommer det tillbaka (`S.sista.visad`). `flytta()` gör om äldre sparfiler: kvällens nummer blir även kapitel, högst 4.

## Beroenden

- `main.js`: `give()`, `serve()`, `cust()`, `bye()`, `start()`, `endNight()`, `update()` anropar `dag.js`.
- `nemesis.js`: stöld ur kassan, delmålen `stold` och `ater`, omkullvälta saker.
- `polis.js`: böter, skadestånd, mutor, `endNight("gripen")`.
- `ui.js`: klockan, lappen, F-tipset. `head.html`: `#stang` och `.bokslut`.

## Vagnarna (`src/vagn.js`)

`VAGN[1]` till `VAGN[4]` har mått, egenskaper och pris. `S.vagn` är spelarens, `LA` den som används och `WMAX` dess varmhållare. `satVagn()` körs i `reset()` och flyttar `ST`, `DISK`, `NEM.SAK` och hindren.

| Nr | Vagn | Pris | Inbyte | Grill | Varmhållare | Klart vid öppning | Hyra |
|---|---|---|---|---|---|---|---|
| 1 | Rishögen | 200 | 100 | 4 | 4 | 0 | 15 |
| 2 | Släpkärran | 450 | 225 | 4 | 6 | 2 | 35 |
| 3 | Helldog-vagnen | 1400 | 700 | 6 | 8 | 5 | 60 |
| 4 | Helldog XL | 3600 | 1800 | 8 | 12 | 8 | 110 |

- Dessutom per vagn: `fart` (grillen), `ko` och `takt` (kön), `syn` (drar kunder), `ro` (hur mycket väntan retar), `dricks`, `lager`.
- Byte sker på dagsavslutet med `kopVagn(k)`: inbytet bokförs in och priset ut under "utrustning". Det går aldrig att tjäna på att byta fram och tillbaka.
- Varmhållaren rymmer alltid minst lika mycket som grillen. Är den ändå full ligger den färdiga biten kvar på svag värme (`s.kant`) och bränns aldrig.
- "Större grill" ger två platser till, högst `max` för vagnen (`platserN()`).
- Nytt spel börjar på vagn 1. Sparningar från före vagnhandeln får vagn 3 (`flytta()`).
- Sakerna på vagnarna: `vagnprylar.js`. De visar läget i spelet: såsens nivå och reserven (`S.sas`), bröden (`S.stock.brod`), kaffet (`G.cups`), trasig grill och kortläsare (`S.dag.smuts`).
- Händerna vid grillen: `grillhand.js`. En bit som tas upp är genast flyttad i spelet (`G.warm`, `G.tray`), `G.lyft` är bara bilden av den på väg dit.
- Utan tång (korv) eller stekspade (burgare) vänder Roffe med fingrarna: en bit var 2,4 sekunder, och tålamodet sjunker (`fingrar()`).
- Grafiken: `vG[nr]` i `gfx.js` är det fasta, `vagnVisa(nr)` byter och flyttar det lösa, `vagnbild()` ritar bilderna i handeln. Alla vagnar har Helldogs dekor (`eld()`, `marke()`, `namn()`).

### Såserna
Ketchup, senap och stark sås ligger i `S.sas` som `[portioner i flaskan, flaskor i reserv]` och sparas mellan kvällarna. En flaska är 8 portioner (16 för ketchup med Industriketchup). Nytt spel: en flaska av varje och en i reserv av ketchup och senap. Nya köps hos Grossen (15, 15 och 20 kr, bokförs som råvaror). Senap och stark sås byts av sig själva när flaskan är tom, ketchupen byts för hand. När allt är slut betalar kunden 10 kr mindre och beställningen går vidare utan. Ketchuptanten tömmer flaskan men en ny följer med, så hon kan alltid serveras. Dagsavslutet visar vad som är kvar, och är något under 5 portioner påminner spelet när dagen börjar.

### Tillbehören
Varje köp under "Rusta vagnen" syns: köskylt vid vagnens vänstra gavel, kaffebryggare på bakre skåpet, kromad ram och gasolflaska för grillen, större ketchupflaska, mikrofon vid streamingmobilen och telefonsvarare med blinkande lampa på disken. Rastborden (350 kr) och parasollerna (200 kr, kräver borden) ställs till vänster om vagnen och finns bara i stan: kunderna sitter där och äter (`SERV.efter()`), och `dragning()` stiger med 0,07 och 0,05. Utan parasoll är borden tomma när det regnar eller snöar.

## Affischer och kundflöde

`AFF` har åtta platser: affischpelaren, fem lyktstolpar och två containrar. `affischera(a)` tar betalt, och affischen sitter tre kvällar (`S.aff[id]` är sista kvällen). `dragning()` väger ihop vagnen, affischerna, ryktet och följarna. Tiden mellan kunder är `EKO.takt` gånger vagnens `takt`, delat med `dragning()`.

## Kundernas psyke (`src/kunder.js`)

Alla vanliga kunder har `c.psy` (typ `a`, tålamod `tal`, temperament `tem`, berusning `ber`, självförtroende `sjalv`, aggressivitet `agg`, humor `hum`) och irritationen `c.irr`, 0–100. Spelaren ser bara kropp, ansikte och repliker (`uttryck()`), aldrig en mätare.

- **Vem får ett psyke:** bara id i `PSYK`. Rosa Pantern, Börje, Kent och Satan står inte där. `nyPsy()` drar grundvärden en gång per sparfil (`S.psy`) och lägger på dagsform.
- **Typer:** `ARK`. `missnojd` ges till den som har en dålig relation sedan en tidigare dag.
- **Irritation:** `reta(c, sak)` är enda vägen. Grundvärden i `PSY.mod`, anpassas efter personlighet. Ironi roar den som har humor (`road()`). Väntan räknas var åttonde sekund, inte varje bildruta. Upprepade ursäkter halveras i värde.
- **`harakiri` (+35):** spelet har inget läge med det namnet. Värdet används när Roffe kokar över inför en kund (`kokar()`).

### Lägen (`c.st`)
ENTERING, QUEUEING, ORDERING, WAITING, IMPATIENT (30), IRRITATED (50), ARGUING (70), DEMANDING_REFUND, ESCALATING, AGGRESSIVE, CALMING_DOWN, LEAVING, REMOVED. `kst()` byter. AGGRESSIVE går bara att nå från ESCALATING, och dit kommer man bara från ett gräl.

### Gräl
`grala(c)` startar vid 70, högst ett per kund och besök, med minst `PSY.paus` sekunder emellan. Upp till tre rundor med svaren proffsigt, ursäkt, ironi, rakt på, ge pengarna tillbaka, fortsätt laga, ignorera och neka. Beställningens klocka står still. Under 45 lugnar kunden sig och står kvar. Över 88 väljer `utfall()` med vikterna i `PSY.vikt`: går, recension, skäms, lugnar sig, förolämpar, kräver pengar, fortsätter, välter något eller vill slåss. De två sista händer högst en gång per dag tillsammans, från arbetsdag 2.

### Minnet (`S.km[id]`)
Besök, relation (−100 till 100), nöjda köp, bråk, återbetalningar, nekanden, löfte om att aldrig komma tillbaka (`lov`, `borta`) och vilka återblickar som sagts (`cb`, minst tre dagar emellan). `valjKund()` håller arga borta samma kväll.

### Anslutningen till kaststriden
`BUSS.on("PROJECTILE_ENCOUNTER_REQUESTED", d => d.ta(generator))`. Generatorn körs i stället för `reserv()`, och kunden går när den är klar. Grälet äger `G.hold` och `G.gral` under tiden, så kö, klockslag för händelser och Rosa väntar.

| Fält | Innehåll |
|---|---|
| typ | `STANDARD_CUSTOMER`, `HARDCORE_NEMESIS` eller `SCRIPTED_BORJE_INTERVENTION` (`MOTE`) |
| id, namn, vem | kunden och figuren |
| psy, irr | personlighet och irritation |
| svar | svårighet 1–5 |
| foremal | saker i närheten: `sak`, `var` (disk eller gata), `X`, `Z`, `d` |
| kap, dag | kapitel och arbetsdag |
| dialog | senaste händelserna: `[svar, ämne eller ändring]` |

`begarMote()` nekar Börjes typ utom under `borje1` i kapitel 3 (`G.borjeEv`), och Rosas typ för alla utom honom. Ingen skickar Börjes typ: hans scen går utanför striden.

Övriga händelser: CONFLICT_STARTED (id, irr) och CONFLICT_RESOLVED (id, ut, irr, topp).

## Försvara luckan (`src/lucka.js`)

Kaststriden tar över `PROJECTILE_ENCOUNTER_REQUESTED` när Roffe står i vagnen med öppen lucka. Annars körs `reserv()`. `G.strid` är striden medan den pågår. Grillen, beställningarna, kön och tålamodets vanliga gång står stilla. Bilden är spelets vanliga vinkel, lite närmare.

**Förlopp (`strid(d)`):** inledning (`INTRO`), kamp (`kastare()`), slut. `D.fas` är `intro`, `kamp`, `slut`, `hund` eller `stangt`.

**Kast:** kunden tittar, sträcker sig, rafsar åt sig en famn saker (`D.famn`, så många som `STRID.omgang` säger), backar och kastar dem i en omgång. Alla går mot där Roffe är när saken lämnar handen, se "Kasten" längst ner.

**Tre val:** A vänster, D höger, S ducka (`stridNer()`, `stridUpp()`, `rorelse()`). Hålls tangenten in stannar han kvar, högst `undan.max` eller `duck.max` sekunder.

**Tempen (`D.temp`, 0–100):** startar på en del av det tålamod som redan är borta och stiger för varje träff (`varmare()`). Den sjunker aldrig, och varken andningen eller vattentunnan går att använda. Vid 100 avbryts allt av `hunden()`: Roffe står kvar, svär (`SVOR`, först lågt, sedan vrål), blir hund på samma plats, och `slakt(c,1,1)` sprutar eld därifrån. Sedan gör `kolna()` kunden till kol. Ingen flyr och ingen äts. Ryktet sjunker, vittnen kan ringa polisen. Klarar han sig sänks tålamodet till högst 100 minus tempen.

**Slut:** `perfekt` (ingen träff), `senap`, `slut`, `backar`, `stulen`, `helldog`, eller stängd lucka genom `stangDagen()`, som räknas som konflikt utan egna avdrag.

**Kvar efteråt (`S.dag.smuts`, sparas):** `fl` fläckar, `skr` skräp, `troja`, `stor` (stora flaskan borta), `grill` (skev, 35 procent långsammare) och `terminal`. Smutsig mat slängs med `slang()`. `stada()` (C) tar bort allt i vagnen, 2,4 sekunder och fyra minuter på klockan. Vid 22 procent smuts klagar kunderna. Det som är kvar vid stängning kostar en gång, i `stadkostnad()`.

**Inställningar:** `STRID` (antal kast, takt, temp, kostnader) och `KAST` (sakerna).

**Händelser:** ENCOUNTER_STARTED, OBJECT_THROWN, OBJECT_DODGED, PLAYER_SPLASHED, EQUIPMENT_CONTAMINATED, OBJECT_STOLEN (`id, sak, vem, typ`, för jakten), ENCOUNTER_COMPLETED (`ut, kast, traff, undvek, temp, smuts, skador, mat, sek`), HATCH_CLOSED, WORKSTATION_CLEANED.

## Rosa Pantern (`src/nemesis.js`, striden i `src/lucka.js`)

Han är aldrig kund: finns inte i `TY` eller `PSYK`, står aldrig i `G.queue` och beställer aldrig. `G.nem` är han medan han är på gatan, `S.nem` minnet och `S.sak` föremålen (båda sparas).

**Beteenden** (`VAD`, väljs av `regi()`): `forbi`, `titta`, `kom`, `prata`, `sabotage`, `vagnsab`, `stold`, `borjes`, `anfall`, `falsk`. Vikterna beror på kapitel, självförtroende (`mod()`, från tidigare möten), om Roffe är upptagen (`distr()`), köns längd och humör (`spand()`) och vad han gjorde senast. `NEM.lage()` är läget för andra system, även `COOLDOWN` och `DROPPING_OBJECT`.

**Kapitel:** 1 går förbi och tittar. 2 sabotage, stöld, jakt och dragkamp, först ketchup eller senap. 3 samma, men `skydd()` håller honom borta från strax före `borje1` tills scenen är över. 4 och framåt även kaststriden, högst en per kväll (`G.anf`).

**Kaststriden (`anfall()` → `begarMote(HARDCORE_NEMESIS)` → `strid()` → `pantKastare()`):** kräver ingen beställning. Startar av sig själv, efter ett gräl eller efter ett avbrutet stöldförsök. Medan den pågår styrs hans kropp av striden (`n.strid`, `n.las`), och `G.gral` och `G.hold` håller kön still. Dragen väljs utan att läsa vad spelaren trycker på:

| Drag | Vad |
|---|---|
| rak | som en kund, men i ojämn takt |
| fint, drojt | låtsas och kastar sedan, eller håller kvar |
| dubbel | en hög långsam boll och en snabb rak |
| kurva | skruvad bana som ändå träffar där Roffe stod |
| stor | senapsmassakern, en gång: lång laddning, mycket senap |
| grepp | låtsas kasta och tar något från disken. Den som redan duckat eller hoppat förlorar saken, den som står kvar slår bort handen |

Lyckas greppet blir det en vanlig flykt (`fly_()`) och Roffe kan springa efter direkt. Full temp ger hunden, men Rosa springer hem brinnande och överlever. Efteråt kan han låtsas gå och komma tillbaka (`falsk()`). Inställningar: `STRID.pant`, `STRID.kast`.

**Sabotage:** lösa saker på gatan (`LOS`, res upp med E) och själva disken (`vagnsab()`: välta flaskor `smuts.valt`, utdragna servetter), städas med C.

**När Roffe springer iväg:** grillen, klockan och beställningarna går vidare. `lamnad()` låter kunderna kommentera det efter 3,5 sekunder, och efter 20 kan en otålig gå.

**Händelser:** OBJECT_STOLEN (`id, sak, vem, typ, live`), OBJECT_RECOVERED (`sak, live`), OBJECT_RETURNED (`sak, live`), NEMESIS_ESCAPED (`sak, jagad`), CLINCH_ENDED (`ut, sak`). `live` är sant när det är telefonen som sändningen går genom: livestreamen i session 5 ska lyssna på den.

## Börje (`src/borje.js`)

Han löser en konflikt en enda gång: `vasten()`, händelsen `borje1` i kapitel 3. Han har då redan köpt två hamburgare och bjuder en annan kund på en av sina egna. `G.borjeEv` gäller hela händelsen (tålamodet står stilla, Rosa hålls borta, inget sparas), `G.bscen` den låsta delen med nära kamera.

- **Bilder:** `narbilder()` visar närbilder över hela skärmen medan spelet och chatten går vidare (`PIP.hel`, klassen `narb`). Bilderna är `vastBilder1()` till `vastBilder4()`.
- **Flagga:** `S.flagg.BORJE_ICONIC_INTERVENTION_COMPLETED`. Finns den körs `EV.krister` i stället.
- **Avbruten:** `aterBorje()` lägger tillbaka händelsen 30 spelminuter senare, annars kommer den först nästa dag.
- **Annars:** `borje2` är ett vanligt besök, två hamburgare som han äter tyst. Det kommer bara efter scenen. `borjes` (Rosa tar hans hamburgare) också.
- **Sändning:** allt spelas likadant utan mobil. Sänds det reagerar chatten med `borje`, `offer`, `vol` och `fred`.

## Livestream (`src/live.js`)

`S.live` sparas: `ag` (äger mobilen), `folj` följare, `rykte` internetrykte (−100 till 100), `don` donationer totalt, `ganger`, `rekord`, `virala` (kväll och sak), `citat` (repliker kunder kan citera). `G.live` är sändningen just nu, `S.dag.live` kvällens siffror. Mobilens plats och tillstånd ligger i `S.sak.strom`, som andra stöldsaker.

**Lägen** (`LIVE.status()`): UNOWNED, OWNED_OFFLINE, STARTING, LIVE, INTERRUPTED (mobilen tappad eller buren), DEVICE_STOLEN, ENDING.

**Köp:** på dagsavslutet, `SAND.pris` (900 kr, ungefär tre bra kvällar). Stjäls den säljer Grossen en ny för `SAK.strom.p`.

**Publik:** `viral(värde, sak)` höjer stämningen, ger följare och kan ge en donation. Värdet gånger `SAND.van` för varje gång samma sak hänt samma kväll. Tittarna rör sig mot ett mål som beror på följare, stämning och internetrykte, och går när det är lugnt.

**Donationer:** bokförs en gång i `donera()` under `donationer`, med tak per kväll. Pengar från Satan ligger under `avtal`.

**Chatt:** `chat(sak)` väljer ur `CHAT`, med fördröjning, väntan per sak och utan upprepning. Småpratet (`smaprat()`) utgår från det som syns.

`src/chatt.js` bestämmer vad som sägs och av vem:
- **Namnen:** `CHATT.antal(tittare)` olika personer är inne. Stamgästerna i `USERS` först, sedan hittas nya på, så att det aldrig finns ett tak. Fler tittare ger också fler rader i minuten (`CHATK.ambient`). Tittarna kommer av följare, internetrykte och stämning (`SAND`).
- **Det som syns:** `fakta()` går igenom beställningen, brickan, grillen, kön, kunden, Roffes humör, vädret, platsen, vagnen, stulna saker, Rosa, gårdagen och hur känd han är. Varje rad har `sant()`, som prövas igen när den ska visas.
- **Händelser:** `chat(sak)` tar först en rad ur `EGNA` som nämner just den kunden, saken eller vädret, sedan det vanliga ur `CHAT`.
- **Frågor:** medan en kund väntar på svar ropar de på ett av alternativen. Det påverkar ingenting.
- **Rutan:** högst åtta rader på dator, fem på pekskärm, färre om de skulle hamna på något annat (`chattPlats()`).

**Slut på sändningen** (`sluta(typ)`):

| Typ | När | Följd |
|---|---|---|
| normal | Roffe trycker av, eller dagen tar slut | bonusföljare och lite internetrykte |
| tidigt | luckan stängs i lugn och ro | −4 internetrykte, ingen bonus |
| konflikt | luckan stängs mitt i ett bråk | −5 till −10 % följare, −10 till −20 internetrykte, ingen bonus |
| avbrott | mobilen borta i 75 sekunder, eller polisen | inget avdrag |

**Kända ansikten:** `kand()` och `fan()`: från 50 följare kan en kund känna igen Roffe, citera honom eller försöka provocera fram ett klipp. Högst fyra per kväll.

**Omladdning** mitt i kvällen: siffrorna är kvar, sändningen är av och får startas igen.

## Kasten (ändrat i session 5)

Inget sikte visas. Varje kast går mot där Roffe är när saken lämnar handen. `STRID.omgang` är antal kast i rad, `fart` och `minst` hur snabbt de flyger. Från en hoppad ställning kan man kasta sig åt andra hållet eller ner direkt.

## Sista Utvägen (`src/pub.js`, `src/pubgfx.js`, mått i `src/draw.js`)

**Kartan.** Allt ligger i samma värld, utan laddning. X och Z är världsmått, vagnen står vid X 0.

| Område | Var | Kommentar |
|---|---|---|
| A Vagnen | X 0, Z −60 | oförändrad |
| B Gränden | X 110 till 270, Z −225 till −556 | skylt mot puben syns från vagnen |
| C Puben | X 370 till 804, Z −965 till −1464 | dörr vid X 700, bakdörr vid Z −1236, dansgolvet mitt i rummet |
| D Uteserveringen | X 376 till 640, Z −808 till −956 | öppning mot dörren |
| E Bakgården | X 812 till 1018, Z −840 till −1284 | passage österut till taxiplatsen |
| F Taxiplatsen | X 1290 till 1560, Z −565 till −700 | taxi kör in från höger |

Vägar mellan puben och vagnen: gränden vid vagnen, gränden vid X 1200, gränden vid X −780, och från bakdörren genom gården och passagen till taxiplatsen.

**Gå och krocka.** `friS()` i `nemesis.js` frågar `norrFri()` norr om bakgatan. `PUBR` är ytorna man får gå på, `PUBH` hindren. Dörrarna räknas bara som öppna i `fri()` medan de är öppna (`PUB.genom()`), aldrig i vägvalets rutnät. Därför går varken polis, hund eller Rosa Pantern in i huset.

**In och ut.** E vid dörren startar `P.dorr`: dörren öppnas och Roffe går några steg själv. När han är inne fälls fasaden och insidan ritas (`PUB.inU()`). Han kan alltid gå ut, även efter stängning. Han släpps inte in medan det kokar, som hund, med polis efter sig eller med stöldgods i famnen (`hejda()`). Polisen väntar med att komma tills han är ute. Kök, kö, klocka och sändning går vidare som när han är ute på gatan.

**Öppettider.** `PUBT.vardag` och `PUBT.helg` (fredag och lördag) är båda 18–06, lika länge som arbetsnatten, i minuter från midnatt på samma klocka som `G.time`. `lageVid(n, t)` ger läget: CLOSED, OPENING, OPEN, LAST_CALL, CLOSING, CLEARING_OUT, CLOSED_FOR_NIGHT. Sista beställningen är 05.30: då kommer rusningen till vagnen (`NL.rusa()`) och några går ut i förväg.

**Gästerna.** `folk` är en fast lista per kväll: fyra stammisar (Uffe, Lena, Ronny, Bettan) och fyra av de vanliga kunderna. På telefon två och tre. Samma figur kommer, sitter, går ut och går hem. När nästa kund ska komma till vagnen väljer `PUB.kund()` ibland någon som sitter på puben, och `cust()` låter just den figuren gå dit. Hur ofta styrs av `PUBT.tillVagn`.

**Platser** (`PUB.PLATS`, `PUB.ORT`): PUB_ENTRANCE, PUB_QUEUE, PUB_BAR, PUB_TABLE, PUB_EXIT, OUTDOOR_SEATING, SMOKING_AREA, ALLEY, WALL_LEAN_POINT, BENCH, WASTE_BIN, DRAIN, TAXI_STOP, COURTYARD, CART_ENTRANCE, PEDESTRIAN_EXIT.

**Händelser** (`BUSS`): PUB_OPENED, PUB_LAST_CALL, PUB_CLOSING, PUB_CLOSED, NPC_ENTERED_PUB, NPC_EXITED_PUB, NPC_ENTERED_ALLEY, NPC_REACHED_CART, NPC_REACHED_TAXI_AREA (`id, a`), PLAYER_ENTERED_PUB, PLAYER_EXITED_PUB (`tid`), PUB_TALK (`id`).

**Ljudet** (`src/publjud.js`). Sju låtar går i blandad ordning under kvällen: en jigg, en reel, en irländsk vals, en synthballad från åttiotalet, dub med djup bas och de två första. Aldrig samma eller två irländska i rad. Musik, röster, glas och skratt går genom ett filter. Inget brus. Dansar någon, eller lägger man tio kronor i jukeboxen, byter musiken till en av sex danslåtar (rock and roll, dansband, disco, irländsk stamp, synthpop, funk med slapbas) i 123 slag per minut, och tillbaka när dansen är slut. Styrka och klang följer avståndet till dörren, om den är öppen och om man är inne (`styrka()`). Spelets egen basgång tystnar medan pubens musik hörs tydligt.

**Berusning.** Varje person i `folk` har `fyll` (0–1) och `grupp`. Resten finns under Nattlivet.

Tillagt efteråt: två nischer i gränden (`NISCH`) där gäster ringer, pratar eller tar luft (platserna `nis1` till `nis3`), en toalett man kan gå in på (`iWc()`, dörren `wc`) med två bås, fyra pissoarer (den sista är gästernas, `wc2`), handfat, tvättränna och bänk, och öl i baren.

**Dansen** (`DANSA`, `src/danser.js`). E på dansgolvet, efter en öl. Varje rörelse är åtta slag. Tre kort visar vad som kan komma sedan (1, 2, 3 eller tryck). Väljer man inget är dansen slut. Kortet med frågetecken är en dans han inte kan: väljer man det lär han sig den. Publiken går från 0 till 100: nytt och i takt höjer, upprepning sänker. Över 42 kommer gäster ut på golvet, över 72 bjuder någon. Sexton danser, tre från början.

**Bordet** (`BORD`, `src/bordsprat.js`). Sitter man pratar E med den som sitter mitt emot. Uffe, Lena, Ronny och Bettan har egna samtal i ordning, Rune har sitt eget, andra delar på tio. Är stolen tom kommer någon efter en stund. Följder: tålamod, relation, en öl, en ny dans, ut på golvet eller hela kvällen.

**Toaletten** (`PUBWC`, `src/pubwc.js`). Båset, pissoarerna och handfaten går att använda på riktigt, med dörr, spolning och rörelser. Mår han illa hjälper det att gå dit i tid.

**Någon bjuder** (`FEST`, `src/fest.js`). Första besöket frågar alltid någon, sedan ungefär varannan gång, högst två gånger per kväll. Sex av tio gånger är det gratis, annars 120 kr. Ett ja spelar en film med två av sex händelser och dansgolvet, och slutar i en minneslucka (`BLACKOUT_EVENTS.md`).

## Nattlivet (`NL` i `src/nattliv.js`)

`NATK` har alla inställningar. Gästerna har `fyll` från början (`start`, `stam`) och blir fullare vid ett glas (`drick` per sekund, olika för olika personer).

- **Går hem:** från `svaj` vinglar de och går långsammare. De kan ramla (`ramla`, en åt gången) och ligger `ligg` sekunder. Från `illa` kan de må illa vid ett av ställena i `STALLEN`. Fläcken (`G.spy`, högst fyra) sköljs bort av regnet eller av Roffe.
- **Vänner:** gästerna hör ihop två och två. Går en full gäst hem följer vännen ofta med, stannar och hjälper till.
- **Roffe:** E hjälper den som ligger eller mår illa (`hjalptFull`, medkänsla 4, en gång per person och dag, rykte +1). E spolar bort fläckar (rykte +1 nära vagnen) och säger åt dem som grälar.
- **Gräl:** ungefär varannan minut, utanför uteserveringen. Tre repliker, sedan tar det slut eller blir en knuff. Micke går emellan.
- **Micke:** nekar den som kommer med `fyll` över `nekas`, hämtar den som nått `ut` inne, och kommer till gräl. Roffe nekas när `G.full` är över 0,9.
- **Stängningen:** en del blir stående utanför (`SAML`), går till vagnen, taxin eller hem. Kunderna kommer 1,7 gånger så ofta (`rusch()`), och taxin oftare.
- **Kunder från puben** är så berusade som de hunnit bli (`psy.ber`). Kent anmärker på en fläck nära vagnen (`spy` i `BRIST`).

Händelser: NPC_FELL, NPC_SICK, NPC_ARGUMENT, BOUNCER_ACTION (`typ`: nekad, ut, brak), NIGHTLIFE_RUSH.

## Folket på gatan (`FOLK` i `src/folk.js`, `GATL` i `src/gatliv.js`)
120 fasta personer, av dem 7 till 36 ute samtidigt beroende på klockslag, veckodag och väder. De går ärenden, sitter, ringer, rastar hund, cyklar, samlar burkar, städar, och ungefär var tredje kund är någon som redan gick på gatan. Tjugotre små händelser. Beskrivs i `STREET_LIFE_SYSTEM.md` och `AMBIENT_INCIDENTS.md`.

## Grossen (`GRO` i `src/butik.js`)

Roffe går in genom dörren vid X 723, plockar varor från hyllorna (`HYLLA`) till famnen (`GRO.korg`, högst 8) och betalar i kassan. Inget dras eller levereras före kassan. Han släpps inte ut med obetalda varor. Priser: `VARA`, `SAS` och `NEM.SAK`. Stulna saker säljs på pallen mitt på golvet. Händelse: GROSSEN_KOP (`kr, n`).

## Kebabkompaniet (`GRO.benny`, `S.keb`)

Benny (`benny.js`) håller till på sitt trädäck utanför huset, bakom en bardisk (`UTE` i `draw.js`, `servering.js`), ur vägen för dem som går på trottoaren. Kebaben görs inne av farbrodern. Ute tappar Benny upp öl åt den som står vid disken, för han har fullständiga rättigheter, och däremellan sopar han, torkar bord, räknar, ropar in folk, skriver på tavlan eller sitter på pallen med kaffe och telefon. Han minns (`S.keb.rel`).
- Vadet: 100, 200 eller 500 kr på vem som säljer mest fram till klockan två. Insatsen dras direkt, vinsten är dubbla insatsen, lika ger den tillbaka. Han säljer 3,3 till 4,9 i timmen, mindre om hans meny är kopierad eller skylten står där. Ställningen står på griffeltavlan.
- Handla: kebab 75 kr (+30 tålamod), kryddan 45 kr (+3 kr per portion hela kvällen), låna 8 bröd när det är slut (tillbaka senast dagen efter, annars hämtar han det själv).
- Jävlas: smygtitta på menyn eller ställa skylten hos honom. Kvällen efter kommer han till kön med lappar, och en eller två kunder följer med honom om ingen kör bort honom.
- Vän (rel 20): han ringer när Rosa är vid vagnen och skickar över någon när kön är tom. Vapenvila kostar 2 korvar.
- Test: `tests/folket.py`, `tests/gatan.py`.

## Fyllan (`FYL` i `src/fylla.js`)

`G.full` går från 0 till 1 och sjunker av sig själv. En stor stark (49 kr) ger 0,2 och en dans 0,06. Från 0,2 svajar gången och bilden (`FYL.f()`), från 0,3 vågar han dansa, vid 0,62 kommer en varning. Vid 1, eller efter sex danser, kör `sup()`: rundan till baren (45 % av kassan, minst 200 kr), golvet, dagsavslutet `fyllan`, och nästa arbetsdag börjar liggande på en plats ur `VAKNA`.

## Berusningen (`RUS`, `RUSKU`, `RUSLIV`, `MIN`)
En del per person för alla som dricker, även Roffe: nivå, det som är på väg, magen, personlighet. `src/rus.js` räknar, `folk.js` och `pub.js` använder den, `ruskund.js` ändrar hur berusade beställer och betalar, `rusliv.js` lägger till 22 händelser på gatan, `minneslucka.js` tar hand om natten och dagen efter. Händelser andra system kan lyssna på: `DRINK_CONSUMED`, `NPC_SICK`, `NPC_FELL`, `CONTAMINATION`, `CONTAMINATION_CLEANED`, `SERVICE_REFUSED`. Allt står i `INTOXICATION_SYSTEM.md` och `BLACKOUT_EVENTS.md`.

## Panten (`PANT`, `S.pase`)

Burkar hamnar i påsen (högst 20, sparas mellan kvällar) och ger 2 kr styck i automaten. Nya burkar dyker upp under kvällen (`burkTick()`).

## Väder och ljus (`src/vader.js`)
`VADER` är sorterna: `kunder` (flödet), `ro` (hur fort irritationen stiger i kön), `tip` (extra dricks) och hur de ser ut. `VAD.plan(n)` ger dagens växlingar för arbetsdag n och är alltid densamma för samma dag. Kalla dagar har snö, milda har regn. Första dagen börjar med regn. `VAD.nu` glider mot det aktuella läget, `tacke` är snötäcket och `vat` vätan. `S.pass` är `"natt"` eller `"dag"` för nästa arbetsdag. `sol()` ger dagsljus `d` och solnedgång `v`. Händelse: `WEATHER_CHANGED`.

## Förklaringar första gången (`src/forsta.js`)
`forstaTick()` körs först i `update()`. När villkoret `nar()` i `FORSTA` är sant och rutan inte är sedd pausas spelet. Den går att stänga efter en halv sekund. Pausmenyn: "Visa igen".

## Gården nedanför vägen (`gardmark.js`)

Två öppna grindar i gärsgården (X −290 och 660) leder ner till sjön. Rosa Pantern och polisen använder samma gränser (`NEM.fri()`, `iSyd()`).

Det man gör där ligger i `gardliv.js`. Klockan och kön går som vanligt under tiden.

| Plats | Hur det går till | Vad det ger |
|---|---|---|
| Bryggan | Kasta, vänta tills flötet dyker, dra upp i tid (1,05 s, 1,35 s på pekskärm). För tidigt eller för sent ger inget | abborre 15 till 45 kr (högst fem om dagen), stövel, såsflaska (högst två) eller mört |
| Elden | Sätt dig på stocken och sitt så länge du vill | 4 tålamod i sekunden |
| Bastun | Byter till badlakan, går in, sitter tills du går ut | 4,5 tålamod och 0,9 hetta i sekunden, klockan går tre gånger så fort. Efter 16 s rinner tålamodet ut, efter 26 s springer han ut nära att koka över |
| Potatislandet | Sex plantor om dagen, en spade och en hink | Arne betalar 9 kr styck vid sitt stånd |
| Rejvet i skogen (natt) | Dansa: tålamod i högst 30 sekunder. DJ Kåda ropar ut vagnen en gång per natt | +2 i rykte och nästa kund kommer snabbt. Läsk 15 kr |
| Bilvraket på rundan | Rota en gång per dag | 60 % chans på 8 till 37 kr |

## När saker låses upp
Bilen går att köpa från kapitel 2. Första gången vagnen kommer till gården låses vädret och dagspasset upp (`S.vad`), och en ruta förklarar det. Sparade spel som redan varit på gården eller jobbat dagpass har allt upplåst.

## Moral och historik (`src/moral.js`)
Två dolda värden och en permanent historik i `S.moral`. Skild från popularitet, rykte och pengar. Skickar `MORAL_EVENT_RECORDED`, `CORRUPTION_STAGE_CHANGED`, `CORRUPTION_THRESHOLD_REACHED`, `ABSOLUTE_CORRUPTION_REACHED` och samma tre för `COMPASSION`, samt `FINAL_EPISODE_STARTED`. Allt om den står i `MORALITY_SYSTEM.md`.

## Satan (`src/satan.js`)
Återkommande figur från kapitel 1 med tre lager: möten, viskningar och ordnade situationer. Läget ligger i `S.satan`, planen för kvällen i `S.satan.evening`. Andra system frågar honom på dessa ställen:

| Fråga | Används i |
|---|---|
| `SAT.tal(n)`, `SAT.vila(v)` | `pat()` och tålamodets vila i `main.js` |
| `SAT.prat()` | klockor, grill, kvällens händelser, Rosa |
| `SAT.ravaror()`, `SAT.paslag()` | Grossens priser och avräkningen |
| `SAT.retlig(p)` | `reta()` i `kunder.js` |
| `SAT.pub()` | publiken i `live.js`. Delas bort för följare, donationer och rekord |
| `SAT.rosaBorta()`, `SAT.rosaArg()` | `NEM.tick()` och `regi()` |
| `SAT.fjarde()` | `banter()` |

Skickar `SATAN_WHISPER`, `SATAN_CONTRACT`, `SATAN_RELATION_CHANGED` och `SATAN_FIRST_ENCOUNTER`. Allt om honom står i `SATAN_SYSTEM.md`.

## Kommunen och räkningarna (`src/kommun.js`)
Kents tillsyner, brev, skulder, överklagan, avbetalning och konkurs. Se `MUNICIPAL_SYSTEM.md`, och `ECONOMY_SYSTEM.md` för belopp och mätningar. Kopplingar: `WORKDAY_ENDED` räknar dygnet, `EQUIPMENT_CONTAMINATED`, `PROPERTY_DAMAGED` och `WORKSTATION_CLEANED` ger bevis, `CUSTOMER_SERVED` betalar av under rekonstruktionen, `KON.skuld` stryker skuld.

## Filmscenerna (`src/bio.js`, `src/biogfx.js`)
Fjorton scener med Satan, högst en per kväll. Regissören `BIO` väljer, sparar i `S.bio` och spelar. Se `CINEMATIC_SYSTEM.md`.
- Taxin på bakgatan frågar vart (`resval.js`): vagnen, torget eller Roffes egen bil för 79 kr (`BIOK.taxi.pris`), Kyrkbacken för 159 kr (`RESVK`). Vagnen och bilen följer aldrig med.
- Slutar en kväll med en scen visas den i stället för den vanliga slutfilmen, och dagsavslutet kommer efteråt.

## Sluten (`src/sluten.js`, `slutA.js`, `slutB.js`)
Börjar efter sista kunden i kapitel 5 (`spelaSlut()` i `borje.js`). Allt sker på en kopia av spelet med eget sparat läge. Beskrivs i `ENDING_SYSTEM.md`, `HELLDOG_ENDING.md` och `HEAVENDOG_ENDING.md`.

## Beaglarna
`src/hundar.js`. De finns bara på gården i skogen, vid elden nere vid sjön (`HUNDK.hem`), i stan är `HUNDAR.L` tom. Lägen: `ligg`, `sitt`, `sta`, `nosa`, `ga`, `folj` och `radd`. `HUNDAR.tick()` kör dem, `HUNDAR.nara()` är E och kommer sist i `near()`. Hund 1 ligger helst, hund 2 nosar och följer efter, hund 3 sitter och vaktar (`V` i `HUNDAR.tick()`). Klapp ger `HUNDK.klapp` i tålamod och en korv `HUNDK.korv`, högst var `HUNDK.vila` sekund per hund. Ingen moral, inga pengar och ingen sparning.

## Skogen väster om gården (`skogstig.js`)
En barrstig går in genom stängslet vid X -690, förbi dasset, och ut vid timmerboden vid X -1800. Från den går en lång stig norrut till Styggens stuga (`styggen.js`), ensam i en glänta med gärsgård vid Z -1945. En smal stig leder till en stubbe längst in.

- **Styggens tomt**: `STIG.tomt()` är gränsen (gärsgården). Innanför växer ingenting (`STIG.vaxer()`), och `STIG.fredat()` håller alla utom Roffe och hundarna ute. Till vänster om stugan och bakom den stiger marken (`STIG.kulle()`): man går uppför kullen och runt bakom, och syns genom taket där (`STIG.bakom()`). Tavlan berättar sägnen.
- **Styggens stuga**: man går in genom dörren. Taket och de två närmaste väggarna fälls medan Roffe är inne (`iStuga()`). `S.styggen` är 1 när han varit inne och 2 när han läst brevet i grytan.
- **Ljuset och böckerna där inne**: bara elden i spisen lyser (`STUGU()`). Vid bordet läser man boken om stugan (planscher ur spelets egna figurer, `styggbilder.js`) och gästboken, där Roffe kan skriva en rad (`S.gast`). I grytan ligger sedlar, mynt, lappar och brevet. Roffe kan ge 10 eller 20 kr (tålamodet stiger högst en gång i minuten).
  - Vita stolen, pallen och bänken går att sitta på: tålamodet stiger `LIVT.eld` per sekund. Vid bordet (pallen och bänken) öppnar E bordet uppifrån med boken om stugan, gästboken och grytan. I gästboken skriver Roffe en rad en gång (`S.gast`).
  - Spisen +28 (70 s), byrån +5 (60 s), skjulet +8 (50 s).
  - Första gången boken om stugan öppnas (`SAGA.natt()` i `sagan.js`): sidorna blir filmscener på gammalt papper, Roffe somnar och arbetsdagen slutar (`endNight("saga")`, halva svinnet, inget tapp i rykte). Nästa dag vaknar han vid bordet med fullt tålamod (`S.sov`), om han inte valde stan. Pågår något annat (`SAGA.kan()`) är det en vanlig bok och sagan väntar. `S.saga` är 1 när det har hänt. Knapp i testmenyn: "Skogen: läs boken och somna".
  - Järngrytan: locket av och man ser ner i den. Brevet läser man genom att klicka på det (`S.styggen` 2). Man kan ge 10 kr (+22 tålamod) eller 20 kr (+30), men tålamodet stiger högst en gång i minuten. Det man gett ligger kvar (`S.gryt`).
  - Tavlan vid öppningen berättar sägnen. Man kan aldrig ta något därifrån.
- **Skjulet, stubben**: lite tålamod och en replik.
- **Dassen** (`dass.js`): de två vid vägen och det röda i skogen. Roffe går in och stänger om sig, det hörs, och han kommer ut lugnare. Hjälper en gång i 45 sekunder.
- **Timmerboden**: högst en gång per dag en flaska senap (`S.dag.tbod`).
- **Blåbär**: fem ställen, en gång per dag (`S.dag.blabar`), +12 tålamod.
- Inget här ger pengar. Klockan går under tiden. Hundarna följer med på promenaden.

## Sällskap, bråk och utryckningar (session 10)
`grupper.js` (sällskapen), `gruppliv.js` (händelser, Rune, årets julbord), `akut.js` (tvister, polis, ambulans), `snack.js` (pratet på gatan). De bygger på `FOLK`, `PUB`, `NL`, `RUS` och `GATL` och har inga egna figurer, ingen egen ekonomi och ingen egen moral. Händelser i `BUSS`: `GROUP_ARRIVED`, `GROUP_PHASE`, `GROUP_SEPARATED`, `GROUP_REUNITED`, `GROUP_MEMBER_LEFT`, `GROUP_ORDER`, `GROUP_SERVED`, `GROUP_DISBANDED`, `EMERGENCY_CALLED`, `NPC_TALK`. Beskrivs i `SOCIAL_GROUP_SYSTEM.md`, `SOCIAL_INCIDENTS.md` och `EMERGENCY_RESPONSE.md`.

## Gubben (session 14A)
`gubben.js`. Bygger på `FOLK` (figuren), `MORAL` (läser bara), `SAT` och `BIO` (turordning), `LIVE`, `PUB` och `LASSE`. Körs i `GUBBE.tick()` direkt efter `FOLK.tick()`. Se `GUBBEN_SYSTEM.md`.

## Hos Styggen
Stugan, tomten, böckerna och det som minns: se `STYGGENS_STUGA.md`. Kod: `skogstig.js`, `styggen.js`, `styggbok.js`, `sagan.js`, `stugminne.js`. Minnet ligger i `S.hos`.

## Ingen ser dig (session 14B)
Åtta möten med Gubben där valet spelar roll, `INGEN` i `src/ingen.js`. Se `NOBODY_SEES_SYSTEM.md`.

## Ut ur stan (`utur.js`)
Kapitlen: 1 (35 kunder), 2 (35, och köp bilen), 3 (45), 4 "Ut ur stan" (50), 5 "Folkhemmets undergång" (70). I kapitel 4 står bara kunderna som mål.
- Första dagen är Kornhamn uppgrävt. Lappen syns på dagsavslutet kvällen före, vagnen börjar på gården, och det går inte att åka hem före 23.00.
- En senare dag somnar Roffe i busskuren och vaknar vid Kyrkbacken, utan att betala. Väljer man gården den dagen kommer bussen nästa dag i stället.
- Den som redan varit där på egen hand skickas inte dit. Utan bil hoppas gården över. Hinner man klart med kapitlet före bussen kommer den i kapitel 5.
- När kapitlet är klart står mannen kvar vid vagnen i en kort filmscen. Han säger ingenting.
- Sparfiler före version 3 i kapitel 4 flyttas till kapitel 5. I tester händer inget utan `window.UTURTEST`.

## Vem som kommer till luckan (`src/kundval.js`)
`KVAL.valj()` väljer nästa kund: först den som hör till något större (Göran, ett sällskap, Rune), sedan någon från puben eller gatan, sedan namngivna (`KVALK.namn`) eller någon ny ur de 120. Ingen kommer två gånger samma dag, ingen med samma kropp som någon i kön, och den som var här i går kommer mer sällan. Runt 43 kunder på en kväll är 43 olika personer.

## Kläder och fickor (`src/klader.js`)
Öppnas med I på gatan eller från pausmenyn. Ligger det snö halkar han i vanliga skor, hur många gånger som helst, mest när han springer. Kängor med broddar (längst bort på bakgatan i öster, vid sista avspärrningen) och snöskor (timmerbodens vägg) gör att han inte halkar. På bar mark är kängorna segare och snöskorna nästan omöjliga att gå i, och Roffe klagar tills man byter. Halsduken (en stolpe vid gården) ger lite tålamod i kylan, jackan kan vara på, av eller på vid behov. Fickorna visar det han bär på.

## Uteserveringarna (`src/servering.js`, `SERV`, mått `UTE` i `src/draw.js`)
- **Bennys däck**: X 300 till 714, Z -146 till 22. Öppet mot trottoaren, staket mot gatan. Disk med plats för tre i kön (`SERV.KO`), två bänkbord med fyra platser var, parasoller med värme, ljusslinga. Den som är hungrig (`AKT.kebab`) går in genom dörren (`SERV.inKebab()`), kommer ut med rullen och sätter sig. Den som är törstig (`AKT.bar`, en gång per kväll) går till disken, Benny tappar i `SERVK.tapp` sekunder. Utan ledig plats säljs inget glas, och glaset lämnar aldrig däcket. Varje glas räknas en gång i berusningen (`tomt()`). Är det glest går någon som ändå är ute dit (`locka()`, `SERVK.minst`). Är det fullt eller oväder tar de med sig kebaben därifrån.
- **Skyltarna**: "VI HAR FULLSTÄNDIGA RÄTTIGHETER" på staketet och i ljuslådan bakom baren. Uttrycket är det riktiga, från små krogar och pizzerior: tillstånd att servera öl, vin och sprit. E vid staketet läser skylten. Roffe kan köpa en stor stark av Benny (`BENK.ol`), som säger nej i samma läge som Maggan varnar (`FYLT.varn`).
- **Roffes rastbord** (`S.up.bord`, `S.up.parasoll`): ute på gatan till vänster om vagnen (`UTE.korv`), vridna så att bänkarna står åt sidorna. Den som har handlat sätter sig där.
- **Roffe** kan sätta sig vid båda (`SERV.sittR()`, `DAGS.vid()`), första steget reser honom.
- Platserna ligger i `FOLK.PLA` med `k:"kebab"` och `k:"korvb"`. I åska och storm reser sig alla.
- Hindren (`UTE.hin()`) gäller bara i stan och aldrig i sluten, där däcket inte finns.
- **Hörnan vid vagnen**: fällstolen (`STOLP`) står till vänster om vagnen, bakom menytavlan, och flyttas av `satVagn()`. Till höger är gränden fri.
- Test: `tests/servering.py`.

## Kylan (`src/kyla.js`, `KYLA`, inställningar i `KYLK`)
`S.dag.kyla`, 0 till 100. Stiger bara ute när det snöar, blåser på vintern eller ligger snö. Kläderna tar sin del: jackan 60 %, halsduken 20 %, kängor eller snöskor 15 %. Utan något: runt två minuter till 100 i snöfall, under en minut i storm. Med bara jackan: drygt sju minuter. Med allt: aldrig.
- 25: huttrar, tips. 50: 10 % saktare, tålamodet sjunker. 75: 24 % saktare, bråttom. 100: `frys()`.
- Stelfrusen: kort film, 25 minuter går, kylan blir 38, rykte -1 (en till för varje gång samma kväll). I stan bär Benny in honom under värmarna, 45 kr för te. På gården ligger hundarna på honom, gratis.
- Varmt: vagnen (fortare med mat på grillen), inomhus, Bennys parasoller, elden vid sjön, bastun, kaffe.
- Syns som is i bildens kant (`#kylV`), raden Kyla i panelen, armarna om kroppen. Test: `tests/kyla.py`.

## Skylten "Strax tillbaka" (`SNART` i `src/skylten.js`)
V i vagnen, eller knappen Strax. Roffe hänger ut skylten och kliver ut. Medan den hänger väntar kön (`SNART.fart()` bromsar väntan, beställningen och irritationen) i 170, 125, 90 och 60 sekunder, mindre för varje gång samma dag. Kommer han tillbaka i god tid stiger ryktet med ett. Går tiden ut blir skylten en lögn: de tröttnar fortare än utan den. Den tas ner av sig själv när han går in. Den sparas inte. Rutan `FORSTA.snart` förklarar den när maten nästan är slut och någon väntar.

## Lockelserna (`LOCKA` i `src/lockelser.js`)
Har Roffe stått 150 sekunder i vagnen, och det är lugnt, ringer eller kommer någon. Vid ja hängs skylten ut, det blir svart i tre sekunder med en torr rad, och sedan står han precis intill det. Sista steget är spelarens.

| id | Vem | Var han hamnar | Sista steget |
|---|---|---|---|
| dans | Maggan ringer | kanten av dansgolvet, lagom full | Dansa |
| skal | någon på gatan | mitt på puben, en gäst kommer med glas | svara (flaskan eller en runda) |
| bord | telefonen | bredvid en tom stol på puben | Sätt dig |
| gransd | någon på gatan | gränden, Ferm väntar | Prata |
| buss | någon på gatan | busskuren, biljetten är betald (`G.lockB`) | Kliv på bussen |
| garage | någon på gatan | garaget, om bilen inte är köpt | Titta på bilen |
| gard | Arne ringer | vid bilen, om den är köpt | Bilen |
| bas | Siv | tjugo steg från rejvet | gå mot ljuset |
| stugan | Arne | öppningen till Styggens tomt, om han aldrig varit där | gå in |
| fiske | Arne | bryggan | Fiska |
| bastu | Siv | bastudörren | Basta |
| torn | Siv | jakttornets stege | Klättra |

Det han inte har sett går först. Högst tre om dagen, 150 till 230 sekunder emellan. Två nej i rad, sedan tar nästa med honom utan att fråga. Händelsen `LURED` skickas på bussen. Alla går att prova i testmenyn under Roffe och vagnen, "Det som drar honom från vagnen".
