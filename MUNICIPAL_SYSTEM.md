# Kommunen (`src/kommun.js`, session 13A.5)

Satan vill ha själen. Kent vill ha pappren. Kent är en vanlig människa som tror att han hjälper. Reglerna är påhittade och gäller bara i spelet.

## Vad som fanns innan

| Fråga | Svar | Klass |
|---|---|---|
| Vad gjorde Kent? | En frågesport med tre frågor i `EV.kent` | Delvis |
| När kom han? | Dag 1 kl. 23.30, sedan ungefär varannan kväll, eller när `S.komm` var minst 1,5 | Fungerade |
| Riktiga tillsyner? | Nej. Bara människokött påverkade, inte smuts eller skador | Saknades |
| Brev? | Bara repliker och en rad i telefonen | Bara text |
| Räkningar att betala? | Nej. 120 kr drogs direkt | Saknades |
| Förfallodagar? | Nej | Saknades |
| Blev en obetald skuld kvar? | Nej. Kassan stannar på noll, så resten glömdes bort | Trasigt |
| Dagliga kostnader? | Ja: platshyra, gas, el och råvaror i `avrakna()` | Fungerade |
| Konkurs? | Nej | Saknades |
| Följd av att strunta i kommunen? | Högre `S.komm`, fler besök | Delvis |
| Skuld för Satans kontrakt? | Nej, `KON.skuld` kunde aldrig erbjudas | Krok |
| Dubbletter? | Inga | |

Kvar från förr: hans utseende, introduktionen (`kentFilm`), delmålen i kapitel 1 och 4, prestationen, `S.komm` och blankett 7B.

## Delar
| Del | Var |
|---|---|
| Inställningar | `KOMK` |
| Brevmallar | `BREV`, sorter i `BTYP` |
| Brister | `BRIST` (texter), `brister()` (vad som syns nu) |
| Repliker och småprat | `KRAD`, `KSCEN` |
| Allt annat | `KOM` |
| Sparat | `S.kommun` |

## Skulder
`nyObl({key,…})` är enda vägen till en ny skuld. Samma `key` ger alltid samma skuld tillbaka. `betala()` är enda vägen att betala. Den går genom `bokfor()` och tar aldrig mer än skulden eller kassan. Alltid sant: `remainingAmount = originalAmount + lateFees − cut − paidAmount − luc`, utom när skulden är avskriven (0).

Statusen räknas ut av `status()`, brevet lånar den från fakturan. Att läsa eller arkivera ett brev ändrar aldrig skulden.

## Tiden
Allt sker i `dygn(n)` vid `WORKDAY_ENDED`. `S.kommun.sist` gör att samma dag aldrig räknas två gånger. Midnatt och laddning gör ingenting.

1. Dag 1 kommer fakturan. Dag 3 är sista kvällen.
2. Förfallen: påminnelse, 25 kr.
3. Två dagar till: andra påminnelsen, 25 kr. Mer än så läggs aldrig på.
4. Två dagar till: sista varningen.
5. Två dagar till: beloppet hämtas ur kassan. 60 kr lämnas alltid kvar.

## Överklagan
En gång per ärende. Utfallet beror bara på vad som hänt, aldrig på slump, så att ladda om hjälper inte.

| Skäl | Beviljas om |
|---|---|
| Kastad | någon kastade något samma kväll och det inte hann städas |
| Rosa Pantern | han orsakade det samma kväll |
| Städat samma kväll | bristen var borta före stängning: halva avgiften |
| Registrerad två gånger | det finns två lika från samma tillsyn |
| Håller inte med | aldrig |

Var händelsen en annan kväll begär kommunen komplettering och väntar en dag till. Betalningen vilar under tiden.

## Avbetalning
Tre delar, varannan dag, från 75 kr. En utebliven del kostar 25 kr, två bryter planen. Då får man ingen ny för samma ärende, och Kent blir misstänksam.

## Tillsynen
`besok()`: han går fram, hälsar, pratar, tittar på grillen, går ner på knä och tittar under vagnen, fotograferar varje brist, antecknar och ger besked. Bristerna är bara sådant som syns och kan åtgärdas: kladd, omkullvälta flaskor, skräp, välta saker, bränd mat, kolhög och människokött. Trasig grill eller kortläsare räknas inte, för den kan spelaren inte laga under kvällen.

- Färskt (under 45 sekunder) ger aldrig avgift.
- Man kan städa medan han väntar, 22 sekunder.
- Första gången en lindrig brist hittas blir det en varning. Sedan avgift, 1,5 gånger så hög vid upprepning. Högst 300 kr per besök.
- Upprepat allvarligt: luckan öppnar en halvtimme senare nästa kväll.
- Rent: tre eller fyra kvällar till nästa besök, och `S.komm` sjunker med 2.
- Avbryts besöket av strid, polis eller hund räknas ingenting.

Skräp på gatan efter en kaststrid gick inte att städa förut. Nu plockas det upp med E.

## Klagomål
Åtta konflikter på en kväll ger ett brev. Det första är gratis, det andra inom tio dagar kostar 75 kr. Gränsen är hög för att en vanlig kväll har fem till sex konflikter (uppmätt).

## Kents hållning
`hallning()` räknar ut NEUTRAL, CAUTIOUS, SATISFIED, IRRITATED, SUSPICIOUS, EXHAUSTED eller OBSESSED ur historiken. Den styr repliker och hur ofta han kommer. Att förolämpa honom är aldrig en moralisk handling.

## Konkurs
Läget räknas alltid ut ur skulder och kassa (`lage()`). Tom kassa räcker aldrig.

- **Konkursrisk:** minst 150 kr förfallet, och kassan täcker inte hälften eller sista varningen har gått ut. Kent kommer och säger det.
- Tre kvällar att lösa det. Den som har råd men vägrar får pengarna hämtade i stället.
- **Konkurs:** luckan är förseglad tills Kent har varit där. Sedan väljer man: en fjärdedel av försäljningen, sälja utrustning (halva priset) eller betala allt. Svarar man inte blir det en fjärdedel. Förseglingen släpper alltid efter högst 110 sekunder.
- Under tiden går det inte att köpa utrustning, bil, dyrare vagn eller streamingmobil. Vagnen är öppen som vanligt.
- När skulden är borta är allt som förut. Kampanjen påverkas inte.

`KOMMUN_BANKRUPT`, `KOMMUN_INVOICE`, `KOMMUN_PAID`, `KOMMUN_INSPECTION` och `KENT_MET_SATAN` går att lyssna på.

## Satan
- `KON.skuld` anropar `sanera()`, se `SATAN_SYSTEM.md`. Berörda fakturor får ”Reglerad av Lucifer Förvaltning AB”.
- Kent tar upp det vid nästa besök, en gång.
- Kent och Satan möts högst en gång i spelet, efter minst två tillsyner. Kent förstår aldrig vem det var.

## Mötet med Satan
Mötet är en filmscen (`SATAN_KENT_INSPECTION`). Villkoren och flaggan `motSatan` är som förut, men den räknas nu som kvällens stora scen. I testerna spelas mötet på gatan.

Den ekonomiska katastrofen (`SATAN_FINANCIAL_DISASTER`) läser `KOM.lage()` och `KOM.kanSaneras()`. Skulden ändras bara genom Skuldsaneringen.

## Telefonen
Kvittot på själen ligger överst i inkorgen när det finns. Det är ingen skuld.

Flikarna Inkorg, Fakturor, Ekonomi, Tillstånd, Ärenden och Historik ligger i Roffes telefon och nås även från dagsavslutet, så en stulen telefon låser aldrig ute någon.

## Sparfiler
`kommunFlytta()`: gamla sparfiler får inga skulder. Tillståndet gäller i sju kvällar från laddningen. Trasiga och dubbla poster tas bort.

## Fläckar (session 9)
`BRIST.spy`: en fläck som ligger inom vagnens område och har legat längre än `RUSK.farskt` sekunder. 70 kr, som vanligt efter en varning. Färska fläckar, sådana på puben och längre bort på gatan räknas aldrig. Ingen avgift kommer av sig själv: Kent måste se fläcken på plats. Uppgifterna kommer från `RUS`, fläcken har ansvar `ROFFE`, `PUB` eller `KOMMUN`.

## Inte byggt
Kräkningar finns inte i spelet. När de gör det: lägg en sort i `BRIST`, `KOMK.bot` och `brister()`.

## Kontakta Kent
Knappen på varje räkning öppnar ett samtal i telefonen (`kentVy()`). Fyra saker, och svaret beror på hur Kent mår (`relationshipState`):
- Mer tid: 4 dagar om han är nöjd, 3 som vanligt, 2 om han är avvaktande, 1 om han är irriterad. En gång per räkning, inte efter förfallodagen. Brevet `tid` kommer.
- En ny titt i morgon (bara avgifter efter tillsyn): är det rent halveras det som är kvar (`synKlar()`), annars står avgiften kvar. Breven `syn` och `synnej`.
- Vad som står i pärmen: säger om det lönar sig att överklaga och vilken ruta man ska kryssa i (`kFraga()`, samma regler som `avgor()`).
- Skriva vad man tycker: räknas som en förolämpning.
Förut gav knappen en enda dag och en rad som försvann.
