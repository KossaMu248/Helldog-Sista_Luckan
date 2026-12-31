# Nattlivet

Puben och de berusade gästerna beskrivs i `GAME_SYSTEMS.md`: avsnitten om Sista Utvägen (`PUB`, `src/pub.js`), nattlivet (`NL`, `src/nattliv.js`) och fyllan (`FYL`, `src/fylla.js`).

Folket på gatan är ett eget system (`STREET_LIFE_SYSTEM.md`). Så här möts de:
- Gatans folk kan gå in på puben genom dörren och kommer ut igen efter en stund. Inne har de ingen figur.
- De kan ta pubens taxi, en i taget. Pubens egna gäster går före.
- Händelserna Fel jacka, Kortet nekades, Vem betalade, Fel taxi och Ahmed sker vid puben (`AMBIENT_INCIDENTS.md`).
- Några få nyfikna stannar och tittar när en gäst faller eller grälar (`FOLK.tittare`).

Kvar till session 9: gatans folk blir inte berusade, och pubens gäster (`PUB.folk`) har ingen plats i gatans lista.

## Festen (30 december 2026)
Lokalen är 174 enheter djupare, med dansgolv, jukebox, ett tredje bås och ett högbord till. Gäster går ut på dansgolvet (`PUB_DANCE`) när dansmusiken går och tillbaka till stolen när den är slut. En gäst som dansar byter också musiken, men inte oftare än varannan minut. Dansen, bordspratet, toaletten och inbjudningarna beskrivs under Sista Utvägen i `GAME_SYSTEMS.md`.

## Session 9
`f.fyll` finns kvar men är nu en väg in till `f.rus.v`. Att kräkas gör ingen nykter. Maggan slutar servera gäster vid `RUSK.nekar` (.76). Roffes egen gräns är `FYLT.nekar` (.86). Dans, sömn, vänner, stöd och magen ligger i `rus.js`, och `nattliv.js` styr stängningen, grälen och Mickes jobb. Hela beskrivningen: `INTOXICATION_SYSTEM.md`.

## Session 10
Sällskap från gatan sitter på puben som gäster (`PUB.gr`, `f.gr`). Nattlivets gräl och Mickes ingripanden är oförändrade; tvister med orsak ligger i `akut.js` och använder samma Micke. Rune har en egen stol och räknas alltid som nykter.

## Dansen, andra omgången, och det publiken bjuder på
Sexton danser går att lära sig från början. Dubbelfingret dyker upp när han kan sex av dem, elva till när han kan nästan alla, och "Allt på en gång" sist. Medan han dansar räknas rörelser och publik (`DANK.vinst`): 4 rörelser och 56 av 100 ger en öl, 8 och 66 ger tre öl på rad, 12 och 74 tar fram flaskan. Märkena bredvid dansens namn tänds när han har nått dem, och han får det när han slutar. Säger han ja till flaskan spelas `PUB_FLASKAN` och kvällen är slut.
