# Styggens stuga

Session 14A.5, 29 december 2026. Platsen som ingen annan bestämmer över. Lugn, utan fiender, uppdrag och belöningar man måste jaga. Roffe är gäst: han får gå in, vila, läsa och lämna något. Han får aldrig ta något.

## Vad som är vad
| Sort | Innehåll |
|---|---|
| Den riktiga platsen | Stugan vid Fredriksberg, byggd mot ett stenblock som är gavel och spis. Karl Johan Persson, kallad Styggen. Den brann 1997 och byggdes upp igen. Utseendet följer ägarens foton. |
| Sägen | Att han kunde trolla, att inget skulle växa på tomten efter hans död 1906, att den som tar något får otur. I spelet står det alltid "det sägs". |
| Spelets tolkning | Den kala tomten, boken som film, brevet i grytan, elden och ljuset som alltid brinner. |
| Påhitt för HELLDOG | Alla besökare i gästboken, raderna från L., de osignerade raderna, filten, Satan vid gärsgården och det Gubben säger. |

Obesvarat med flit: vem som la filten på Roffe, varför Satan inte går in, hur han skrev i boken, vem den osignerade är, varför inget växer. Lägg aldrig till en förklaring.

## Huset
Väggar, tak, sten, skjul, dörr, gärsgård, tavla och möbler är oförändrade sedan tidigare. `STIG.lok()` och `STIG.ut()` översätter till stugans mått, `STIG.mobler` och `STIG.sits` är möblerna. Taket och de närmaste väggarna fälls när Roffe är inne.

**Ljuset:** elden i spisen först, stearinljuset på bordet sedan, inget mer. Ljuset brinner alltid: i filmen, när han sover, dagen efter och i båda sluten. Lågan fladdrar till när dörren går.

## Gränsen
`STIG.tomt(X,Z,r)` är den enda gränsen, samma ellips som gärsgården. Fråga aldrig med ett eget avstånd.

| Fråga | Svar i koden |
|---|---|
| På tomten? | `STIG.iTomt(X,Z,r)`, Roffe: `HOS.inne()` |
| I stugan? | `iStuga(X,Z)`, Roffe: `HOS.stuga()` |
| Får något växa? | `STIG.vaxer(lista)` |
| Får någon annan stå där? | `STIG.fredat()` ställer ut alla utom Roffe och hundarna, varje bildruta |
| Får något hända honom? | Satan, filmerna och illamåendet frågar `HOS.inne()` |
| Blod och blommor i sluten | `flack()` och `blom()` frågar `STIG.iTomt` |

Skogen utanför är orörd: blåbären, dasset, stubben och timmerboden fungerar som förut.

## Grytan
`S.gryt` är antalet tior och tjugolappar Roffe lagt i. De ligger kvar. Tålamodet är som förut: 22 och 30, en gång i minuten. Den första gåvan i ett spel ger dold medkänsla: 2 för en tia, 4 för en tjugolapp, sedan aldrig mer (`HOS.gava()`, posten `styggenGava`).

## Gästboken
Ordningen: de gamla raderna, åtta nya besökare (`HOSB`), raderna från L., fotot, Roffes rad.
- **Roffe** väljer mellan de tre gamla raderna och två av sex nya. Vilka två bestäms en gång per spel. Det han skrev sparas ordagrant i `S.hos.rad`. Raderna ger aldrig moral.
- **L.** (`HOSL`): högst en ny rad per besök, två dagar emellan, fyra per spel. Varje rad har ett villkor som läser det riktiga spelet.
- **Osignerad** (`HOSO`): en per spel, under fotot. Kräver ett samtal med Gubben och ett tidigare besök.
- Raden om filten finns bara för den som själv har vaknat där och kommer tillbaka.
- **Efter slut E:** en rad under Roffes egen. När han stänger boken säger han två ord.

Ingenting av det syns som ett meddelande. En rad räknas som läst när sidan har legat uppe.

## Boken och natten
Första gången spelas boken som film och Roffe somnar (`SAGA`, `S.saga`). Kvällen avräknas en gång. Vill han vakna i stugan sätts `S.hos.filt` i `SAGA.vakna()`. Väljer han stan händer det inte. Sedan är det en vanlig bok på åtta sidor.

## Satan vid gärsgården
Han lutar sig mot ett träd vid stigen och följer med till öppningen, men inte in. Villkor: presenterad, ett besök en tidigare dag, 55 % chans per dag. Går Roffe därifrån mitt i får mötet en chans till en annan dag. Sedan aldrig mer.

## Minnet, `S.hos`
`dagar` (dagar han varit inne), `gav`, `rad`, `val`, `sat`, `okand`, `filt`, `grans`/`gransN`/`gransH` (börjat, försök, klart), `fragat`, `gub`, `ep`. `hosFlytta()` läser äldre sparningar: det Roffe redan lagt i eller skrivit blir minne men aldrig poäng. `S.styggen`, `S.gast`, `S.gryt`, `S.saga` och `S.sov` är oförändrade.

## Pröva
Testmenyn, gruppen "Styggens stuga": platserna, gränsen (med det som växer), grytan, varje rad i boken, mötena och en lista med allt som sparas. Inget sparas förrän man har varit i huvudmenyn. Test: `python3 tests/stugan.py` och `python3 tests/skogstig.py`. I andra tester är mötet vid gärsgården av om inte `window.HOSTEST` är satt.

## Kvar
- Ljudet och en riktig telefon är inte provade.
- Slut F finns inte. Raden efter slutet är förberedd för det.

## Filten i stan (session 14B)
`filt` i `HOS.gub`: Roffe frågar om det var han som la på honom filten. Kräver att han vaknat där och att "Sov du gott?" har sagts. Ger ingenting. Inget i stugan är ändrat.

## Källarboden och slut A (31 december)
Boden mot stenblocket har en sten framför dörren. Tre tag, sedan rullar den undan och dörren går upp. Första gången han tittar in är det en film: mörker, två ögon, ett ansikte. Det är hans eget, i en spegel. Han går, och den i spegeln står kvar och nickar. Nästa gång är spegeln borta. Inget förklaras.
I slut A är allt på bordet hans: "Roffes stuga", samma åtta kapitel med honom på bilderna, gästboken i en enda handstil, brevet undertecknat R. Har han läst båda säger han att det inte finns någon stuga. Fotot: Roffe ensam, någon i fönstret. I vanliga spelet står samma någon bland träden bakom gärsgården.

## Taket och källarboden (1 januari 2027)

- Man kan gå upp på skjulets tak från kullen i väster, fram till bräderna från gaveln (`STIG.paTak`, `STIG.takY`). Däruppe kan han se sig om.
- Skrämseln i källarboden (`lista()` i `kallarbod.js`) är snabb: den kommer mitt i en mening, tre klipp på en sekund, med tomma ögon (`tom` i `fig()`) och ljuset underifrån. Gör den aldrig långsam igen: ägaren tyckte att den var för mjuk.
