# Slut A: Sista beställningen

Ondskan har vunnit, men ingen blir ett monster. Roffe är människa hela vägen, i sin vanliga svarta tröja, och rasande: rött ansikte och ånga ur öronen. Bilden är i färg.

**Öppningen** (`A1`): en hop står framför vagnen (`SLHOP`, sexton personer, nio på pekskärm) och säger åt honom att lugna sig, en efter en och sedan i kör. För varje gång svarar han att han är lugn, och är lite rödare. Röken ur öronen kommer först när han har fått fram geväret. Han tar fram Bettan och skjuter rakt in i hopen, nio skott. Kropparna, lemmarna och blodet ligger kvar på samma ställen när man börjar spela, efter omladdning och efter resan till gården.

**Gamla Bettan** är ett gammalt slitet pumphagelgevär under disken. Hon träffar hus, skyltar, saker och folk. Pekar man på någon är det den som träffas (`pekad()`, räknat på skärmen från fötter till huvud), annars den han är vänd mot. Djur kan aldrig träffas, och hos Styggen gäller inget av det.

## Blodbadet (`src/blodbad.js`)
| Avstånd | Vad som händer |
|---|---|
| Riktigt nära | ibland sprängs hela kroppen, annars slungas den iväg |
| Nära | en eller två lemmar eller huvudet lossnar, kroppen flyger. Var den landar räknas ut i förväg (`BB.dod`), så att ingen hamnar i en vägg eller en bil |
| Långt bort | ofta bara sårad: ner på knä, ber för sig, och kan avrättas (Mellanslag intill). Annars dör han av sig själv efter 9 till 14 sekunder |

Lösa delar rullar, blöder och går att sparka på. Blod landar på gatan och på husväggar, och Roffe får blodiga fotspår. Den första avrättningen och sedan var tredje är en film. Taken står i `BBK`.

**Avrättningarna.** Rosa, Kent, Lena, Micke, Maggan, Benny och Börje har var sin film med ett val: Avrätta eller Låt gå. Den som skjutits ligger kvar (`E.avrattade`). Satan går att skjuta på, men det biter inte. Alla går till på olika sätt (`stil` i `AVR()`, sätten i `AVRS`): `mark` Rosa, `flykt` Kent, `roffe` Lena, `tva` Micke, `sitter` Maggan, `tippar` Benny, `langt` Börje. Vanligt folk får sex sätt i tur och ordning (`XR_()`). Den som blir skjuten ska synas i bild tills den ligger still.

**Genom stan.** Tar man bilen till gården kör den genom hela gatan med Roffe i takluckan och Satan bredvid (`bilTick()`). Inne i bilen sitter han i framsätet och pratar, olika för varje resa (`SLRESA`). Den kör på folk, Upp och Ner byter fil, och E hoppar över.

## Vad man gör
| Var | Vad |
|---|---|
| Stan | Kebabkompaniet, Kommunens hus och Sista Utvägen måste falla. Grossen, Nätkaféet, Sista rundan, gränden och vagnen går också att ha sönder |
| Möten | utspridda i stan (`MOTE`): Rosa längst bort på gatan, Kent bland pappren, Lena vid taxin, Micke bakom husen, Maggan på kajen, Börje på bänken sist. De ropar när man kommer nära. Satan har ingen egen plats, han dyker upp där Roffe är, en stund efteråt (`satan()`) |
| Gården | fyra av fem saker som inte hör hemma där: hans eget köksbord med annonsen och varmt kaffe, en brevlåda full av räkningar, rösterna i timmerboden, luckan där han ser sig själv jobba, klockan i skogen. Och Styggens stuga. Gården är tom på folk med flit: den är Roffes eget ställe i huvudet, inte en plats andra kommer till. Han säger det när han kommer dit, och Satan frågar om det i bilen |
| Sist | vagnen. Någon står redan bakom disken |

Ingenting förklaras. Det kan ha hänt, vara ett minne eller något annat.

## Husen
Skadan i `E.environmentDamage` går 0 till 100: hel, skadad (20), svårt skadad (50), på väg (80), rasad (100). Bilden görs av `husRita()`, rutor och hål av `brott()`, resterna av `ruin()` med skylten kvar. Rasmassorna (`SLA.RAS`) går att gå runt men inte igenom. De tre stora får en egen film. Från 20 brinner det, vid 50 smäller det och vid 100 exploderar huset (`SLUT.bom()`, bilden i `bomRita()`, elden i `brand()`). Bilvraken (`SLA.VRAK`) går att spränga.

**Elden.** Intill ett hus står det "Tänd på" (E): Roffe kastar en flaska (`kastaF()`, `flaskT()`). Skott som ger 20 i skada tänder också. Sedan brinner det av sig självt (`brinn()`, `SLK.A.brand` per sekund, ungefär 25 sekunder) tills huset faller, även om han går därifrån. Filmen visas bara om han står i närheten. Lågorna, glöden och raset ligger i `src/elden.js` (`ELDG()`): en instansierad yta med egen shader i platta färgsteg, inga nya lampor. Fasaden delas i block som lossnar uppifrån. Skala aldrig ihop ett hus.

Lågorna, röken, eldklotet och fasadens bitar är former från Blender (`verktyg/blender/mask.py`). En bred eld är flera tungor bredvid varandra. Bitarna faller, landar platt i ett moln av damm, och några ligger kvar i högen (`hog()`).

## Ljudet
Inget regn och ingen vind. Musiken görs i `SLA.ljud()` i fyra lägen: stan, bilen, slutstriden och gården. I stan driver skotten upp den (`F.het`) och den sjunker till en puls när det är lugnt.

## Han bakom disken
`SLA.boss()`: samma figur, kläder och gevär som Roffe (`SP.roffe`). Man kan bara träffa när `SLA.oppen()` är sann. Fem ronder (`ROND`), var och en med ny plats och eget sätt:
1. Han siktar, man flyttar sig, och skjuter när han laddar om.
2. Tre likadana. Den som är röd i ansiktet är rätt, de andra blir rök.
3. Han kastar gasoltuber. Skuggan visar var de landar.
4. Han försvinner och dyker upp bakom. Skjut först.
5. Han skjuter inte. Det man gör med honom känns i båda.

Det han säger hämtas ur det som verkligen hänt (`slMinne()`). Hittar spelaren inte mönstret tar ronden slut av sig själv efter `rondTid` sekunder.

Sedan sitter en man på en kartong och äter korv. "Blev det bättre nu, Roffe?" Han får inte namnges.

## Gården i slut A
Gården är något Roffe har i huvudet. I den gamla luckan (`AL4`) ser han sig själv servera. Den andre säger "Och du?". Roffe skjuter tre gånger, den andre svarar "Du missar alltid dig själv", och sedan är luckan tom. Han skakar av sig det, vet att den har varit tom i trettio år och kan inte säga hur han vet det. Raderna på gården (`PLR`) byts mot `PLR2` efteråt. Boken och gästboken hos Styggen: `STYGGENS_STUGA.md`. På avdelningen hänger ett inramat tryck av gläntan. Ingen kommenterar det.

## Avdelning 7B

Båda sluten börjar i svart. Någon ropar "Roffe? … Hallå? … Roffe?" med eko, först långt borta och dovt, sedan allt närmare. Det är sköterskan, men det står inget namn. Ekot hänger kvar in i första bilden av rummet.
Rakt klipp, ingen musik. Roffe håller en hoprullad tidning som han höll geväret. Mannen i kostym står i dörren och är borta när någon går förbi.

Inställningar: `SLK.A`. Möjliga ändringar: hur mycket som krävs (`kvarStad`, `kvarLand`, `minnen`), hur många skott ett hus tål (`skada`).

**Bilen.** Luckan i taket åker upp, sedan reser sig Roffe ur den (`F.bilT`). Bara han står där: Satan sitter inne i bilen och hörs. När färden genom stan är slut visas ingen film av bilen i stan igen (`SLUT.res(o,vagn,1)`), de är redan ute i skogen.

**Vägvisaren.** Det som är kvar att göra lyser i världen: en ring och en ljuspelare, och en lysande ruta på husens fasad (`malRita()` i `slutgfx.js`, listan från `malen()`). Det närmaste lyser starkast. Är det utanför bild visar en liten lapp i kanten åt vilket håll (`kantR()` i `sluten.js`). Inga pilar på marken och ingen text mitt i bilden: ägaren tyckte att det låg över allt. Samma i slut B.

**Slutet på filmen.** Efter "Blev det bättre nu, Roffe?" försvinner Bettan ur händerna, han sätter sig vid vagnen medan stan brinner ut, och bilden slocknar långsamt innan sjukhuset.

## Siktet och avrättningarna
Musen styr siktet (`sikte.js`): rött på den som går att träffa, blått på någon Roffe känner (då blir det ett möte), matt om det är för långt. Huvud, mage, armar och ben är olika träffar (`BB.traffa`, `prick()`). Utan mus väljer spelet själv den han är vänd mot.
En avrättning är en lista med skott (`avratt.js`). Varje skott är en bild med ljud, och kameran räknar själv ut att båda får plats.

## Hemresan (1 januari 2027)
Första gången de kör från gården till stan står klockan i bilen på 6:66 och en egen låt går igång (`hogvag.js`, `HOGV`): ägarens egen inspelning, först genom bilradion och sedan för full hals, klippt med `verktyg/ljud/billat.py`, 116 slag i minuten, som spelar vidare 95 sekunder i stan (`F.latT`). Båda gungar med huvudet i takt (`bang()`). Han heter Ferm hela vägen.
