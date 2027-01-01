# Folket på gatan

Session 8. Koden: `src/folk.js` (vilka de är och vad de gör), `src/gatliv.js` (händelserna, se `AMBIENT_INCIDENTS.md`), `src/gatgfx.js` (sakerna och djuren). Test: `tests/staden.py`.

## Grunden
- Kvarteret har en fast lista med 120 personer (`FOLKT.antal`). `FOLK.person(i)` ger alltid samma namn, kläder, hårfärg, gång och sätt för samma nummer, varje kväll. Inget av det sparas.
- `FOLK.L` är de som är ute just nu. Alla går hela tiden. Bara de nära Roffe har en figur (`p.a`).
- 48 av dem har en egen roll, sex av varje: turist, burksamlare, matbud, hundägare, städare, morgonjobbare, cyklist och musikant (`ROLL`). Resten är vanligt folk och par.
- Figurerna är varianter av figurer som redan är byggda (`sp.bas`). Kläder, hår och mössa får nya färger i shadern (`pf`, `pt` i `figur.js`), så inget nytt byggs vid starten och ingen annan figur ändras. Hårfärgen måste ligga på plats 1.
- Reglerna om de namngivna: de byts aldrig ut. En vanlig namngiven kund syns på gatan bara efter att ha handlat.

## Tre nivåer av simulering
| Nivå | När | Vad |
|---|---|---|
| Full | inom 1050 från Roffe | figur, krockar, gester, prat, ljud |
| Enkel | längre bort | flyttas fem gånger i sekunden längs sin väg, utan figur |
| Inomhus | i en port, puben eller Kebabkompaniet | bara en tid kvar |

Ingen dyker upp på öppen gata närmare än 680. De kommer ur en port, ur pubens dörr eller in från gatans ändar.

## Hur många
`FOLKT.mal` är antalet i hela kvarteret per klockslag, `FOLKT.syns` taket för figurer (26 på dator, 7 på telefon). Regn och vind drar ner antalet, telefon får 42 procent. Ungefär varannan promenad går förbi där Roffe är (`FOLKT.forbi`).

| | 21 | 23 | 01 | 02.45 | 03.15 | 04.30 |
|---|---|---|---|---|---|---|
| Vardag | 12 | 18 | 14 | 8 | 7 | 7 |
| Helg | 16 | 28 | 34 | 26 | 24 | 9 |

Arbetsdagen slutar 06.00, så hela natten går att spela: städarna kommer efter 03.12 och morgonjobbarna efter 03.48.

## Vad de gör (`AKT` och `TYP`)
Går, skriver på telefonen, pratar i telefon, sitter på bänk, lutar sig mot vägg (ibland med cigarett), söker skydd för regn, står vid brunnen, väntar och tittar på klockan, letar efter en port, tittar i skyltfönster, läser Roffes meny, handlar kebab, går in på puben, skräpar ner, tappar något, går in i en gränd när det är kö till toaletten. Efter 2 till 5 saker går de hem: genom en port, med taxin eller ut ur kvarteret.
- **Hund**: fyra raser (`FRAS`), aldrig beaglar. Kopplet går från handen till halsbandet och blir aldrig längre än 84.
- **Burksamlare**: burken bokas (`c.res`), så ingen tas två gånger. Pantar i automaten och vilar sedan.
- **Cyklist**: egna ben på pedalerna (`a.cyk`), bromsar och plingar, låser ibland cykeln.
- **Polispatrull**: går förbi, säger något, gör ingenting. Aldrig samtidigt som polisen har med Roffe att göra.
- **Städare**: från 01.09. Tar bort skräp och burkar på riktigt, aldrig Roffes egen kolhög eller smuts.
- **Morgonjobbare**: från 01.18.

## Vägen fram
`vag()` använder `NEM.hitta()`. Kommer någon inte fram: vänta, gå åt sidan, räkna om, ta en annan väg, och till sist gå hem utom synhåll. Finns ingen väg alls väljer hen något annat. Portar som är inbyggda bakom saker används inte. Platser bokas med `q.av` och släpps i `lamna()`.

## Kunderna
Högst varannan kund (`FOLKT.kund`) är någon som redan går på gatan. `cust()` frågar `FOLK.har(id)`, och `FOLK.tillVagn(id)` låter samma figur gå fram till luckan. Efteråt tar `FOLK.efter(a)` emot kunden igen med maten i handen. Antalet kunder är oförändrat: den som går på gatan ersätter en vanlig kund, det blir aldrig en extra.

## Borttappade saker
`G.skr` är allt på marken, högst 14. En sak med ägare (`s.ag`) städas aldrig bort. Ägaren märker det och går tillbaka. Tar Roffe upp saken (`G.hit`, `S.folk.hit`) letar ägaren vid vagnen, och den kan lämnas tillbaka en gång: medkänsla och lite kaxighet, aldrig pengar. Behåller han den kommer ägaren tillbaka en annan kväll.

## Pratet (`src/snack.js`)
Den som man pratar med på gatan har något eget på gång. `SLIV` är historierna (24), `ROLLP` frågorna för den som är ute av en särskild anledning (turist, burksamlare, bud, städare, morgonresenär, musikant, hundägare), `NU_` det som händer just nu (full, mat i handen, såg ett bråk, blöt, sent).
- Första gången berättar personen, och Roffe väljer ett av tre svar som hör till just den frågan. Svaret sparas i `S.folk.m[i].s`.
- En senare kväll fortsätter samma historia efter just det svaret, och tar slut. Nästa gång börjar en ny.
- `m.v` (-5 till 5) är vad personen tycker om Roffe. Den som tycker om honom ger lite dricks vid luckan, högst tre per kväll. Den som är sårad vill inte prata, eller säger det vid luckan.
- Följder: `kop` ställer sig i kön (också med sitt sällskap), `van` tar med en vän, `ut` handlar inte, `hem`, `pub`, `sitt`, `ring`, `tak` är vad personen gör sedan, `pant` ger burkar, `rosa` säger var Rosa Pantern är just nu, `prog` ger morgondagens väder.
- Aldrig moral och aldrig pengar direkt på gatan. En gång per person och kväll, sedan en rad som hör ihop med det de sagt.
- Rutan visar personens eget ansikte.

Test: `python3 tests/snack.py`.

## Hunden, elden och de andra
De som är nära flyr och kommer inte tillbaka samma kväll. Folket på gatan är aldrig hundens byte, annars tar jakten slut direkt. Ingen går till gården, skogen eller Styggens stuga: där är listan tom, och stan sparas tills Roffe kommer tillbaka.

## Sparning
`S.dag.folk` är vilka som är ute, var, och vad som ligger på marken (under 1 kB). `S.folk` är det som varar: vilka händelser som setts och när, vilka som handlat eller fått hjälp, och en sak Roffe har kvar. Gamla sparfiler utan detta fungerar.

## Byggt men används inte än
- Personens minne (`S.folk.m`: `kop`, `hjalpt`) påverkar bara en hälsning.
- `BUSS` skickar `NPC_ENTERED_PUB`, `NPC_EXITED_PUB`, `NPC_REACHED_CART`, `NPC_LEFT_CART`, `ITEM_DROPPED`, `ITEM_RETURNED`, `CITY_DOG_REACTION`, `CITY_INCIDENT`. Bara testerna lyssnar på dem i dag.

## Berusade på gatan (session 9, klar)
Folket och pubens gäster har samma del (`p.rus`, se `INTOXICATION_SYSTEM.md`). Den som sitter ensam kan somna på en bänk (`RUS.sover()`), och en vän kan stötta. Avsnittet nedan är hur det såg ut innan session 9.

## Till session 9, "Sisten ut är nykter"
Folket som går in på puben (`p.pub`) är inte samma lista som pubens egna gäster (`PUB.folk`, `NL`), och de blir inte fulla. Det är det första som behöver bindas ihop.

## Sällskap (session 10)
En person med typ `grupp` hör till ett sällskap (`p.gr`). Kärnan i `folk.js` flyttar dem som alla andra, `grupper.js` säger vart. Se `SOCIAL_GROUP_SYSTEM.md`.

## Gubben (session 14A)
En person med typ `gubbe` och `i:-9` i `FOLK.L`. Han skapas bara av `gubben.js`, flyr inte, blir aldrig kund och räknas inte som vittne. Folk som lånas till hans småhändelser har `p.han` som vanligt.

## Fasta platser
`POSTER` i `folk.js`: sju platser där någon alltid håller till, mest i den breda delen av stan. Gitarristen framför statyn på torget, en turist som fotograferar den, någon vid kaffeautomaten, bion, busskuren, kajen och Sista Rundan. Det är vanliga personer ur `FOLK` i sina vanliga roller. De räknas inte in i hur många som är ute, blir aldrig kunder och byts ut efter ett par timmar. På telefon är varannan plats tom.

Platserna måste fungera i regn: innan gården är upptäckt regnar det alltid i stan. `tak` på en plats är dit man flyttar när det regnar (gitarristen spelar under biotaket), `tak:1` att platsen redan ligger under något. De andra fäller upp paraplyet (bara i regn, aldrig i snö: då är det mössa som gäller, och någon enstaka äldre som inte har gett upp) och håller koppen, luren, kameran eller cigaretten i andra handen. I åska och snöstorm är bara de under tak kvar.

## Saker i vägen
Folk letar väg runt det som står i `HINDER` (`nemesis.js`). Pollarna (`POLLARE` i `draw.js`) och de lösa sakerna på trottoaren (stolar, papperskorgar, skyltar) är inga hinder där, för Roffe och tjuven ska kunna springa omkull det lösa. Folk går runt dem ändå (`sma()` i `folk.js`) och ställer sig aldrig i dem.

## Farten och trottoaren (1 januari 2027)
Folk gick i slowmotion: 0,8 meter i sekunden i figurernas egen skala. `gangF()` i `main.js` gör `sd` till fart, så att vanlig gång blir runt 100 enheter i sekunden (1,3 m/s). De långsamma höjs mest, den som springer inte alls, och Gubben går sakta med flit. Samma funktion gäller dem utan figur. Går det trögt på datorn räknas flera steg per bild (`ett()`), så att spelet inte går långsammare när bilden hackar.

Trottoaren är bara en person bred mellan väggen och lyktorna (`FIL`). Där stannar ingen: den som ska skriva eller vänta ställer sig på gatan strax utanför kantstenen, och aldrig där någon redan står. Papperskorgarna står i linje med lyktorna.
