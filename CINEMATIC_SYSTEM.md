# De stora filmscenerna

Session 13B, 28 december 2026. Scenerna och regissören ligger i `src/bio.js`, rummen och sakerna i `src/biogfx.js`, bildrutan i `src/film.js`. Innehållet beskrivs i `SATAN_CINEMATICS.md`.

## Delar
| Del | Var |
|---|---|
| Chanser, vikter, pauser | `BIOK` |
| Ljuden och rummens bakgrund | `BIOL`, `BIOA` |
| Scenerna | `BIOS` |
| Regissören, minnet, visaren | `BIO` |
| Rum (`RUM`) och lösa saker utomhus (`SAK`) | `KINOG()` |
| Rita ett rum | `kino()` i `gfx.js` |
| Rita på riktiga gatan | `draw()` med `fs.gata` |
| Val, papper, hoppa över | `filmVal()`, `filmAvtal()`, `filmHoppa()` i `film.js` |

## En scen
`BIOS[ID]` har `n` (namn), `plats`, `pool` (när den kan väljas), `max` (gånger per spel), `varianter`, `stad` (bara i stan), `saknas` (väntar på ett annat system), `nar` (förklaring i visaren), `folk` (grundläget för var och en), `kam` (kameror), `kan(c)` (villkor) och `bild(c,v)` (stegen, `v` är varianten).

Ett steg ändrar bara det som skiljer sig från steget innan. `f:{roffe:{mood:"irr"}}` byter min och låter resten vara. `f:{satan:0}` tar bort honom. `s:{...}` är saker om rummet. Samma `k` två steg i rad låter kamerarörelsen fortsätta i stället för att börja om. Alla fält står överst i `bio.js`.

- Tal får vara funktioner av tiden i bilden: `x:t=>10*t`.
- `fore` och `efter` är pauserna runt repliken. Vanlig replik .3 till .7 s, förvirring .8 till 1.5, pinsam tystnad 1.5 till 3.
- `gor(){}` är följden. Den körs en gång, även när man hoppar över.
- `val:[[text, ()=>steg, 1]]` väntar på spelaren. Ettan betyder att Roffe säger svaret högt. Stegen efter valet ersätter resten av scenen.
- `avtal:"skuld"` visar det riktiga papperet ur `KON`. `ja` och `nej` är fortsättningen. Läggs papperet ner går kontraktet ut och `nej` spelas.

## Regissören
- `BIO.valj(pool,c)` väljer med vikterna i `BIOK[pool]`. "vanligt" betyder ingen scen.
- Högst en stor scen per kväll (`BIOK.vila`). En scen man sett får lägre vikt (`igen`) och kommer tidigast efter `igenPaus` kvällar.
- `BIO.bokat` är en lista funktioner. Svarar någon av dem sant för en pool visas ingen Satan där. Den är till för session 14.
- `BIO.spela(id,klar,{v,...})` spelar direkt. `yield*BIO.scen(id)` gör det inuti en händelse.
- `BUSS` skickar `CINEMATIC_STARTED`, `CINEMATIC_CHOICE` och `CINEMATIC_DONE`.

## Krokarna
| Pool | Var |
|---|---|
| gripen, fyllan, slut | `endNight()` i `main.js` via `BIO.slut()` |
| morgonstart | `start()` via `BIO.morgon()` |
| taxi, wc | `PUB.nara()` via `BIO.taxi()` och `BIO.wc()` |
| morgon, kvitto, tomt | `BIO.tick()` |
| kent | `motSatan()` i `kommun.js` |
| sjukhus | `BUSS.ut("HOSPITAL_ADMITTED",{klar})`. Skickas av `kyrkliv.js` när Roffe svimmar vid blodgivningen |
| kyrka | `GUBBE.kyrkaKan()`: Satan presenterad, Gubben träffad två gånger, minst kapitel 2, inte absolut ondska |

## Sparat i `S.bio`
`sedda` (antal, dag och varianter per scen), `sist` (senaste kvällen med en scen), `val`, `kvitto`, `tatuering`, `pagar` och `logg`. `bioFlytta()` tål gamla och trasiga sparningar. En scen räknas som sedd först när den är slut. Kvällens sista scen ligger i `pagar` tills den är klar, så att en omladdning spelar den igen. Kvällen avräknas alltid före scenen, alltså bara en gång.

## Bilden
Rummen har en egen scen med fast antal lampor: himmel, en riktad och två punktljus. Lägg aldrig till fler, sätt `ljus()` per rum. Väder och dagsljus (`VU`) nollas medan ett rum ritas och läggs tillbaka efteråt. Figurerna är egna modeller (`kFig`), aldrig de på gatan. Allt byggs medan bilden är svart (`kinoLadda()`).

En ny plats: skriv `RUM.namn` i `biogfx.js` som ger `{g, ljus, rita}`, och en rad i `BIOA`. En ny sak utomhus: `SAK.namn`, och nämn den i `s:{sak:[...],lagen:{...}}`.

## Platsen och himlen
En scen utan särskild plats händer där Roffe är. `D.har` i `BIOS` säger var i manuset han står (`o`), vilka ställen som måste gå att stå på (`s`), kamerans mitt i sidled (`m`) och hur långt den når (`d`). `HAR.plats()` prövar fjorton håll och ger det friaste, eller null: då väntar scenen. `HAR.flytta()` vrider kameror, figurer, ljus och blommor dit och lägger till markens höjd. Närbilder (`KL`) får bakgrunden från platsen med `HAR.narbilder()`.

Egen plats har: kyrktrappan, telefonen i gränden, busshållplatsen, kyrkan, sjukhuset, toaletten, puben, taxin, gästerna i slut A och B, och när Satan upptäcker blommorna (vid vagnen).

Himlen (`himmel.js`) finns i alla scener utomhus och följer vädret, dagsljuset och sluten.

## Filmvisaren
Ligger i testmenyn under Filmscener. Den räknar på en kopia av spelet: ingen sparning, och `S`, `G` och `P` läggs tillbaka. Där väljer man läge (ondska, medkänsla, såld själ, skuld, tidigare gripen, Kent, berusad) och variant. Under filmen finns bild framåt och bakåt, paus, nästa replik, börja om, prova hoppa över och avsluta.

## Test
`tests/bio.py` spelar alla scener och varianter och kontrollerar villkor, val, papper, pengar, moral, omladdning och visaren. Med `window.TEST` visas inga scener av sig själva om inte `window.BIOTEST` är satt. `window.BIOVAL` bestämmer vilken som väljs.

## Slutens scener
`SLUTS` (C till E i `src/sluten.js`, A och B i `src/slutfilm.js`) har samma format som `BIOS`, men visas aldrig av sig själva: bara `SLUT` och testmenyn startar dem.

Egna fält där: `kam` på filmen med namngivna kameror som bilderna väljer med `k:"namn"`, `stopp:1` (Hoppa över stannar här), `liten:1` (mindre skylt), `s.fin:{k,amt}` (slutets färger), `s.skada`, `s.hel`, `s.blom`, `s.vagnX`, `s.desoto`, och på en figur `bet` (Bettan, eller `"tidning"`), `sikt`, `rek`, `pump`, `hem` (tröjan 0 till 1), `oga`, `kind`, `flin`, `ving`, `gloria`, `krita`, `tar`, `lyft`. `DUO()` ger ett möte mellan Roffe och en till med färdiga kameror, `SKAM()` är kamerorna för den som är huvudet högre.

## Satan vid gärsgården
Spelas i den vanliga världen, inte i filmvisaren: `scen()` i `stugminne.js`. Kameran går närmare medan de pratar vid öppningen (`HOS.nara()`), och Roffe står still tills Satan har sagt hej då.

## Svar som inte går att välja (session 14B)
`val:[[text, steg, säg det, skäl]]`: finns ett skäl är knappen släckt och skälet står under. Fler än fyra svar läggs i spalter (`#fiV.manga`). `regnf` i `s` är regnets styrka i en gatubild, `flim` får ljuset (`foll`) att blinka. `jacka` på Roffe tar på honom jackan. `SAK.gubblager` är där Gubben sover.

## Rummen
`RUM.sovrum` och `RUM.sjukhus` ligger i `biogfx.js`, `RUM.kok` och `RUM.avdelning` i `slutgfx.js`. Fönster, utsikt, gardiner, lister, element och allt smått kommer ur `ruminre.js` (`RI.rum(g,namn)`), puben ur `pubinre.js`. Utsikten är tre plan bakom hålet i väggen, så att den rör sig när kameran åker. `PUB_FLASKAN` spelas i den riktiga puben med taket på (`pubb:1`) och startas av `FLASKAN()` i `fest.js`.

## Bilen som åker (1 januari 2027)
`POLUT(med)` är bilderna från gatan: bilen kör framåt förbi kön och in i tunneln. `POLNATT(med)` är rummet `natten`: kameran lyfter medan bilen blir en prick. `s.bil` är bilens X, ett tal eller en funktion av tiden, `bilmed` de som syns genom rutorna. `BIOX` är scener utan Ferm som ändå spelas av samma motor (`BIO.extra("GRIPEN",klar,c)`).

Rummen på sjukhuset: `RUM.sjukhus` i `biogfx.js` och `RUM.avdelning` i `avdelning.js`. Där är ytorna rena (`RENT.pa`), och trycket på väggen ritas först när bilden är avkodad, annars blir det en svart ruta som ser ut som en tv.
