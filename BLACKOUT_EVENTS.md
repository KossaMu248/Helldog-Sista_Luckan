# Minnesluckor och baksmälla

Session 9. Koden: `src/minneslucka.js` (`MIN`, `MINK`, fem scener i `BIOS`) och `sup()` i `src/fylla.js`. Test: `tests/rus.py` och `tests/bio.py`.

## Vad som utlöser den
Roffe når `FYLT.slut` (.97) genom att dricka fort, dansa för mycket, eller genom att följa med gästerna när de bjuder (`FEST`). Runda till hela baren (en femtedel av kassan, 120 till 500 kr), golvet, svart. Har han följt med de andra är det filmen `PUB_FEST` som visar hur det gick, och då kostar det ingenting eller 120 kr. Den kan inte starta när hunden, polisen eller vagnen har honom. Har han somnat med boken hos Styggen är kvällen redan slut: de två kan aldrig räkna av samma kväll.

## Ordningen
1. `sup()` bokför rundan (`fylla`), en gång.
2. `MIN.borja()` sätter baksmällan för nästa dag, väljer högst två saker som hände och lägger meddelanden i telefonen.
3. `endNight("fyllan")` räknar av kvällen en gång.
4. `BIO.valj("fyllan")` väljer scen. Så länge någon av de stora (`BIOK.stora`: gränden, Sista rundan och vägen upp till taket) är osedd kommer en av dem. Sedan väljs bland det andra han inte har sett, efter vikt. När allt är sett kan också "vanligt" komma, den gamla filmen, och då vaknar han på en plats i `VAKNA`.
5. Scenens följd (`MIN.folj()`) ligger i den sista bildens `gor`, så den blir av även om man hoppar över.

## Utfallen
| id | Vad | Följd |
|---|---|---|
| (vanligt) | Vaknar på en av åtta platser | måste gå till vagnen |
| `FEL_HALLPLATS` | Hållplats Slakthusgatan, 04.12 | börjar vid vagnen |
| `MYSTISK_PASE` | En påse med sex saker | påsen nämns på morgonen, en gång |
| `EFTERFESTEN` | Ett kök. Någons. | ett meddelande |
| `SAKNAD_SKO` | En sko borta | han går i strumpan tills skon hittas på en av platserna i `SKOPL` |
| `OVANTAD_VAN` | Vän med någon han var osams med | relationen upp, avstängningen hävd |
| `SATAN_PUB_BLACKOUT` | Sista rundan (session 13B) | som förut |
| `VAGEN_UPP` | Någon drar honom uppför en torntrappa med klockrepet runt magen. Han räknar stegen. Ingen svarar | nästa dag börjar i en säng på kyrkans tak (`S.tak.vak`, `TAK.vakna()`) |

De fem nya har `egen:1`: de kräver inte att Satan är presenterad och räknas inte mot hans kvot. De spelas bara i stan. Scener som redan är sedda blir ovanligare.

## Pengar och moral
Bara rundan kostar. Inga pengar försvinner i scenerna. `blackout` i moralen är minne, inte ondska.

## Dagen efter
`MIN.bak()` går från 1 till 0 på 75 spelminuter: 18 mindre tålamod från början, lite långsammare steg, fem repliker, dämpad bild. Meddelandena (`HAND_`) kommer bara ur det som faktiskt kan ha hänt: Kebabkompaniet om man mött Benny, Kent om man mött honom, Maggan om rundan kostade något. De han var ute med hör av sig om det som hände (`FSMS`). Högst 26 sparas. Alla går att svara på (`SMSR` i `src/meddelanden.js`), och svaren kan ge en betald öl, bättre relation eller lite tålamod. Oläst syns som en röd siffra på telefonen.

## Satan
Står det en sko någonstans och han är presenterad skickar han två rader. Annars bara `RAD.full` och reaktioner när någon mår illa eller Roffe dricker.

## Gränden (session 14B)
`GUBBEN_BLACKOUT_ALLEY`, vikt 4, en gång per spel. Puben, svart, bakgränden 04.37, sex svar. Valet väntar hur länge som helst, och "Hoppa över" stannar där. Ett svar man inte har råd med, eller inte har något att ge till, syns men går inte att välja, med skälet under. Följden görs av `INGEN.lucka()`. Kvällen räknas av en enda gång, som i de andra scenerna. Dagen efter säger Roffe en rad som passar (`MORG` i `ingen.js`). Se `NOBODY_SEES_SYSTEM.md`.

## Flaggor
`S.fylN` antal kvällar, `S.rus.utf` historiken (högst 20), `S.rus.bak`, `S.rus.sko`, `S.rus.pase`, `S.rus.van`, `S.rus.sms`, `S.bio.sedda` och `alcoholBlackoutCount` i moralens flaggor.

## Svampen (31 december)
Natten på rejvet slutar med `endNight("svamp")` och `S.sov = 2`: nästa dag börjar alltid på gården, i fårhuset. `MIN.borja(1)` ger samma baksmälla och meddelanden som efter fyllan, plus två från dem som var där (`svkada`, `svsiv`, `svarne`, `svgran`), och ibland ligger skon i skogen (`SKOPL` med `omr:"skog"`). Första gången visas hela filmen, sedan tre scener åt gången, de osedda först.
