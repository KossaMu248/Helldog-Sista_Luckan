# Stockholm minns

Session 11. Koden: `src/minns.js` (`MINNS`, inställningar i `MINK_`, texterna i `RYKTE`). Del A, det här dokumentet, är klar. Del B (folk som kommer tillbaka) och del C (spår i stan) står i `TODO.md`.

## Minnet
Något händer, och de som ser det minns. Ser ingen det finns inget minne.
- **Källorna:** `RYMOR` säger vilken moralisk handling som blir vilket minne. Gräl, matkrig och jakten på Rosa kommer från `BUSS`. Den som stannade hos någon som mådde dåligt läses ur `S.grupp.hist` på morgonen.
- **Vittnen (`sag()`):** folk inom `MINK_.syn`, i gränder bara inom `MINK_.skugga`, inne på puben bara de som är inne. Den som äts upp minns inget.
- Samma sorts sak samma kväll är ett enda minne.
- `vet[id]` är hur förvrängd personens version är: 0 är sanningen. `og` är de som såg det själva. `lj` är över noll när Roffe har sagt som det var, under när han har gjort det värre.

## Ryktet
- Under kvällen går det mellan två som står nära varandra. Är Roffe nära hör han det.
- Över natten (`natt()`) går det till bekanta, oftast i samma krets: kontoret, Stureplan, fotbollen, puben eller kvarteret.
- För varje steg kan det bli sämre: ett bröd blir en stol, en stol blir en buss. Vittnen minns alltid rätt.
- Lätta minnen är borta efter en vecka, tunga efter en och en halv månad. Högst `MINK_.max` minnen, `MINK_.vet` personer per minne.

## Vad man tycker
`tycker(p)` väger ihop det egna samtalet, det personen har sett eller hört, och kretsen. Kretsarna går tillbaka mot noll av sig själva, så ett dåligt rykte går att reparera genom att göra bra saker, aldrig genom att betala.

## Det märks så här
- De som tycker om Roffe hälsar. De som inte gör det byter sida.
- Den som har hört något frågar. Tre svar, egna för varje sak: som det var, neka, eller göra det värre. Neka inför den som stod där är dumt.
- Vid luckan säger några få per kväll vad de har hört. Tålamodet från början är lite bättre eller sämre.
- Andra kommer till luckan, men aldrig färre.
- På puben pratar gästerna, och Rune har alltid frågat någon som var där.

## Regler
- Aldrig moral, aldrig pengar, aldrig siffror i spelet.
- Hunden är ett rykte som folk är oense om, aldrig ett faktum.
- Den som mådde dåligt (`ren:1`) förvrängs aldrig och blir aldrig ett skämt.
- Bara i stan, aldrig i sluten, aldrig hos Styggen.
- Ett nytt rykte: en rad i `RYKTE` med tre versioner, tre svar när det är sant och tre när det är förvrängt. Texten måste fungera efter både "Korvgubben" och "du", annars `s:1`.

## Pröva
Testmenyn, gruppen "Stan minns": plantera ett rykte, låt dagar gå, se vem som vet vad. Inget sparas. Test: `python3 tests/minns.py`. I andra tester är minnet av om inte `window.MINNSTEST` är satt.
