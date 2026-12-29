# Små händelser på gatan

Session 8. Koden: `HEND` i `src/gatliv.js`. Test: `H` i `tests/staden.py` kör var och en på riktigt och kontrollerar att den tar slut, att något sägs, att ingen hoppar och att alla släpps.

## Regler
- Högst en åt gången, 38 till 80 sekunder emellan, var femte gång dubbelt så länge. Högst 11 per kväll. En vanlig kväll blir det 6 till 9.
- Samma händelse kommer aldrig två gånger samma kväll (`ikv`), och vilar sedan så många kvällar som står i tabellen (`S.folk.h`). Gräl får upprepas, men aldrig samma gräl samma kväll.
- De väntar tills det är lugnt (`lugnt()`): ingen strid, jakt, hund, särskild kund, Börje eller Satan.
- Deltagarna lånas ur folket och går tillbaka till sitt. De går dit på riktigt, eller kommer ur en port.
- Platsen väljs helst där den syns i bild. Det som sker vid trottoarkanten börjar inte alls om det inte syns.
- Allt avbryts efter 110 sekunder, eller om hunden kommer, någon försvinner eller Roffe reser.
- Aldrig pengar, straff eller moral.

## Listan
Alla är färdiga och går att starta i testmenyn under Händelser på gatan.

| id | Namn | Vilka | När | Var | Vad som händer | Hur det slutar | Vila (kvällar) |
|---|---|---|---|---|---|---|---|
| `varardu` | 01 Var är du? | två vanliga | alltid | öppen yta på gatan | Båda ringer varandra, ryggarna mot varandra, tills de vänder sig om. | De går i väg tillsammans | 2 |
| `bussen` | 02 Sista bussen | en | efter 23, Roffe vid vagnen | gatan öster om vagnen | Springer efter bussen man hör men inte ser. | "Jävla skit." Går till luckan och läser menyn | 2 |
| `hunden` | 03 Den envisa hunden | en med hund | en hundägare är ute | framför vagnen | Hunden sätter sig vid luckan och vägrar. Ägaren ger upp och sätter sig bredvid. | Efter en stund går de | 2 |
| `dejten` | 04 Första dejten | två | uppehåll, ledig bänk nära | en bänk | "Vad jobbar du med då?" "Kommunen." Tystnad. | De går vidare | 3 |
| `jackan` | 05 Fel jacka | en från puben | puben öppen, Roffe på bakgatan | utanför puben | Hittar en främlings saker i fickorna. | Går in igen med jackan | 3 |
| `bilden` | 06 Livets bild | turist och en till | alltid | gatan | Samma person går in i varje bild. | Turisten ger upp och tar bilden ändå | 2 |
| `kortet` | 07 Kortet nekades | en från puben | puben öppen, Roffe på bakgatan | utanför puben | "Nej, jag är inte ute." Dörren går upp bakom. | Går längre bort: "Det var tv:n." | 2 |
| `betalade` | 08 Vem betalade? | två från puben | puben öppen, Roffe på bakgatan | utanför puben | "Betalade du?" "Nej, du gjorde väl det?" | De går in igen | 2 |
| `taxin` | 09 Fel taxi | en och chauffören | taxin väntar ledig | taxiplatsen | Kliver ur, går runt bilen och försöker igen från andra sidan. | "Det är samma bil." | 2 |
| `fredrik` | 10 Hemligt samtal | två | Roffe på gatan | vid en container | "Nej, jag är hemma." En vän ropar: "TJENA FREDRIK!" | "Ja. Han bor också här." | 3 |
| `korven` | 11 Den tappade korven | en kund som just handlat | tre av tio gånger när den inte setts på två kvällar | intill vagnen | Korven far ur brödet. | "Det där är utanför garantin." Korven ligger kvar tills den städas | 1 |
| `nycklar` | 12 Nycklarna | en | alltid | vid en port | Söker i alla fickor med nycklarna i handen. | Går in genom porten | 2 |
| `vagen` | 13 Fråga om vägen | en äldre, en yngre | alltid | gatan | Får en säker vägvisning, som den som svarade sedan kontrollerar i telefonen. | "Höger. Det var höger." (ibland) | 2 |
| `romantik` | 14 Romantik | tre | efter 22.30, eller utanför öppen pub | gatan eller puben | Två kysser varandra, den tredje håller all mat. | "Min mat blir kall." De går alla tre | 2 |
| `pant` | 15 Pantburken | burksamlare och en till | en burksamlare är ute | där hen är | Någon ställer ner sin burk, ångrar sig och räcker fram den i stället. | "Här. Den är tom." Burken räknas en gång | 2 |
| `jobbet` | 16 Arbetsdagen börjar | morgonjobbare och en till | efter 01.06 | gatan | "Är du fortfarande ute?" "Jag är på väg till jobbet." | Står tysta en stund, går åt var sitt håll | 2 |
| `cykeln` | 17 Cykeln | två och två cyklar | inga andra cyklar står där | trottoarkanten | Försöker låsa upp fel cykel. Ägaren kommer. | Båda cyklar hem på sina egna | 3 |
| `mobilen` | 18 Den försvunna mobilen | två | alltid | gatan | Lånar någons mobil för att ringa sin egen. Den ringer i fickan. | "Tack!" | 2 |
| `tillsyn` | 19 Kommunal tillsyn | Kent och en städare | efter 00.48, Roffe har träffat Kent, Kent är inte redan här | gatan | Kent antecknar ett papper. Städaren tar bort det under tiden. | "Det var där när jag började." Inga böter, inga brev | 4 |
| `kon` | 20 Den tysta kön | fyra | alltid | vid en port | Några ställer sig bakom en som bara skriver på sin telefon. Den första går. | "Vad köar vi till?" | 3 |
| `ahmed` | Är det du som är Ahmed? | en och chauffören | taxin väntar ledig | taxiplatsen | "Nej." "Är du säker?" "Ganska." | Går hem | 2 |
| `fredag` | Varenda jävla fredag | två städare | efter 01.18 | gatan | "Varenda jävla fredag." "Det är tisdag." Rätt veckodag varje kväll | De sopar vidare | 2 |
| `bild_gral` | Litet gräl | två eller tre | alltid | gatan | Nio gräl med orsak (`GRAL_`): hemgången, Emma, krocken, taxin, vägen, notan, telefonen, bänken, löken | En går och den andra går efter, åt var sitt håll, eller tillsammans | 0 |

## Berusade händelser (session 9, `src/rusliv.js`)
De läggs i samma lista och följer samma regler, men kommer tidigast 22.18, är högst fem per kväll och har egen vila (45 till 80 sekunder). Test: `tests/staden.py`.

`r_vagg` Den osynliga väggen, `r_ganget` Det försvunna gänget, `r_taxi` Närmaste taxi, `r_ursakt` Den stora ursäkten, `r_omvag` Den onödiga omvägen, `r_efterfest` Efterfest, `r_jacka` Hämta jackan, `r_samtal` Det personliga samtalet, `r_hjalpsam` Den hjälpsamma, `r_kanner` Du känner mig, `r_bank` Bänken, `r_telefon` Fel telefon, `r_kebab` Kebabkonspirationen, `r_coach` Livscoachen, `r_cigg` En sista cigarett, `r_pendel` Det sista pendeltåget, `r_nykter` Nykterhetskontrollen, `r_jocke` Din taxi är här, `r_sopko` Är du sist?, `r_hejda` Hej då, `r_port` Fel port, `r_selfie` Gruppbilden. Tre av specens händelser sker vid luckan i stället (`ruskund.js`): hemlagat, det starkaste och tredje korven.

## Kopplingar
- `bussen` gör personen sugen på korv, så hen kan bli kund.
- `korven` startas av `FOLK.efter()` när en kund går från luckan.
- `taxin` och `ahmed` använder pubens taxi (`PUB.taxi()`), och börjar bara när den står ledig.
- `tillsyn` ändrar ingenting i `S.kommun`.
- `cykeln` lämnar över cyklarna till `p.cyk`, som sedan cyklar ut ur kvarteret.
- Sänder Roffe kan chatten säga något (`gatan`, `taxi` i `CHAT`), annars aldrig.

## Lägga till en ny
En rad i `HEND` med `n`, `v`, `vila`, `kan` och `f`. Låna folk med `lan()`, ställ dem med `samla()`, gå med `ga()`, prata med `yield sag()`. Lägg sedan id:t i `IDS` i `tests/staden.py`.

## Session 10
Tjugofyra händelser till på gatan och två inne på puben hör till sällskapen (`gr:1`), och tvisten (`tvist`) har egna orsaker. De står i `SOCIAL_INCIDENTS.md` och `EMERGENCY_RESPONSE.md`, och prövas av `tests/grupper.py`.
