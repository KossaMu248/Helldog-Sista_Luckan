# Slut B: Kärlek med bröd

Samma kväll, samma kund, samma replik. Den här gången svarar Roffe "Du har helt rätt". Tröjan blir vit med märket HEAVENDOG, och ögonen blir stora. Han är fortfarande Roffe. Vingar och gloria kommer inte förrän i uppstigningen.

## Gör alla lyckliga
Allt är gratis. Knappen bjuder på korv, E kramar, hjälper, dansar, pyntar och kör vagnen.

| Sort | Hur |
|---|---|
| vanlig | en korv |
| ledsen | en kram först, sedan korv |
| bär på något | hjälp att bära, sedan korv |
| dansar | dansa med hen |
| sur | "Jag vill inte ha någon jävla korv." Det slutar med att hen gråter |

Lyckan är inte omtanken i moralen och rör den aldrig. Den räknas fram ur vad som är gjort (`SLB.lyck`): en gång per person, plats och möte. Stan ger högst 62 och gården högst 38, så båda behövs, men allt behövs inte. Det går inte att tjata sig till mer.

| Lycka | Det som händer |
|---|---|
| 10 | Blommor överallt |
| 25 | Alla är vänner |
| 40 | Staden vaknar: husen gungar i takt |
| 55 | Kärleken sprider sig: moln och regnbåge |
| 70 | Total lycka: tåget följer efter Roffe |
| 85 | Överväldigande glädje |
| 100 | gå till vagnen |

17 platser kan pyntas (`PLAT`, utseendet i `PYNT`). Sju möten: Benny, Rosa, Kent, Micke, Lena, Börje och Satan. Fåren får en klapp men ingen korv.

**Vagnen** kör man från sin plats bakom disken. Alla flyttar sig för den. Kör den ut ur bild för att komma till den andra kartan.

**Blommorna** växer där Roffe går och där vagnen kör, högst `SLK.B.blom`/2 per karta (de äldsta försvinner). De är ritade i ett svep per sort. Aldrig hos Styggen, inomhus, i väggar eller på bilen.

## Uppstigningen och Avdelning 7B
Bara vid 100 och bara vid vagnen i stan. Vingarna fälls ut, en jättelik korv lyser på himlen, och mitt i ansiktet klipper det rakt till rummet: samma rum, stol och kameror som i A, men han delar ut servetter. På väggen sitter en kritteckning av vagnen. Patienterna är lugna och värdiga, och ingen säger vad någon har.

Med minskade rörelser gungar inte husen, färgerna står stilla och ögonen snurrar inte. Inget blinkar i något läge.

Inställningar: `SLK.B`.

Himlen i filmerna ligger i `himmel.js`: blå och rosa med strålar, tuschade moln och regnbåge. Den följer `VU.fin.y`, och stadens mörka utkant göms när den är över 0,4.

## När korgen är tom
Ljuset som visar vägen går till vagnen, inte till nästa gäst, tills korgen är fylld. Den fylls av sig själv när man står vid vagnen.

## Det som lever (1 januari 2027)
- **Vagnen** är ommålad hela slutet (`syn().vit`): vit kropp, pastellmarkis med blommor (`vagnB()`), GRATIS-skylten sitter på den gamla menytavlan. Den gungar en enhet, inte mer (`Y` i `syn()`), och kör i stan på Z 178 så att den går fri från Bennys däck.
- **Bilen** (`bilLiv()` i `slutgfx.js`): samma bil, lacken omräknad till pastell, HEAVENDOG på sidorna och två ögon på framskärmarna som följer Roffe. Tar han bilen visar resan bilen (`SLRESA(...,2)`).
- **Gömställena** i stan (`gomLiv()`): containern har väggar, botten och innehåll i slut B, ögonen sitter i plåten och blinkar. Båten guppar långsamt. `gomDod()` återställer. På gården lever höskrindorna, höstacken och utedassen (`gomLand()`): ögonen sitter i höet och på dörren.
- **Skyltarna på gården** sitter 125 högre än i stan: lägre skymmer de.
- **Leendet** ritas i ansiktet (`mun` under noll i `figur.js`), aldrig som en egen lapp framför.
- **Rummet**: teckningen måste hänga framför väggen (z över -79,5), och sköterskan är utanför bild när Roffe är i närbild.
