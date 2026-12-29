# Staden

En kort karta över var saker finns. Måtten ligger i `src/draw.js`.

- **Gatan**: vagnen, trottoaren, kajen med tre bänkar (`BANKAR`), Kebabkompaniet, Grossen, brunnen, pantautomaten. Portarna i husen går att öppna för folket (`PORTAR`, bladen ritas i `gatgfx.js`).
- **Bakgatan** (`BAK`): Sista Utvägen, uteserveringen, taxiplatsen.
- **Gränderna** (`GRAND`): vägarna mellan dem.
- **Hinder**: `HINDER` i `nemesis.js`. Bänkarna räknas in därifrån.
- **Vilka som är ute**: `STREET_LIFE_SYSTEM.md`. **Det som händer**: `AMBIENT_INCIDENTS.md`. **Puben**: `NIGHTLIFE_SYSTEM.md`.
- **Gården, skogen och Styggens stuga** hör inte till staden. Inget av folket går dit.

## Gatans längd och stadens utkant
Gatan går från `GA0` till `GA1` (`draw.js`), 320 enheter längre åt varje håll än från början. Gårdens ände (`GS0`) är oberoende av den. Bortom avspärrningarna stänger två husrader gatan, och längre bort ligger andra stranden och taken bakom husen som tecknade bilder (`plan()` i `gfx.js`), så att filmerna aldrig visar svart tomrum. Lösa högar av lådor, backar och stolar finns inte: gatan ska gå att gå på.
