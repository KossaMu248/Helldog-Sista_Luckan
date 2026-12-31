# Ingen ser dig (session 14B)

Åtta möten där det spelar roll vad Roffe gör mot Gubben. Allt ligger i `src/ingen.js` (`INGEN`, inställningar i `INGK`), utom själva scenen i gränden som är en vanlig filmscen i `src/minneslucka.js`. Spelaren får aldrig se att något räknas, och aldrig veta vem han är.

## Mötena
| Id | I spelet | När | Utfall (medkänsla / ondska) |
|---|---|---|---|
| `GUBBEN_BLACKOUT_ALLEY` | Gränden 04.37 | en av följderna när kvällen tar slut på puben, i stan, en gång, aldrig vid absolut ondska | ursakt 0, pengar +10, jacka +20, flytta /5, pissat /25, gick 0 |
| `GUBBEN_HUNGRY_STRANGER` | `hungrig` | 23.12 till 24.36, Roffe i vagnen och ingen beställning på gång | rester +3, ny +5, mal +10, inget 0, elak /2, betalt 0 |
| `GUBBEN_SPILLED_CANS` | `spill` | 22.12 till 24.12, på natten | hjalpte +5, hjalpteDyrt +10 (minst två förlorade kunder), pase +3, pengar +3 (efter beloppet), forsvarade +7, skratt /10, inget 0 |
| `GUBBEN_COLD_NIGHT` | `kall` | hårt regn, snö eller storm | skydd eller varmt +5, skyddDyrt +12 (en kund gick på riktigt när Roffe tog hans parti), jacka +20, nej 0, skickades 0, kor /5 |
| `GUBBEN_LOST_WALLET` | plånboken på gatan, sedan `hittad` | från dag 3, dagen efter att de pratat | hel +8, inlamnad +3, tom /10, stal /10, lat 0. Pengarna tillbaka senare: +3, ondskan står kvar |
| `GUBBEN_STOLEN_JACKET` | `snott` | minst tre dagar efter att han fått jackan | behall +7, kop +7, bada +15, tog /5, lat 0 |
| `GUBBEN_PUBLIC_HUMILIATION` | `hanad` | från kapitel 2, på natten | stoppade eller mat +7 (+12 om en kund gick), skratt /10, sand /15, inget 0 |
| `GUBBEN_LAST_CONVERSATION` | `sista` | kapitel 5, sent, på en bänk | aldrig moral. Svaret sparas i `S.ingen.ord` |

Dagarna kan heta något annat i spelet: tiderna ovan är spelets inre klocka. Högst ett stort möte per kväll, och minst `INGK.paus` dagar mellan dem. Att gå förbi är alltid neutralt. En sträcka på 16 kvällar ger i snitt 2,7 stora möten utöver plånboken och gränden, aldrig fler än fem. Allt går att nå nykter: gränden behövs inte.

## Avgörandet
`INGEN.avgor(id, val, o)` är det enda stället där något avgörs: pengar (`bokfor`), moral (`MORAL.handla` med `vk` eller `v`), minnet och sparningen, i samma steg. Är mötet redan avgjort ger den `null` och gör ingenting. Därför kan en omladdning aldrig ge något två gånger. I gränden görs det i samma stund som man väljer (`INGEN.lucka()`), så att det som är valt gäller även om sidan laddas om mitt i filmen. `BIO.fortsatt` spelar inte om en gränd som är avgjord, men kommer tillbaka till valet om den inte är det.

## Minnet, `S.ingen`
- `m`: ett minne per möte: `val`, `dag`, `kap`, `plats`, `kr`, `sak`, `tapp` (förlorade kunder), `sedd` (hur många som såg), `film`, `priv`, `full`, `mor` (moralhändelsens id).
- `jackor`: varje jacka har ett id och finns på ett enda ställe: `roffe`, `gubben`, `tjuv`, `bar` (Roffe bär tillbaka den) eller `annan`.
- `plb`: plånboken (id, läge, pengar, plats). En per spel.
- `han` pengar han fått och har kvar, `grill` att han ville ha grillad, `sist` senaste stora mötet, `ord` svaret i sista samtalet, `morgon` det Roffe ska mumla dagen efter.
`ingenFlytta()` läser gamla och trasiga sparningar. En gammal sparning får en jacka och ett tomt minne: inget hittas på.

Minnet är skilt från vad stan tycker. Det ingen såg (`ctx.privat`) blir aldrig ett rykte i `minns.js`, och Satan reagerar inte direkt på något som rör Gubben (`npc:"gubben"`).

## Jackan
En mörk arbetsjacka. Roffe har den på ute när det är ruskigt (`INGEN.ruskigt()`) och på puben den där kvällen, annars syns bara tröjan. Utan jacka tappar han lite tålamod i sådant väder (`INGK.frys`). Grossen säljer en ny för 249 kr. Gubben är `SP.gubbenJ` när han har den: samma figur, andra färger. Skalet byggs en gång av `jackG()` i `gfx.js` efter Roffes egen kropp.

## Tidningen
`INGEN.tidning()` gör raderna han skrivit i marginalen, bara av det som finns i `S.ingen.m`. De visas bara i testmenyn. Spelaren hör honom skriva (`skriver`, `gammal`) men får inte läsa. Texterna ligger i `TIDN`.

## Satan
Fyra korta samtal i `GUBBE.SATL`, minst två dagar efter det de handlar om: märkligt folk (minst ett möte), jackan, tvåhundra spänn och "bevisa nånting för honom" (minst tre goda utfall). Han säger aldrig vem Gubben är.

## Stugan
Frågan om filten (`filt` i `HOS.gub`) kommer bara om Roffe vaknat där och de redan pratat om det, och räknas in i de högst två om stugan per spel. Gubben är aldrig hos Styggen.

## Pröva
Testmenyn, fliken Gubben, "Ingen ser dig": hela gränden, varje svar, utan pengar, utan jacka, när han redan känner Roffe, plånboken, jackan, filten, morgonen och det antecknade. Resten av mötena ligger under "Gubben: mötena". Allt körs på en kopia. Test: `python3 tests/ingen.py`.

## Kända brister
- Ingen stol att erbjuda under taket: det finns ingen vid vagnen.
- Ljuden är inte avlyssnade, och inget är provat på en riktig telefon.
- Tjuven är en vanlig person ur `folk.js`, så hen minns inte Roffe efteråt.

## Till session 14C
`INGEN.tidning()`, `S.ingen.m`, `S.ingen.ord` (med ondska och medkänsla den dagen) och `INGEN.goda()` går att läsa. Inget av avslöjandet är byggt.
