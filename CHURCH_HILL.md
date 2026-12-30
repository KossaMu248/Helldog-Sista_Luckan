# Kyrkbacken

Ett område man åker till med nattbussen från kuren vid torget (39 kr, från arbetsdag 2). Kyrkan, kyrkogården, sjukhuset och församlingshemmet med soppköket. Det är hit man går för att göra något annat än att sälja korv.

## Filer
| Fil | Vad |
|---|---|
| `src/kyrkbacken.js` | `KYB`: måtten, rummen, hindren. `iKB()` (Roffe är där), `iKBin()` (rummets namn), `friKB()` (var man får gå) |
| `src/kyrkgfx.js` | `KYRKG()`: hur det ser ut. Byggs första gången man åker dit, bakom svart skärm |
| `src/kyrkliv.js` | `KYBL`: allt man gör. `KYBK` inställningar, texterna överst, läget i `S.kb` |
| `tests/kyrkan.py` | resan, att allt går att nå, varje svar i varje samtal, sparningen och balansen |

Området ligger i samma värld som stan, långt österut (X över 8000). `S.omr` är fortfarande `"stad"`. Rummen är egna platser ännu längre bort, med golv och två väggar.

## Resan
`KYBL.kanAka()` säger varför det inte går: kö, polis, sent på kvällen. Vagnen stängs. Medan Roffe är borta står stan stilla (`update()` kör bara `KYBL.tick()`, vädret och berusningen), men klockan går. Priset är kvällens försäljning. Sista bussen går av sig själv 32 minuter före stängning. Laddar man om hamnar man vid vagnen.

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
