# Sällskapen

Folk som hör ihop och är ute av en anledning (session 10). Koden: `src/grupper.js` (`GRUPP`, inställningar i `GRPT`, sorterna i `GT`). Händelserna: `SOCIAL_INCIDENTS.md`. Bråk och utryckningar: `EMERGENCY_RESPONSE.md`.

## Grunden
Ett sällskap är bara en lista med folk ur `folk.js`: samma 120 personer, samma berusning (`p.rus`), samma vägar och samma minne. Inget nytt folk skapas och inga nya figurer byggs.
- `g` är sällskapet: id, sort, medlemmar, ledare, plan, humör, sammanhållning och minne.
- `p.gr` är personens del: roll, relationer, plats och eget ärende (`p.gr.del`).
- Planen är en rad faser ur `FAS_`: samlas, foto, pub, hang, mat, hem. Var och en går i sin egen takt.
- Finns bara i stan, aldrig i sluten, och allt har ett slut.

## Sorterna (`GT`)
Svensexa, möhippa, företagets julbord, after work, supportrar, födelsedag, Stureplansgänget, stamgänget, kompisgänget och de som kommer från en minnesstund (tysta, inga skämt på deras bekostnad). Stamgänget och företaget är samma personer varje gång (`S.grupp`).

## Ledaren och relationerna
Ledaren går först och väljs om när hen är för full eller har gått (`nyLedare()`). Relationerna börjar olika per sort och ändras av det som händer (`andra()`): att bli hämtad hem ger mer än en gemensam öl.

## Tappa bort varandra
`forsvinn()` skickar iväg någon, `saknaTick()` märker det efter en stund, två går och letar, någon ringer, och `hittad()` avslutar. Personen kan också komma tillbaka själv eller ha gått hem. Roffe kan ha sett den som saknas och välja vad han säger.

## Beställa och betala
En från sällskapet ställer sig i kön. Lappen visar allas mat, och betalningen går på fyra sätt: delad, gemensam, företagskort eller en som tar allt. Pengarna går en gång genom samma väg som för alla andra kunder. Sällskap ger inga extra kunder: de tar en av kvällens platser.

## På puben
`PUB.gr` lånar samma figur in genom dörren. De sitter nära varandra och kommer ut som samma personer.

## Lasse
Stamgäst med fast stol (`bas3`), `LASSE` i `gruppliv.js`. Han är nykter fast ingen vet om det. Han säger aldrig något nytt om sig själv oftare än några gånger på hela spelet (`S.grupp.lasse`).

## Hur många
`GRPT.samtidigt`, `GRPT.ute`, `GRPT.inne`, `GRPT.plan` (per vardag, kväll och helg) har egna tal för dator och pekskärm. Vardag ungefär två sällskap, helg ungefär fyra.

## Sparning
`S.grupp`: historik (högst 40), klipp (högst 24), stamgänget, företaget, Lasse. Ungefär 1,5 till 8 kB. Sällskap som är ute mitt i kvällen sparas med `ut()` och ställs tillbaka med `in_()`.

## Pröva
Testmenyn, gruppen "Sällskapen": alla sorter, storlek, fylla, ledarens läggning, försvinna, hitta, beställa, bråk, polis, ambulans, varje händelse, hela julbordet, vem som hör ihop och vart de går, relationer och historik, snabb tid. Inget där sparas (`RUSPROV`). Test: `python3 tests/grupper.py`.
