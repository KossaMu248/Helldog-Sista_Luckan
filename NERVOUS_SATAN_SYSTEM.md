# Han börjar bli nervös (session 14C)

Ju mer godhet Roffe samlar, desto oroligare blir Satan. Gubben gör som han alltid gjort. Allt ligger i `src/nervos.js`: inställningar i `NERK`, minnet i `S.nerv`.

## Regler som inte får brytas
- Inget tredje värde. Steget räknas alltid ur `S.moral.compassion` med `NERV.niv()`. Vid absolut ondska är det noll.
- Ingenting förklaras för spelaren: inga siffror, inga rutor, inga meddelanden om blommor, inget i hjälptexten.
- Gubben kallas aldrig gud eller ängel. Vem Satan ringer får ingen veta.
- Moral ändras bara av kontrakt, genom `kJa()`. Att sitta, lyssna, vägra eller avvisa kostar och ger ingenting.
- Blommor, Satan och Gubben är aldrig på Styggens tomt. Roffes figur ändras aldrig: tröjan, ögonen och vingarna hör till slut B.

## Stegen (`NERK.steg`, `NERK.gang`)
| Steg | Godhet | Fart | Nytt |
|---|---|---|---|
| 0 | 0–49 | 1,00 | som förut |
| 1 | 50 | 1,10 | undrar om gratis mat, En kväll utan idioter, Fullt hus |
| 2 | 100 | 1,25 | frågar om Gubben, syns på håll, En ren start, Folkets favorit, Glöm det där |
| 3 | 150 | 1,45 | ifrågasätter affärsmodellen, kyrktrappan |
| 4 | 200 | 1,70 | sätter sig vid vagnen, övergångsstället, telefonsamtalet, själen med en lugn kväll |
| 5 | 250 | 2,00 | tappar fattningen |
| 6 | 300 | 2,25 | blir tyst |

Farten gångras med antalet möten och viskningar i `kvall()`, slumpvis avrundat. Taket är 4 möten och 6 viskningar per kväll. Vilan mellan dem är oförändrad. Skymtarna (`E.B`) är inga möten: han står på håll och går när Roffe kommer närmare än 200 eller efter 16 sekunder.

## Samtalen (`MANUS`)
Högst ett per kväll, vart och ett en gång per spel, 75 % av de möten som bara är prat. `kan()` ser till att det som sägs är sant (obetalda räkningar, gratis mat, såld själ).

## Kontrakten
| Kontrakt | Ondska | Ger | Villkor |
|---|---|---|---|
| En ren start | 25 | 25–50 % av öppna skulder, högst 200 kr | minst 40 kr skuld, inte i konkursläge, högst två per spel |
| En kväll utan idioter | 15 | en arbetskväll: ilska ×0,7, längre mellan gräl ×1,6, tålamod i kön ×0,75, sabotage ×0,35 | före 22 samma kväll, annars nästa |
| Fullt hus | 18 | kunder ×1,6 i 90 minuter | i vagnen, minst sex bitar kött |
| Folkets favorit | 20 | publik ×1,6, klipp ×2, chans till donation ×1,4 i 90 minuter | streamingmobil och pågående sändning |
| Glöm det där | 20 | det värsta ryktet slutar spridas | någon som inte var där har hört det |
| Sista erbjudandet | 40–60 | högst två av: skuld (högst 250 kr), lagad vagn, tystat rykte, lugn kväll, 200 kr | bara i filmen, en gång per spel |

Själen kostar och ger samma som förut (75, 500 eller 600 kr). Från steg 4 följer en lugn kväll med. Skuld stryks med `KOM.lindra()`, aldrig genom att pengar betalas ut. `MINNS.tysta()` tar bort hörsägen men lämnar vittnen, Gubben och historiken orörda.

## Scenerna
| ID | När | En gång |
|---|---|---|
| `SATAN_GUBBEN_CHURCH` | Kyrkbackens kyrktrappa, från kapitel 2, efter 21.30, godhet 150, minst två möten med Gubben. Spelas på plats, inte som film | ja |
| `GUBBEN_INTERVENTION_HELLDOG` | det kokar över i stan, i vagnen eller där Roffe står om det finns plats, Roffe har varit hund förut och pratat med Gubben minst två gånger | ja |
| `GUBBEN_INTERVENTION_CHANGE` | mötet `vaxeln`: under 400 kr i kassan, godhet 50, har offrat något. Högst 100 kr med maten inräknad | ja |
| `GUBBEN_INTERVENTION_BENCH` | mötet `ledig`: fyra förlorade kunder, strid, gripen eller 150 kr back dagen innan | ja |
| `HEAVENDOG_FIRST_FLOWER` | går ute i stan eller på gården (inte intill vagnen), godhet 220, minst en blomma har vuxit | ja |
| `SATAN_FLOWER_DISCOVERY` | tomt vid luckan efter 21.30, godhet 200, en blomma har vuxit. Stan och gården | ja |
| `SATAN_PRIVATE_PHONE` | går förbi gränden på natten, steg 4, har gett bort mat | ja |
| `SATAN_LAST_OFFER` | kapitel 4, efter midnatt, i vagnen med tomt vid luckan eller där Roffe står ute, i stan eller på gården, godhet 285, minst fyra möten | ja |

Satans filmer och trappan delar på en stor scen per kväll (`BIO.kvot()`). Hoppa över stannar vid valet och skriver aldrig under.

"Nej, Roffe" (`NERV.nej()`) anropas i `kokar()`. Lugna sig ger 45 i tålamod, tystnad 32, gå därifrån 25 och kunden går. Avvisas han fortsätter kokningen där den var.

## Det lilla som händer (`SAMT`)
Efter en god handling, eller någon gång av sig självt. Högst tre per kväll, 40 sekunder emellan, aldrig pengar eller moral. Från 100: tack, kaffe, ursäkt, en hund. Från 150: regnet lättar i bilden, duvor, ett leende. Från 200: en blomma, "Vad glor du på?", någon torkar en tår. Från 250: några blommor längs stigen, glada människor, varmare sken.

Högst 12 blommor samtidigt, de vissnar efter 26 sekunder. De använder slut B:s blommor (`blomRita()`) och byggs vid dagens början från godhet 180.

## Sparning
`S.nerv`: `klar` (scenerna med dag och val), `sagt` (samtalen), `dD` (senaste kvällen), `blom` (antal som vuxit), `lugn` (kvällen som själen köpte), `sam`, `hist`. `nervFlytta()` ger gamla sparfiler tomma värden. Kontrakten ligger kvar i `S.satan.contracts`.

## Pröva
Testmenyn: "Nervös: …" under Satan, "Gubben griper in" under Gubben. Filmerna går på en kopia, resten stänger av sparningen. `python3 tests/nervos.py`.

## Kända brister
- Glöden i Roffes ögon och rörelser som går i takt är inte gjorda. Det ljusnar i bilden i stället.
- Sista erbjudandet, telefonen, trappan och Gubben finns bara i stan. Den som bor på gården måste åka in.
- Regnet som lättar syns, men hörs inte.
- Inte provat på riktig telefon, och ljuden är inte avlyssnade.
