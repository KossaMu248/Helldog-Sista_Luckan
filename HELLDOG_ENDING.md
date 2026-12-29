# Slut A: Sista beställningen

Ondskan har vunnit, men ingen blir ett monster. Roffe är människa hela vägen, i sin vanliga svarta tröja. Allt runt honom blir kallt och urblekt. Bara det röda, huden och lågorna har färg kvar.

**Gamla Bettan** är ett gammalt slitet pumphagelgevär under disken. Hon träffar hus, skyltar och saker. Siktet väljer själv det närmaste och kan aldrig välja en människa: folk springer därifrån, hela och levande.

## Vad man gör
| Var | Vad |
|---|---|
| Stan | Kebabkompaniet, Kommunens hus och Sista Utvägen måste falla. Grossen, Nätkaféet, Sista rundan, gränden och vagnen går också att ha sönder |
| Möten | Rosa i gränden, Kent bland pappren, Lena vid taxin, Micke vid puben, Börje och Satan. Satan säger mindre för varje gång |
| Gården | fyra av fem saker som inte hör hemma där: affischen på köksbordet, räkningen på stubben, rösterna i timmerboden, luckan där han ser sig själv jobba, klockan i skogen. Och Styggens stuga |
| Sist | vagnen. Någon står redan bakom disken |

Ingenting förklaras. Det kan ha hänt, vara ett minne eller något annat.

## Husen
Skadan i `E.environmentDamage` går 0 till 100: hel, skadad (20), svårt skadad (50), på väg (80), rasad (100). Bilden görs av `husRita()`, rutor och hål av `brott()`, resterna av `ruin()` med skylten kvar. Rasmassorna (`SLA.RAS`) går att gå runt men inte igenom. De tre stora får en egen film.

## Han bakom disken
`SLA.boss()`: samma figur, kläder och gevär som Roffe (`SP.roffe`). Han går dit spelaren går, spegelvänt, och skjuter en stund efter att spelaren skjutit. När han laddar om är han öppen. Fem ronder, och runt dem skiftar platsen: gatan nu, gatan som den var, första kvällen, gården, en tom stad. Det han säger hämtas ur det som verkligen hänt (`slMinne()`). Hittar spelaren inte mönstret tar ronden slut av sig själv efter `rondTid` sekunder.

Sedan sitter en man på en kartong och äter korv. "Blev det bättre nu, Roffe?" Han får inte namnges.

## Avdelning 7B
Rakt klipp, ingen musik. Roffe håller en hoprullad tidning som han höll geväret. Mannen i kostym står i dörren och är borta när någon går förbi.

Inställningar: `SLK.A`. Möjliga ändringar: hur mycket som krävs (`kvarStad`, `kvarLand`, `minnen`), hur många skott ett hus tål (`skada`).
