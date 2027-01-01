# Satans filmscener

Tekniken beskrivs i `CINEMATIC_SYSTEM.md`. Alla kommer av sig själva i spelet. Alla kräver att Satan har presenterats.

| Scen | När | Följd | Gånger |
|---|---|---|---|
| SATAN_POLICE_CAR | Roffe grips | ingen. Båda sitter kvar på sina platser hela vägen, poliserna frågar vad han pratar om, ingen svarar på "Skattebrott.", och bilen försvinner ut i staden | återkommer med annan text |
| SATAN_DRUNK_CELL | Roffe grips med fylla över `BIOK.cell` | ingen | fem varianter |
| SATAN_PUB_BLACKOUT | han dricker tills kvällen tar slut | tatueringen, Benny ser den en gång | två varianter |
| SATAN_TAXI_RIDE | taxin vid puben med fylla över `BIOK.taxi.full` | betala 79 kr, gentjänst (`KON.skjuts`, +10 ondska) eller gå | två varianter |
| SATAN_FINANCIAL_DISASTER | konkursvarning, konkurs eller minst 400 kr förlust | Skuldsaneringen om den gäller | två varianter |
| SATAN_KENT_INSPECTION | Kent och Satan vid vagnen samtidigt | samma flagga som förut | en gång |
| SATAN_BATHROOM_FLOOR | pubens toalett med fylla över `BIOK.wc.full` | lite tålamod | en gång |
| SATAN_MORNING_AFTER | första gången vid vagnen efter att ha vaknat på okänd plats | en korv i lagret | en gång |
| SATAN_DESPERATION_BEDROOM | ny dag, medkänsla minst 275, tre nej, ondskan inte låst | bara om man frågar och ett kontrakt gäller | en gång |
| SATAN_SOUL_RECEIPT | nära stängning, två dagar efter att själen såldes | kvittot i telefonens inkorg | en gång |
| SATAN_BUS_STOP | sen, dålig kväll utan egen bil | ingen | en gång |
| SATAN_EMPTY_CART | öppen lucka utan kunder i 24 sekunder | en vanlig försäljning | två gånger |
| SATAN_HOSPITAL_VISIT | Roffe svimmar när han lämnar blod på Kyrkbacken | ingen | en gång |
| SATAN_CHURCH_ENCOUNTER | väntar på session 14 | ingen | en gång |

## Regler
- Ingen scen ger ondska av sig själv. Bara ett undertecknat papper räknas.
- Att hoppa över stannar vid nästa val och skriver aldrig under något.
- Taxametern visar 666,00 kr. Det beloppet dras aldrig.
- Ingen annan i scenen får se Satan, utom Kent, som ser en avvikelse.
- Föremålen blir kvar när han är borta: korsordet, apelsinskalet, kvittot, tatueringen, korven.
- Han minns bara sådant som har hänt (`bM_()`): priset på själen, Kent, Rosa och tidigare möten.

## Smådetaljer
Klockan 06:66 i bilen, ärende 0201-666-16, taxikortet "L. Förvaltning", besöksbrickan på sjukhuset, reklamen "Byt liv" vid hållplatsen, klottret på toaletten och P1:s program om korvens historia.

## Session 9
Fem scener till ligger i samma `BIOS` men har `egen:1`: de handlar om minnesluckor, visar aldrig Satan och räknas inte mot hans kvot. De står i `BLACKOUT_EVENTS.md`. `SATAN_PUB_BLACKOUT` finns kvar i samma lotteri. Bilen göms nu i alla scener vid busshållplatsen, eftersom den skymde kameran.

## Till session 14: GUBBEN, THE MYSTERIOUS STRANGER, COMPASSION AND THE OPPOSING SUPERNATURAL FORCE
- Mannen längst fram i kyrkan är Gubben (`SP.gubben`, session 14A). Han har inget namn på skylten, inga repliker och ingen förklaring. Satan blir allvarlig när mannen vänder sig om, tar av sig glasögonen och går.
- Klart i 14A: scenen kommer efter stängning när `GUBBE.kyrkaKan()` är sant, en gång per spel, och sparas i `S.gubben.kyrka`.
- Behöver hans scener en blackout, ett gripande eller en kvällsavslutning: lägg en funktion i `BIO.bokat`, så håller sig Satan borta.
- Rummen går att använda igen: cellen, puben, sjukhuset, sovrummet och kyrkan.
- Medkänslan får aldrig låsa ett slut. Det gör bara absolut ondska.

## Session 14C
Fem scener till i `BIOS` med `pool:"nervos"`: de väljs av `NERV.filmer()` och `NERV.nej()`, inte av `BIO.valj()`. En bild kan ha `blom`: `[X, Z, art, färg, storlek, född, borta efter]`. Se `NERVOUS_SATAN_SYSTEM.md`.
