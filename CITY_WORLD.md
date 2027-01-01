# Staden

En kort karta över var saker finns. Måtten ligger i `src/draw.js`.

- **Gatan**: vagnen, trottoaren, kajen med tre bänkar (`BANKAR`), Kebabkompaniet, Grossen, Nätkafé (öster om Grossen), fontänen (`PLATSER.brunn`, `kajen.js`), pantautomaten. Vattentunnan (`TUNNA`) står i nischen i gränden i stan och vid lyktan på gården. Längs kajen står blomsterlådor, ett ankare, livbojar och låga lyktor (`KAJD`). Portarna i husen går att öppna för folket (`PORTAR`, bladen ritas i `gatgfx.js`).
- **Bakgatan** (`BAK`): Sista Utvägen, uteserveringen, taxiplatsen.
- **Gränderna** (`GRAND`): vägarna mellan dem.
- **Hinder**: `HINDER` i `nemesis.js`. Bänkarna räknas in därifrån.
- **Vilka som är ute**: `STREET_LIFE_SYSTEM.md`. **Det som händer**: `AMBIENT_INCIDENTS.md`. **Puben**: `NIGHTLIFE_SYSTEM.md`.
- **Gården, skogen och Styggens stuga** hör inte till staden. Inget av folket går dit.

## Gatans längd och stadens utkant
Gatan går från `GA0` till `GA1` (`draw.js`), 320 enheter längre åt varje håll än från början. Gårdens ände (`GS0`) är oberoende av den. Bortom avspärrningarna stänger två husrader gatan, och längre bort ligger andra stranden och taken bakom husen som tecknade bilder (`plan()` i `gfx.js`), så att filmerna aldrig visar svart tomrum. Lösa högar av lådor, backar och stolar finns inte: gatan ska gå att gå på.

## Den nya delen i öster (29 december 2026)
Gatan går nu till X 3450 i stället för 1880 (`OST` = 1570), ungefär 45 procent längre. I ordning österut från gränden vid garaget: ett hus, Grossen, två hus, Tvättomaten, busskuren med kaffeautomaten, en ny gränd, Bio Mörkret, torget, Hotell Kajen och två hus till. Bakgatan går hela vägen bakom.
- **Torget** (`TORG`, X 2800 till 3280): statyn av den som väntade på sin tur, fyra kala träd, två bänkar och en stängd tidningskiosk. Det är öppet ut mot bakgatan. Husen fälls som i gränderna när Roffe är där uppe, men torget räknas inte som skugga: där syns allt.
- **Kajen**: M/S Sista Turen ligger förtöjd med avspärrad landgång. Den är låg så att den aldrig skymmer gatan.
- **Att göra** (`TORGPL`): läsa på statyn, köpa automatkaffe (10 kr, lugnar), läsa busstidtabellen (rätt klockslag), se kvällens film (byts varje dag), titta in i tvättomaten, ringa på hotellets nattklocka, läsa löpsedlarna (byts med det som hänt) och läsa om färjan.
- **Folket**: lika många som förut, men de rör sig runt Roffe var han än är (`FOLK.bredd()`, `vX()`, `oX()`). Sällskapen har fyra mötesplatser till och väljer dem som ligger nära.
- **Bilarna** kommer alltid utifrån bilden, också när Roffe står längst österut.
- Gården är orörd. Inga nya ljuskällor.

Test: `python3 tests/torget.py`.

## Fria dörrar (30 december 2026)
Inget står längre framför en port. Containrarna och bajamajan (`KONT`, `KONTZ`, `BAJA`) står sedan den 1 januari vid kajen: den vänstra containern och bajamajan hör till vägarbetet längst i väster (`BYGGE`), papperskorgen till 778 (`KORG`), affischpelaren till 1432, bänken till 895 och busskuren till 2140. Sju lyktor har flyttat upp till femtio enheter i sidled. `tests/dorrar.py` går ut genom varje port och följer folk på trottoaren.

## Mer plats (30 december 2026)
- Kajen ligger 150 enheter längre ut (`KAJ`), så att ytan framför vagnen är ungefär 40 procent djupare. Bänkarna på kajen, ekan, bajamajan, kikaren och färjan följde med.
- **Grossen** ligger nu på andra sidan gränden, X 1440 till 1740 (`GDX`). **Kommunens hus** ligger längst i väster, X -1600 till -1370 (`KDX`), med anslagstavlan bredvid.
- **Garaget** (`GARAGE`, X 890 till 1130): öppet, med DeSoton till salu. När den är köpt står bilen vid vagnen och garaget är tomt.
- Den parkerade taxin vid vagnen är borta. Taxi finns bara vid taxiplatsen på bakgatan.
- Folk väjer i god tid för varandra (`undvik()` i `main.js`), alltid åt samma håll.
- Man pratar på längre håll än förut, och kan klicka eller trycka på någon (`klick.js`).

Test: `python3 tests/klick.py` och `python3 tests/bil.py`.

## Gatans ändar och taken (1 januari 2027)
- I väster går gatan in i **Kornhamnstunneln** under en viadukt, X -1985. Alla bilar försvinner där. I öster fälls husen undan när Roffe är nära, och marken fortsätter bortom den gamla kanten.
- `nattstad.js` är hela staden sedd uppifrån på natten: vatten, broar, fönster, gatlyktor. Den finns bara som filmrum.
- Alla hus man kan gå in i har tak och fyra väggar i närbilderna (`innetak.js`). Det snöar och regnar aldrig i dem (`inomhus()`).
