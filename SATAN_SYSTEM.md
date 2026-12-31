# Satan

Session 13A, 28 december 2026. Koden ligger i `src/satan.js`, inställningarna i `SATK`. Moralen beskrivs i `MORALITY_SYSTEM.md`.

## Vem han är
En äldre herre i mörk kostym som vill köpa Roffes själ. Affärsman, artig, lite trött. Han finns från kapitel 1, först som en udda gäst som äter det starkaste Roffe har utan att röra en min. Han presenterar sig först vid det andra mötet (`presented`). Innan dess heter han "Mannen i kostym".

Han vill inte alltid något. Ofta småpratar han, och ibland är han bara tyst. Ingen ikon och ingen uppdragsmarkör visar var han är.

## Uppbyggnad
| Del | Var |
|---|---|
| Sparat läge | `S.satan` (`satanNy_()`, `satanFlytta()`) |
| Repliker | `RAD` med villkor för värdena, `PRAT` småprat, `FJ` det fjärde svaret |
| Kontrakt | `KON`, liv i `kErbjud()`, `kJa()`, `kNej()`, `kLage()` |
| Gentjänster | `TJANST` |
| Ordnade situationer | `SIT` |
| Figur, regissör, möten | `SAT` |
| Filmscenerna | `bio.js` |
| Utseende | `SP.satan` i `data.js`, `djavul` i `build()` i `gfx.js` |

## Tre lager
1. **Han själv** (`SAT.kom(plats, ärende)`): vid vagnen, bakom den, tvärs över gatan, lyktan, gränden, kebaben, trottoaren, puben (ute, inne, rökplatsen, dörren), bakgården, taxin och två platser på gården. Är platsen upptagen eller stängd väljs en annan, annars inget möte alls. Syns platsen i bild går han dit till fots. Det finns aldrig två av honom.
2. **Viskningar** (`viska()`): text utan avsändare. Tar inga tryck och försvinner själv. Handskrift i benvitt med mörkröd kant på en riven bläckremsa, i nedre tredjedelen av bilden (`viskning.js`). Den stannar ungefär 3 sekunder, längre för långa rader. En i taget: den väntar på meddelanden och frågor i högst 6 sekunder och faller sedan bort, och en ny fråga väntar tills han är klar. Bildens kanter mörknar lite och det andra ljudet sänks medan den syns.
3. **Situationer** (`SIT`): en riktig kund hamnar i ett läge där spelaren väljer. Kunden som inte räknar växeln, den som säger sig ha halkat, Rosas plånbok, chatten som vill ha blod, kusinen till någon som brann. Ondska ges bara av det spelaren väljer.

## Regissören
`kvall()` gör en plan per kväll och sparar den, så att en omladdning inte ger nya besök. `regi()` kör en gång i sekunden.

| Inställning | Värde |
|---|---|
| Möten per kväll | 1 till 2, upp till 4 när han är som ivrigast |
| Viskningar per kväll | 2 till 4, plus 1 vid hög iver. Aldrig fler reaktioner efter 6 |
| Chans till situation | 55 %, högre med iver, aldrig första kvällen |
| Vila | 70 s efter möte, 36 s efter viskning, 60 s efter situation |

`stilla()` avgör när han får synas. Han håller sig borta vid frågor, filmer, strid, polis, hell mode, Börjes scen, sista kunden, utbrott, hundläge, stängning, fall och medan Roffe gör något på gården. Medan han pratar står kundernas klockor stilla, grillen går på 30 % och tålamodet kan inte ta slut.

Ärendet väljs i `arende()`: obetald tjänst först, sedan kontrakt som passar läget (vikterna i `KON.x.vikt()`), annars småprat.

## Relationen
`relation()` räknar läget ur ondska och omtanke var för sig, plus antal möten och nej:
CURIOUS, BUSINESSLIKE, FAMILIAR, AMUSED, ENCOURAGING, PROUD, POSSESSIVE, SUSPICIOUS, FRUSTRATED, DESPERATE, VICTORIOUS. Byte skickar `SATAN_RELATION_CHANGED`.

`iver()` (0 till 5, sparas som `desperationLevel`) stiger vid 50, 100, 150, 200 och 250 i omtanke och efter fyra nekade kontrakt. Högre iver ger fler möten, fler erbjudanden och mer irriterad hållning. Omtanke gör honom alltid mer närvarande, aldrig mindre. Den låser ingenting, och han sänker den aldrig.

Repliker upprepas inte förrän 30 andra har sagts. Är allt sagt är han tyst.

## Kontrakten
Lägen: AVAILABLE, OFFERED, ACCEPTED, ACTIVE, AWAITING_PAYMENT, FULFILLED, REJECTED, EXPIRED. AVAILABLE är läget innan något finns i listan. Varje kontrakt har eget id och historik. `kJa()` kräver läget OFFERED, så inget kan ge effekt två gånger. Samma sort kommer tidigast två kvällar senare.

| Kontrakt | Ondska | Ger | Kostar | Krav |
|---|---|---|---|---|
| Girighet | 10 | +30 % på såld mat resten av kvällen | råvaror +20 % nästa kväll | i vagnen |
| Vrede | 10 | dubbel popularitet i 60 min | kunder blir lättare stötta, mest de hetsiga | i vagnen |
| Berömmelse | 15 | upp till dubbel publik i 70 min | fler som kommer för att bråka | sändning pågår |
| Hämnd | 25 | Rosa stör inte en kväll | en senare kväll är han värre | Rosa har nyss stulit eller förstört, kapitlet kräver honom inte |
| Odödligt tålamod | 15 | inget tar på tålamodet i 120 min | nästa kväll börjar på 20 och vila hjälper dåligt till 22 | i vagnen |
| Sista chansen | 10 | fullt tålamod | en gentjänst | tålamod högst 25 |
| Som nytt | 20 | lagar skadorna | en gentjänst | något är verkligen trasigt |
| Släpp loss | 10 + 10 | hunden på gatan, spelaren styr | det han gör räknas som vanligt | har förvandlats förut |
| Själen | 300, låst | 4 000 eller 4 500 kr | går aldrig att ångra: bara slut A är kvar | kapitel 2, fyra möten, ett erbjudande |

**Papperet** (`avtalVisa()`) visar alla villkor och pausar spelet. Att läsa kostar inget. Knapparna är avstängda i 0,9 sekunder och underskriften kräver två tryck, så ett tryck från samtalet kan inte skriva under. Papperet säger aldrig vad det gör med moralen.

**Gentjänsten** krävs in från nästa kväll. Den går alltid att neka. Då sjunker tålamodet med 20 och två kunder kommer på dåligt humör. Ett nej ger ingen ondska.

**Själen** säljs en gång per kampanj, för exakt 500 kr, eller 600 om man prutar. `S.satan.soul` minns pris, dag och om man prutade. "Glöm det" är slutgiltigt. Går man därifrån utan att svara kan han fråga igen.

## Ekonomi
Alla pengar bokförs under `avtal` ("Enligt avtal"). Girighet räknar bara på det kunden betalat för mat. Satan betalar inte längre 666 kr. Talet finns bara kvar på kvitton och avtalsnummer. Något kontrakt som ger 3 000 kr finns inte och ska inte läggas till.

- **Skuldsanering** (`KON.skuld`, +30) finns sedan session 13A.5. Den erbjuds bara när konkursen är nära eller redan här, med minst 100 kr i förfallen skuld. Den stryker högst 300 kr, ger aldrig pengar, uppdaterar planer och konkurs direkt och kostar en gentjänst (`major:1`, `payDay` nästa kväll). Den går att ingå en gång per spel. Ett nej är inte bindande: han kan fråga igen.
- Under `EKO.nodkassa` skjuter Börje till pengar. Pengabrist är därför aldrig en stark frestelse.

## Det fjärde svaret
`SAT.fjarde()` lägger ibland till ett svar i ett vanligt samtal, högst två per kväll. Det syns på stilen men är inte märkt som ont. Varje svar har en baksida, oftast ryktet. Att välja det ger 3 i ondska (`viskning`).

## Vad andra ser
Kunder ser bara Roffe och undrar ibland vem han pratar med. I sändningen syns Satan inte för tittarna, och chatten (`CHAT.satan`) reagerar på det, bara när det sänds.

Små detaljer: hornen finns bara i skuggan, ögonen glimmar till ibland, regnet ångar av axlarna, cigaretten tar aldrig slut, och ibland ligger ett kort kvar på marken. Han nämner aldrig den hemlöse. Rosa blir aldrig kund, och Börjes ingripande i kapitel 3 är orört.

## Låset
Vid 300 i ondska sätts `absoluteCorruptionLocked`. Då är bara slut A möjligt, även med full omtanke. Spelet fortsätter som vanligt och Satan slutar erbjuda kontrakt. 250 är sista varningen och låser inget. Inget annat i spelet låser något.

## Sparning
`satanFlytta()` tål saknade och trasiga fält. Har en äldre fil redan träffat Satan räknas första mötet som gjort. Ett erbjudande som låg framme vid laddning blir EXPIRED. Straff och räkningar tas vid dagens början eller avräkningen och är bundna till kontraktets läge, så en laddning upprepar dem inte.

## Testmenyn
Gruppen "Satan": varje kontrakt, småprat, gentjänst, viskning, situationer och "Visa läget". Allt räknas på en kopia (`SAT.prov()`), precis som moralen.

Med `window.TEST` är regissören av. `window.SATTEST=1` slår på den, `window.SATSVAR=k=>"ja"|"nej"|"ner"` svarar på papperet. Tester: `python3 tests/satan.py`.

## Rörelser och saker
**Finns:** stå, gå, händerna bakom ryggen, luta sig mot vagnen, sitta med benen i kors, titta på klockan, rätta till slipsen, läsa tidning, röka, skratta tyst, långsam applåd, hålla kontrakt, räkna sedlar, himla med ögonen, gnugga tinningen, sucka, slå ut med händerna.

**Saknas:**
- Han räcker inte fram en penna. Underskriften syns bara på papperet.
- Skrattet och himlandet är huvud och ansikte, inte egna rörelser för ögonen.
- Han lutar kroppen vid vagnen men armen vilar inte på disken.
- Sedlarna ligger still i händerna medan han räknar.
- Ingen avvikande spegelbild i pölarna.
- Ingen röst, bara ett lågt ljud vid viskningar.

## Kända begränsningar
- Replikerna om kunder som mår illa (`RAD.krak`) används inte, eftersom det inte händer i spelet.
- Reaktionerna är viskningar. Han pekar eller tittar inte på det han talar om.
- Frekvens och värden är satta efter robotkvällar, inte efter riktiga spelare.
- Ingen förklaringsruta i `FORSTA`: papperet förklarar sig självt.

## Filmscenerna
De tio krokarna i `SATCINE` är borta och ersatta av fjorton riktiga scener. Se `SATAN_CINEMATICS.md` och `CINEMATIC_SYSTEM.md`. Kontraktet `skjuts` finns bara i taxin: `kan()` är alltid falsk, så han erbjuder det aldrig vid luckan.

## Gubben (session 14A)
`regi()` skjuter upp Satans besök medan Gubben är nära (`GUBBE.har()`), och Gubben väntar på honom. `samtal()` börjar ibland med Satans obehag (`GUBBE.satan()`). Kvällen då Gubben varnat hålls Satans slutscen undan (`BIO.bokat`).

## Hos Styggen (session 14A.5)
Han går aldrig in på tomten. `SAT.stilla()` är falskt medan Roffe är där (`HOS.inne()`), och kvällens planerade besök och viskningar skjuts upp glest. Avtal, tjänster och själen påverkas inte.
- Mötet vid gärsgården (`scen()` i `stugminne.js`): en gång per spel, bara om han är presenterad och Roffe varit där en tidigare dag. Inget avtal, ingen moral.
- Rader från L. i gästboken (`HOSL`): bara om det har hänt, högst fyra per spel. Hur de kom dit förklaras aldrig.
- Frågan om boken (`HOS.fraga()`): i ett vanligt möte en senare dag, en gång, om Roffe har läst en rad och mötet vid gärsgården har hänt.

## Om Gubben (session 14B)
Fyra samtal till i `GUBBE.SATL` med `fri:1` (de hör inte till ordningen): `umgas`, `jacka`, `tvahundra`, `bevisa`. De kommer minst två dagar efteråt och bara om det har hänt. Moralhändelser med `npcId:"gubben"` ger ingen reaktion direkt.

## Nervositeten (session 14C)
Hur ofta han kommer, samtalen, de nya kontrakten och de sista scenerna styrs av `src/nervos.js`. Se `NERVOUS_SATAN_SYSTEM.md`. `D.ger`, `D.pris` och `D.intro` får vara funktioner, `villkor()` fryser det som gäller när papperet läggs fram och `film()` ersätter `kan()` i en filmscen.
