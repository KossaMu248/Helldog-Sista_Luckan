# Ekonomin

Alla pengar går genom `bokfor(kategori, belopp)` i `src/dag.js`. Kassan går aldrig under noll. Skulder ligger i `S.kommun.obl`, aldrig i kassan.

## Kategorier
Försäljning, donationer, dricks, avtal (Satan), bidrag (Börje), råvaror, drift, återbetalningar, förstörd mat, reparationer, utrustning, skadestånd, böter och avgifter, **kommunala avgifter** (tillstånd, avfall), **betalda skulder** (allt förfallet, planer, rekonstruktion), stöld, fylla, övrigt. Varje kvälls bok sparas i `S.hist` och visas under Historik.

Skuld som Satan stryker är inga pengar och syns bara i fakturans och kommunens historik.

## Priser
Start 250 kr. Korv 35, hamburgare 65, bröd 5. Inköp: 12, 26 och 4. Streamingmobil 900.

## Kostnader
| Kostnad | Belopp | Var |
|---|---|---|
| Platshyra | 15, 35, 60 eller 110 kr per kväll efter vagn | `VAGN.hyra`, fanns |
| Gas och el | 22 kr per timme, 198 för en hel kväll (21 till 06) | `EKO.drift`, fanns |
| Tillstånd | 100 kr per 7 kvällar, ungefär 14 per kväll | `KOMK.tillstand` |
| Avfall | 35 kr per 3 kvällar, ungefär 12 per kväll | `KOMK.sopor` |
| Avgift efter tillsyn | 50 till 200 per brist, högst 300 | `KOMK.bot` |
| Upprepat klagomål | 75 kr | `KOMK.buller` |
| Påminnelse | 25 kr, högst två gånger | `KOMK.paminnelse` |

Specens förslag på platshyra (40) och gas och el (20 till 35) lades inte till, eftersom de kostnaderna redan fanns.

## Uppmätt
Mätt när kvällen slutade 02.00. Sedan den slutar 06.00 är både intäkter och kostnader större, och tabellerna är inte ommätta.

Automatspelare, tre kvällar per omgång, tidigt i spelet. Den är inte en människa: siffrorna säger hur det är jämfört med förut, inte vad en spelare tjänar. Variationen är stor.

| Läge | Före | Efter |
|---|---|---|
| Kväll 1, vagn 1, vänliga svar (10 omgångar) | 283 kr | 299 kr |
| Kväll 2 | 296 kr | 264 kr |
| Kväll 3 | 128 kr | 31 kr |
| Kunder per kväll | 16,5 | 15,7 |

Kväll 3 är låg i båda. Efter-omgången har ett gripande och en bulleravgift från en gräns som sedan höjdes från 3 till 8 konflikter.

Kväll 5 till 7, när både tillstånd och avfall förfaller (8 omgångar, 24 kvällar, efter ändringen):

| Läge | Resultat per kväll |
|---|---|
| Vänliga svar | 126 kr, varav −45 till kommunen |
| Slumpade svar | 70 kr, varav −45 till kommunen |
| I konkurs med 420 kr i skuld och tom kassa | 31 kr efter −137 i avbetalning. Alla åtta var ute ur konkursen efter tre kvällar |

−45 är högre än snittet, eftersom perioden råkar innehålla båda fakturorna. Räknat över tid är det ungefär 26 kr per kväll.

Beräknat, inte uppmätt: tillstånd och avfall är ungefär 26 kr av en normal kväll på 100 till 200 kr.

## Skydd
- Börje fyller på till 60 kr vid stängning, som förut.
- Grundlagret finns alltid nästa kväll.
- Kommunen tar aldrig de sista 60 kronorna.
- Överklagan, avbetalning, konkurs och skuldsanering ger aldrig pengar i kassan. Tillbehör säljs alltid för halva priset.
- Själen kostar 500 eller 600 kr som förut. Ingen belöning på 3 000 kr finns.
