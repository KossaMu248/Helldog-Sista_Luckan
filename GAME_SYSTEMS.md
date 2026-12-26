# Spelets system

## Arbetsdagen (`src/dag.js`)

En arbetsdag är inte ett kapitel. `S.night` är dagens nummer (1 är en fredag), `S.kap` är kapitlet.

**Lägen** (`S.dag.fas`, byts med `fas()`): PREPARATION → OPENING → OPEN ⇄ INCIDENT → CLOSING → DAY_SUMMARY → nästa dag. INCIDENT gäller medan `incident()` är sant (polis, dragkamp, ilska och liknande). NEXT_DAY finns i tabellen `FASER`, men används inte: nästa dag skapas direkt av `nyDag()`.

**Tid:** `EKO.oppnar` (21.00) och `EKO.stanger` (02.00), minuter från midnatt samma arbetsdag. 26*60 är alltså 02.00. Dagen behåller sitt namn efter midnatt på dagsavslutet, men klockan i spelet visar rätt veckodag.

**`S.dag`** är dagens uppgifter: `bok` (kronor per kategori), `kunder`, `nojda`, `forlorade`, `konflikter`, `skador`, `svinn`, `ev` (händelser som redan varit), `tid`, `kassa0`, `rep0`, `skuld`.

## Kassaboken

`bokfor(kategori, belopp)` är det enda stället som ändrar `S.cash`. Kategorierna finns i `KAT`. Kassan går aldrig under noll, och det som bokförs är det som verkligen drogs. Livstidssummor ligger i `S.tot`, de senaste 30 dagarna i `S.hist`.

- **Försäljning:** kunden betalar vid servering, eller i förskott (`EKO.forskott`, 35 %, ”Betald” på lappen). `slutbetala()` drar av det som redan är betalt.
- **Återbetalning:** `aterbetala(O)` nollar `O.bet`, så samma order kan inte betalas tillbaka två gånger.
- **Avräkning:** `avrakna(typ)` körs en gång per dag (`D.avr`, `G.klar`). Ordning: återbetalning, svinn, reparationer, drift, påfyllning av lagret, bidrag.
- **Råvaror:** lagret fylls till `EKO.lager` så långt pengarna räcker. Slängd mat får egen rad.
- **Skydd mot att fastna:** under `EKO.nodkassa` (60 kr) skjuter Börje till resten, och dagen börjar alltid med minst `EKO.minst` i lager.

## Stänga i förtid

Håll F i vagnen i `EKO.hall` sekunder, eller välj ”Avsluta arbetsdagen” i pausmenyn. Ett kort tryck på F lugnar Roffe som förut. `slutTyp()` avgör avdraget (`EKO.straff`):

| Typ | När | Rykte | Savage | Färdig mat som slängs |
|---|---|---|---|---|
| ordinarie | efter 02.00 | 0 | 0 | ingen |
| tidigt | lugnt | −5 | −10 | hälften |
| konflikt | pågående händelse eller bråk de senaste 20 sekunderna | −15 | −25 | allt |
| gripen | polisen tar Roffe | 0 här | 0 | hälften |

Det går inte att stänga under förhör, jakt, gasmask, när han är hund eller medan polisbilen är framme (`kanStanga()`).

## Kapitel

`KAPITEL` har namn och mål. `delmal(id)` räknar upp. Är alla mål klara vid dagsavslutet börjar nästa kapitel, högst ett per dag, hur dagen än slutade. `timeline(kapitel)` lägger ouppklarade händelser först på kvällen. Efter kapitel 4 sätts `S.epilog` och spelet fortsätter.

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

En framtida livestream ska avslutas genom att lyssna på EARLY_CLOSURE och WORKDAY_ENDED.

## Sparning

`sistaluckan` i localStorage. `sparaDag()` sparar mitt i kvällen när inget pågår. Mat som ligger framme räknas tillbaka till lagret, och en betald men olevererad order blir `dag.skuld`, som betalas tillbaka en gång vid laddning. Stängs fliken på dagsavslutet kommer det tillbaka (`S.sista.visad`). `flytta()` gör om äldre sparfiler: kvällens nummer blir även kapitel, högst 4.

## Beroenden

- `main.js`: `give()`, `serve()`, `cust()`, `bye()`, `start()`, `endNight()`, `update()` anropar `dag.js`.
- `nemesis.js`: stöld ur kassan, delmålen `stold` och `ater`, omkullvälta saker.
- `polis.js`: böter, skadestånd, mutor, `endNight("gripen")`.
- `ui.js`: klockan, lappen, F-tipset. `head.html`: `#stang` och `.bokslut`.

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

`begarMote()` nekar Börjes typ utom under `borje1` i kapitel 3 (`G.borjeEv`), och Rosas typ för alla utom honom. Ingen skickar de två typerna än.

Övriga händelser: CONFLICT_STARTED (id, irr) och CONFLICT_RESOLVED (id, ut, irr, topp).

## Försvara luckan (`src/lucka.js`)

Kaststriden tar över `PROJECTILE_ENCOUNTER_REQUESTED` när Roffe står i vagnen med öppen lucka. Annars körs `reserv()`. `G.strid` är striden medan den pågår. Grillen, beställningarna, kön och tålamodets vanliga gång står stilla. Bilden är spelets vanliga vinkel, lite närmare.

**Förlopp (`strid(d)`):** inledning (`INTRO`), kamp (`kastare()`), slut. `D.fas` är `intro`, `kamp`, `slut`, `hund` eller `stangt`.

**Kast:** kunden tittar, sträcker sig, tar, backar, laddar och kastar. `malpunkt()` väljer målet när kunden laddar, och `siktRita()` visar det: rött mot Roffe, gult när det går bredvid eller mot maten eller grillen. `taKast()` flyttar saken från disken eller lagret till handen, så den finns bara på ett ställe. `bana()` räknar ut farten och `flygSteg()` flyttar saken och känner av träffar.

**Tre val:** A vänster, D höger, S ducka (`stridNer()`, `stridUpp()`, `rorelse()`). Hålls tangenten in stannar han kvar, högst `undan.max` eller `duck.max` sekunder.

**Tempen (`D.temp`, 0–100):** startar på en del av det tålamod som redan är borta och stiger för varje träff (`varmare()`). Den sjunker aldrig, och varken andningen eller vattentunnan går att använda. Vid 100 avbryts allt av `hunden()`: `slakt(c,1,1)` sprutar eld genast och `kolna()` gör kunden till kol. Ingen flyr och ingen äts. Ryktet sjunker, vittnen kan ringa polisen. Klarar han sig sänks tålamodet till högst 100 minus tempen.

**Slut:** `perfekt` (ingen träff), `senap`, `slut`, `backar`, `stulen`, `helldog`, eller stängd lucka genom `stangDagen()`, som räknas som konflikt utan egna avdrag.

**Kvar efteråt (`S.dag.smuts`, sparas):** `fl` fläckar, `skr` skräp, `troja`, `stor` (stora flaskan borta), `grill` (skev, 35 procent långsammare) och `terminal`. Smutsig mat slängs med `slang()`. `stada()` (C) tar bort allt i vagnen, 2,4 sekunder och fyra minuter på klockan. Vid 22 procent smuts klagar kunderna. Det som är kvar vid stängning kostar en gång, i `stadkostnad()`.

**Inställningar:** `STRID` (antal kast, takt, temp, kostnader) och `KAST` (sakerna).

**Händelser:** ENCOUNTER_STARTED, OBJECT_THROWN, OBJECT_DODGED, PLAYER_SPLASHED, EQUIPMENT_CONTAMINATED, OBJECT_STOLEN (`id, sak, vem, typ`, för jakten), ENCOUNTER_COMPLETED (`ut, kast, traff, undvek, temp, smuts, skador, mat, sek`), HATCH_CLOSED, WORKSTATION_CLEANED.

**För session 4:** `HARDCORE_NEMESIS` har egna värden i `STRID.kast` och `STRID.stold` och släpps igenom av lyssnaren, men ingen skickar typen och den är inte provad. `SCRIPTED_BORJE_INTERVENTION` startar aldrig striden.
