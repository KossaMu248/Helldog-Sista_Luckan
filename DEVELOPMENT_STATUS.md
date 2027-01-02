# Sista luckan: utvecklingsstatus

Version 0.2, alla sex sessioner klara. 26 december 2026. Senaste läget står sist.

## Raggarnas kläder går att läsa (1 januari 2027)
- Connys ryggmärke (BENSIN, V8, PILSNER) och märkena fram är större, med fetare bokstäver. Flaggan har en ljus kant, mustaschen är ljusare och fickorna som täckte märkena är borta.
- Tompas text står på två rader.

## Ägarens karta (1 januari 2027)
- 21 anteckningar från ägarens karta är gjorda: fri gränd, borden vridna ute på gatan, tunnan i nischen, Nätkafé flyttat, ny fontän, blommor och detaljer längs kajen.
- Puben: baren hela vägen, dansgolvet tvärs över, biljardbordet borta, två rymliga bås, en mur vid Micke, och huset bredvid står kvar.
- Gården: boningshuset, fågelskrämman, dassen går att använda, Arnes och loppisens stånd vända mot vägen, klättringen i tornet, taket hos Styggen och skrämseln i källarboden.
- Test: `tests/servering.py`, `tests/omradet.py`, `tests/pub.py`, `tests/festen.py`.

## Medvetna avsteg från specen
- Roffe är ett stiliserat porträtt av spelets ägare, på ägarens egen begäran: kort, rund, skallig, grått getskägg, svart Helldog-tröja (`swp` i `gfx.js`).
- Hell mode (gasmasken): hettan stiger 17 per rätt servering. Dans, korvkast, lågor och musik i 168 BPM. Efter förlaga i ägarens spel Helldog Flush.
- Börje är en karikatyr efter en bild från spelets ägare. Han har en enda uppgift: ibland kommer han tomhänt, köper en hamburgare av Roffe och ger den till en otrevlig kund som Roffe vägrar servera och som vägrar gå. Se `vagrar()` i `main.js`. Han finns inte på gatan, i menyn eller i utbrotten.
- Människorna är ombyggda för att matcha hunden och gatan: egen kroppsform, hållning och tillbehör per figur, djupa veck, sömmar, slitna knän, smutsiga fållar, nya skor och frisyrer, blöta tyger och skuggning i vecken. Göran och Bengt har fått mössa respektive keps.

## Ersatt grafik
- Alla figurer: skulpterade 3D-modeller (SDF till nät) med målade hörnfärger. Tidigare klot och cylindrar är borta.
- Vagnen: slitet vinrött plåtskal, svart tak, stålbänk, glödande grill, redskap, betalterminal, kaffe, meny.
- Gatsten: oregelbundna stenar, sprickor, fukt, pölar med ringar och spegling av scenen.
- Fasader: puts med blottat tegel, tegelhus, stengrund, jalusier, klotter, skyltar, stuprör.
- Rendering: nästan full skärmupplösning upp till 1440p (halveras på 4K, sänks automatiskt om bilden hackar), tuschkontur, kontaktskuggor, raster, kyla mot värme, dis.
- 2D-reservläget är borttaget. Spelet kräver WebGL.

## Kamera
Isometrisk, 34 graders höjdvinkel. Vagn och figur är cirka 35-40 procent större i bild än tidigare. Kameran låses till pixelrutnätet.

## Gränssnitt
Helskärm. Mål uppe till vänster, status uppe till höger, flytande chatt (max 5 meddelanden, kan minimeras), kvitto vid beställning, matlagning på själva grillen, dialog med porträtt, svar med 1-4, karta med byggnader och norrpil.

## Animationer för Roffe
Finns: andning, gång, grilla, vända, servera, ta betalt, vända huvudet mot kund, irriterad huvudskakning, telefon, suck, korsade armar. Humörgester: händer på magen, händer i sidan, fottramp, handen för pannan, knuten näve, armarna i luften, stamp, jubel, slokande armar, fingret med en eller två händer.
Saknas: peka på menyn (posen finns men används inte), egen rörelse för att öppna och stänga luckan.

## Testat
- Automatspelare: 7 kvällar i rad utan stopp eller fel, sedan 3 kvällar på slutversionen.
- Bildgranskning i 1920x1080, 1600x900, 1366x768, 1280x720 och 390x844.
- Riktiga tangenter och klick: gå, in i och ut ur vagnen, öppna lucka, lägga på, vända, bröd, svara, telefon.

## Inte testat
- Bildfrekvens på riktigt grafikkort eller riktig telefon. Testmiljön saknar grafikkort.
- Ljud, och komisk tajming med en människa vid tangentbordet.

## Kända begränsningar
- Telefoner och svaga datorer får ingen spegling i vattnet. Kvaliteten sänks automatiskt om bilden hackar.
- Människornas ansikten är enklare än hundens och delar grundform.
- På smal mobilskärm kan kvittot täcka en pratbubbla.

## Skulle vinna på extern illustration
- Dialogporträtt med flera ansiktsuttryck.
- Titelbild.
- Börje i samma detaljnivå som hunden.

## Filmscener
Kvällen börjar utan film: kameran startar nära Roffe i spelvärlden och glider ut till spelvyn (`intro()`). Man kan inte röra sig under introt, och det väntar tills alla figurer är laddade. Viktiga personer introduceras i helskärm (stor närbild framför den riktiga miljön, Rosa och polisen med färgyta, Helldog med klösmärken på svart, namnskylt, text som skrivs ut), en gång per sparat spel: Helldog, Rosa Pantern, Kommun-Kent, Börje, Satan, polisen, Grossen, Benny, Maggan och Arne. Helldog visas först efter första förvandlingen. Spelet står stilla under tiden. Tryck går vidare, "Hoppa över" avslutar. Manus och regi i `src/film.js`, bilden i `src/gfx.js`.

## Helldog tar en kund (2026-12-26)
- `src/slakt.js`: vrål, grepp, drag in över disken, bett, kvarn. Kunden blir korv och burgare i lagret. Händer sällan (`SLUMP`, aldrig två kvällar i rad) när Roffe inte lyckats lugna sig, eller via testmenyn. Han äter direkt, utan eld först.
- Rosa Pantern, skallig i rosa t-shirt (`kind:"tee"`), pekar på korvar. Fjärde svaret ger honom en smäll. Någon i kön kan då ringa polisen. Han har ersatt Den Rosa med paraplyet, som är borttagen.
- Ingen filmruta när Helldog sprutar eld eller äter.
- Bränd kund springer brinnande därifrån eller blir en kolhög som måste sopas bort (E, fyra tag). Osopad hög anmäls efter en minut.
- Hela kön flyr. Ett vittne kan ringa polisen och kan mutas med 100 kr under samtalet.
- Polisen: förhör med fem snabba frågor och balansnål. Misslyckas det får man fly och gömma sig (två containrar, bajamaja, eka) och hålla andan. Tagen: handklovar, polisbil, böter och kvällen är slut.
- Tand i maten och Kommun-Kent som hittar köttet finns kvar.
- Händerna satt på fel arm (tummen utåt). Bytta, och varje pose har egen vridning (`HV`).
- Hacken på 0,2 till 1,9 sekunder är rättade. De kom av att shaders kompilerades mitt i spelet: lampan `foll` släcktes med `visible` (alla material kompilerades om) och nya effekter ritades första gången. `R3.varma()` förbereder allt vid start. Första starten i en ny webbläsare tar därför några sekunder längre.
- Två filmer samtidigt låste spelet. Rättat i `film()`.
- Armarna är längre, händerna större, handleden böjs per pose (`HV`, `handled()`), knytnäve (`kn`) och pekande hand (`pe`) finns.

## Rosa Pantern som nemesis (`src/nemesis.js`)

Byggt: egen vilja, minne mellan kvällar, elva föremål att stjäla, följder för köket, jakt med vägval runt hinder, dragkamp, sabotage, halka, Börjes ingripande, "Det där är Börjes" och kapad sändning.

Testat: varje stöld med spara/ladda/hämta/ersätta, 44 jakter, 20 Börje-jakter, 16 dragkamper och nio kvällar i rad utan fel. Spelat i Chrome med riktiga tangenter.

Inte testat: ljud och riktig telefon. Roffe kan bara nå såser och vagn från rätt sida; spelaren stoppas vid grändernas öppning, eftersom kameran inte ser in i dem.

## Lugna sig (2026-12-26)

Tålamod noll startar tre andetag på tid. Missar han har han 4,8 sekunder att nå vattentunnan till höger om vagnen. Annars blir han Helldog, även ute på gatan, och springer tillbaka till vagnen. Svårigheten är inte provad av en människa: `KOK`, fältets bredd `w` och ilskans fart i `komboTick()`.

## Större karta, gränder och krockar (2026-12-26)

Gatan är cirka 30 procent längre och har tre gränder upp till en bakgata. Nya platser: pantautomat, kikare, brunn och affischpelare, plus två gömställen till. Kokar det över i en gränd blir han Helldog utan att någon ser det, men anfaller den som kommer för nära. Figurer går inte längre genom varandra, Roffe eller polisbilen.

Provat i Brave på dator: tre kvällar med automatisk spelare utan fel, anfall med bett och eld, polisjakt in på bakgatan, 60 bilder i sekunden. Inte provat: mobil, och svårigheten för en människa. Gränden närmast vagnen nås på ungefär 1,4 sekunder av 4,8, så den kan vara för lätt att hinna till.

Bilarna är ombyggda i rätt skala (samma kaross för taxi och polisbil) och går inte att gå igenom. Gripandet slutar med ett förhör i polisbilen: tre slumpade frågor av 22 med tre svar var, och ingen fråga kommer igen förrän de andra har ställts.

## Arbetsdag, ekonomi och kapitel (session 1 av 6, 2026-12-26)

Byggt i `src/dag.js`, beskrivet i `GAME_SYSTEMS.md`: arbetsdagar skilda från fyra kapitel med mål, kassabok, förskott och återbetalning, stängning i förtid (håll F), dagsavslut med ”Nästa arbetsdag”, sparning mitt i kvällen, omgjorda äldre sparfiler och händelser för kommande system.

Provat i Brave: tre hela dagar i rad med automatisk spelare (+463, +330 och +127 kr, kapitel 1 klart dag 1), midnatt, stängning i förtid med och utan konflikt, återbetalning, minusdag med tom kassa, gripen, omladdning mitt i kvällen två gånger, omladdning på dagsavslutet, köp av utrustning, ”Börja om” och äldre eller trasiga sparfiler. Inga fel, och summorna stämde.

Rättat på vägen: nästa dag ärvde klockslaget från den förra, omladdning gav gratis mat, kommunens skylt täckte kassan i hörnet.

Inte provat: `tests/*.py` (Playwright saknas på datorn), mobil, ljud, kapitel 3 och 4 från början till slut, och om priserna känns rätt för en människa.

Kända brister:
- Popularitet dras av men påverkar inget. Ryktet påverkar kundflödet sedan vagnhandeln.
- Bidraget från Börje betalas aldrig tillbaka.

## Kundernas psyke och konflikter (session 2 av 6, 2026-12-26)

Byggt i `src/kunder.js`, beskrivet i `GAME_SYSTEMS.md`: personligheter, tio typer, irritation, tretton lägen, gräl med åtta svar, utfall efter personlighet, minne mellan dagar och anslutningen `PROJECTILE_ENCOUNTER_REQUESTED` med en ofarlig reserv.

Ändrat i det gamla: Börje löser inte längre slumpmässiga kundkonflikter, bara `borje1` i kapitel 3. I övriga kapitel kommer Krister utan honom (`EV.krister`). En kund går inte längre på ren slump efter ett hårt svar, utan efter hur irriterad kunden är.

Provat i Brave med automatisk spelare: fem kvällar totalt, varav en i kapitel 3, utan fel i kö, kassa eller arbetsdag. En långsam och otrevlig spelare fick fem gräl och förlorade alla kunderna, en ursäktande fick fyra och löste alla. Kontrollerna i `tests/customers.py` och `tests/workday.py` finns; den första är körd i Brave och gick igenom.

Uppmätt risk att ett kritiskt gräl med den konfrontativa typen blir fysiskt: cirka 17 procent. För de flesta andra typer noll.

Inte provat: `tests/*.py` med Playwright (saknas på datorn), mobil, ljud, och känslan för en människa.

Kända brister:
- Bildfrekvensen: 46–54 bilder per sekund med tre kunder i kön, men mätt medan en annan flik i Brave tog cirka 76 procent av grafikkortet. Måste mätas om utan den. Spelet gör cirka 1 800 ritanrop per bild redan med tom gata (färg och skuggor cirka 940, kontur cirka 460, spegling cirka 520 varannan bild), eftersom gatans cirka 1 100 delar ritas var för sig. `kundTick()` tar under 0,001 ms.
- Spelet har bara tolv vanliga kunder, så samma person kan komma två gånger samma kväll.

## Försvara luckan (session 3 av 6, 2026-12-26)

Byggt i `src/lucka.js` och blocket KASTSTRIDEN i `src/gfx.js`, beskrivet i `GAME_SYSTEMS.md`: sju kastbara saker med riktiga banor, sikte, tre undanmanövrar, temp, fläckar som ligger kvar, städning och kostnader.

Omgjort samma dag efter provspelning: axelkameran, brickan, perfekt block, skydda saker och svara emot är borttagna. Striden går nu i vanliga vinkeln, och full temp ger Helldog som eldar upp kunden.

Provat i Brave: `tests/strid.py` (72 strider, 6 till 28 sekunder, 2 till 5 kast, inga låsningar), `tests/customers.py` och `tests/workday.py` utan fel. Tre kvällar i rad med automatisk spelare och strider ur riktiga gräl, med rätt summor.

Rättat: servetter som spreds låste striden, och Rosa Pantern kunde krascha spelet när han inte hittade någon väg (äldre fel i `ror()`).

Inte provat: Playwright (saknas), mobil, ljud och `HARDCORE_NEMESIS`.


## Styrspak för pekskärm (2026-12-26)

Ersätter de fyra pilknapparna. Provad i Brave i ramar på 390x760 och 844x390 med simulerade pekare: gå, springa, gå i vagnen, hoppa och ducka, dold vid dialoger, av och på i menyerna. Inget ligger ovanpå något annat i de lägena. Efter prov på telefon: låsningen när spaken gömdes under fingret är rättad, spaken flyttad till höger och kameran i stående läge visar hela kön. Osynliga kunder och frysningar vid dialog är rättade: figurerna byggdes mitt i spelet. Provat med fördröjda och tystade byggtrådar.

## Rosa Pantern, svår fiende (session 4 av 6, 2026-12-26)

Fanns redan: egen vilja, minne, elva stöldföremål med följder, jakt, dragkamp, halka och ersättning hos Grossen. Tillagt: kaststriden med åtta drag, falsk reträtt, sabotage vid disken, lös korvskylt, kunder som reagerar när Roffe springer iväg, skydd för Börjes scen i kapitel 3, händelser till livestreamen. Kapitel 1 är nu bara bakgrund, och Börje medlar bara i kapitel 3.

Avsteg från specen: 12 till 18 kast i stället för 5 till 10, eftersom vanliga strider förlängdes efter provspelning. Ingen axelkamera, den är borttagen sedan tidigare.

Provat i Brave: `tests/nemesis.py` fem gånger i rad utan fel (varje stöld fram och tillbaka, 105 strider, dragkamper, flykt, kapitel), `strid.py`, `customers.py` och `workday.py`, samt tre kvällar i kapitel 4 och en i kapitel 3 med automatisk spelare. En spelare som reagerar på 0,2 sekunder träffas 0 till 3 gånger, en som står still blir alltid hund.

Inte provat: känslan för en människa, ljudet, och jakten med riktig spelare efter den här ändringen.

## Livestream (session 5 av 6, 2026-12-26)

Byggt enligt specen: inget internet i ett nytt spel, köp på dagsavslutet, av och på för hand, publik som växer och går, chatt efter händelser, donationer som egen rad, sex nivåer, kunder som känner igen Roffe, olika följder av olika slut, kapad sändning med bild i bild, sammanfattning och sparning. Kasten är samtidigt omgjorda: snabbare, fler, inget sikte, alltid mot Roffe.

Avsteg från specen: mobilen kostar 900 kr i stället för 1 200, eftersom en automatisk spelare tjänar 200 till 300 kr en vanlig kväll. I äldre sparfiler försvinner de gamla följarna.

Provat i Brave: `tests/live.py`, `strid.py`, `nemesis.py`, `customers.py`, `workday.py` utan fel, och nio automatiska kvällar. En automatisk spelare som reagerar på 0,25 sekunder klarar striden nästan utan träff, på 0,33 sekunder träffas den 4 till 10 gånger, står den still blir det alltid hund.

Inte provat: känslan för en människa, och ljudet.

## Börje, kampanjen och slutkontrollen (session 6 av 6, 2026-12-26)

**Starta:** öppna `dist/index.html` i en webbläsare med WebGL och nät. Bygg om med `python3 build.py`.

**Byggt** (`src/borje.js`, beskrivet i `GAME_SYSTEMS.md`): Börjes scen i kapitel 3 enligt manus, med flagga och ny chans om den avbryts. Sista kunden som väntat hela kvällen, slutfilmen med hamburgaren och titelskylten. Lättare första strid, andrum mellan stora händelser, vanliga besök av Börje efter scenen.

**Borttaget:** Börjes slumpvisa medling mellan Roffe och Rosa Pantern, även i dragkampen, och den gamla scenen där han köpte en hamburgare först efter bråket.

**Rättat på vägen:** avbröts Börjes scen låg grälet kvar och låste kön.

**Avsteg från specen:** axelkameran är borttagen sedan tidigare på ägarens begäran. Scenen går från vanliga vinkeln, inzoomad, till närbilder. Kaststriderna är längre och snabbare än specens förslag, också på ägarens begäran.

**Balans, uppmätt med automatisk spelare (en kväll per kapitel, 15 till 16 minuter):** 74 till 85 procent vanligt arbete, 14 till 18 procent samtal och gräl, 1 till 10 procent strider och jakter. Resultat 106 till 810 kr en kväll utan gripande, minus 295 kr med. Första kvällen börjar Krister kasta 16 gånger av 40 för en otrevlig spelare och 0 av 40 för en trevlig.

**Inställningar:** `EKO` (pengar, andrum), `PSY` (humör), `STRID` och `KAST` (kast), `SAND` (sändning), `STRID.pant` och `regi()` (Rosa).

**Provat i Brave:** alla sex testfilerna `borje.py`, `customers.py`, `workday.py`, `nemesis.py`, `live.py` och `strid.py`, körda i webbläsaren utan Playwright, utan fel. `borje.py` prövar scenen utan mobil, med mobilen avstängd och i sändning, avbrott, äldre sparfiler, slutet, huvudmenyn och de tre kedjorna i specen (strid och städning, stöld och dragkamp, sändning och stängning). Närbilderna och slutfilmens bilder är granskade på bild.

**Inte provat:** ljud, riktig telefon efter den här sessionen (bara telefonstorlek i webbläsaren), Playwright, kampanjen spelad från början till slut av en människa, och om svårigheten känns rätt.

**Kända brister:** Gatan ritas av många små delar, vilket kostar bildfrekvens på svaga datorer.

## Gasmasken (2026-12-26)
Filmscenen visas i helskärm varje gång hettan når 100, med dansen först efteråt. Slutet är ett efterspel på 4,6 sekunder (`HU` i `main.js`): musiken bromsar in, elden och ljuset tonar ut, gatan jublar, masken åker av och folk går hem en och en. Test: `tests/hell.py`.

## Vagnhandel och affischer (2026-12-26)

Fyra vagnar i Helldog-stil, köp med inbyte på dagsavslutet, åtta affischplatser som drar kunder, och "Savage" heter nu "Popularitet". Beskrivs i `GAME_SYSTEMS.md`.

Provat i Brave: alla sju tidigare testerna och `tests/vagn.py` på var och en av de fyra vagnarna, utan fel. Strid på vagn 1 och gasmask på vagn 4 i bild. Bildfrekvens 57 i vagn 4, starttid som förut.

Uppmätt vinst per kväll i kapitel 2 med automatisk spelare (medel av åtta kvällar), utan och med tre affischer: vagn 1 25 och 157 kr, vagn 2 146 och 220, vagn 3 202 och 272, vagn 4 668 och 513. Spridningen mellan kvällar är stor.

Inte provat: om priserna känns rätt för en människa, mobil.

## Hunden och gatans saker (2026-12-26)

Hunden håller på i 26 sekunder om han inte har tagit någon (förut 3 i vagnen, 8 i skuggan). I vagnen väntar han på nästa kund, och spelaren kan gå ut och leta.

Containrar, bajamajor, tunnan, affischpelaren, papperskorgar, pollare, stolar och kartonger har flyttats från körbanan till kantsten, fasad, gränd eller kaj. Trottoaren har en höjd (`markH()`), så inget står nedsjunket i stenen, inte heller figurerna.

Provat i Brave: `tests/hund.py` och de åtta andra testerna på vagn 1 och 3 utan fel, polisjakt till varje gömställe och tre hela kvällar.

## Sista Utvägen (session 7, 2026-12-26)

Byggt: puben med målad fasad, skyltar, uteservering, bakgård, passage, taxiplats och insida i samma värld. Fungerande dörrar, öppettider efter spelklockan, gäster som behåller sin identitet hela vägen till vagnen, bartendern Maggan, dörrvakten Micke, sittplatser för gäster och Roffe, saker att titta på, taxi som hämtar gäster, eget ljud och platser och händelser för kommande system.

Provat i Playwright med programvarugrafik: `tests/pub.py` (går till puben och tillbaka båda vägarna med styrspaken, in, ut, bakvägen, sitta, stängt, öppettider över midnatt, tre hela nätter utan att någon fastnar eller går genom fasaden, äldre sparfil) och alla tolv äldre tester. Bilder granskade från alla tio platser, i 1280×720, 1920×1080, 844×390 och 390×844.

Inte provat: ljudet har ingen lyssnat på, bildfrekvens på riktigt grafikkort, riktig telefon, 1600×900.

Kända begränsningar och avsteg:
- Rosa Pantern går inte in på puben.
- Gästerna går längs fasta vägar och väjer för varandra, men knuffas ibland lite.
- Starten tar ungefär en halv sekund längre i testmiljön, och sex figurer till ska byggas (fyra på telefon).

## Efter provspelning (2026-12-27)

Klart: räckvidd på nära håll för allt man använder, dagsklocka, nischer och toalett, helgstängning som syns, Grossen som butik, Benny på kebaben, pant i automaten, affischer i gränderna i stället för vid vagnen, öl och fylla med uppvaknande, pausmeny som korvmeny och testmeny på telefon. Nätkaféet är bara en fasad tills vidare.

Provat: alla 14 tester, bilder i 1280×720, 1600×900, 844×390 och 390×844. Inte provat: riktig telefon, ljud, grafikkort.

## Telefonens knappar, klockan och saker i händerna (27 december)
- Knapparna är små bilder i stället för stora textknappar, i stående och liggande läge. Fingerknapparna sitter vid spaken.
- Klockan finns bara i Roffes telefon och visar klockslaget.
- Vänd, ta upp och bränns står på själva köttbiten.
- Alla saker hålls i handen: ny gripande hand (`gripG()`, böjs fram ur den öppna handen utan ny skulptering), läge per sak i `HALL`.
- Kontrollerat i 393x632, 360x560, 734x284 och 844x390 med simulerad pekskärm. Inte provat på en riktig telefon.

## Tecknade figurer och mjuka hörn (27 december)
- Alla figurer har tuschlinjer, platta färger och hårda skuggor. Porträtten är 320 bildpunkter i stället för 96 och har egna konturer.
- Rutor, knappar, mätare och pratbubblor har rundade hörn. Raden KLART är tillbaka på telefon.
- Bildtakten är inte mätt på en riktig telefon.

## Skarpare telefon och nytt märke (27 december)
- Telefonen ritar ungefär fyra gånger så många bildpunkter i stående läge som förut.
- Helldogs märke bygger på ägarens egen bild och sitter på tröjan, alla vagnar, köskylten och kaffefläcken.
- Fingerknapparna är mindre och svagare. Telefonen och testmenyn har stängknapp överst, och i testmenyn kan man välja flera saker.

## Sämre vagn, tecknade saker och riktiga fall (27 december)
- Vagn 1 är hopspikad av olika brädor med plåt, tejp och sneda bokstäver. Vagn 2 har inga lågor, bara svart sprej över det mintgröna.
- Mat, öl, flaskor, saker i händerna, puben, butiken och gatans enfärgade saker har samma tecknade ljus som figurerna.
- Fyra sorters fall som följer knuffen, och ingen hamnar inne i vagnar, väggar eller tunnor. `tests/fall.py`.
- Inte mätt: bildfrekvens på riktig telefon.

## Roffes bil och gården i skogen (27 december)
- Bilen köps för 3 500 kr från kapitel 2, på gatan eller vid dagsavslutet. Före det står taxin där. Den är 14 procent kortare än förlagan.
- Med bilen når man gården: skog, röd bod, får, foderhäck, traktor och stuga efter ägarens foton. 40 procent högre priser, färre kunder, 40 kr i platshyra och ingen Grossen.
- Scenerna följer bilen längs vägen, med tunna linjer.
- Inte mätt: bildfrekvens på riktig telefon i skogen (träden är många men ritas i ett anrop per sort).

## Skogsmarknaden och trälocken (27 december)
- Vagnen står bland marknadsstånd med hagen bakom. Boden och traktorn står längre österut. Fem stånd, två säljare, ljusslinga och höskrindor i stället för sopcontainrar.
- En gömd glänta med en gammal korvlucka ger ett recept som höjer priset med 3 kr.
- De två billiga vagnarna stängs med ett lågt lock av trä.

## Väder, dagsljus, fårhuset och förklaringar (27 december 2026)
- Vädret växlar under arbetsdagen: klart, mulet, duggregn, regn, åska, dimma, snö och snöstorm. Det ändrar hur många som kommer, hur länge de orkar vänta och dricksen. Snö lägger sig, smälter och är hal att springa på. Prognosen står i telefonen och vid dagsavslutet.
- Dagspass: väljs vid dagsavslutet. Klockan 11 till 16 med dagsljus och solnedgång. Fler och lugnare kunder, lägre priser, puben stängd.
- Fårhuset, hagen, foderhäcken, fåren och traktorn är ombyggda efter ägarens foton. Huset går att gå in i, fåren strövar och kommer när man lägger hö.
- Förklarande rutor pausar spelet första gången något nytt händer (`src/forsta.js`).
- Inte testat: bildfrekvens på riktig telefon med dagsljus och snö, ljudet av åska och regn, och om dagspassets priser och kundtakt känns rätt.

## Gårdens mark och sjön (27 december)
- Marken, vägen och växterna på gården är omritade i samma skärpa som stan. Vädret är orört.
- Nytt nedanför vägen: brygga, sjöbod, vindskydd med eld, bastu och potatisland.
- Rättat: man kunde bara gå fram till fårhuset genom en smal remsa. Konturer syntes genom träd och tak.
- Ekan låg på land. Den ligger nu vid bryggan, och gömstället är en höstack.
- Inte mätt: bildfrekvens på riktig telefon.

## Riktiga handlingar på gården (27 december)
- Fiska, elden, bastun och potatisen är animerade och styrs av spelaren, i stället för en knapp som gav resultat direkt. Roffe har ett stort badlakan i bastun.
- Osåld potatis försvinner när dagen är slut.
- Inte mätt: känslan i fisket på riktig telefon (`LIVT.napp`).

## Gården som egen plats (28 december)
- Vägen är längre västerut, stånden står glest på båda sidor, utedass i trä, egna saker att välta.
- Vädret och dagspasset låses upp på gården.
- Inforutorna har bilder.

## Session 12: moral, följder och historik (28 december)
- Klart: två dolda värden, historik, skydd mot dubbletter och mjölkning, steg med händelser, flaggor, villkor för sex slut, flytt av gamla sparfiler, verktyg i testmenyn och `tests/moral.py`.
- Inkopplat: förvandling, eld, uppätna, mutat vittne, lurad kund, sabotage mot Benny, förnedring, hjälpt full, gratis mat, Börjes hamburgare, självkontroll, gripen, minneslucka och mötet med Satan.
- Inte byggt i session 12: kontrakten (kom i 13A), den hemlöse, drömmar, synliga följder och själva sluten. Omtanken når bara ungefär 35 av 300 tills mer innehåll finns.
- Inte testat: balansen med riktiga spelare, och på telefon.

## Session 13A: Satan, kontrakt och frestelser (28 december)
- Klart: ny figur (äldre herre i kostym), regissör, viskningar, elva lägen i relationen, nio kontrakt, gentjänster, fem ordnade situationer, det fjärde svaret, chattens reaktioner, låset vid absolut ondska, flytt av gamla sparfiler, testmeny och `tests/satan.py`.
- Borttaget: Satans 666 kr. Förut gick de att få om och om igen.
- Rättat: 300 i båda värdena gav blandat slut, nu ger det alltid A.
- Provat i Brave: `tests/satan.py` på alla fyra vagnarna, övriga tester på vagn 1 och 3 eller på standardvagnen, nio robotkvällar med Satan på, papperet med riktiga tangenter, och bilder på poserna, puben, vagnen, papperet och presentationen.
- Inte testat: telefon och pekskärm, handkontroll, bildfrekvens, balans med riktiga spelare.
- Inte byggt: scenerna i 13B. Skuldsaneringen kom i session 13A.5. Rörelser som saknas står i `SATAN_SYSTEM.md`.

## Session 13A.5: Kommun-Kent, post, räkningar och konkurs
- Kent gör riktiga tillsyner av det som syns. Frågesporten och den raka avgiften på 120 kr är borta.
- Brev, fakturor, förfallodagar, påminnelser, överklagan, avbetalning, klagomål, tillstånd och avfall. Allt i telefonen och vid dagsavslutet.
- Konkursvarning, konkurs och vägen ut. Satans skuldsanering är inkopplad.
- Testat i Brave med `tests/kommun.py` på vagn 1 till 4. Övriga tester, utom telefontestet, på vagn 1 och 3 eller på vagn 1 (figur- och områdestesterna).
- Inte testat: telefon, bildfrekvens och balansen med riktiga spelare. Spelet har inget stöd för handkontroll.
- Beskrivs i `MUNICIPAL_SYSTEM.md` och `ECONOMY_SYSTEM.md`.

## Session 13B: Satans filmscener
- Klart i spelet: polisbilen, fyllecellen, puben, taxin, katastrofen, Kent, toaletten, morgonen efter, sovrummet, kvittot, hållplatsen och den vanliga kunden.
- Klart men väntar: sjukhuset (det finns inget sjukhus i spelet) och kyrkan (session 14). Båda går att se i filmvisaren.
- Nytt: egna rum, egen kamera i perspektiv, val och kontrakt inne i filmen, ljud per plats, filmvisaren, taxiresan.
- Rättat: `G.vaknat` nollades aldrig, så efter den första natten på okänd plats höll sig Satan borta före halv tio resten av spelet.
- Testat: `tests/bio.py` på alla fyra vagnarna och övriga tester på vagn 1 och 3. Varje scen är granskad bild för bild i liggande format.
- Inte testat: telefon och stående bild. Balansen är inte provspelad.
- Kända brister: hårytan på figurerna är grov i närbild, bojorna är stora, munnen rör sig utan att följa orden.

## Telefonen och testmenyn (28 december)
- Telefonen är en mobil i Roffes hand med hemskärm, appar och olästa markerade. Kommunens post, fakturor och ekonomi är appar. Fungerar också från dagsavslutet.
- Testmenyn har flikar under sex rubriker, alla stängda från början. Den minns vilka som är öppna tills sidan laddas om.
- I liggande telefonläge visas luren utan hand, eftersom höjden inte räcker. Inte provat på en riktig telefon.

## Sluten A till E (28 december 2026)
- Klart: fem slut efter hur man spelat. A och B har varsin spelbar del. Alla går att starta i testmenyn under Sluten, på en kopia.
- Provat i Brave på dator: `tests/slut.py` och övriga testfiler på vagn 1 och 3 utom de som bara går på en vagn, 60 bilder i sekunden i båda spelbara delarna. Inte körda: `nights.py`, `transform.py`, `mobil.py`.
- Inte provat: telefon, ljudet, och om svårigheten känns rätt för en människa.
- Slut B går nästan inte att nå i vanligt spel innan det finns mer omtanke. F väntar på session 14.

## Ägarens tre beaglar (28 december 2026)
- Tre egna hundar efter ägarens bilder, i spelets tecknade stil. De bor på gården och är aldrig i stan. När vagnen står där håller de till vid den: ligger, sitter, nosar, följer Roffe, skäller på Rosa och går undan när det blir farligt.
- E klappar (tålamod), eller ger en färdig korv, en per hund och kväll. Knappar i testmenyn under Hundarna.
- Inte provat: riktig telefon och ljudet. Hundarna saknar namn och syns inte i filmscener.

## Telefonen i spelets stil (28 december 2026)
- Handen är skulpterad och tuschad som figurerna (`src/telefonhand.js`, görs med `verktyg/telefonhand.html`). Apparna har tecknade saker som bilder, gatan är bakgrund, målen ligger på en papperslapp.
- Prövat i en ruta med en iPhones mått i Brave, inte på en riktig telefon.

## Större toalett på puben (28 december 2026)
- Tre bås, två pissoarer med skärm emellan (går att använda), två handfat, städhink och skylt. Rummet är ungefär tre gånger så stort och går ända fram till grannhuset, så att ingen gatsten syns inne i puben. Grannhuset fälls när Roffe är där.
- `tests/gatan.py` missar ibland av slump (en fotgängare i vägen till Grossen, eller fler öl än väntat). Det gjorde den även före den här ändringen.

## Skogen väster om gården (28 december 2026)
- Skogen (`skogstig.js`) är byggd efter ägarens foton. Styggens stuga (`styggen.js`) ligger ensam djupt in och går att gå in i, efter bilder av den riktiga stugan. Inte provad på en riktig telefon.

## Nattlivet på Sista Utvägen (28 december 2026)
Session 7 gicks igenom mot spelet: allt i den fanns redan. Det som sparats till senare är nu byggt: berusning, fall, illamående, vänner som hjälps åt, gräl, Micke som ingriper och trängseln vid stängning (`src/nattliv.js`). Byggt utan texten till session 8. Kommer den, jämför med den först.

Provat: `tests/nattliv.py` (varje händelse och tre hela nätter), bilder på dator och stående telefon. Inte provat: riktig telefon, ljud, hur ofta det känns lagom.

## Session 7.2: svarta ytor, minne och start (28 december 2026)
**Bevisat i testmiljön**
- Orsaken till startfelet på telefon: spelet hade 452 MB målade dukar redan i menyn och 531 MB när alla laddat. Med Safaris gamla tak (384 MB) gav nästa duk ingen yta, `cv()` kraschade och felet visades som "Spelet kräver WebGL".
- Orsaken till svarta kläder och ansikten vid ett lite högre tak: `malaPlagg()` och `malaAnsikte()` fick ingen duk.
- Orsaken till att laddningen fastnade: ett fel i `onmessage` (porträtt, kläder) gjorde att uppdraget aldrig räknades av. Vakten startade om samma figur efter 20 s, upp till fyra gånger, och reservvägen räknade om från början.
- Ett enda fel i en bildruta stoppade spelet för alltid, eftersom nästa bildruta beställdes sist.
- Förklaringsrutorna gick att stänga direkt på långsamma enheter.

**Troligt, inte bevisat:** att telefonen laddade om sidan själv när minnet tog slut. Det syns nu i felrapporten som "avbruten".

**Före och efter (telefonläge i Chromium med programvarugrafik):** dukar 531 till 32-53 MB, texturer vid vagnen 452 till 214 MB, menyn 5,5 till 4,9 s. Alla 399 målade bilder är identiska med de gamla.

**Provat:** `tests/start.py` (tak 224 MB, inga trådar, tyst tråd, trasig figur, trasigt porträtt, trasig shader, tappad grafik, utan three.js, avbrutna starter, säkert läge, upprepade starter, tråd mot direkt för alla figurer).

**Inte provat:** riktig iPhone, WebKit (gick inte att installera här), riktigt grafikkort.

**iPhone 14 Pro, Brave, iOS 18.7 (ägarens telefon, 28 december):** två rapporter utan fel med version 105e753e. Meny 2,1-2,3 s, första kunderna 4,0-4,3 s, alla 7,5-9,3 s, ingen tappad grafik. Efter fem minuter hade `tune()` sänkt bilden till 511x824. Regeln räknade 30 bilder i sekunden som långsamt, vilket är taket i strömsparläge. Nu provas en sänkning och tas tillbaka om den inte hjälper. En tråd dog i en tidigare start (Krister), reserven för det finns. Ägaren har inte bekräftat färgerna än.

**Felrapport på telefon:** startmenyn eller pausmenyn, Grafik, Kopiera felrapport.

## Session 8: staden sover aldrig (29 december 2026)
Klart: folket på gatan (`folk.js`), 20 händelser ur specen och tre till (`gatliv.js`), cyklar, stadshundar med koppel, bänkar, portar, paraplyer, städvagn, gitarr, skräp och borttappade saker (`gatgfx.js`), testfliken Staden och `tests/staden.py`.

**Mätt i Brave på dator, 1470 x 783, Hög** (median per bild, samma mätning före och efter):

| Figurer i bild | Före | Efter, alla olika |
|---|---|---|
| 0 | 13,6 ms | 8,8 ms |
| 10 | 16,5 ms | 12-21 ms |
| 20 | 21,9 ms | 15-19 ms |
| 30 | 34,3 ms | 23-24 ms |

Trianglar med 30 figurer: 9,2 till 2,3 miljoner, för att figurer längre bort har glesare nät. Mätningarna varierar några millisekunder mellan körningarna. Sex kvällar i rad med full gata och en resa till gården: minnet planar ut (989 till 994 former de tre sista). Kunder per kväll är oförändrat: 32 till 34 mot 31 till 36.

**Fel som hittades och rättades på vägen:** den som flytt från hunden sprang resten av spelet, hunden tog folk på gatan direkt så att jakten blev fyra sekunder, folk gick genom hus när en port var inbyggd bakom saker.

**Kända brister**
- Arbetsdagen slutade 02.00 då. Sedan 31 december 2026 slutar den 06.00.
- Folk kan ibland nudda ett hörn i ett par sekunder (en gång på 54 körda kvällar).
- `tests/nattliv.py` missar ibland av slump ("inget gräl", "släpptes in"). Det gjorde den oftare före den här ändringen.
- Inte provat: riktig telefon, ljud.

## Session 9: Sisten ut är nykter (29 december 2026)
Klart i spelet: en egen berusning per person med sex steg och tolv drag, gång, stöd, snubblande och fall, magen, fläckar och städning, 12 förvirrade beställningar, 9 sätt att betala, 22 nya händelser på gatan, Roffes egen fylla ute och i vagnen, Maggan och Micke som säger nej, fem nya filmscener efter minnesluckan, baksmälla, meddelanden i telefonen, en tappad sko, och testmenyns avdelning Fyllan (87 knappar som ändrar något, 89 i allt).

Testat i webbläsaren med testfilernas egen kod (Playwright finns inte på datorn): alla sviter på vagn 1 och 3 utan fel, `tests/rus.py` 26 gånger i rad, fem simulerade kvällar (måndag, fredag, lördag, tisdag i regn med Roffe lite full, måndag i regn med honom packad). Kunder per kväll 32 till 33 mot 32 till 34 förut. Telefon: fyra storlekar i en ram på datorn, ingenting ligger över något annat, högst 6 på gatan och 8 på puben.

Känt:
- Inte provat på en riktig telefon, och ljuden är inte avlyssnade.
- `GUBBEN_BLACKOUT_ALLEY` är bara en krok.

## Slut A och B ombyggda (29 december 2026)
Klart: gemensam öppning, A "Sista beställningen" och B "Kärlek med bröd" på båda kartorna, tre stora ras med film, sju möten i B och sex figurer i A, resor med bil och vagn, spegelstriden, uppstigningen, sjukhuset i två varianter, eget sparat läge, vägen tillbaka till före slutet, 56 knappar i testmenyn. Borttaget: kolfigurerna, jätten, den färdiga Heavendog-kroppen, vågorna och de 24 korvarna.

Provat i Brave på dator med testfilernas egen kod: `tests/slut.py` (regler, två hela genomspelningar, alla förhandsvisningar), A och B spelade 78 gånger i rad av en robot utan att fastna, alla övriga sviter. Telefonstorlek stående och liggande i en ruta i Brave.

**Mätt** (en bild, 1456 x 831, Hög): vanlig kväll 15,7 ms, A i stan 8,1, A på gården 14,3, B i stan vid 99 % 12,5, B på gården vid 99 % 17,4.

Inte provat: riktig telefon, ljudet med öronen, Playwright. En robot går rakt på målen och är klar med det spelbara på ungefär två och en halv (A) och tre och en halv minut (B): en människa behöver längre.

## Slut A: blodbadet (29 december 2026)
- Klart: Roffe rasande i färg, hopen och massakern i öppningen, kroppar som ligger kvar, lemmar och blod med fysik, sårade på knä, avrättningsfilmer för Rosa, Kent, Lena, Micke, Benny, Börje och vanligt folk, färden genom stan i bilen, sikte med mus.
- Tid per bild vid vagnen, mätt på ägarens dator med kropparna: 12,8 ms mot 9 utan. Inte provat på en riktig telefon. Ljudet är inte lyssnat på.

## Slut A, andra omgången (29 december 2026)
- Ljudet: regn och vind är borta ur slut A. Egen musik i fyra lägen som följer hur mycket som händer. Gårdens musik är omskriven till mjuka plockade ackord. Ljudet är bara kontrollerat med mätning, inte med öronen.
- Siktet träffar den man pekar på. Kroppar landar aldrig i väggar eller bilar, mötena har egna fria platser.
- Husen brinner, smäller och exploderar. Bilvraken går att spränga.
- Öppningen: han svarar att han är lugn och blir rödare. Röken kommer efter geväret, och puffarna är riktiga former utan svarta prickar.
- Mötena är utspridda, Maggan är med, Satan dyker upp längs vägen och sitter bredvid i bilen.
- Slutstriden har ett eget sätt att spela för varje rond.
- Stan är längre åt båda håll, med stadens utkant runt om. Lösa högar av lådor och stolar är borta.
- Kvar att pröva: en riktig telefon.

## Session 10: En jävla kväll (29 december 2026)
- Klart: tio sorters sällskap, ledare och relationer, tappa bort och hitta varandra, gemensamma beställningar och fyra sätt att betala, 26 händelser, årets julbord i sju steg, Rune, tvister med arton orsaker, Micke, polis och ambulans, vittnen och klipp, sparning och testmenyn.
- Klart: pratet på gatan är nytt. Var och en har en egen historia, svaren sparas och ger följder.
- Roffes röda ansikte slår som en puls.
- Testat i webbläsare: `grupper`, `snack` och de äldre testerna för gatan, puben, berusningen, pengarna, Rosa, kommunen, moralen, gården, skogen och sluten. Mobiltestet (`mobil.py`) är inte kört, efter ägarens önskan.
- Prestanda på ägarens dator i 1470 x 839: 8 ms per bild utan folk, 16 till 17 ms med trettio figurer i bild.
- Förberett men inte gjort: att stan minns och reagerar på det (session 11).

## Större stad (29 december 2026)
- Klart: ungefär 45 procent längre gata med torg, bio, hotell, tvättomat, buss, färja, en gränd och åtta saker att göra. Se `CITY_WORLD.md`.
- Testat: `torget.py` och alla tester för gatan, puben, sällskapen, Rosa, kommunen, gården, skogen och sluten. 8 ms per bild på torget, 11 vid vagnen, 14 på puben (1470 x 839).
- Inte testat: minnestaket på en riktig telefon. De nya husen lägger till bilder på grafikkortet.
- Känt: `nattliv.py` kan ibland säga "släpptes in", när en full gäst slinker förbi Micke medan han är upptagen.

## Session 11, del A: Stockholm minns (29 december 2026)
- Klart: minnen med riktiga vittnen, rykten som förvrängs, fem kretsar, hälsningar, folk som byter sida, frågor med egna svar, rader vid luckan och på puben. Se `CITY_MEMORY_SYSTEM.md`.
- Lasse heter nu Rune.
- Biotaket göms när husen fälls: det låg kvar som en gul matta på trottoaren.
- Testat med `minns.py` och testerna för gatan, puben, sällskapen, samtalen, moralen, torget och kunderna.

## Session 11, del B och C (29 december 2026)
- Klart: sjutton händelser som kräver att något hände förut, par och ovänner som ändras över nätterna, Runes historia i sex delar, löpsedlar, lappar, statyn, appen Klipp och bekanta ansikten i slut B. Se `CITY_MEMORY_SYSTEM.md`.
- Testat med `aterliv.py` och testerna för gatan, puben, sällskapen, samtalen, telefonen, kommunen och sluten.
- Inte testat: riktig telefon, och hur tätt det känns över en hel kampanj.

## Slut A, nio synpunkter från ägaren
- Pilarna, den stora texten och plattan mitt i bilden är borta. Det som är kvar att göra lyser i stället.
- Hamnen har tecknat vatten med krusningar och vågor mot kajen, samma sätt som sjön på gården.
- Husen tänds på med en flaska, brinner våning för våning och faller i block. Ny eld i `src/elden.js`.
- Bettan hålls på riktigt: tvärs över bröstet eller med kolven i axeln, båda händerna på plats. Scenen där han tar fram den är omgjord.
- Sju namngivna och sex vanliga avrättningar, alla olika.
- Bara Roffe i takluckan, ingen stadsfilm efter färden genom stan, fem omgjorda fynd på gården som öppnas med E.
- Längre och lugnare väg från sista striden till sjukhuset.
- Provat i Brave på dator. Inte provat på telefon.

## Session 14A: Gubben (29 december 2026)
Klart: figuren, tolv samtal och två händelser, kvällens plan, minnet, konstigheterna, folkets, Satans, Runes, Mickes, Lenas och Helldogs reaktioner, varningen, frågan om stugan, kyrkan, testmenyn och `tests/gubben.py`. Förberett men inte byggt: de åtta händelserna till 14B och tidningens avslöjande. Brister står i `GUBBEN_SYSTEM.md`.

## Session 14A.5: Styggens stuga (29 december 2026)
Klart: första gåvan, raderna i gästboken, filten, Satan vid gärsgården, frågan om boken, Gubbens tre samtal, tomten som fredad plats för andra system, Heavendogs stopp vid gränsen, raden efter slut E, testmenyn och `tests/stugan.py`. Stugan, möblerna, bilderna, boken och musiken är inte ändrade. Ändrat efter önskemål: ljuset på bordet slocknar aldrig, Roffe är oftast tyst när han sitter.
Inte provat: riktig telefon, ljudet.

## Session 14B: Ingen ser dig (30 december 2026)
Klart: gränden 04.37 med sex svar, sju möten på gatan, jackan (ny, syns på Roffe och Gubben), plånboken, Gubbens eget minne, raderna i tidningen (bara i testmenyn), morgonen efter, Satans fyra samtal, frågan om filten, testmenyn och `tests/ingen.py`. Se `NOBODY_SEES_SYSTEM.md`.
Inte provat: riktig telefon, ljudet.

## Kyrkbacken (30 december 2026)
Klart: nytt område med kyrka, kyrkogård, sjukhus och soppkök, nattbussen dit, mässan, bönen, bikten med tretton synder, botgöringen, Gösta, de tomma gravarna, Rosas enda chans, gåvobordet, blodet, Satans besök på sjukhuset, vakan hos Evert, testmenyn och `tests/kyrkan.py`. Slut B går nu att nå i vanligt spel. Se `CHURCH_HILL.md`.
Inte provat: riktig telefon, ljudet.

## Klippning och placering (30 december 2026)
Klart: geväret hålls med båda händerna i alla lägen, papper och pärmar hålls i kanterna, ingen står i grillen i filmerna, Satan sitter på takkanten på alla fyra vagnarna, folk springer runt Roffe, mötena städas från lösa delar, Rosas och Mickes scener har fri sikt, sjukhussängen, toalettdörren, kyrkans tidning och hållplatsens tavla. Alla filmer är genomsedda bild för bild i stående format.
Inte provat: riktig telefon.

## Rättat efter Kyrkbacken (30 december 2026)
Knapparna från vagnen följde med till Kyrkbacken när luckan var öppen, och "Gå ut" flyttade Roffe hem. Han kommer nu fram bredvid hållplatsens skylt, inte bakom den. Det gick inte att gå in på kyrkogården eller förbi de första bänkarna i kyrkan, för att stans regel om husraden gällde även där. Den som hämtar sin cykel fastnar inte längre i en port. Känt: `tests/grupper.py` kan ibland säga att `k16` (Runes historia) inte startade, för att ingen satt och lyssnade.

## Session 14C: Han börjar bli nervös (30 december 2026)
Klart: Satans sju steg, 16 samtal, fem nya kontrakt och ett sista erbjudande, kyrktrappan, Gubbens tre ingripanden, blommorna och det lilla som händer, fem filmscener, testmenyn och `tests/nervos.py`. Se `NERVOUS_SATAN_SYSTEM.md`.
Rättat på vägen: det Satan och Gubben sa från gatan syntes aldrig på telefon när Roffe stod i vagnen.
Inte provat: riktig telefon, ljudet.

## Himlen och platserna (30 december 2026)
- Alla filmscener utomhus har en riktig himmel (`himmel.js`): natt, dag, kväll, moln efter vädret, rök i slut A och en ljus himmel i Heavendog. Förut var det en enda färg.
- Scener som inte kräver en särskild plats händer där Roffe är (`scenplats.js`): Gubbens ingripande, första blomman, sista erbjudandet, konkursen, tomma vagnen, närbilderna och gripandet.
- Finns det ingen plats för figurer och kamera, till exempel i en trång gränd, väntar scenen tills han står friare.
- Ej provat på riktig telefon.

## Mer plats och prat (30 december 2026)
- Djupare kaj, Grossen och Kommunens hus utspridda, garaget med DeSoton, riktiga dörröppningar på puben och hos Grossen, klick på folk och längre räckvidd. Se `CITY_WORLD.md`.
- Uppmätt: tiden då två personer på gatan står i varandra gick från 28 till 3 sekunder på drygt sex minuter.
- Ej provat på riktig telefon.

## Festen på Sista Utvägen (30 december 2026)
Ägarens önskemål efter provspelning: bruset i puben, toaletten, prat vid borden, större lokal, annan musik när man dansar, fler danser, viktiga scener när man däckar, gäster som bjuder, svar på meddelanden och en tydlig ikon, och fria dörrar.
- Bruset var en slinga som skulle låta som sorl. Den är borta, och sorlet är nu små röster. Fläkten på bakgården och regnet hörs inte inne.
- Nytt: `publjud.js`, `pubwc.js`, `bordsprat.js`, `danser.js`, `fest.js`, `meddelanden.js`. Tester: `festen.py`, `dorrar.py`.
- Rundan när kvällen tar slut är billigare: 20 procent av kassan i stället för 45.
- Stadsbilden bakom husen (`plan(T2,...)`) flyttades bakåt, annars skymde den pubens nya bakvägg.
- Inte testat på en riktig telefon. Musiken är kontrollerad med mätning (nivå och frekvens), inte lyssnad på.

## Taket ovanpå kyrkan (2026-12-30)
- En ny plats efter ägarens två bilder: huset på kyrkans tak, frukostbordet med grammofonen, rummet med sängen, klockrummet och urverket. Man vaknar där efter en kväll man inte minns, och går ner genom tornet där Gubben sitter. Sedan är dörren i kyrkan öppen. Beskrivs i `CHURCH_HILL.md`.
- Någon bor där. Man ser aldrig vem. 18 lappar, 6 saker att skriva och få svar på, och 9 saker som ändras mellan besöken.
- Ny stor minneslucka: `VAGEN_UPP`. De osedda stora kommer nu alltid före de små.
- Himlen i filmbilder med spelets kamera strålade ut från mitten. Rättat för alla sådana bilder.
- Inne i rum på Kyrkbacken var regnet redan dovt. Taket är undantaget: där hörs och syns det.
- Inte provat: bildfrekvens och minne på riktig telefon med taket byggt, och hur grammofonen låter i en telefonhögtalare.
- Rättat i slut B: när korgen är tom visar ljuset nu vägen till vagnen. Förut stod det kvar på någon som väntade på en korv, och då kunde man fastna där (`uppdrag()` i `slutB.js`).
- Hela testsviten godkänd utom `start.py`, som mest gäller telefonen och är sparad till senare.

## Provspelning: täcken, fart, presentationer, längre natt (31 december 2026)
- Täcken och filtar mäter kroppen under sig (`tacke.js`): sjukhuset, sovrummet, loftet och Kyrkbacken. Förut stack mage, händer och ben igenom.
- Folk på gatan gick 2,2 gånger för fort i djupled. Rättat för alla figurer. De som går på gatan glider nu längs hinder i stället för igenom dem. Busskuren och kaffeautomaten hade hindren kvar där de stod förut, så folk gick rakt igenom dem. Nu följer hindren med. Folk går också runt pollare, stolar och papperskorgar.
- Rosa Pantern presenterar sig andra kvällen (`hej` i `nemesis.js`), Börje först i kapitel 2 (`borjeHej` i `borje.js`). Den stora scenen i kapitel 3 är orörd.
- Åtta sätt att börja dagen (`dagstart.js`): fällstolen, kajen, rökning, kaffe, en tupplur, recensioner och busringningar. Stolen står kvar och går att sitta i.
- Fasta platser på gatan, även i regn. Se `STREET_LIFE_SYSTEM.md`.
- Natten slutar 06.00 och dagpasset 20.00, nio timmar var (förut fem). Händelser, folk, väder, solnedgång, puben (03.00, helg 04.00) och lagret är utsträckta. Kundmålen i kapitlen är höjda till 35, 35, 45 och 70 (förut 20, 20, 25 och 40).
- Priserna på bilen och vagnarna och de moraliska värdena är orörda.
- Ej provat på riktig telefon.

## Nytt kapitel: Ut ur stan (31 december 2026)
- Fem kapitel i stället för fyra, bilen är ett mål i kapitel 2. Se `GAME_SYSTEMS.md`. Test: `tests/utur.py`.
- Ej provat på riktig telefon.

## Ny musik i stan (31 december 2026)
- Slingan på åtta sekunder är borta. Nu en lugn jazzlåt på drygt fyra minuter per varv med små variationer, som ändrar färg med natt, dag, regn och snö. Gatumusikanten spelar i samma tonart, och låten viker undan för honom.
- Pubens, kyrkans, skogens, gårdens och stugans musik är orörd.
- Natten gjordes om samma dag, ägaren tyckte att den var för sömnig: 104 slag i minuten i stället för 74, gående bas, korta ackord mellan slagen, mjuka trummor (toner, inget brus) och ett eget riff. Ett varv är 3,7 minuter. Dagens musik är som förut. Kontrollerat med mätning, inte lyssnat på.
- Kontrollerad med mätning, inte lyssnad på. Ej provad på telefon.

## Rutor som låg på varandra på dator (31 december 2026)
- Laddtexten "Folk på väg till vagnen" låg på statusrutan medan figurerna byggdes. I spelet ligger den nu ovanför kartan, och i film visas den inte alls (mätaren stack fram ovanför "Hoppa över").
- Knapptipsen täckte svaren i frågerutan i fönster som är 1024 punkter breda eller smalare. De lägger sig nu ovanför rutan, hur hög den än blir (`tipsH()` i `ui.js`).
- Nytt test: `tests/rutor.py`, fem fönsterstorlekar i elva lägen.
- Telefonens upplägg är orört, utom att laddtexten är borta även där i film. Ej provat på telefon.

## Chatten i sändningen (31 december 2026)
- Chatten handlar om det som händer just nu: vem som står i luckan, vad som är beställt, fel sås på brickan, vad som bränns, vädret, gatan bakom kön och gårdagen. En rad som inte längre stämmer visas aldrig.
- Antalet olika namn och takten följer tittarna, som följer hur känd Roffe är. Tidigare var det alltid samma 14 namn.
- Tittarna pratar med varandra, ropar på svar och skriver av Roffes repliker. Moderatorns rader står under hans eget namn.
- Test: `tests/live.py` och `tests/rutor.py`. Inte testat på en riktig telefon.

## Puben till 06 och Rosas vägar (31 december 2026)
- Puben har öppet till 06.00 alla nätter (förut 03.00, helg 04.00). Sista beställningen och rusningen är 05.30.
- Rosa Pantern kom och försvann i gränden precis bakom vagnen. Nu går han till gatans eller bakgatans ändar, minst 900 enheter bort när han kommer, och försvinner aldrig framför Roffe. Jagas han till gatans ände svänger han runt över hela bredden och springer tillbaka förbi Roffe, högst tre gånger. Jagas han för länge släpper han det han bär.
- Kaxighet heter nu Popularitet på skärmen, i dagsavslutet och i Satans kontrakt. Värdet (`S.xp`) är detsamma.

## Ferm och bilen (31 december 2026)
- Mannen i kostym heter Ferm tills slutfilmerna börjar. Äldre sparfiler får det nya namnet i brev, kvitton och meddelanden när de laddas.
- Bilen går att köpa direkt i garaget så fort pengarna räcker, i alla kapitel. Bladet har riktiga uppgifter om modellen och säljarens handskrivna rader längst ner.
- Filten hos Styggen syns nu: om Roffes axlar i filmens sista bild av honom och när han vaknar. När han reser sig är den borta.
- Grossens skyltfönster är ett riktigt fönster med karm, glas, varor på hyllor och lokalen bakom.

## Viskningarna går att läsa (31 december 2026)
- Ny stil, fast plats, egen tid och egen kö (`src/viskning.js`). Vad han säger, hur ofta och moralen är oförändrat.
- `tests/satan.py` prövar tiden, kön, meddelanden och frågor. `tests/rutor.py` prövar platsen på dator och på telefon i stående och liggande format. `tests/stugan.py` prövar att han är tyst där.
- I liggande telefon med full kö kan remsan täcka kundernas fötter: det finns ingen helt fri plats där.
- Ej provat på en riktig telefon.

## Pubens musik (31 december 2026)
- Från två till sju låtar under kvällen och från tre till sex danslåtar: irländskt, åttiotal och bas. Alla är egna melodier. Ordningen är ny varje kväll.
- `tests/pubmusik.py` mäter toner mot ackord, nivå, bas, vasshet, hål och ordningen.

## Stadens musik på dagen (31 december 2026)
- Dagen går i 116 slag i minuten i stället för 86, med eget riff, studsande bas och lätta trummor av toner.
- En regnig dag har ett eget arrangemang i moll. Bytet mellan sol och regn kommer vid nästa takt, även från testmenyn. Natten låter som förut.

## Rejvets musik (31 december 2026)
- Fem skivor i blandad ordning, en minut var: den ursprungliga, eurodansen som förut låg i pubens jukebox, syra, trance och breakbeat. Puben fick en rock and roll-låt i stället. De delar ingen låt.

## Kyrkbyn, jakttornet och den stora kyrkan (31 december 2026)
- Ny del av Kyrkbacken efter ägarens bild: Kyrkbyn. Tre gårdar, loge, ladugård, hönshus, torp, folkskola, lanthandel, prästgård, brunn, bäck med två träbroar, hage, hässjor, äppelträd och grönsaksland. Kor, två hästar, höns och en tupp som har egna dagar. Åtta personer: sex att prata med (28 samtal med tre svar i varje), Signe som bjuder på sju sorters kakor och Elsa i handeln. Drygt tjugo saker att göra.
- Barnen på bilden är utelämnade med flit: folk blir uppätna i det här spelet. Skolan stängde 1974.
- Jakttornet i skogen vid gården går att klättra upp i. Man ser sig om själv, kisar, och kan få syn på nio saker. Ser man byn följer blicken stigen hem, och då går risen över grinden att flytta. Stigen kostar inget och tar tolv minuter.
- Kyrkan är lika stor som taket ovanpå. Från marken går murarna ut ur bilden, så att taket och huset där uppe förblir en hemlighet. Från jakttornet ser man alltihop. Framsidan har stenbild, kalkmålning, helgon, smide, runsten och solvisare, och allt går att titta på.
- Kyrkogården: trettio gravar med egna namn, år och texter. Ljus att tända, Pihl som beställer mat, stenen som lutar, graven man kan hjälpa till med och ramla ner i.
- Musik i byn: egen låt i moll, dag och natt, bara toner.
- Test: `tests/byn.py`. Den går med spaken till allt man kan göra, dag och natt, och prövar varje svar i varje samtal.
- Inte provat: riktig telefon, riktigt grafikkort (utsikten byggs på knappt tre sekunder i testmiljön) och ljudet med öronen.

## Fingret bara när det behövs (31 december 2026)
- Fingret och Båda är borta ur tangenttipsen. G och J fungerar som förut. När gasmasken är på visas de som stora fingrar på var sida om knappen, i takt med musiken.
- Tangenttipsen täckte knappen för luckan i vagnen på skärmar runt 1920 punkter. Det gör de inte längre.
- `tests/rutor.py` och `tests/hell.py` prövar det.

## Stigen till Kyrkbyn blev svårare att hitta (31 december 2026)
- Jakttornets stege är trasig och ska lagas: pinnar, spik och en hammare finns på gården.
- Stigen syns inte förrän man har sett den från tornet. Den är sju gånger så lång som förut och går genom ny, tät skog.
- Bussen till kyrkan avslöjar inte byn längre. Vägen mellan dem öppnas från byns håll.
- Äldre sparfiler: stigen är okänd igen, resten i byn är kvar.
- Test: `tests/byn.py` går hela stigen, lagar stegen och prövar båda sidorna av granarna.

## Gården är Roffes huvud (31 december)
- Snö låg på golvet hos Styggen och i fårhuset, och föll i filmer inomhus. Nu inte.
- Källarboden: sten i tre tag, mörkret, ögonen och en spegel (`kallarbod.js`). Spegeln är borta nästa gång.
- Svampen på rejvet (`svampen.js`): dansen som inte går att sluta, fyra nya danser, filmen, fårhuset morgonen efter, meddelanden, sko i skogen.
- Slut A: boken och gästboken handlar om Roffe (`roffebok.js`), han skjuter på sig själv i den gamla luckan (`AL4`), gården säger mer (`PLR`, `PLR2`), och gläntan hänger inramad på avdelningen.
- Gästboken har riktiga handstilar, inbakade i spelet (`handstil.js`), två rader per sida, och någon står bakom gärsgården på fotot.
- Test: `tests/huvudet.py`. Inte prövat: riktig telefon, riktigt grafikkort, ljudet med öronen.

## Zoom, hetta och tålamod (31 december)
- Mushjulet zoomar (0,68 till 2,4 gånger), även + och -, 0 ställer tillbaka.
- Gasmasken kom åtta till nio gånger om dagen för den som serverade rätt, 2 400 kr. Nu högst en gång, högst 600 kr. Mätt med en bot som aldrig gör fel: en gång första dagen, ingen gång de två följande.
- Tålamod noll gjorde ingenting ute, i en tom vagn eller om kunden inte stod exakt rätt. Nu kokar det alltid över. Test: `tests/noll.py`.

## Bettan, siktet och avrättningarna (31 december)
- Ny modell av geväret och nytt grepp i tre lägen. Kolven når axeln, högerhanden sitter på ett pistolgrepp.
- Musen har ett sikte i slut A. Man träffar den man pekar på, och den kroppsdel man pekar på.
- Avrättningarna är omskrivna: flera skott, ljud och mynningseld i varje, båda i bild. Magen kan öppnas och det sprutar där något har gått av.
- DeSoton har stora genomskinliga rutor, inredning och folk i.
- Den gamla luckan: kopian står inne i den, Roffe är arg hela vägen, musiken fortsätter. Ny sista sida i boken och Satan på tre av bilderna.
- Test: `tests/sikte.py`. Kollat i simulerad webbläsare, inte på riktig dator eller telefon.

## Efter nio provspelade kvällar (31 december)
- Kyrkogården: han halkade på snön och reste sig aldrig, för klockan som räknar ner fallet stod still på kyrkbacken. Samma fel gjorde att händerna fastnade framför ansiktet efter ett högerklick där. Rättat, och ett skyddsnät (`losT()`) släpper honom om något annat skulle hålla fast honom.
- Man kan åka fast det står folk i kön. Utan mat åker man direkt.
- Delad räkning går att betala hel. "Betala allt" i listan.
- Själen: 4 000 kr, högsta ondskan, ingen väg tillbaka.
- Kunderna: ingen kommer två gånger samma dag. Sexton nya namngivna, 34 nya frågor för vanligt folk och 26 för de gamla.
- Vintern: mycket mindre halka, tre saker att hitta (kängor, snöskor, halsduk), kläder och fickor. Ny jacka: brun flygarjacka med fårskinn och märket inbränt på ryggen.
- Dagen efter: rykten vid luckan, på gatan, i rubrikerna och i telefonen.
- Test: `tests/speltest.py`. Kollat i simulerad webbläsare, inte på riktig dator eller telefon.

## Folket, Benny och Kent (31 december, kväll)
- Sexton nya figurer bara för folket och de nya kunderna: höga, korta, breda, afro, tuppkam, sjal, hatt, huva, flätor. Sex nya namngivna kunder.
- Sällskap vid vagnen syns nu hela. Förut saknade några av dem figur, så en ensam person beställde åt fyra.
- Fler fulla vid luckan ju senare det blir, och de har kompisar med sig.
- Runt 150 nya rader i förbifarten, och ingen sägs två gånger samma dag. Den som säger att hen pratar i telefon har en telefon.
- Benny: vad om vem som säljer mest, krydda, lånat bröd, lappar i kön.
- Kontakta Kent är ett samtal med följder.
- Svarta skärmen "NEJ ROFFE, DU SKA HEM NU!" är borta, och alla i filmen på puben har sina egna namn.
- Test: `tests/folket.py`. Kollat i simulerad webbläsare, inte på riktig dator eller telefon.

## Puben och rummen (31 december, sen kväll)
- Puben är en tredjedel djupare, dansgolvet dubbelt så stort. Biljardbord, två bås till, ny barhylla, tavlor och neon.
- Filmscenerna på puben har tak med bjälkar, ölstop, vimplar, en cykel och en gädda. Väggarna mot öster och söder finns där också.
- Tolv nya danser efter de första, med Dubbelfingret efter sex. Publiken bjuder på en öl, tre öl eller flaskan. Ny film: Roffe tömmer flaskan, snurrar och somnar på golvet.
- Gästerna på dansgolvet skakar inte längre.
- Roffes sovrum, köket, sjukhusrummet och avdelning 7B: riktiga fönster med utsikt på djupet, och mycket mer i rummen.
- Test: `tests/dansgolv.py`. Kollat i simulerad webbläsare, inte på riktig dator eller telefon.

## Gångtakten, uteserveringarna och kylan (1 januari 2027)
- Folk går i normal takt, inte i slowmotion, och fastnar inte längre utanför Kebabkompaniet. De som står blockerar inte trottoaren.
- Benny har ett trädäck med staket, bänkbord, parasoller med värme, ljusslinga och en egen bar. Kebaben görs inne, spettet syns i ett burspråk vid dörren. "Vi har fullständiga rättigheter" står på staketet och bakom baren. Han sitter på sin pall däremellan.
- Roffes fällstol har flyttat in till vagnens gavel, med vindskydd, ölback och lykta.
- Nya köp: två rastbord och parasoller. Kunderna sitter där och äter.
- Paraply bara i regn.
- Kylan: Roffe blir kallare och kallare i snö utan vinterkläder, och stelnar till slut.
- Containern utanför Kebabkompaniet står vid kajen.
- Test: `tests/servering.py`, `tests/kyla.py`. Kollat i simulerad webbläsare, inte på riktig dator eller telefon.

## Polisbilen, sjukhuset, taken och det som lockar (1 januari 2027)
- Ny polisbil och ambulans med genomskinliga rutor. De kör alltid framåt och försvinner i en tunnel. Ambulansen syns nu ungefär varje kväll.
- Filmen när Roffe grips: fasta platser, Ferm sitter kvar, ny replik från polisen, tystnad efter svaret, och kameran lyfter över hela staden innan dagen är slut.
- Avdelningen ombyggd utan tv. Sjukrummet har fått färg.
- Tak i närbilderna i alla hus man kan gå in i, och ingen snö inne.
- Bråket om vem som stod först: den man väljer stannar.
- Skylten "Strax tillbaka" (V) håller kvar kön medan man handlar.
- Tolv lockelser som drar Roffe från vagnen och ställer honom precis före något annat.
- Roffe sitter på en tunna på puben i filmerna, inte genom en stol.
- Roffe och Helveteshunden gjorda i Blender kom in från ägarens andra arbetspass och är ihopslagna med det här.
- Test: `tests/fordon.py`, `tests/lockelser.py`. Kollat i simulerad webbläsare, inte på riktig dator eller telefon. Ljudet är inte avlyssnat.

## Genomgången av stan (1 januari 2027)
- Rastborden står till vänster om vagnen, bilen är parkerad vid kajen i väster.
- Containern och bajamajan hör till ett vägarbete i hörnet mot kajen.
- Plankorna med gula lådor på bakgatan är borta. De var bakdörrar som hamnat framför fasaderna.
- Muren mot bakgården är hel. Grossens rum syns inte från bakgatan. Snön har inga svarta streck.
- Toaletten syns som en del av huset så fort man är på puben, och dörren går av sig själv åt båda hållen.
- Sällskap står glesare och aldrig i gångstråken.
- Test: `tests/omradet.py`. Kollat i simulerad webbläsare, inte på riktig dator eller telefon.

## Halkan och skorna (1 januari 2027)
- Ingen gräns för hur ofta Roffe halkar i vanliga skor på snö. Också den som går halkar, men mer sällan. Aldrig inomhus, aldrig som hund.
- Kängorna har flyttat från gränden vid vagnen till bakgatans bortre ände i öster. Det folk säger är vagt först, och tydligt efter sex fall.
- Kängorna är segare på bar mark. Snöskorna är nästan omöjliga där: han går på mindre än halva farten, snavar, och ramlar om han springer. Han klagar mycket i båda.
- Test: `tests/speltest.py`. Kollat i simulerad webbläsare, inte på riktig dator eller telefon.

## Kyrkan, sjukhuset och kyrkogården (1 januari 2027, eftermiddag)
- Prästen är en man med eget ansikte ur Blender. Han predikar från predikstolen, och kameran visar både honom och Roffe. Den som lyssnar i biktstolen är bara en skugga bakom ett galler.
- Man kan sitta på varje ledig plats: i kyrkan, soppköket, väntrummet, på kyrkogården och vid hållplatsen. Alla som sitter mäts, så att ingen svävar eller går genom ryggen.
- Sängen på taket: Roffe ligger platt med huvudet på kudden. Trappan i filmen: han vilar på stegen, och repet går runt magen.
- Sjukhuset är ombyggt: reception och väntrum, sal tre och blodcentral. Nio olika skador. Doktor Tandberg.
- Kyrkogården förändras i fem steg, ett per kapitel.
- Fel som rättades: kyrkans framsida och alla gravstenar var gömda för den som kom med bussen innan byn var öppnad. Väder kunde ritas i filmbilder under tak. Snöskorna gick att snava i inomhus.
- Test: `tests/banksits.py`, `tests/sjukhus.py`, `tests/gravsteg.py`. Kollat i simulerad webbläsare, inte på riktig dator eller telefon. Ljudet är inte avlyssnat.

## Det som var gjort men aldrig syntes (1 januari 2027, kväll)
- De tolv märkena på pubens hylla har riktiga etiketter, i spelet och i filmerna. Roffe kan läsa dem vid disken, ett i taget.
- Ferms korsord visas två gånger i fyllecellen: först med tomma rutor, sist ifyllt.
- Roffe pekar på Ferm med båda händerna i bojor i polisbilen.
- Sirenen långt bort hörs i slut A när staden brinner ut och i slut B på avdelningen. Ljudet är inte avlyssnat.

## Bussen, taxin och starten (1 januari 2027, kväll)
- Bussen till Kyrkbacken går att ta från hela busskuren och från första dagen, och kuren har en skylt. Taxin frågar vart. Hem från kyrkan går buss (gratis) och taxi.
- Starten fryser inte efter en ny version: grafikkortet förbereder gatan i bakgrunden med en mätare. Kollat i simulerad webbläsare med låtsad bakgrundskompilering, inte på riktig Windows-dator.

## Flaskan, folket på gatan och kvasten (1 januari 2027, sen kväll)
- Filmen med flaskan är omgjord: Maggan, fyra olika gäster, musik på full volym, flaskan i handen hela tiden, fallet syns.
- Morgonen efter hänger ihop: han vaknar där natten slutade och vagnen står kvar. Vinterkläderna syns i bilen.
- Folk på gatan skakar inte och fastnar inte (mätt: från ungefär 450 störningar till 10 på samma tid), och de står inte i varandra. Mätningen är en simulering, inte en riktig dator.
- Ny kvast gjord i Blender, damm, paraplyer rakt upp, vattentunnan med ånga, stolen, fall med vingel.
- Ljuset på figurerna är mjukare. Jackans nedre text syns. Bilder saknas inte längre på de namngivna kunderna.
- Slå till, ketchuptanten mer sällan, lockelserna bara en gång, ingen paus när man byter skärm.
- Inte prövat: ljudet (bara att det inte finns brus i koden) och en riktig dator med grafikkort.

## Kyrkbacken och Kyrkbyn, andra genomgången (2 januari 2027)
- Nya redskap gjorda i Blender: spade, yxa och högaffel, hållna med båda händerna. Roffe går ner i graven på stegen, gräver, slänger upp jorden och klättrar upp. Samma spade på gårdens potatisland.
- Blodcentralen: doktorn står intill, håller om handleden och sätter nålen i den uppkavlade armen. Påsen bärs i båda händerna. Bullen äts i tre bett.
- Ljus hos Pihl, Stina och (om han är förlåten) Gösta.
- Soppköket och kyrkans möbler är ombyggda. Gåvobordet visar de riktiga sakerna från vagnen.
- Byn: yxan, nya skyltar, bänk vid brunnen, bredare kuskbock, pallen och stolarna i rätt höjd, och omkring 800 små hinder uppmätta i bilden så att Roffe inte går genom trappor, trävirke och lådor.
- Inte prövat: en riktig dator, rörelserna i full fart (bara bild för bild) och ljudet.

## Huset vid bäcken (2 januari 2027)
- Det igenspikade huset i Kyrkbyn går att köpa för 6 000 kr: ring, fråga tre i byn, bryt upp dörren, läs kontraktet, betala i delar, laga. Sedan blir det Roffes, Rosas eller ingens. `src/byhus.js`, `src/byhusgfx.js`, `tests/huset.py`.
- Roffe kan sova där till nästa dag. Skylten är flyttad till vänster om huset och granarna framför är lägre, så att huset syns.
- Hålet i taket låg inne i taket och syntes aldrig. Nu syns det, och lagningen också.
- `tests/byn.py` föll två gånger på yxan och slipstenen men har sedan gått igenom fem gånger i rad. Orsaken är inte hittad.
- Inte prövat: en riktig dator, rörelserna i full fart och ljudet.

## Ögonen på skaft (2 januari 2027)
- Omgjorda: käken öppnas på riktigt och skägget följer med, tänder, svalg, en tunga som rullar ut, mjuka skaft, ögonlock som spänns, hjärtan som slår och bryn som flyger av. Tre bilder i stället för en. Roffes svar är bytt till "Jag vet. De brukar komma tillbaka."
- Böjda former i närbilder uppdaterades aldrig efter första bilden. Rättat i `R3.scen()`.
- Inte prövat: ljudet och en riktig dator.
- Mona omgjord: mjukare ansikte, vågigt kopparrött hår, tunga ögonlock och halvt leende, blinkar, leker med håret och står med höften ut. Går med lite sväng.
- Testet `rorelse` svänger mycket av sig självt (55 till 203, gränsen är 110), även på oförändrad kod. Mest gäster på puben som studsar mot varandra. Kör om det flera gånger innan något skylls på en ändring.
- Monas ansikte är nu riktiga former i Blender: ögon som tittar, lock som stängs, fransar, bryn och läppar som rör sig. Sminket är fortfarande målat. Röda naglar.
