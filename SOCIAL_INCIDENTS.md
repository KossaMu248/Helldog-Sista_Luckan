# Händelserna kring sällskapen

Koden: `src/gruppliv.js` (`GLIV`). De som sker på gatan (`H`) ligger i `GATL.HEND` med `gr:1` och går genom samma regi som alla andra: högst en åt gången, aldrig när något viktigt pågår. De som bara sker inne på puben ligger i `IN`.

| Id | Händelse |
|---|---|
| k01 | Vem fan är Kenneth? |
| k02 | Sista kvällen i frihet |
| k03 | Företagskortet |
| k04 | Den stora bekännelsen |
| k05 | Fel svensexa |
| k06 | Möhippans sista uppdrag |
| k07 | Taxin rymmer fyra |
| k08 | Den försvunna chefen (inne) |
| k09 | Fel jacka, rätt problem |
| k10 | Supportern och domaren |
| k11 | Den hemliga relationen |
| k12 | Alla ska hem |
| k13 | Den oönskade föreläsningen |
| k14 | Den stora ursäkten |
| k15 | Mickes tålamod |
| k16 | Lasses historia (inne) |
| k17 | Fel begravning |
| k18 | Gratis konsultation |
| k19 | Bilden på alla |
| k20 | Övernattningen |
| k21 | Den nyktra kompisen |
| k22 | HR-samtalet |
| k23 | Kebab eller korv |
| k24 | Den gamla klasskamraten |
| k25 | Måndagsmötet |
| k26 | Den upplockade mobilen |
| k33 | Årets julbord, det sista samtalet |

## Regler
- De tar sina personer ur riktiga sällskap (`grp()`, `tar()`), aldrig egna figurer.
- Allt slutar av sig självt och ger aldrig pengar. Moralen rörs bara av det Roffe själv väljer.
- Det som händer sparas med `GRUPP.hand()`: vem, var, varför, vittnen och hur det slutade.
- Högst `GLIVK.max` per kväll, med vila emellan. De väljs oftare än vanliga gatuhändelser när villkoren stämmer (`vikt()`), för det gör de sällan.

## Årets julbord
Ett enda sällskap följs hela kvällen i sju steg (`steg`): kommer korrekta, delar på sig, slipsen, kortet, allt på en gång, samlas ihop, och slutet, som kan bli sams eller enkät. Tidigast natt fyra, på helg, med många kvällar emellan (`GRPT.arets`).

## Lägga till en ny
En post i `H` med `n`, `v`, `typ`, `kan`, `plats` och `*f()`, en rad i `prep()` om den behöver något särskilt, dess id i `IDS` i `tests/grupper.py` och en rad här.
