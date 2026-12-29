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

**Avrättningarna.** Rosa, Kent, Lena, Micke, Maggan, Benny och Börje har var sin film med ett val: Avrätta eller Låt gå. Den som skjutits ligger kvar (`E.avrattade`). Satan går att skjuta på, men det biter inte.

**Genom stan.** Tar man bilen till gården kör den genom hela gatan med Roffe i takluckan och Satan bredvid (`bilTick()`). Inne i bilen sitter han i framsätet och pratar, olika för varje resa (`SLRESA`). Den kör på folk, Upp och Ner byter fil, och E hoppar över.

## Vad man gör
| Var | Vad |
|---|---|
| Stan | Kebabkompaniet, Kommunens hus och Sista Utvägen måste falla. Grossen, Nätkaféet, Sista rundan, gränden och vagnen går också att ha sönder |
| Möten | utspridda i stan (`MOTE`): Rosa längst bort på gatan, Kent bland pappren, Lena vid taxin, Micke bakom husen, Maggan på kajen, Börje på bänken sist. De ropar när man kommer nära. Satan har ingen egen plats, han dyker upp där Roffe är, en stund efteråt (`satan()`) |
| Gården | fyra av fem saker som inte hör hemma där: affischen på köksbordet, räkningen på stubben, rösterna i timmerboden, luckan där han ser sig själv jobba, klockan i skogen. Och Styggens stuga. Gården är tom på folk med flit: den är Roffes eget ställe i huvudet, inte en plats andra kommer till. Han säger det när han kommer dit, och Satan frågar om det i bilen |
| Sist | vagnen. Någon står redan bakom disken |

Ingenting förklaras. Det kan ha hänt, vara ett minne eller något annat.

## Husen
Skadan i `E.environmentDamage` går 0 till 100: hel, skadad (20), svårt skadad (50), på väg (80), rasad (100). Bilden görs av `husRita()`, rutor och hål av `brott()`, resterna av `ruin()` med skylten kvar. Rasmassorna (`SLA.RAS`) går att gå runt men inte igenom. De tre stora får en egen film. Från 20 brinner det, vid 50 smäller det och vid 100 exploderar huset (`SLUT.bom()`, bilden i `bomRita()`, elden i `brand()`). Bilvraken (`SLA.VRAK`) går att spränga.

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

## Avdelning 7B
Rakt klipp, ingen musik. Roffe håller en hoprullad tidning som han höll geväret. Mannen i kostym står i dörren och är borta när någon går förbi.

Inställningar: `SLK.A`. Möjliga ändringar: hur mycket som krävs (`kvarStad`, `kvarLand`, `minnen`), hur många skott ett hus tål (`skada`).
