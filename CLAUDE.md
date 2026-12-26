# Sista luckan

Svenskt mörkt komiskt webbläsarspel om korvgubben Roffe, som blir en helveteshund när tålamodet brister. Allt i spelet är på svenska.

## Kommandon
- Bygg: `python3 build.py` (skriver `dist/index.html`). Ändra i `src/`, aldrig i `dist/`.
- Testa: `pip install playwright && playwright install chromium`, sedan `python3 tests/nights.py`, `python3 tests/workday.py`, `python3 tests/customers.py`, `python3 tests/strid.py` och `python3 tests/transform.py`.
- Spela: öppna `dist/index.html` i webbläsaren. Kräver nät (three.js r128 och typsnitt) och WebGL.

## Källkod
Filerna slås ihop i en gemensam scope, i den här ordningen:
- `head.html`: HTML och CSS
- `data.js`: figurer (SP), kunder och repliker (TY), chatt, prestationer, uppgraderingar
- `draw.js`: små hjälpfunktioner och kartdata
- `sculpt.js`: skulpterar figurer (SDF till nät). `dogParts()` är hunden, `humanParts()` människorna
- `figur.js`: figurernas yta. `figur()` är shadern (tyg, hud, hår, läder via `mt` per hörn), `malaAnsikte()` ansikten per humör, `malaPlagg()` jackor, kavajer och kappor (fram och bak), `plaggTyp()` vem som har vad
- `dag.js`: arbetsdagen, kassaboken, kapitlen och dagsavslutet. Inställningar i `EKO`, händelser i `BUSS`. Beskrivs i `GAME_SYSTEMS.md`
- `kunder.js`: kundernas personlighet, irritation, gräl och minne. Inställningar i `PSY`, typer i `ARK`. Beskrivs i `GAME_SYSTEMS.md`
- `main.js`: spellogik, händelser (EV), ljud, menyer, tangenter
- `slakt.js`: Helldog tar en kund. `slakt(c)` är hela förloppet (eld, grepp, drag över disken, bett, kvarn), `slakt(c,1)` bara elden. `slaktTick()` flyttar figurerna. `beslag()` tar köttet
- `polis.js`: följderna. `vittnen()` (kön flyr, någon ringer), `kolna()` och `sopa()` (kolhög, `G.kol`), `polis()`, `forhor()` (frågor och balansnål, `G.fh`), `jakt()` med gömställena `GOM`, `leta()`, `gripen()`. `lagTick()` körs varje bildruta, `nara()` avgör vad E gör
- `pantern.js`: `smäll(c)` är Roffes slag över disken, `G.smack` läget och `smackTick()` rörelsen
- `nemesis.js`: Rosa Pantern som återkommande fiende. Allt ligger i `NEM`. Han är aldrig kund och aldrig i `G.queue`. Beteenden (`forbi`, `titta`, `kom`, `prata`, `sabotage`, `stold`, `borjes`) är generatorer som väljs av `regi()` och drivs av `NEM.tick()`. `fly_()` är flykten, `ta()`/`kamp()`/`slutKl()` dragkampen
- `lucka.js`: kaststriden, "Försvara luckan". `G.strid`, inställningar i `STRID` och `KAST`, det som blir kvar i `S.dag.smuts`. Beskrivs i `GAME_SYSTEMS.md`
- `gfx.js`: three.js-scen, vagn, ljus, animation, efterbehandling
- `ui.js`: gränssnitt, dialog, chatt, karta, pratbubblor
- `film.js`: filmscener (mellanspel) och deras manus
- `testmeny.js`: testmenyn (pausmenyn eller '). Lägg nya händelser i `TEST()`
- `boot.js`: start

## Bra att veta
- `index.html` i roten skickar bara vidare till `dist/index.html` (för GitHub Pages). Ändra inget där.
- Händelser är generatorer. `yield 2` väntar två sekunder, `yield()=>x` väntar tills x är sant.
- `P.sp` växlar mellan `SP.roffe` och `SP.hund`. `P.beast` är sekunder kvar som hund.
- Roffes humör styrs av `humor()` i `gfx.js` (tålamod, `P.glad`, `P.sad`). Gester per humör ligger i `GST`, ansiktsuttryck i `EXPR`, poser i `pose3()`.
- Gasmasken: rätt serveringar höjer `G.heat`. På 100 kör `startHell()` 16 takter i 168 BPM (`hellTick`, `hellMusic`, `hellHit` i `main.js`, `dans()` och `gasmask()` i `gfx.js`). Alla händelser (`tick`) och klockan står stilla medan `G.hell>0`.
- I vagnen går Roffe med A/D (`gavagn()`), `CK[0]` är hans x. `ST` har platserna. Tangenter kräver att han står vid platsen (`har()`), klick och pekskärm går dit själv (`dit()`).
- Färdig mat: `G.warm` (max 8 bitar, `take()`, 7/8). Raden `#klart` visar bild och antal av det som tagits upp från grillen. Det som ligger på grillen syns bara där. Man kan också klicka på köttet i vagnen (`klickMat()`). `bort()` (B) lägger tillbaka rent kött, annars slängs det.
- Filmscener: `film(lista, klar)` eller `yield*scen(lista)` i en händelse visas som bild i bild (`PIP`, `#pip`) medan spelet går vidare, och `klar` körs direkt. Bara `film(lista, klar, 1)` tar hela skärmen (kvällens slut); då är `mode` `"scen"` och spelet står stilla. Introt går inte att röra sig i och väntar vid `G.iz` .75 tills `window.ALLA` är satt (högst 30 s). Bilderna ritas av `R3.scen()` i `gfx.js` (`narbild()`, `filmbild()`) med samma ansikten och efterbehandling (`pm`) som spelet; bakgrunden är en bild av riktiga gatan (`gatbild()`, kameror och färgton i `FBG`). `G.sedd` är sett ikväll, `S.film` sett i det sparade spelet. Med `window.TEST` hoppas de över om inte `window.FILMTEST` är satt.
- `G.lag` är `"forhor"`, `"jakt"` eller `"gripen"` medan polisen har Roffe: kö, klocka och tålamod står stilla. `G.pvag` är satt från det att någon ringer tills polisen har åkt. `P.gomd` är gömstället han sitter i. Grips han slutar kvällen (`G.gripen`, `gripenFilm()`).
- `finger(n)` i `main.js` ger fingret med en eller två händer (G, J).
- Figurerna byggs på egna trådar vid start (`trad()` i `boot.js`). Trådarna får koden från `data.js` till markeringen sist i `figur.js`, så de filerna får inte röra sidan när de laddas. `R3.vanta` är de som inte är klara.
- Ilskan: tålamod noll (eller F under 35) startar `rage()`, där Roffe försöker lugna sig (`G.combo`, `r` är ilskan, tre träffar räddar honom, `lugnad()`). Annars `kokar()`: `G.kok` räknar ner `KOK` sekunder till vattentunnan (`TUNNA` i `draw.js`, `doppa()`, `G.dopp`). Hinner han inte: `helldog()`, i vagnen eller ute.
- `G.slakt` är satt medan hunden tar en kund: klocka, kö och tangenter står stilla. `tarKund()`: `SLUMP` är chansen att kunden äts direkt utan eld, aldrig två kvällar i rad (`S.slN`). Annars eld, och `brannKund()` avgör om kunden springer iväg brinnande eller blir kol. Köttet hamnar i `G.warm` (`hk:1`) och `S.stock`, `S.mk` räknar människobitar i lagret. Händelsefigurer (utan `TY`) överlever alltid. Eld och blod ritas av `slaktRita()` i `gfx.js`.
- Människornas utseende styrs av fälten i `SP`/`TY` i `data.js`: `b` mage, `ax` axelbredd, `sc` längd, `hk` framåtlutad hållning, `vila` vad händerna gör i vila (`ficka`, `hips`), `bx` byxor (`jeans`, `cargo`, `lapp`), `sk`/`skf` skor (`gympa`, `kanga`, `fin`) och färg, `lapp` armbågslappar, `ac` det de bär (`halsduk`, `handduk`, `vaska`, `ryggsack`, `kamera`, `bricka`, `kedja`, `lur`, `balte`, byggs i `tillbehor()`). Benen byggs en gång och speglas i `build()`.
- `sculpt()`: `ao` ger skuggning i veck, `par:1` ger även spegelbilden, `cell` är upplösningen. Halverad `cell` tar ungefär fyra gånger så lång tid att bygga, så mät starttiden (`window.ALLA`) efter ändringar.
- Blöta tyger och droppar: `vat` i `figur()`. Hunden har `vat` 0. Huden får samma smuts och ljus som gatan (`if(hud)` i `figur()`): ge den aldrig eget sken (`emissive`), då sticker huvudena ut.
- Pekskärm: styrspaken `#spak` (längst ner i `main.js`) sätter `K.ax`/`K.ay`, `K.left` med flera och `K.shift` vid fullt utslag. I kaststriden blir svep hopp och duckning. Den syns av sig själv på pekskärm (`body.touch`) och är dold på dator. Valet i start- och pausmenyn (`spakByt()`) sparas under `sistaluckan.spak`, utanför spelet. Klassen `spak` på `body` visar den.
- Handleden styrs per pose av `HV` och `handled()` i `gfx.js`: handflatans och fingrarnas riktning. Knytnäve `kn`, pekande hand `pe`, långfinger `fi`.
- Släck aldrig en lampa med `visible` under spelet, använd `intensity=0`. Annars kompileras alla shaders om och bilden fryser. Nya effekter och material ska med i `varma()`.
- Skuggor och spegling ritas varannan bild, turvis (`tur`, `allt` i `draw()` i `gfx.js`). `nyR=true` tvingar fram båda nästa bild, till exempel efter kameraklipp.
- Rosa Pantern: `G.nem` är han medan han är på gatan (`st` läget, `sak` det han bär), `S.nem` minnet och `S.sak` föremålens tillstånd (båda sparas). Fråga alltid `NEM.finns("ketchup")` innan något på vagnen används. `P.bar` är det spelaren bär tillbaka. Nya stöldsaker: `SAK` i `nemesis.js` och `sakG()` i `gfx.js`.
- Gatans mått ligger i `draw.js`: `GA0`/`GA1` ändarna, `GRAND` gränderna, `BAK` bakgatans djup, `PLATSER` pantautomat, kikare, brunn och affischpelare. `iSkugga(a)` är sant i gränd och på bakgata. Husen ligger i `husG` (`gfx.js`) och fälls ner (`husU`) när Roffe är där. Figurer går rakt mot sitt mål, så den som ska ut från bakgatan måste först köra `yield*urGrand(a)`.
- Kokar det över utanför vagnen: `vild()` i `slakt.js`. Spelaren styr hunden, och kommer en kund inom `NARA` tar `overfall()` över (`G.slakt.ute`, rörelsen i `uteTick()`). I skuggan ser ingen det utom de som står nära (`vittnaGrand()`).
- Bilarna: `bilB()` i `gfx.js` är karossen för både taxin (`TAXI`) och polisbilen (`G.bil`, körfält `BILZ`). `BILM` är halva längden och bredden. En människa är ungefär 135 enheter hög. Polisbilen är ett hinder i `NEM.fri()` och vägvalet. Polisen går alltid med `gaRunt()` och kliver ur vid `dorr()`. `undan()` flyttar folk när bilen kör.
- Gripandet slutar i polisbilens kupé: `gripenFilm()` i `film.js`. Frågorna ligger i `BILQ`, och `S.fr` minns vilka som ställts. Kupén är `kup.fram` och `kup.bak` i `gfx.js`, bilden utanför rutorna ritas av `vagRita()`.
- Krockar: `undvik()` (figurer väjer för varandra och polisbilen) och `tatt()` (får Roffe stå här) i `main.js`. Mått: `KROPP`.
- Koden körs i filordning vid start: konstanter från senare filer (till exempel `KZ` i `gfx.js`) finns bara inuti funktioner, inte i listor högst upp i `main.js`.
- Hinder på gatan: `HINDER` och `NEM.fri(X,Z)`. Nya fasta saker på gatan ska in där. `NEM.vag(a,b)` ger nästa punkt runt hindren.
- `S.night` är arbetsdagens nummer, `S.kap` kapitlet (1–4). Kapitlet går vidare vid dagsavslutet när målen i `KAPITEL` är klara, aldrig av att en dag går.
- Ändra aldrig `S.cash` direkt: `bokfor(kategori, belopp)`. Resultatet på dagsavslutet är kassan efter minus före.
- Ändra aldrig `c.irr` direkt: `reta(c, sak)`. Nya kunder i `TY` måste också in i `PSYK`. `G.gral` är kunden som grälar.
- Börje löser bara en kundkonflikt i `borje1` i kapitel 3. `krister` är samma gäst utan Börje.
- Kaststriden har bara tre val (A, D, S) och vanliga vinkeln. Tempen (`G.strid.temp`) går bara uppåt, och vid 100 tar `hunden()` över: eld direkt och kunden blir kol. Lägg inte till något sätt att lugna sig där.
- En sak som kastas ska lämna lagret i `taKast()` och hamna rätt i `landat()`. Varje väntan i `kastare()` måste ha en tidsgräns.
- Kvällen slutar alltid med `endNight(typ)`, som avräknar en gång. Stänga i förtid: `stangDagen()` (håll F i vagnen).
- Rosa Panterns beteende följer kapitel (`S.kap`): 1 bara i bakgrunden, 2 sabotage och första stölden, 3 Börje i fokus (Rosa drar sig undan medan `G.hold` är satt), 4 och framåt allt.
- Tangenten ' (även § och `) öppnar och stänger testmenyn.
- Spelet sparas i localStorage under `sistaluckan` vid dagens början, var trettionde spelminut när det är lugnt (`sparaDag()`), i pausmenyn och vid dagsavslutet. `sistaluckan.start` är dagens början, för "Börja om".

Systemen och deras kopplingar: `GAME_SYSTEMS.md`. Status och kända brister: `DEVELOPMENT_STATUS.md`. Nästa steg: `TODO.md`.
