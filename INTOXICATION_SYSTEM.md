# Berusningen

Session 9, "Sisten ut är nykter". Koden: `src/rus.js` (delen alla har, rörelser, magen, fläckarna), `src/ruskund.js` (vid luckan), `src/rusliv.js` (händelserna på gatan), `src/fylla.js` (Roffe), `src/nattliv.js` (vänner, Micke, stängning). Det som händer efter en minneslucka står i `BLACKOUT_EVENTS.md`. Test: `tests/rus.py`.

## En egen del per person
Var och en som dricker har `rus` (`RUS.ny()`): `v` nivån 0 till 1, `p` det som är drucket men inte känns än, `ill` magen, `ig` återhämtning, `tal` tålighet, `kans` känslig mage (0 för knappt hälften), `prof` två drag. Pubens gamla `f.fyll` läser och skriver `f.rus.v`, så äldre kod fungerar oförändrad.

| Steg | Från nivå | Syns som |
|---|---|---|
| nykter | 0 | vanlig gång |
| lite glad | .16 | lite lösare |
| salongsberusad | .36 | kursen drar, ojämna steg |
| ordentligt packad | .56 | söker stöd, snubblar, beställer fel |
| redlös | .76 | Maggan slutar servera, kan falla |
| behöver hjälp | .91 | sätter sig, vänner eller taxi |

En klunk är en enda händelse: när glaset är tomt läggs `RUSK.styrka` till i `p` och `DRINK_CONSUMED` skickas en gång. Den slår till gradvis (`RUSK.in`) och går ur långsamt (`RUSK.ur`). Att må illa gör ingen nykter.

## Personligheter (`PROFIL`)
Tolv drag: kärleksfull, högljudd, filosof, lättkränkt, generös, förvirrad, trött, självsäker, gråtmild, social, tyst, osynlig. Två per person. De ändrar vad man säger och gör, som sömn, dans, prat vid luckan och dricks. Inget av dem gör någon aggressiv: slagsmål hör till session 10.

## Rörelser
`gang(v)` säger hur mycket det syns, och `brus()` är mjuk slump i stället för sinusvågor. Gången bygger på figurens vanliga animation: kursen drar, stegen blir ojämna, överkroppen kommer efter. Man kan snubbla och fånga sig, falla med `NEM.ramla()` och stödja sig mot lyktor, väggar och räcken (`RUS.stallen()`, `RUS.stodOk()`: platsen måste gå att nå och får inte ligga dold). Nya poser i `gfx.js`: `stod`, `mun`, `kna_`. Den som stöttar en vän går tätt bredvid i den fullas takt.

## Magen
Lägena är COMFORTABLE, UNEASY, NAUSEOUS, URGENT, VOMITING och RECOVERING. Olustig från .2, illamående .45, bråttom .7. Vid illamående försöker gästen hinna till toaletten. På gatan väljs en rimlig plats i sidled: brunn, papperskorg, vägg, kaj. Förvarning, vänd bort, händerna på knäna, återhämtning. Droppar är en liten InstancedMesh, ljudet dämpas med avståndet. Högst en åt gången och sex per kväll (`RUSK.spyNatt`).

## Fläckar (`G.spy`)
Varje fläck har plats, yta, läge (`stad`), ansvar (`ansvar`), tid och om Kent har sett den. Högst sex (`RUSK.flackar`). Regn och tid tar dem som ligger ute. Roffe blöter ner och sopar, eller spolar, med hink och kvast. Micke tar det som ligger inne och städvagnen det på gatan. Bara det som ligger nära vagnen är Roffes ansvar, och `RUSK.farskt` sekunder får han på sig innan Kent kan anmärka (`BRIST.spy`, 70 kr). Se `MUNICIPAL_SYSTEM.md`.

## Vid luckan (`RUSKU`)
12 förvirrade beställningar, 9 sätt att betala, 4 monologer och 10 repliker. Chansen följer steget (`RUSKT.chans`), och varje sort har ett tak per kväll (`RUSKT.max`) och 35 sekunders vila. Beställningen är alltid riktig till slut och varje betalning ger pengar en gång. "Jag har inte betalat va?" kommer högst en gång per person och dag. Tar Roffe betalt igen är det `utnyttjatFull` i moralen. Över .91 kommer ingen beställning alls: personen behöver hjälp (`hjalptFull`).

## Roffe
Samma del, men egen: `RUS.R`, och `G.full` är nivån. En öl kostar 49 kr och känns när glaset är tomt. Från .45 gör han fel i vagnen, alltid synligt innan det kostar något. Från .86 säger Maggan nej resten av kvällen, även efter en omladdning. Tjatar han tre gånger följer Micke honom ut. Över .97 tar kvällen slut (`sup()`).

## Bild och tillgänglighet
Mörka kanter, tunga ögonlock och en kamera som släpar lite. Aldrig CSS-filter över spelbilden, aldrig en jämn gungning. "Minska berusningseffekter" i pausmenyn (`S.lugnB`) och systemets minskade rörelse tar bort bilden och ljudet men inte följderna.

## Sparning
`RUS.ut()` och `RUS.in_()`: Roffes nivå och nekandet, folkets nivåer, fläckarna, kvällens tak. `S.rus` är det som följer med mellan kvällar. `rusFlytta()` fyller i det som saknas i äldre sparfiler och kastar det som är trasigt.

## Prestanda
Inga nya figurer, lampor eller shaders. Mätt på ägarens dator, 1470 x 783, millisekunder per bild vid 0, 10, 20 och 30 figurer: före 8,8 / 12–21 / 15–19 / 23–24, efter 7,4 / 11,4 / 13,5 / 14,9, och med alla berusade 11,6 / 14,5 / 15,7 vid 10, 20 och 30. Skillnaden nedåt är mätbrus, inte en förbättring. Hela spellogiken med 19 som druckit tar 0,03 ms per steg.

## Pröva
Testmenyn, rubriken Fyllan. Allt prövas på en kopia: medan `RUSPROV` är satt sparar varken `save()` eller `sparaDag()`. "Sluta pröva" läser in sparfilen igen.

## Session 10
Sällskapen använder samma `p.rus`. Glasen räknas på puben som för alla andra. En ledare som blir för full byts ut, och den nyktra kompisen (k21) är någon med låg nivå på riktigt.

## Fler fulla vid luckan, och deras kompisar
`kvall()` i `rus.js` höjer nivån på dem som kommer till luckan ju senare det blir: ungefär 6 procent klockan nio, 20 till 25 vid elva, hälften efter ett, lite fler fredag och lördag. Aldrig över nivå 3. Hälften har en burk eller ett glas i handen. Fem kunder i `NYK` har alltid druckit (`full`).
`kompisar.js`: sju av tio fulla kunder har en till tre vänner med sig. De står strax bakom kön, sjunger, skålar, kramas, ropar in i beställningen och sätter sig på marken. De går hem när kunden går.
