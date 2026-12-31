# Stockholm minns

Session 11. Koden: `src/minns.js` (`MINNS`, inställningar i `MINK_`, texterna i `RYKTE`). Det som kommer tillbaka och spåren i stan ligger i `src/aterliv.js` (`ATER`, inställningar i `ATERK`).

## Minnet
Något händer, och de som ser det minns. Ser ingen det finns inget minne.
- **Källorna:** `RYMOR` säger vilken moralisk handling som blir vilket minne. Gräl, matkrig och jakten på Rosa kommer från `BUSS`. Den som stannade hos någon som mådde dåligt läses ur `S.grupp.hist` på morgonen.
- **Vittnen (`sag()`):** folk inom `MINK_.syn`, i gränder bara inom `MINK_.skugga`, inne på puben bara de som är inne. Den som äts upp minns inget.
- Samma sorts sak samma kväll är ett enda minne.
- `vet[id]` är hur förvrängd personens version är: 0 är sanningen. `og` är de som såg det själva. `lj` är över noll när Roffe har sagt som det var, under när han har gjort det värre.

## Ryktet
- Under kvällen går det mellan två som står nära varandra. Är Roffe nära hör han det.
- Över natten (`natt()`) går det till bekanta, oftast i samma krets: kontoret, Stureplan, fotbollen, puben eller kvarteret.
- För varje steg kan det bli sämre: ett bröd blir en stol, en stol blir en buss. Vittnen minns alltid rätt.
- Lätta minnen är borta efter en vecka, tunga efter en och en halv månad. Högst `MINK_.max` minnen, `MINK_.vet` personer per minne.

## Vad man tycker
`tycker(p)` väger ihop det egna samtalet, det personen har sett eller hört, och kretsen. Kretsarna går tillbaka mot noll av sig själva, så ett dåligt rykte går att reparera genom att göra bra saker, aldrig genom att betala.

## Det märks så här
- De som tycker om Roffe hälsar. De som inte gör det byter sida.
- Den som har hört något frågar. Tre svar, egna för varje sak: som det var, neka, eller göra det värre. Neka inför den som stod där är dumt.
- Vid luckan säger några få per kväll vad de har hört. Tålamodet från början är lite bättre eller sämre.
- Andra kommer till luckan, men aldrig färre.
- På puben pratar gästerna, och Rune har alltid frågat någon som var där.

## Det som kommer tillbaka
Händelserna ligger i `GATL.HEND` med `mn:1`, högst `ATERK.max` per kväll. De sker bara om orsaken finns, och samma minne kommer tillbaka en gång (`at`).

| Id | Händelse | Kräver |
|---|---|---|
| m01 | Den som kom tillbaka | Roffe hjälpte, bjöd, lämnade tillbaka eller förlät |
| m02 | Inför hela kön | Roffe förnedrade, lurade eller skrek |
| m03 | Hemma igen | Roffe stannade hos den som mådde dåligt |
| m04 | Berättelsen har vuxit | ett rykte som finns i flera versioner |
| m05 | Spåren | någon såg hunden |
| m06 | En vid båge | eld vid vagnen |
| m07 | Den som skulle köpa korv | någon försvann |
| m08 | Vadet | jakten på Rosa |
| m09 | Är det här det är gratis? | Roffe bjöd på mat |
| m10 | Skjutsen | Roffe åkte med polisen |
| m11 | Har du en minut? | en öppen historia från ett samtal |
| m12 | Första träffen | två har börjat ses |
| m13 | Två om en korv | de är ihop |
| m14 | Jackan tillbaka | det tog slut |
| m15 | På var sin sida | två är ovänner |
| m16 | Ingen sa förlåt | de är vänner igen |
| m17 | Kontorets måndag | årets julbord, några dagar senare |

Ber Roffe om ursäkt i m02 bleknar minnet fortare och personen tycker bättre om honom. Säger han emot blir det värre.

## Par och ovänner
`S.minns.par`, högst `ATERK.parMax`. Lägena och hur länge de varar står i `PARV`: traffas, ihop, slut, ovan, sams. De ändras på natten (`ATER.natt()`). Riktiga gräl på gatan kan ge ovänner. Pratar Roffe med någon av dem berättar hen, en gång per läge (`PARP`).

## Rune
Hans historia har sex delar (`RUNEH`, `S.minns.rune`), minst tre dagar emellan, och bara om Roffe pratar med honom på puben.

## Spåren
- **Kiosken på torget:** löpsedeln handlar om det som flest har hört, alltid i en förvrängd version (`LOPS`).
- **Busskuren:** varannan gång en lapp på glaset (`LAPPAR`).
- **Statyn:** någon skriver under med tusch om Roffe har gjort mycket gott eller mycket ont.
- **Telefonen:** appen Klipp visar det andra har filmat (`S.grupp.klipp`), aldrig den som mådde dåligt.
- **Slut B:** upp till tre av gästerna är sådana som Roffe har gjort något bra för. De väljer inte slutet.

## Regler
- Aldrig moral, aldrig pengar, aldrig siffror i spelet.
- Hunden är ett rykte som folk är oense om, aldrig ett faktum.
- Den som mådde dåligt (`ren:1`) förvrängs aldrig och blir aldrig ett skämt.
- Bara i stan, aldrig hos Styggen. I sluten bara de bekanta ansiktena i B.
- Ett nytt rykte: en rad i `RYKTE` med tre versioner, tre svar när det är sant och tre när det är förvrängt. Texten måste fungera efter både "Korvgubben" och "du", annars `s:1`.

## Pröva
Testmenyn, gruppen "Stan minns": plantera ett rykte, låt dagar gå, se vem som vet vad. Inget sparas. Test: `python3 tests/minns.py` och `python3 tests/aterliv.py`. I andra tester är minnet av om inte `window.MINNSTEST` är satt.

## Gubben
Han har ett eget minne (`S.gubben`) och är inte med i ryktena: ingen sprider något om honom.

## Dagen efter (`src/efterspel.js`)
Ägaren spelade nio kvällar utan att märka ett enda rykte. Minnena fanns och spreds, men det krävdes tur att möta rätt person. Nu gäller:
- **Mer blir minnen:** fyllan (när fler än han själv ser den, eller när kvällen tar slut på puben), dansen, magen, fingret (tredje gången samma kväll), kön han lämnade, masken och den han portade.
- **Morgonen efter:** det tyngsta från i går blir en rubrik i telefonen, och någon skriver (`EFTSMS`): Micke, Maggan, Benny, ett okänt nummer eller grannen två trappor upp. Alla går att svara.
- **Vid luckan:** så länge något från de senaste fyra dagarna är osagt (`MINNS.osagt()`) frågar nästa kunder om det, två säkra gånger per kväll (`MINK_.sakert`). Roffe väljer: säga som det var, neka eller göra det värre.
- **På gatan:** två som står nära Roffe pratar om det, eller en i telefon, högst två gånger per kväll.
- Ingen vet något som ingen såg. Aldrig moral, pengar eller fler kunder.
