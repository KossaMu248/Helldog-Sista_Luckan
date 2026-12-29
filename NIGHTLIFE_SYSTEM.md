# Nattlivet

Puben och de berusade gästerna beskrivs i `GAME_SYSTEMS.md`: avsnitten om Sista Utvägen (`PUB`, `src/pub.js`), nattlivet (`NL`, `src/nattliv.js`) och fyllan (`FYL`, `src/fylla.js`).

Folket på gatan är ett eget system (`STREET_LIFE_SYSTEM.md`). Så här möts de:
- Gatans folk kan gå in på puben genom dörren och kommer ut igen efter en stund. Inne har de ingen figur.
- De kan ta pubens taxi, en i taget. Pubens egna gäster går före.
- Händelserna Fel jacka, Kortet nekades, Vem betalade, Fel taxi och Ahmed sker vid puben (`AMBIENT_INCIDENTS.md`).
- Några få nyfikna stannar och tittar när en gäst faller eller grälar (`FOLK.tittare`).

Kvar till session 9: gatans folk blir inte berusade, och pubens gäster (`PUB.folk`) har ingen plats i gatans lista.

## Session 9
`f.fyll` finns kvar men är nu en väg in till `f.rus.v`. Att kräkas gör ingen nykter. Maggan slutar servera gäster vid `RUSK.nekar` (.76). Roffes egen gräns är `FYLT.nekar` (.86). Dans, sömn, vänner, stöd och magen ligger i `rus.js`, och `nattliv.js` styr stängningen, grälen och Mickes jobb. Hela beskrivningen: `INTOXICATION_SYSTEM.md`.

## Session 10
Sällskap från gatan sitter på puben som gäster (`PUB.gr`, `f.gr`). Nattlivets gräl och Mickes ingripanden är oförändrade; tvister med orsak ligger i `akut.js` och använder samma Micke. Lasse har en egen stol och räknas alltid som nykter.
