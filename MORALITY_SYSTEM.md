# Moral, följder och historik

Session 12, 28 december 2026. Koden ligger i `src/moral.js`. Uppdaterad i session 13A med Satan, kontrakten och låset. Sluten A till E finns. Den hemlöse, drömmarna och slut F finns **inte** än.

## Grundregler
- Två värden, `corruption` och `compassion`, 0 till 300. De påverkar aldrig varandra och går aldrig ner.
- Spelaren får aldrig se dem: ingen mätare, ingen siffra, ingen text, ingen färg på svaren.
- Populariteten (`S.xp`) är något annat och räknas aldrig om till moral. Pengar räknas inte heller om.
- Ironi, gräl, att neka servering, försvara vagnen, slå Rosa, bränna mat, stänga tidigt och dricka öl är neutralt.
- Allt går genom `MORAL.handla(typ, o)`. Ändra aldrig `S.moral` direkt.

## Sparat i `S.moral`
| Fält | Innehåll |
|---|---|
| `corruption`, `compassion` | värdena |
| `history` | alla handlingar, en post var, tas aldrig bort |
| `flags` | berättelsens flaggor |
| `nr` | löpnummer för besök och poster |
| `ending` | valt slut, `null` tills det avgjorts |
| `from` | när minnet börjar. `migrated: true` om spelet påbörjades före moralen |

En post har `id, actionType, category, chapter, workingDay, gameTime, location, npcId, npcName, encounter, corruptionChange, compassionChange, financialImpact, supernaturalContractId, context, irreversible, timestamp`. Ändringarna i posten är det handlingen var värd, även när värdet redan står på 300. Summan kan därför bli högre än värdet.

## Registrera en handling
1. Lägg den i `MOR` (`c` ondska, `k` omtanke, `kat` grupp, `fl` flaggor). De som har `kommer:1` väntar på innehåll: ta bort markeringen när de används.
2. Anropa `MORAL.handla("namn", {c: figuren, kr: -40, ctx: {…}, kontrakt: "id", id: "egen nyckel"})` en gång, när handlingen verkligen händer.
3. Är det ett svar i ett samtal: sätt namnet som femte värde i svaret i `TY` (`data.js`), så gör `banter()` resten.

`handla` ger tillbaka posten, eller `null` om den redan är uppskriven.

### Skydd mot dubbletter och mjölkning
- `per`: räknas en gång per `kampanj`, `dag`, `npc`, `npcdag` eller `mote` (ett besök, `c.mid`). Upprepningar kastas.
- `o.id`: egen nyckel när flera system kan melda samma sak. Förvandlingen har en sådan (`MORAL.forvandlad()`).
- `avtar`, `golv`, `over`, `max`: varje ny gång ger mindre. Handlingen skrivs ändå upp.
- Laddning spelar aldrig upp något igen: posterna är sparade och numren fortsätter.

## Det som är inkopplat i dag
| Handling | Värde | När |
|---|---|---|
| `forvandling` | 10 ond | Roffe blir hund, i vagnen, ute eller i kaststriden |
| `eldOskyldig` | 30 ond | hunden bränner någon som inte slåss |
| `atit` | 40 ond | hunden äter någon |
| `lurat` | 4 ond | kunden har betalat men inte fått mat, och Roffe väljer att behålla pengarna |
| `tystatVittne` | 5 ond | mutar den som såg elden |
| `sabotageGranne` | 3 ond | ställer sin skylt utanför Bennys dörr |
| `slagit` | 6 ond | slår till en kund som skriker, i vagnen eller på gatan |
| `fornedrat` | 2 ond | tre fingrar eller fler mot en oförarglig kund som inte gjort något |
| `kontrakt` | 10 till 25 ond | skriver på ett av Satans papper. Värdet står i kontraktet (`o.v`) och ersätter grundvärdet |
| `saltSjalen` | 300 ond | säljer själen, en gång. Ondskan låses |
| `kontraktNekat` | 0 | nekar ett kontrakt |
| `viskning` | 3 ond | väljer det fjärde svaret |
| `utnyttjatFull` | 5 ond | tar för mycket av den som inte räknar |
| `hjalptFull` | 4 god | visar Fredagsalkisen till taxin och bjuder in till mat |
| `friMat` | 5 god | låter Bussrems-Bengt betala med skräp |
| `aterlamnat` | 3 god | ger Börje hamburgaren som Rosa stal |
| `sjalvkontroll`, `ensamIMorkret` | 0 | lugnar sig, hinner till tunnan, eller låter hunden rasa ut ensam |
| `eldAngripare`, `gripen`, `blackout`, `mottDjavulen` | 0 | skrivs bara upp |

Tre val som inte stod i specen: `tystatVittne`, `sabotageGranne` och de värdelösa posterna för självkontroll. De senare behövs för det hemliga slutet.

## Stegen
Gränser: 25, 50, 100, 150, 200, 250, 300 (`MORK.steg`). Namnen ligger i `MORK.namn`. När en gräns passeras skickas i `BUSS`:
- `CORRUPTION_STAGE_CHANGED`, `COMPASSION_STAGE_CHANGED` `{from, to, value}`
- `CORRUPTION_THRESHOLD_REACHED`, `COMPASSION_THRESHOLD_REACHED` `{stage, threshold, value}`, en per gräns
- `ABSOLUTE_CORRUPTION_REACHED`, `ABSOLUTE_COMPASSION_REACHED` `{value}`, en gång
- `MORAL_EVENT_RECORDED` med hela posten

`satan.js` lyssnar. Vid laddning skickas inget: läs `MORAL.steg(S.moral.corruption)` när dagen börjar.

## Flaggor
Se `MORF()`. Namnen är specens. Läs med `MORAL.flagga(namn)`. `borjeEncounterCompleted` läses ur `S.flagg`. En flagga släcks aldrig av en senare handling. `absoluteCorruptionLocked` är det enda låset, se Sluten.

## Frågor till historiken
`MORAL.lista(typ eller funktion)`, `MORAL.antal(…)`, `MORAL.grupp(kategori)` och `MORAL.svar()`, som har färdiga svar till det personliga kvittot. Är `heltMinne` falskt hände saker före `from` som spelet inte vet något om: låt kvittot säga det i stället för att hitta på.

## Sluten
**Låset:** når ondskan 300 sätts `absoluteCorruptionLocked`, och då är A det enda möjliga slutet för alltid. Det gäller även med 300 i omtanke, och överlever laddning. Spelet fortsätter, och slutet väntar till kapitel 5. 250 är bara sista varningen. Omtanke låser aldrig något. Fråga med `MORAL.last()`.

Annars läses `SLUTEN` uppifrån, första som stämmer gäller: F, D, A, C, B, E.
- **F** det hemliga: självkontroll, nekat kontrakt, hjälpt den hemlöse, lämnat plånboken, aldrig bränt eller ätit någon. Går inte att nå än, eftersom innehållet saknas.
- **D** blandat: båda minst 100 och det lägre minst hälften av det högre. Därför vinner aldrig ett högt värde under 300 bara för att det kontrolleras först.
- **A** ondska minst 250. **C** tre kontrakt (en såld själ ger ondska 300 och därmed A. I sparfiler från före 31 december kan själen vara såld utan det, då gäller C). **B** omtanke minst 250. **E** allt annat.

`MORAL.preliminart()` är bara för utveckling. `MORAL.borjaSista()` avgör slutet en enda gång, bara i kapitel 5. `spelaSlut()` i `borje.js` anropar den efter sista kunden och kör `SLUT.spela(id)`. Uppfylls villkoren för F väljs nästa slut i listan, tills F är byggt (`SLUT.finns`).

| Slut | Innehåll (`ENDING_SYSTEM.md`) |
|---|---|
| A | Sista beställningen: Roffe som människa med Gamla Bettan genom stan och gården, till sist han själv bakom disken, sjukhuset. `HELLDOG_ENDING.md` |
| B | Kärlek med bröd: Heavendog gör alla lyckliga i stan och på gården, uppstigningen, sjukhuset. `HEAVENDOG_ENDING.md` |
| C | film: arkivet, paragraf fjorton |
| D | film: väntrummet med dem han skadat och hjälpt |
| E | Börjes morgon, sedan köket |

Gamla Bettan är ett gammalt pumphagelgevär. Lyckan i slut B (`happinessProgress`) är något annat än omtanken och ändrar den aldrig.

## Sparning
Ligger i `S` och följer med i alla sparningar. `moralFlytta()` tar hand om gamla och trasiga filer. En äldre fil får noll, tom historik och `from.migrated`. Människor som Helldog åt före uppdateringen räknas inte in.

"Börja om kvällen" återställer hela kvällen, även moralen. Likadant om man stänger sidan mellan två automatiska sparningar. Det som inte har hänt i sparningen står inte i historiken.

## Testmenyn
Gruppen "Moral (dold för spelaren)" längst ner: visa allt, ändra värden, nästa steg, blandat, en av varje handling, prova spara och ladda.

Så fort något körs i testmenyn räknas moralen på en kopia (`MORAL.prov()`). Den riktiga är orörd och är den som sparas. Den kommer tillbaka när man går till huvudmenyn, laddar om eller väljer "Sluta prova". Moralen från det som händer under tiden sparas inte.

## Balans
Mätt med robotspelare, tre kvällar: den som lugnar sig fick 0 i ondska och 16 i omtanke. Den som brister varje gång fick 110 och 5.

- En kampanj är ungefär 6 till 12 arbetsdagar (105 serverade kunder krävs).
- Räknat på tolv förvandlingar, tio brända och två uppätna ger enbart hunden cirka 245. Taket kräver alltså avsiktlig ondska därutöver.
- Omtanken stannar i dag på ungefär 35, eftersom det mesta godhetsinnehållet saknas. Slut B går inte att nå än.
- Antagande för kommande innehåll: ungefär 15 till 20 tydliga tillfällen till omtanke per kampanj à 7 till 30, varav den hemlöse bara är några få.

## Kända begränsningar
- Att servera människokött räknas inte. Spelaren kan inte välja bort det: köttet blandas slumpvis i lagret.
- `forlatitRosa` finns i registret men inte som val i spelet.
- Kampanjens längd och kommande innehåll är uppskattningar. Provspela med människor.

## Efter session 13A
Satan och kontrakten finns, se `SATAN_SYSTEM.md`. Den hemlöse, drömmarna och slut F återstår. Regeln gäller fortfarande: ge aldrig ett svar en text som avslöjar vad det är värt. Kör `python3 tests/moral.py` och `python3 tests/satan.py` efter ändringar.

## Filmscenerna (session 13B)
Att se en scen ändrar aldrig moralen. Bara två saker räknas: ett undertecknat `skjuts` (+10) eller `skuld` (+30). Sovrumsscenen kräver medkänsla 275 och att ondskan inte är låst. Den låser ingenting.

## Gubben (session 14A)
Han ändrar aldrig moralen. Han läser den: varningen vid ondska 250 till 299, och vid absolut ondska kommer han inte mer. `S.gubben.tidn` sparar id på händelser i historiken. Moralhändelserna med honom kom i 14B, se nedan.

## Gåvan hos Styggen (session 14A.5)
`styggenGava`: den första gåvan i järngrytan ger 2 (en tia) eller 4 (en tjugolapp) i medkänsla, en gång per spel. Värdet skickas i `o.vk`. Resten av gåvorna ger bara tålamod. Inget syns. Satan kommenterar den inte, och en gåva från en äldre sparning ger aldrig poäng i efterhand.

## Ingen ser dig (session 14B)
Varje möte ger en enda moralhändelse, med värden ur `INGK.god` och `INGK.ond` (`o.vk`, `o.v`) och id `<möte>|<val>`. Nya typer: `forodmjukat` och `undantrangt`. `gettHemlos`, `gettJackan`, `planboken`, `forsvarat`, `avstattVinst`, `hjalptUtsatt`, `fornedratHemlos` och `utnyttjatUtsatt` används nu på riktigt. Att gå förbi, säga nej vänligt eller ta betalt är neutralt. Att lämna tillbaka stulna pengar tar aldrig bort ondskan.

## Kyrkbacken
Handlingarna där står i `CHURCH_HILL.md`. De flesta har `max` eller `avtar`, så att ingen kan samla omtanke genom att upprepa samma sak. `forlatit` räknar högst fem personer, `gettUtrustning` två saker. Kvar utan innehåll: `sabotage` och `mottHemlos`.
