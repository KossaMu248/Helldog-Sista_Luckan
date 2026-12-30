# Gubben (session 14A)

En äldre man som bor ute, läser tidningen och ibland pratar lite med Roffe. Spelet säger aldrig att han är något annat. Allt ligger i `src/gubben.js` (`GUBK` inställningar, `GREP` replikerna, `GUBBE` systemet, `GUBBG()` sakerna på marken). Figuren är `SP.gubben` och samma överallt: gatan, kyrkan och båda sluten.

## Regler som inte får brytas
- Aldrig ord som Gud, Jesus eller ängel. Ingen markör, inget uppdrag, ingen ruta i `FORSTA`, inget meddelande om att något räknats.
- Han ger aldrig moral, pengar, tålamod eller följare. Han är aldrig kund, aldrig byte för hunden, aldrig i kön och står aldrig i vägen.
- Han är en människa: han har smak, humor och säger nej tack. Ingen ömkan.
- Satan och han är aldrig på samma ställe, utom i kyrkan. Den som väntar får vänta, inget stryks.
- Aldrig på gården, aldrig innanför Styggens gränser.
- Han kommer och går utom synhåll. Namnet är "Äldre man" tills de har pratat, sedan "Gubben".

## Kvällens plan
`GUBBE.planera()` bestämmer en gång per kväll och sparar i `S.gubben.plan`: om han kommer, vilket möte och när. Chansen växer med antalet kvällar sedan sist (`GUBK.chans`), lite till om kapitlet inte har haft sitt möte (`GUBK.mal`). Aldrig två kvällar i rad, och helst inte samma plats två gånger. Efter en omladdning kommer han tillbaka om han var mitt i ett besök, men det som är sagt spelas inte om.

Är Roffe i vagnen sitter han helst där han syns från luckan: hörnet vid gränden, eller mot containern när vagnen är stor. "Sedd" räknas bara när han verkligen är i bild (`iBild()`).

| Möte | Var | När |
|---|---|---|
| `forsta` | bänk eller kartong | första gången, burkar och en slängd tidning |
| `vader` | port | regn |
| `faglar` | bänk | uppehåll |
| `tidning`, `mat`, `planbok` | bänk eller kartong | när som helst (`mat` efter första samtalet) |
| `stangning` | vid vagnen | strax före stängning |
| `namn`, `kaffe`, `bank`, `hund`, `minne` | bänk eller kartong | från kapitel 2 |
| `stuga` | bänk eller kartong | en senare kväll, om Roffe har sovit hos Styggen (`S.gubben.sov`) |
| `varning` | vid vagnen | ondska 250 till 299, en gång, går före allt annat |
| `forbi`, `burkar`, `sitter` | gatan | bara i bakgrunden |

Uträkning, 400 spel på 14 kvällar per rad:

| Spelare | Syns | Möten | Varav stora (`m:1`) |
|---|---|---|---|
| Nykter | 5,5 | 4,5 | 3,2 |
| Mycket medkänsla | 5,5 | 4,5 | 3,1 |
| Mycket ondska | 5,9 | 4,9 | 3,6 (varningen kommer alltid) |
| Ofta på puben | 4,7 | 4,1 | 2,8 |
| Sovit hos Styggen | 5,5 | 4,5 | 3,2 (frågan kommer i sju av tio spel) |
| Absolut ondska från kväll 8 | 2,9 | 2,4 | 1,3 (inget efter kväll 7) |

## Minnet, `S.gubben`
`sedd`, `talat` (dag för första gången), `nS`/`nT`/`nM` (sedd, pratat, möten), `plats`, `sistDag`, `sagt` (möten som hänt), `hist`, `hj`/`ign`/`illa`, `vittne`, `kyrka`, `varnat`, `sov`, `stuga`, `kaffe`, `tidn` (id i `S.moral.history`, aldrig egna texter), `av` (konstigheter som synts), `satan`, `rune`, `svar`, `hund`, `fick`, `bok`, `plan`. `gubbFlytta()` läser gamla och trasiga sparningar utan att hitta på något.

## Det som är lite konstigt
Högst en sak per besök, var sak en gång, aldrig första gången: regnet når inte fram (`torr()`), en lykta som blinkar är lugn medan han sitter där (`flimmer()`), en rubrik som går att läsa på flera sätt (`tidning2`), sätet är tomt när man tittar igen, skuggan faller åt fel håll, någon i chatten såg honom i kameran. Dessutom den lugna hunden och den varma termosen. Inga nya lampor och inga egna ritpass.

## De andra
- Folk på gatan (`FK`): hälsar, ger en burk, kaffe eller mat, vill att han flyttar, tittar bort, sätter sig bredvid.
- Micke och Lena svarar en gång var (`fraga()`). Rune har ett kort svar och ett samtal som bara händer en gång (`rune()`).
- Satan blir obekväm (`SATL`, fyra delar i ordning). Del 3 kräver `namn`, del 4 att Roffe drack kaffet. Han går tidigare.
- Helldog stannar framför honom en gång per spel (`hund()`): `G.gubH` fryser hundens tid medan det pågår.
- Kyrkan: `SATAN_CHURCH_ENCOUNTER` kommer efter stängning när Satan är presenterad, Gubben är träffad minst två gånger och det är minst kapitel 2.

## Mötena från session 14B
Åtta möten med val ligger i `src/ingen.js`, se `NOBODY_SEES_SYSTEM.md`. De är vanliga poster i `ENC` med `stor:1`, och kan ha egna `liv` (hela förloppet), `sjalv` (när han själv börjar), `nara` (E) och `tick`. `GUBBE.H_` är verktygen de använder, och `spel(D,id,f)` kör ett samtal med val. `GUBBE.bokning(id)` visar läget. Två småprat om tidningen (`skriver`, `gammal`) och två sysslor i bakgrunden (`sover`, `automat`) kom samtidigt.

## Kända brister
- Det finns inga fotspår, ingen buss och ingen klocka på gatan. Därför saknas fotspåren och klockan som stannar, och det tomma sätet sker utan buss.
- Ljuden är inte avlyssnade och figuren är inte provad på en riktig telefon.

## Nya möten
Lägg ett nytt möte i `ENC` (plats, villkor, vikt) och `GREP` (repliker: `["g"|"r", text]`, tal är paus, ord är rörelser i `rep()`). Lägg det också i `GUBN` i `testmeny.js` och i testet. Tidningen är tänkt att avslöja vad han antecknat: `tidn` pekar redan på de riktiga händelserna.

## Pröva
Testmenyn, gruppen "Gubben": mötena, figuren, konstigheterna, de andra, ställ in och en lista med minne, villkor och bokningar. Inget sparas. Test: `python3 tests/gubben.py`. I andra tester är han av om inte `window.GUBBTEST` är satt.

## Stugan (session 14A.5)
Tre nya möten, alla i stan: `stuga2` (skogen, efter "Sov du gott?"), `gava` (tian, om Roffe lagt något i grytan) och `rad` (det Roffe skrev i gästboken, ett svar per rad i `HOSG`). Högst två av dem per spel, minst tre dagar mellan allt som rör stugan, aldrig efter absolut ondska. Han säger aldrig hur han vet, nämner aldrig grytan eller boken och ger ingen moral.

## Ingripandena (session 14C)
`vaxeln` och `ledig` är vanliga möten som läggs till i `nervos.js`. "Nej, Roffe" är en film och trappan spelas på Kyrkbacken: det är den enda gången han och Satan är på samma plats. Se `NERVOUS_SATAN_SYSTEM.md`.

## Tornet
Han sitter vid kyrkans urverk första gången Roffe går ner från taket (`TAK.forsta()`), och ungefär varannan senare kväll (`TAKK.gubbe`) med ett kort samtal i taget (`TAKG_`). Det räknas inte som ett av hans möten: bara en rad i `S.gubben.hist`. Har de aldrig träffats heter han fortfarande "Äldre man". Han är aldrig där vid absolut ondska. Han svarar aldrig på vem som bor där uppe, och spelet säger aldrig om det är han.
