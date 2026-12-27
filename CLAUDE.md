# Sista luckan

Svenskt mörkt komiskt webbläsarspel om korvgubben Roffe, som blir en helveteshund när tålamodet brister. Allt i spelet är på svenska.

## Kommandon
- Bygg: `python3 build.py` (skriver `dist/index.html`). Ändra i `src/`, aldrig i `dist/`.
- Testa: `pip install playwright && playwright install chromium`, sedan `python3 tests/nights.py`, `python3 tests/workday.py`, `python3 tests/customers.py`, `python3 tests/strid.py`, `python3 tests/nemesis.py`, `python3 tests/live.py`, `python3 tests/borje.py`, `python3 tests/hell.py`, `python3 tests/vagn.py`, `python3 tests/hund.py`, `python3 tests/sas.py`, `python3 tests/pub.py`, `python3 tests/gatan.py`, `python3 tests/mobil.py` och `python3 tests/transform.py`.
- Spela: öppna `dist/index.html` i webbläsaren. Kräver nät (three.js r128 och typsnitt) och WebGL.

## Källkod
Filerna slås ihop i en gemensam scope, i den här ordningen:
- `head.html`: HTML och CSS
- `data.js`: figurer (SP), kunder och repliker (TY), chatt, prestationer, uppgraderingar
- `draw.js`: små hjälpfunktioner och kartdata
- `sculpt.js`: skulpterar figurer (SDF till nät). `dogParts()` är hunden, `humanParts()` människorna
- `figur.js`: figurernas yta. `figur()` är shadern (tyg, hud, hår, läder via `mt` per hörn), `malaAnsikte()` ansikten per humör, `malaPlagg()` jackor, kavajer och kappor (fram och bak), `plaggTyp()` vem som har vad
- `logga.js`: Helldogs märke. `HUNDI` är hunden med korven, utklippt ur ägarens egen bild (webp i filen). `emblem()` ritar hunden (färg eller enfärgad), `loggan()` hela märket med namn och klingor. Bilden avkodas innan `boot()` ritar något. `sliten()` och `stampel()` målar märket i en enda färg som flagnat. På röda vagnar är hunden samma benvita färg som bokstäverna, aldrig i eldfärger
- `dag.js`: arbetsdagen, kassaboken, kapitlen och dagsavslutet. Inställningar i `EKO`, händelser i `BUSS`. Beskrivs i `GAME_SYSTEMS.md`
- `kunder.js`: kundernas personlighet, irritation, gräl och minne. Inställningar i `PSY`, typer i `ARK`. Beskrivs i `GAME_SYSTEMS.md`
- `vagn.js`: de fyra vagnarna (`VAGN`), vagnhandeln, affischerna (`AFF`) och kundflödet (`dragning()`). Beskrivs i `GAME_SYSTEMS.md`
- `main.js`: spellogik, händelser (EV), ljud, menyer, tangenter
- `slakt.js`: Helldog tar en kund. `slakt(c)` är hela förloppet (eld, grepp, drag över disken, bett, kvarn), `slakt(c,1)` bara elden. `slaktTick()` flyttar figurerna. `beslag()` tar köttet
- `polis.js`: följderna. `vittnen()` (kön flyr, någon ringer), `kolna()` och `sopa()` (kolhög, `G.kol`), `polis()`, `forhor()` (frågor och balansnål, `G.fh`), `jakt()` med gömställena `GOM`, `leta()`, `gripen()`. `lagTick()` körs varje bildruta, `nara()` avgör vad E gör
- `pantern.js`: `smäll(c)` är Roffes slag över disken, `G.smack` läget och `smackTick()` rörelsen
- `nemesis.js`: Rosa Pantern som återkommande fiende. Allt ligger i `NEM`. Han är aldrig kund och aldrig i `G.queue`. Beteenden (`forbi`, `titta`, `kom`, `prata`, `sabotage`, `stold`, `borjes`, `vagnsab`, `anfall`, `falsk`) är generatorer som väljs av `regi()` och drivs av `NEM.tick()`. `fly_()` är flykten, `ta()`/`kamp()`/`slutKl()` dragkampen
- `pub.js`: Sista Utvägen, allt i `PUB`: öppettider (`PUBT`, `lageVid()`), gäster med fast identitet (`folk`), personal, dörrar, sittplatser (`PLATS`), platser för kommande system (`ORT`), taxin och ljudet. Beskrivs i `GAME_SYSTEMS.md`
- `pubgfx.js`: hur puben, uteserveringen, bakgården, gränden och taxiplatsen ser ut (`PUBSC()`, anropas från `init3()`). Fasta delar slås ihop med `smalt()`
- `butik.js`: Grossens butik (`GRO`: hyllor, famnen `korg`, kassan) och Benny på Kebabkompaniet (`S.keb`, `benny()`). Bilden är `GROSC()` sist i `pubgfx.js`
- `fylla.js`: ölen, fylledansen, kvällen som tar slut (`FYL`, inställningar i `FYLT`, `sup()`), var man vaknar (`VAKNA`, `S.vak`) och panten (`PANT`, `S.pase`)
- `pausmeny.js`: pausmenyn (`paus()`), all hjälptext, och kaffefläcken som öppnar testmenyn (`flackTryck()`)
- `lucka.js`: kaststriden, "Försvara luckan". `G.strid`, inställningar i `STRID` och `KAST`, det som blir kvar i `S.dag.smuts`. Beskrivs i `GAME_SYSTEMS.md`
- `live.js`: livestreamen, allt i `LIVE`, inställningar i `SAND`. Köpt streamingmobil (`SAK.strom`), publik, chatt, donationer, nivåer (`NIVA`), kunder som känner igen Roffe. `viral()` och `chat()` bor här. Beskrivs i `GAME_SYSTEMS.md`
- `borje.js`: Börjes scen i kapitel 3 (`vasten()`), hans vanliga besök, sista kunden (`sistaKund()`) och slutet (`spelaSlut()`, `finalFilm()`). Flaggor i `S.flagg`. Beskrivs i `GAME_SYSTEMS.md`
- `gfx.js`: three.js-scen, vagn, ljus, animation, efterbehandling
- `ui.js`: gränssnitt, dialog, chatt, karta, pratbubblor
- `film.js`: filmscener (mellanspel) och deras manus
- `testmeny.js`: testmenyn (bara tangenten '). Lägg nya händelser i `TEST()`
- `boot.js`: start

## Bra att veta
- `index.html` i roten skickar bara vidare till `dist/index.html` (för GitHub Pages). Ändra inget där.
- Vagnen: skriv aldrig fasta x-mått för vagnen. Använd `LA` (kanter `x0`/`x1`, Roffes gräns `r0`/`r1`, grillen `GX`/`GW`), `ST`, `DISK`, `iVagn()`, `paGrill()` och `paMat()`. `VAGN[3]` är originalvagnen: ändra inte dess utseende. Alla vagnar ska ha Helldog-stil men gå att skilja åt direkt: 1 röd plywood, 2 mintgrön glassvagn med svart sprej, 3 klassisk röd och benvit, 4 svart med märket i färg. Testerna kan köras på en annan vagn med `window.VAGN0`.
- Såserna tar slut: `S.sas[k]` är `[portioner i flaskan, flaskor i reserv]`, `SAS` och `FLASKA` i `vagn.js`. De fylls aldrig på vid dagsavslutet, bara hos Grossen. `G.ket` är ett annat namn på `S.sas.ketchup[0]`. Är såsen slut tar `NEM.justera()` bort den från beställningen mot avdrag, så att ingen fastnar.
- Köpta tillbehör (`UPS`, `S.up`) ska alltid synas på vagnen: `upG` i `gfx.js`, plats per vagn i `upFlytta()`, synlighet i `upRita()`. Det som står på gatan ska också in i `NEM.vagnMatt()`.
- Händelser är generatorer. `yield 2` väntar två sekunder, `yield()=>x` väntar tills x är sant.
- `P.sp` växlar mellan `SP.roffe` och `SP.hund`. `P.beast` är sekunder kvar som hund.
- Roffes humör styrs av `humor()` i `gfx.js` (tålamod, `P.glad`, `P.sad`). Gester per humör ligger i `GST`, ansiktsuttryck i `EXPR`, poser i `pose3()`.
- Gasmasken: rätt serveringar höjer `G.heat`. På 100 kör `startHell()` 16 takter i 168 BPM (`hellTick`, `hellMusic`, `hellHit` i `main.js`, `dans()` och `gasmask()` i `gfx.js`). Alla händelser (`tick`) och klockan står stilla medan `G.hell>0`. Den börjar alltid med `hellFilm()` (`maskFilm()` i helskärm, varje gång). De sista `HU` sekunderna är efterspelet: `hellUt()` är sekunder in i det, `hellKvar()` går från 1 till 0 för ljus, eld och dans, och `hellSlut()` har ljud och repliker. Lägg inget som slutar tvärt i `endHell()`.
- I vagnen går Roffe med A/D (`gavagn()`), `CK[0]` är hans x. `ST` har platserna. Tangenter kräver att han står vid platsen (`har()`), klick och pekskärm går dit själv (`dit()`).
- Färdig mat: `G.warm` (max `WMAX` bitar, `take()`, 7/8). Raden `#klart` visar bild och antal av det som tagits upp från grillen. Det som ligger på grillen syns bara där. Man kan också klicka på köttet i vagnen (`klickMat()`). `bort()` (B) lägger tillbaka rent kött, annars slängs det.
- Filmscener: `film(lista, klar)` eller `yield*scen(lista)` i en händelse visas som bild i bild (`PIP`, `#pip`) medan spelet går vidare, och `klar` körs direkt. Bara `film(lista, klar, 1)` tar hela skärmen (kvällens slut, gasmasken); då är `mode` `"scen"` och spelet står stilla. Introt går inte att röra sig i och väntar vid `G.iz` .75 tills `window.ALLA` är satt (högst 30 s). Bilderna ritas av `R3.scen()` i `gfx.js` (`narbild()`, `filmbild()`) med samma ansikten och efterbehandling (`pm`) som spelet; bakgrunden är en bild av riktiga gatan (`gatbild()`, kameror och färgton i `FBG`). `G.sedd` är sett ikväll, `S.film` sett i det sparade spelet. Med `window.TEST` hoppas de över om inte `window.FILMTEST` är satt.
- `G.lag` är `"forhor"`, `"jakt"` eller `"gripen"` medan polisen har Roffe: kö, klocka och tålamod står stilla. `G.pvag` är satt från det att någon ringer tills polisen har åkt. `P.gomd` är gömstället han sitter i. Grips han slutar kvällen (`G.gripen`, `gripenFilm()`).
- `finger(n)` i `main.js` ger fingret med en eller två händer (G, J).
- Figurerna byggs på egna trådar vid start (`trad()` i `boot.js`). Trådarna får koden från `data.js` till markeringen sist i `figur.js`, så de filerna får inte röra sidan när de laddas. `R3.vanta` är de som inte är klara.
- Ilskan: tålamod noll (eller F under 35) startar `rage()`, där Roffe försöker lugna sig (`G.combo`, `r` är ilskan, tre träffar räddar honom, `lugnad()`). Annars `kokar()`: `G.kok` räknar ner `KOK` sekunder till vattentunnan (`TUNNA` i `draw.js`, `doppa()`, `G.dopp`). Hinner han inte: `helldog()`, i vagnen eller ute.
- `G.slakt` är satt medan hunden tar en kund: klocka, kö och tangenter står stilla. `tarKund()`: `SLUMP` är chansen att kunden äts direkt utan eld, aldrig två kvällar i rad (`S.slN`). Annars eld, och `brannKund()` avgör om kunden springer iväg brinnande eller blir kol. Köttet hamnar i `G.warm` (`hk:1`) och `S.stock`, `S.mk` räknar människobitar i lagret. Händelsefigurer (utan `TY`) överlever alltid. Eld och blod ritas av `slaktRita()` i `gfx.js`.
- Människornas utseende styrs av fälten i `SP`/`TY` i `data.js`: `b` mage, `ax` axelbredd, `sc` längd, `hk` framåtlutad hållning, `vila` vad händerna gör i vila (`ficka`, `hips`), `bx` byxor (`jeans`, `cargo`, `lapp`), `sk`/`skf` skor (`gympa`, `kanga`, `fin`) och färg, `lapp` armbågslappar, `ac` det de bär (`halsduk`, `handduk`, `vaska`, `ryggsack`, `kamera`, `bricka`, `kedja`, `lur`, `balte`, byggs i `tillbehor()`). Benen byggs en gång och speglas i `build()`.
- `sculpt()`: `ao` ger skuggning i veck, `par:1` ger även spegelbilden, `cell` är upplösningen. Halverad `cell` tar ungefär fyra gånger så lång tid att bygga, så mät starttiden (`window.ALLA`) efter ändringar.
- Figurerna är tecknade (svarta tuschlinjer, platta färger, hårda skuggor), ägaren vill inte ha tillbaka den mjuka lerytan. Ljuset delas i steg sist i `figur()` (`#include <envmap_fragment>`), huden går från varm dager till mörkbrun skugga. `rit` är sant för människor (`vat` över 0): inga ojämnheter eller stänk på dem. `malaAnsikte()` ritar hårda ytor (`yta()`) och penseldrag (`T()`), aldrig mjuka övergångar. `RITAD` i `sculpt.js` håller veck och skuggor i formen låga. Tuschlinjens bredd är `tj` i `pm`/`fiM`, i porträtten `R1`/`R2` i `portrait()`. Rita stilen, aldrig någon annans figurer.
- Upplösning på pekskärm: ungefär 0,95 miljoner bildpunkter i alla lägen (`resize()` i `gfx.js`), hälften om det går trögt (`tune()`). Bilden skalas mjukt (`.touch #g3`).
- Blad med `sheet(h,1)` får en stängknapp som alltid syns överst (`.topp`, `#clT`). I testmenyn väljer man flera saker och trycker Kör.
- Rutor och knappar har mjuka hörn: `--r` och `--r2` sist i CSS:en, `rr()` för det som ritas på duken. Lägg inte till skarpa hörn. Orden på grillen (dator) är små genomskinliga rutor med liten text: "vänd (Q)", "klar (W)", "bränns (E)". Raden `KLART` ska ha båda sorterna på telefon.
- Pekskärm: styrspaken `#spak` (längst ner i `main.js`) sätter `K.ax`/`K.ay`, `K.left` med flera och `K.shift` vid fullt utslag. I kaststriden blir svep hopp och duckning. Den syns av sig själv på pekskärm (`body.touch`) och är dold på dator. Valet i start- och pausmenyn (`spakByt()`) sparas under `sistaluckan.spak`, utanför spelet. Klassen `spak` på `body` visar den. Telefoner meddelar inte alltid att fingret släppt när ett element göms, så släpp aldrig bara på elementets egen `pointerup` (se `spakKoll()` och `allt()`).
- Pekskärmens upplägg: spaken i nedre högra hörnet i alla lägen, fingerknapparna (`#fbt`) strax ovanför den, knapparna till vänster om den, kartan nere till vänster ute. Kön står till vänster i bild: lägg inget där. Stående bild har egen kamera i vagnen (`port` i `draw()`), så att tre kunder och Roffe ryms. Knapparna är bara bilder (`lit()` i `renderCook()`), i stående läge fyra i bredd, i liggande en enda rad. Raden `#rad` ovanför har det färdiga köttet och beställningen som bilder (`lapp()`). Räkna bredder i procent av `#stage`, aldrig i `vw`: i liggande läge är sidan smalare än `100vw` i vissa webbläsare. `tests/mobil.py` kontrollerar att inget ligger över något annat.
- Köttet på grillen: på dator står orden (vänd, klar, bränns) vid varje bit, på pekskärm bara ett litet tecken på själva biten (`GI`). Tecknen tar inga tryck: `klickMat()` väljer närmaste bit, så att en bit aldrig skymmer en annan. `grillKn()` lägger dem, `upd()` ger text och tid.
- Frågor: `ask()` i `main.js` visas bara när Roffe är vid luckan eller intill den som frågar (`vidLuckan()`). Är han borta väntar kunden högst `BORTA` sekunder. De som inte står vid luckan står i `VAR_`.
- Klassen `full` är menyernas (hela skärmen, fast läge). Använd den aldrig på knappar.
- Pratbubblor: `bubblor()` och `BUB` i `ui.js`. Högst två åt gången på telefon, tre på dator. Medan en fråga är öppen (`G.ask`, klassen `fraga` på `body`) syns inga utom vrål (`lv` 5). `a.tyst` betyder att repliken inte visas mer. Viktig information får därför inte bara finnas i en bubbla.
- Saker i händerna: `HALL` i `gfx.js` säger för varje sak vilken hand (`gr` griper om, `ha` öppen, `kn` knuten), hur den ligger och om den bärs i båda händerna (`tva`). `sattSak()` lägger den efter handens vridning. En ny sak måste in i `HALL` och byggs i `sakH()` eller `sakG()`. Flytta aldrig en sak med fasta mått från armen.
- Pekskärm, överst: `#bStat` är en liten knapp som visar tålamodet när det är under 65 eller just fallit. Tryck ger klassen `info` på `body` (hela panelen och målet). `hudKort()` i `ui.js` visar kassa och hetta en stund när de ändras. Lägg inget nytt som alltid syns där.
- Ljud på iPhone: `ljudVag()` i `main.js` gör att spelet hörs även med ljudlös-reglaget på, och varje tryck väcker ljudet om det stannat. I bakgrunden pausas det.
- Bygg aldrig en figur mitt i spelet: en tar runt en sekund på telefon. `portrait()` ger null och `draw()` hoppar över den som inte är byggd (`R3.har(sp)`), och `valjKund()` väljer bara färdiga. På pekskärm (avgörs i `boot()`) är nätet glesare (`window.GROV`), kunderna byggs först, trådarna är högst tre och fotgängarna fyra (`ambient()`). En tråd som tystnar i 20 s startas om.
- Tom ketchupflaska: `G.sw` är tangenten 4 som hålls inne, `G.swA` ett tryck på knappen (byter klart själv). Händelser som väntar på spelaren måste ha en tidsgräns och ett tips i `toast()`: målrutan är gömd på telefon.
- `sculpt()` räknar bara på de former som ligger nära varje block (`nara_()`, listan `L` till `D()` och `col()`). Använd `hyp()`, aldrig `Math.hypot`, i kod som körs per punkt.
- Förloppsmätaren vid starten är `#ladd`, styrs av `ladd(n)` i `boot.js`. Dialogporträtten är `PS` pixlar breda och kameran följer huvudet (`portrait()` i `gfx.js`).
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
- Puben: måtten ligger i `draw.js` (`PB` huset, `PUBR` gångbara ytor norr om bakgatan, `PUBH` hinder, `DORRAR`). Flyttas en möbel ska den ändras både i `pubgfx.js` och `PUBH`, och platsen i `PLATS`. Insidan är samma värld, ingen egen scen: `PUB.inne(a)` säger om någon är där, `PUB.inU()` går 0-1 när fasaden fälls.
- Pubens gäster styrs av `PUB.tick()` längs fasta vägar, inte av `run()`. De har `a.pub` och `a.amb`. Vill något annat ta över en figur räcker det att sätta `a.gone` eller `G.slakt.c`, då släpper puben den.
- Nya lampor behövs inte vid puben: `ljus()` lånar vagnens fyra när Roffe är där, och `lampor` är listan för gatlyktorna i gränden och bakgatan. Lägg aldrig till fler ljuskällor, alla material räknar på dem.
- Trottoaren är `TRO` hög: `markH(X,Z)` i `draw.js` ger markens höjd. Allt som ställs på gatan ska stå på den, och ha ett skäl att stå där: mot fasad, kantsten eller kaj, aldrig ensamt i körbanan.
- Hunden håller på i `HUNDT` sekunder om han inte har tagit någon: `vild()` ute, `lurar()` i vagnen. Tar han någon slutar det direkt.
- Hinder på gatan: `HINDER` och `NEM.fri(X,Z)`. Nya fasta saker på gatan ska in där. `NEM.vag(a,b)` ger nästa punkt runt hindren.
- `S.night` är arbetsdagens nummer, `S.kap` kapitlet (1–4). Kapitlet går vidare vid dagsavslutet när målen i `KAPITEL` är klara, aldrig av att en dag går.
- Ändra aldrig `S.cash` direkt: `bokfor(kategori, belopp)`. Resultatet på dagsavslutet är kassan efter minus före.
- Ändra aldrig `c.irr` direkt: `reta(c, sak)`. Nya kunder i `TY` måste också in i `PSYK`. `G.gral` är kunden som grälar.
- Börje löser en konflikt en enda gång i spelet, i `borje1` i kapitel 3 (`vasten()`). Låt honom aldrig bjuda på mat någon annanstans, utom till Roffe i slutfilmen. `krister` är samma gäst utan Börje.
- Helskärmsnärbilder utan paus: `yield*narbilder(lista)`. En bild kan ha `x` som funktion av tiden, `cx` (kameran i sidled), `sitt`, `nod`, `torr` (inget regn) och `svart` (textskylt).
- Stora händelser ska respektera `andrum()`.
- Livestream: utan streamingmobil (`S.live.ag`) får inget om internet synas eller räknas. `viral(värde, sak)` och `chat(sak)` gör ingenting när det inte sänds, så de kan anropas fritt. Ge alltid `viral` en sak: samma sak ger mindre för varje gång. Ändra aldrig följare eller donationer någon annanstans än i `live.js`. Chatten får bara nämna den som synts. `mobil` är vanliga telefonen, `strom` streamingmobilen.
- Alla kast siktar på där Roffe är när saken lämnar handen (`sikta()`), även när han duckar. Kasta aldrig bredvid med flit och visa inget sikte: ägaren vill att den som står still alltid blir träffad.
- Kaststriden har bara tre val (A, D, S) och vanliga vinkeln. Tempen (`G.strid.temp`) går bara uppåt, och vid 100 tar `hunden()` över: Roffe svär (`SVOR`), blir hund där han står, och kunden blir kol. Lägg inte till något sätt att lugna sig där.
- En sak som kastas ska lämna lagret i `taKast()` och hamna rätt i `landat()`. Varje väntan i `kastare()` måste ha en tidsgräns.
- Kvällen slutar alltid med `endNight(typ)`, som avräknar en gång. Stänga i förtid: `stangDagen()` (håll F i vagnen).
- Rosa Panterns beteende följer kapitel (`S.kap`): 1 bara i bakgrunden, 2 sabotage och första stölden, 3 Börje i fokus (`skydd()` håller Rosa borta runt `borje1`), 4 och framåt allt, även kaststriden. Medan `n.strid` är satt styrs han av `pantKastare()` i `lucka.js`: rör inte `n.g` då. Han får aldrig dö eller bli kol.
- Testmenyn öppnas med tangenten ', eller på telefon med kaffefläcken i pausmenyn: tio tryck första gången, sedan ett (`sistaluckan.fl` i localStorage). Den är dold: nämn den aldrig i spelets text, menyer eller tangenttips.
- Räckvidd: man ska stå intill det man använder. Saker i `PL` har en låda `b` i världsmått och ett avstånd `r` på ungefär 40 till 50 (`avL()`). Roffe är 15 i radie. `tests/pub.py` kontrollerar att inget går att använda på håll.
- Klockan syns bara i Roffes telefon (`klockHtml()` i `ui.js`), aldrig på spelskärmen. Den visar klockslaget, inte en nedräkning. `dagKlocka()` varnar en timme och en kvart före stängning.
- Grossens lokal ligger i två av husen i `husG`: de är skal, och taken (`skal`) göms när `GRO.inU()` är över noll. `ljus()` i `pubgfx.js` har tre lägen: 0 vagnen, 1 puben, 2 Grossen.
- Burkar ger inga pengar på gatan, bara i automaten (`panta()`). Affischer får aldrig sitta intill vagnen.
- Spelet sparas i localStorage under `sistaluckan` vid dagens början, var trettionde spelminut när det är lugnt (`sparaDag()`), i pausmenyn och vid dagsavslutet. `sistaluckan.start` är dagens början, för "Börja om".

Systemen och deras kopplingar: `GAME_SYSTEMS.md`. Status och kända brister: `DEVELOPMENT_STATUS.md`. Nästa steg: `TODO.md`.
