# Kyrkbacken

Ett område man åker till med nattbussen från kuren vid torget (39 kr) eller med taxi från bakgatan (159 kr), eller går till på stigen från gården när man har hittat den. Kyrkan, kyrkogården, sjukhuset och församlingshemmet med soppköket, och nedanför backen **Kyrkbyn**: en hel liten by. Det är hit man går för att göra något annat än att sälja korv.

## Filer
| Fil | Vad |
|---|---|
| `src/kyrkbacken.js` | `KYB`: måtten, rummen, hindren. `iKB()` (Roffe är där), `iKBin()` (rummets namn), `friKB()` (var man får gå) |
| `src/kyrkfasad.js` | `FASADG()`: kyrkans framsida, västra muren, det man ser på långt håll, kyrkogården, gravljusen |
| `src/gravar.js`, `src/gravliv.js` | `GRAVAR`: en person per sten. `GRAVL`: det man gör på kyrkogården och vid fasaden (`GRAVK`, `PIHLT`, `FASL`) |
| `src/gravsteg.js` | `GRAVS`: hur kyrkogården förändras, ett steg per kapitel |
| `src/banksits.js` | `BNK`: bänkarna man kan sitta på, i alla rummen och ute |
| `src/sjukhus.js` | `SJUV`, `SJUKG()`, `SKADG()`: väntrummet, sal tre, blodcentralen |
| `src/byn.js` | `BY`: byns mått, marken, husen, stängslen, träden och var man får gå. `iBy()`. `byKarta()` är kartan över hela området |
| `src/bygge.js`, `src/bygfx.js`, `src/bygront.js` | verktygen (`BYGGSATS`), husen, vägarna och bäcken (`BYNG`), träden och blommorna (`BYGRONT`) |
| `src/byinne.js` | lanthandeln inuti (`HANDELG`), rummet `handel` |
| `src/djur.js`, `src/bydjurgfx.js`, `src/bydjur.js` | djurens former (`djurParts()`), hur de ritas och rör sig (`DJURG`), vad de gör (`BYDJ`, inställningar i `BYDK`) |
| `src/byliv.js` | `BYL`: folket i byn och det man gör där. Inställningar i `BYK`, texterna överst, läget i `S.by` |
| `src/tornet.js`, `src/torngfx.js` | jakttornet i skogen, utsikten, stegen som ska lagas, granarna och stigen (`TORNET`, `TORNK`, `SIKT`, `TORNG()`, `TORNU()`) |
| `src/kyrkgfx.js` | `KYRKG()`: hur det ser ut. Byggs första gången man åker dit, bakom svart skärm |
| `src/kyrkliv.js` | `KYBL`: allt man gör. `KYBK` inställningar, texterna överst, läget i `S.kb` |
| `tests/kyrkan.py` | resan, att allt går att nå, varje svar i varje samtal, sparningen och balansen |
| `tests/banksits.py` | varje plats på varje bänk, och mätt ur bilden att ingen svävar eller går genom ryggen |
| `tests/sjukhus.py` | väntrummet tolv kvällar, dörrarna, blodgivningen från nål till påse |
| `tests/gravsteg.py` | kyrkogården i alla fem stegen |
| `tests/byn.py` | byn, djuren, gravarna natt för natt, fasaden, jakttornet, stigen och sparningen |

Området ligger i samma värld som stan, långt österut (X över `KYB.gr`). `S.omr` säger var vagnen står: `"stad"` om man kom med bussen, `"skog"` om man gick från gården. `iSkog()` är alltid falskt medan Roffe är här, `skogS()` säger att vagnen är på gården. Rummen är egna platser ännu längre bort, med golv och två väggar.

## Resan
`KYBL.kanAka()` säger varför det inte går: kö, polis, sent på kvällen. Vagnen stängs. Medan Roffe är borta står stan stilla (`update()` kör bara `KYBL.tick()`, vädret och berusningen), men klockan går. Priset är kvällens försäljning. Sista bussen går av sig själv 32 minuter före stängning. Laddar man om hamnar man vid vagnen.

**Till fots** (`KYBL.fots()` och `hemFots()`): man går den långa stigen genom skogen själv, och det kostar inget. Vagnen står kvar på gården. Bussen tar honom inte hem då, och har han kommit med bussen leder stigen ingenstans: vagnen står i stan. Strax före stängning går han hem av sig själv och hamnar vid vagnen.

## Vad man gör
| Plats | Sak | Gräns |
|---|---|---|
| Kyrkan | Mässan 22.00, 23.30 och 01.00: predikan med fråga, psalmen där sista ordet saknas, nattvard, kollekt, fridshälsning | sex predikningar, värde de fem första gångerna |
| | Fridshälsningen: den som Roffe är mest osams med sitter bredvid | en försoning var fjärde dag |
| | Bön vid altaret: tio böner | två per dag, var och en en gång. De två själviska ger bara tålamod |
| | Bikten: tretton synder, bara sådant som har hänt på riktigt | varje synd en gång. Ånger, undanflykt eller skryt |
| | Botgöringen: fyra uppgifter från prästen | en åt gången |
| | Ljus, 5 kr | en gång per person |
| Kyrkogården | Gösta, den gamla chefen: tre besök på tre dagar, sedan ett val | en gång |
| | Tomma gravar efter dem Helldog har ätit | en gång per grav, högst fyra syns |
| | Rosa vid Ruts sten, från kapitel 4 och tredje besöket | en enda chans. Förlåten stjäl och slåss han mycket mer sällan |
| Soppköket | Ge mat ur vagnens lager, arbeta ett pass, ge bort en sak från vagnen | mat och pass en gång per dag, saker var fjärde dag och två räknas |
| Sjukhuset | Besöka dem Roffe satt eld på, lämna blod, vakan | blod var femte dag |

**Blodet** är vägen in till Satans besök på sjukhuset: första gången Satan är känd svimmar Roffe, dagen slutar med `endNight("inlagd")` och `HOSPITAL_ADMITTED` skickas.

**Sjukhuset** har tre delar med en korridor framför. Receptionen och väntrummet: sju personer från stan, olika varje kväll, med varsin skada och en kort historia, och minst åtta lediga stolar. Sal tre: den Roffe satt eld på, en tom säng och Evert vid fönstret. Blodcentralen: doktor Tandberg, som bara tar nattpass. En röd linje i golvet leder dit. När Roffe lämnar blod rinner det från armen genom slangen till påsen i takt med pulsen, doktorn lutar sig närmare och närmare och berömmer hur färskt det är, och till sist bär han påsen själv. Det Roffe har gett står på en egen hylla i kylskåpet. Vem doktorn påminner om sägs aldrig.

**Vakan** är den stora uppoffringen. Evert i sista sängen har ingen. Stannar Roffe är kvällens försäljning borta (`endNight("vaka")`). Säger han nej väntar Evert i fyra dagar, sedan är sängen tom. Han skrivs aldrig som ett skämt.

## Medkänslan
Handlingarna står i `MOR`: `massa`, `bon`, `bikt`, `bot`, `tantLjus`, `forlatit`, `forlatitRosa`, `soppGava`, `soppPass`, `gettUtrustning`, `gettBlod`, `besoktSjuk`, `storUppoffring`. Alla har tak. Ondska ges av `skrytBikt` (skryta i biktstolen, håna de döda) och `mankottSoppa`. Bikten tar aldrig bort ondska, och ingenting av det syns för spelaren.

Räknat i `tests/kyrkan.py` med en spelare som gör allt snällt i 14 dagar: 138 med ett enda besök, 265 med fyra hela kvällar där han också vakar hos Evert och förlåter Rosa, 300 med sju. Slut B kräver 250.

## Regler
- Inget från stan får finnas där: ingen polis, Rosa (utom vid graven), Satan eller Gubben som går omkring. Nya system i `update()` ska ligga i grenen för stan.
- Figurerna är folk ur `FOLK.person()` med `kb:1`. De skapas i `folkIn()` och tas bort när man byter rum. Prästen (`SP.prast`) byggs bakom svart skärm.
- Ett samtal är en generator i `borja(namn, kamera, generator)`. Den låser Roffe och släpper honom alltid efteråt. Varje fråga har en tidsgräns, och tystnad ska vara ett giltigt svar.
- Psalmerna och bönerna är egna. Skriv aldrig av riktiga.
- Inget högt får stå öster eller söder om något man ska se.

## Inte provat
Riktig telefon, ljudet (harmoniet, klockorna) och hur det känns över en hel kampanj.

## Trappan (session 14C)
Kyrkan har tre låga steg (`KYB.trappa`, höjden i `trappH()`). En kväll sitter Gubben där (`NERV.trappa()`).

## Taket ovanpå kyrkan
Ett hus på kyrkans tak, efter ägarens två bilder: grästak, faluröd och grå flagnad panel, gräddvitt räcke med svarvade pinnar, pump, snirklig lyktstolpe, gul brevlåda, tvättlina, byst, holk, gul sprucken skorsten, och ett grönt frukostbord med en grammofon på skorstenen bredvid. Koden: `src/taket.js` (`TAK`), `src/takgfx.js` (ute), `src/takinne.js` (inne). Test: `tests/taket.py`.

**Vägen dit.** Man kan inte gå dit själv första gången. Roffe hamnar där efter en minneslucka (`VAGEN_UPP`): någon drar upp honom med klockrepet. Nästa kväll börjar i sängen (`TAK.vakna()` från `start()`). Då låses dörren till tornet i kyrkan upp för gott (`S.tak.upp`). Innan dess är den låst, men det luktar nybakat bröd genom nyckelhålet.

**Vägen ner.** Huset (`loft`) → taket (`tak`) → luckan i tornet → klockrummet (`klock`) → urverket (`verk`) → en liten dörr vid västra väggen i kyrkan → nattbussen, som är gratis hem. Första gången sitter Gubben i urverket. Han säger att Roffe sov länge, frågar om han åt, och svarar inte på vem som bor där uppe. När Roffe kommer ut i kyrkan säger prästen att tornet har varit låst sedan 1974.

**Vem som bor där** får man aldrig veta. Det finns lappar på tre platser: tunnan vid sängen, frukostbordet och brevlådan (flaggan är uppe när det ligger en). En ny per plats och kväll, valda efter vad som hänt: om han åt, lämnade hälften, ställde mat i korgen eller skrev i brevlådan. Svaret på det han skrev kommer nästa kväll.

**Att göra:** äta (en gång per kväll, tar baksmällan om det är kvällen han vaknade), pumpa vatten, sätta på och av grammofonen (två egna låtar), titta ut över stan, ställa mat i korgen, lägga sig en stund, sitta vid elden, vända på en tavla per kväll, titta på hyllan med ensamma skor, ringa i klockan. Inget ger pengar eller moral, bara tålamod och lite nykterhet. Klockan går som på resten av Kyrkbacken, och sista bussen gäller.

**Det som ändras mellan besöken** (`TAK.har()`, besök nummer `S.tak.ggr`): 2 luvan på bysten, Roffes tröja på tvättlinan, en sko till på hyllan, en servett från vagnen om han ätit. 3 en tallrik och en låda till, tofflor vid sängen, en fågel i holken om han lämnat mat. 4 en krok med hans namn. 5 en kudde på stolen.

**Tekniken.** Ingenting byggs vid starten: `R3.tak()` kör `TAKG` och `TAKI` bakom svart första gången. Taket räknas som ute (`iKBtak()` är falskt), så regn, väder och dagsljus syns där. Bygden långt där nere är en målad karta 470 enheter under taket, i en fjärdedels skala, med dimma emellan och nattbussens två ljus som kör på vägen. Stadens silhuett syns bara i filmbilden.

# Kyrkan utifrån
Kyrkan är lika stor som taket ovanpå: 1100 bred, 560 djup och `KYB.kh` (640) hög. Står man framför den går murarna och tornet ut ur bilden. **Inget tak syns någonsin från marken.** Det som finns där uppe (huset, det övre tornet, skorstenen) ligger i en egen grupp, `FAS.FJ`, och visas bara från jakttornet och i filmen när man kommer till byn. Så förblir det en hemlighet för den som inte har varit där.

Framsidan från vänster: hörntornet med klockan som går rätt, årtalet 1623 och en runsten, vapenhuset med fyra valv i två färger och en relief över dörren, porten med smide, ett blyinfattat fönster, tre helgon i nischer (ett är lånat sedan 1971), en gammal kalkmålning, ett fönster till och solvisaren. Allt går att titta på (`FASL`). Vattenkastarna är hundar.

# Kyrkogården
Den förändras ett steg per kapitel (`gravsteg.js`), utan att någon förklarar det:

| Kapitel | Hur det ser ut | Att göra |
|---|---|---|
| 1 | bortglömd: högt gräs, murgröna, löv, lyktan blinkar | dra undan grenen på gången |
| 2 | halva är krattad, löven ligger i högar | hoppa i en lövhög |
| 3 | skött: klippt häck, vita stenar, två marschaller | ta en kölapp |
| 4 | etapp två på andra sidan muren, svarta stenar med lappen RESERVERAD | läs på skylten |
| 5 | full: etapp två klar, marschaller längs gången, monumentet | titta på monumentet |

Trettio gravar, och ingen är den andra lik: eget namn, egna år, egen text, egen form, och något Roffe säger om just den (`GRAVAR`). Gösta, Evert, Rut och de tomma gravarna har kvar sina platser.

| Sak | Vad som händer | Gräns |
|---|---|---|
| Läs en sten | texten och Roffes ord | hur ofta som helst |
| Tänd ett ljus, 5 kr | ljuset brinner resten av natten | ett per sten och natt |
| Alla trettio | hela kyrkogården lyser. Ingen ser det | en gång. Ger `tantLjus`, som har sitt vanliga tak |
| Pihls klocka | han var rädd att vakna där nere. Någon ringer. En lapp kommer upp ur röret: han vill ha en kokt med bröd | tre nätter, en sak per natt, ur vagnens lager |
| Stina Falls sten | lutar. Räta upp den, så lutar den åt andra hållet nästa natt | tre nätter, sedan säger hon ifrån |
| Den öppna graven | gräv med Verner i tre nätter. Är man klar för natten kan man titta ner. Då ramlar man ner | |
| Stenen på fjärde natten | ”ROLF. KÖN SLUTAR HÄR.” Beställd och betald av en herre i svart kostym | en gång |

# Kyrkbyn
Efter ägarens bild: tre röda gårdar med vita farstukvistar och staket, en gul lanthandel med randig markis, folkskolan med klocka och flagga, loge, ladugård, hönshus, två torp med grönsaksland och tvättlina, ett dass, ett hus som är till salu, prästgården, hus uppe på kullen, brunnen mitt i byn, en bäck med två träbroar, hagen, hässjorna och äppelträden. Grusvägen är samma väg som går upp till kyrkan.

**Djuren** (`BYDJ`): fyra kor i hagen, hästen Balder vid hölasset, hästen Pärla med mjölkkärran som går sin runda runt byn, sju höns och en tupp. De har sina egna dagar: betar, tittar, lägger sig på natten. Kärran stannar för Roffe. Inget djur kan skadas, och hunden finns inte här.

**Folket** (`BYPRAT`, figurerna i `BYL.FO`): Bror på bänken, Hedvig vid linan, Evald som är bonde, Oskar på kärran, Holger som städar skolan som stängde 1974, Signe i syrenbersån, Elsa i handeln och Verner som gräver gravarna. De är figurer som redan fanns, i egna kläder. Bara vuxna bor här.

| Sak | Vad |
|---|---|
| Brunnen | veva upp vatten, drick det eller bär det till Hedvigs land |
| Hönorna | tre rymmer varje dag. Fånga dem, bär hem dem en i taget. Evald betalar med korv |
| Korna | locka, klia, mjölka i lugn takt. Går det för fort sparkar hon |
| Hästarna | klappa, eller ge dem äpplet eller moroten man har plockat |
| Mjölkkärran | åk med hela varvet, på dagen |
| Kaffe hos Signe | sju sorter. Efter det hälsar byn på ett annat sätt |
| Hässjorna, hölasset | hjälp till, eller lägg dig en stund |
| Skolklockan, bron, äppelträdet, dasset, huset till salu | |
| Lanthandeln | öppen på dagen: såser, bröd och kola. På natten står en låda och en burk utanför |

Inget där ger pengar, och samtalen ändrar varken moral eller något annat. Handeln är dyrare än Grossen.

# Jakttornet och stigen
Tornet står i skogen vid gården, mellan spången och rejvet. Stegen går att klättra på riktigt (`P.gor` med `k:"torn"`). Där uppe är `mode` `"torn"`: spelet står stilla och bara `TORNET.tick()` går.

**Man ser sig om själv** med A, D, W och S eller musen, kisar med mellanslag och klättrar ner med E. Det man ser är den riktiga gården med de fem fåren, den riktiga stugan med sin rök, rejvet om det är natt, och den riktiga byn med kyrkan och huset på taket. Bara träden är lägre än i verkligheten, och byn flyttas dit medan man tittar (`BYPL`). Nio saker går att få syn på (`SIKT`), och var och en har något mer för den som kisar.

**Stegen** är trasig. Första gången går den av under honom. Då behövs fyra pinnar (timmerboden vid skogens andra öppning), spik (sjöboden) och en hammare (Arne lånar ut den mot en korv med bröd). Tre slag per pinne. Slår man för fort träffar man tummen.

**Stigen**: när blicken vilar på byn första gången följer den stigen hem, från byns södra grind genom tre svängar till granarna strax norr om tornet. `S.by.stig` blir 1 och stigen syns på kartan. Innan dess syns den inte alls, och där finns inget att trycka på. Granarna är lösa: någon har ställt dit dem. Roffe drar undan dem (2) och går den långa vägen norrut, förbi tre målade skyltar och en älg, till grinden mot Kyrkbyn.

**Mellan byn och kyrkan** står likadana granar på vägen. De går bara att dra undan från byns håll (`S.by.oppen`). Tills dess ser den som kommer med bussen bara skog väster om församlingshemmet. Därefter kan man gå mellan dem åt båda håll.

**Yxan**: granarna är för tunga för händerna. Roffe försöker, och får veta att det sitter en yxa i en huggkubbe någonstans i byn. Den sitter vid brunnen och lossnar på tredje rycket, men är slö. Slipstenen står utanför logen. Sedan hugger han undan de sex granarna en i taget och yxan hamnar i kubben igen. `S.by.yxa`: 0 inget, 1 vet, 2 slö, 3 vass. Man kan hitta kubben först också.

## Huset vid bäcken: "Allt i huset ingår"
Filer: `src/byhus.js` (`HUSET`, `HUSK`), `src/byhusgfx.js` (rummet `hus`), `tests/huset.py`. Läget i `S.hus`.

1. **Numret på skylten.** Inget pris står där. Roffe ringer, och en röst säger 6 000 kr. Allt i huset ingår.
2. **Tre svar.** Bror, Hedvig och Signe vet vem som bodde där, och alla säger olika (`HUSH`).
3. **Dörren.** Två brädor, spikade från insidan. Den tredje gången går dörren upp av sig själv. Inne är det dukat för en och soppan är varm.
4. **Kontraktet.** Sex rader (`HUSR`). Man får stryka en. "Priset avser huset. Bordet hyrs." är den som kostar något: 40 kr per måltid, tills någon annan i huset säger upp den efter tre kvitton.
5. **Betala**, 500 eller 1 000 kr åt gången eller allt på en gång.
6. **Laga.** Brädorna från fönstren lagar taket, ved huggs vid brunnen med yxan, skorstenen sotas och spisen tänds.
7. **Vems blir det?**

| Val | Vad som händer |
|---|---|
| Jag | Bord med mat en gång om dagen, vila en gång om dagen, sova till nästa dag (`S.sov` 3, vagnen står kvar). En ny liten sak för varje besök (`HUSB`) |
| Rosa Pantern | Går bara om han är förlåten (`S.kb.rosa` 1). Han är hemma på natten, pratar (`HUSP`) och lägger något stulet på trappan varannan dag (`HUSG`) |
| Ingen | Skylten tas ner. Natten efter står där en ny: "INTE TILL SALU. Tack." Dörren går bara att knacka på |

Kammaren står på glänt och det är svart där inne. Den som är där svarar på knackningar, andas och dukar. Mer än så får ingen veta.

## Regler för byn och tornet
- Mått och hinder i `BY`, aldrig egna siffror någon annanstans. En ny sak som står på marken ska in med `BY.sma()` eller i `BY.H_`.
- Allt högt byggs med `tona:1`, så att det löses upp när det står mellan kameran och Roffe.
- `skiva()` i `kyrkfasad.js` vänder själv en kontur som går åt fel håll. En yta som går att se igenom är nästan alltid vänd åt fel håll.
- Utsikten får bara röra sådant som `satt()` i `torngfx.js` ställer tillbaka.
- Vem som bor på taket besvaras inte här heller. Uppifrån tornet syns bara att det lyser.
- Ferm finns i byn bara på skylten vid huset till salu, i luren när man ringer numret på den, på husets papper och på räkningen för stenen.

## Inte provat
Riktig telefon och riktigt grafikkort, och musiken med öronen. Utsikten byggs första gången man kommer upp (knappt tre sekunder i testmiljön, bakom svart).
