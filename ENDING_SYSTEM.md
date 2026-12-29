# Sluten: motorn

Ombyggt 29 december 2026. A och B är helt nya, C, D och E är de samma filmerna som förut. Vilket slut man får står i `MORALITY_SYSTEM.md` och är orört.
Se även `HELLDOG_ENDING.md` (A), `HEAVENDOG_ENDING.md` (B) och `CINEMATIC_SYSTEM.md` (filmformatet).

| Fil | Innehåll |
|---|---|
| `src/sluten.js` | inställningar (`SLK`), platserna (`SLP`), motorn (`SLUT`), C, D och E |
| `src/slutA.js` | det man spelar i A (`SLA`) |
| `src/blodbad.js` | blodet, hopen vid luckan och avrättningarna i A |
| `src/slutB.js` | det man spelar i B (`SLB`) |
| `src/slutfilm.js` | alla filmer i A och B, resorna och sjukhuset |
| `src/slutgfx.js` | Bettan, tröjan, ögonen, vingarna, husen som går sönder, pyntet, blommorna, himlen |

## Vägen genom A och B
`SLUT.E.endingPhase`: `opening` · `world` · `boss` (A) eller `ascension` (B) · `resolution` · `hospital` · `credits`. `SLUT.till(fas)` byter. `G.final.lage` är `film` eller `varld`.
Öppningen (`OPP()`) används av B. A har en egen öppning med en hop vid luckan (`SLHOP` i `blodbad.js`). De två första replikerna är samma. `tests/slut.py` kontrollerar det.

## Båda kartorna
`SLP` är listan över platser i stan och på gården. Man reser med bilen (A och B) eller genom att köra vagnen ut ur bild (B). `SLUT.res(karta)` spelar en resa: hela första gången åt varje håll, sedan en kort. Det som har hänt på en karta är kvar när man kommer tillbaka. Ordningen är fri, pilen visar det närmaste som är kvar (`uppdrag()`).

## Läget
`E` (skapas av `nyE`) har fälten ur specen: `endingRoute`, `endingStarted`, `endingPhase`, `currentEndingMap`, `visitedMapIds`, `visitedLocationIds`, `completedCharacterEncounters`, `completedCinematics`, `environmentDamage`, `destroyedBuildingIds`, `happinessProgress`, `happyNpcIds`, `transformedLocationIds`, `flowerTrailState`, `vehicleState`, `cabinBoundaryVisited`, `finalBossStarted`, `finalBossCompleted`, `ascensionStarted`, `hospitalRevealCompleted`, `endingCreditsCompleted`, och dessutom `natt`, `pos`, `hjalpt`, `sagt`.
- Sparas i `sistaluckan.slut`, aldrig i det vanliga spelet. Allt spelas på en kopia av `S`.
- `sistaluckan.fore` är hela spelet strax före A eller B. Pausmenyn har "Tillbaka till före slutet" och "Se slutet igen" under Efterrätt när man är klar.
- "Hoppa till nästa del" i paus går alltid framåt och ger samma framsteg som om man spelat. "Hoppa över" i en film stannar på första bilden från sjukhuset.

## Hos Styggen
Allt slutar vid gärsgården, i båda sluten: färgerna, pyntet, fjädrarna, blommorna, musiken och Bettan. `SLUT.frid()` är sant där. Ljuset, elden, boken, grytan och stolarna fungerar som vanligt. Ingen annan än Roffe kommer in, inget går sönder och ingenting förklaras. Blommorna börjar igen när man går ut.

## Pröva dem
Testmenyn (se `CLAUDE.md`) har tre flikar: "Slut A: Helldog", "Slut B: Heavendog" och "Sluten C, D, E". Varje möte, plats, steg och film har en egen knapp. Allt sker på en kopia: spelet, moralen, pengarna och sparfilen är orörda. `SLUT.prov(id,{fas,film,inst})` är samma sak i kod.

## Test
`tests/slut.py`: **T** reglerna, C till E, sparning, resor, taken, hoppa över. **A** och **B** en hel genomspelning med vanliga tangenter, från sista kunden till eftertexterna. **V** alla knappar i testmenyn.

## Att tänka på
- Man kan inte förlora, och ingen rond eller film får sakna tidsgräns.
- `R3.slut.forbered()` bygger det som ska synas bakom den svarta skärmen. Bygg aldrig något mitt i en scen.
- Tak: `SLK.B.blom` blommor, 90 gnistor (`gnS`), 8 i tåget. Allt i förråd som återanvänds.
- Filmernas färger kommer från `VU.fin`, inte från `FBG`: annars blir det varmt gatuljus i mardrömmen.
- En ny plats i `SLP` kan behöva en rad i `PLAT` och `PYNT` (B) eller `PLR` (A).

## Vägvisaren
Det som är kvar att göra lyser i världen (`malRita()`), och en liten lapp i kanten visar riktningen när det är utanför bild (`kantR()`). Målet ligger fast tills det är klart (`valjMal()`). Inga pilar.

## Gubben
I AU och BU är han `SP.gubben`. Namnskylten är "Äldre man" om Roffe aldrig har pratat med honom. Han är med i sluten även vid absolut ondska.

## Hos Styggen, tillägg i session 14A.5
I B stannar Roffe innanför gärsgården, ser ner i marken, vänder sig mot blommorna och tar ett steg till (`tomtSteg()` i `slutB.js`). Besök och gåvor under sluten räknas aldrig i `S.hos`. Efter slut E (och F när det finns) finns en ny osignerad rad i gästboken under den Roffe skrev, `HOS.epKan()`. Den är frivillig och ändrar inget.
