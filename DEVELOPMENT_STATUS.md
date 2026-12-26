# Sista luckan: utvecklingsstatus

Version 0.1.1, grafisk ombyggnad och förvandling. 26 december 2026.

## Medvetna avsteg från specen
- Roffe är ett stiliserat porträtt av spelets ägare, på ägarens egen begäran: kort, rund, skallig, grått getskägg, svart Helldog-tröja (`swp` i `gfx.js`).
- Hell mode (gasmasken): hettan stiger 17 per rätt servering. Dans, korvkast, lågor och musik i 168 BPM. Efter förlaga i ägarens spel Helldog Flush.
- Börje är en karikatyr efter en bild från spelets ägare. Han har en enda uppgift: ibland kommer han tomhänt, köper en hamburgare av Roffe och ger den till en otrevlig kund som Roffe vägrar servera och som vägrar gå. Se `vagrar()` i `main.js`. Han finns inte på gatan, i menyn eller i utbrotten.
- Övriga har kvar sina designer (kläder, färger, hattar) men är ommodellerade i den nya tekniken.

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
Kvällen börjar utan film: kameran startar nära Roffe i spelvärlden och glider ut till spelvyn (`intro()`). Man kan inte röra sig under introt, och det väntar tills alla figurer är laddade. Närbilder i samma stil som spelet, framför riktiga gatan, visas i en liten ruta medan spelet går vidare; bara kvällens slut tar hela skärmen: slutet av varje kväll, hunden, gasmasken och Börje (en gång per kväll), samt första mötet med Kommun-Kent, Rosa Pantern och Satan (en gång per sparat spel). Manus och regi i `src/film.js`, bilden i `src/gfx.js`.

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
