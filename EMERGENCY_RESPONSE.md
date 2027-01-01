# Bråk, vakter, polis och ambulans

Koden: `src/akut.js` (`AKUT`, inställningar i `AKUTK`, orsakerna i `TVIST`).

## Tvisten
Ett bråk har alltid en orsak: kön, spilld öl, en stöt, notan, en bild, matchen, en stol, en jacka, ett skämt, svartsjuka, jobbprat, en förolämpad vän, fel person, någon som inte vill gå, en vän som säger stopp, vart de ska, taxin eller korven. `kan` säger var orsaken passar.
Den växer i steg: prat, högre röster, knuff. De flesta tar slut innan, för att någon säger något rimligt eller en vän går emellan. Roffe kan lägga sig i, från disken eller ute. Tak per kväll: `AKUTK.tvist`, `AKUTK.knuff`.

## Micke
Hör till puben och går bara så långt som uteserveringen och gränden. Han pratar först, ställer sig emellan och visar ut. Han slår aldrig.

## Polisen
Kommer sällan (`AKUTK.polis`, högst en gång per kväll) och bara om det blev en knuff och någon ringde. Samma bil, körfält och poliser som i Roffes egna äventyr, men de är här för någon annan: `G.bil.typ` är satt och `G.lag` rörs aldrig. De pratar, kan fråga Roffe och åker.

## Ambulansen
Från ungefär 22.20, oftare än förut men aldrig två dagar i rad (`AKUTK.amb`, `ambVila`). Bakdörrarna öppnas, personen följer med in där bak, och den kör vidare framåt genom tunneln. Någon sätter sig och orkar inte upp, en vän ringer, folk ger plats, Roffe kan ringa 112 eller stanna kvar. Inga skämt om den som mår dåligt, ingen musik, inga poäng. Personen är tillbaka i stan några dagar senare.

## Vittnen och filmer
`vittna()` sparar de som faktiskt såg det, högst åtta. Den som filmade lägger ett klipp i `S.grupp.klipp`. Sänder Roffe själv går det genom `viral()` och `chat()` med orsak, som allt annat.

## Bilarna
En åt gången: `kanBil()` säger nej om polisen, taxin på bakgatan eller Roffes egen jakt använder vägen. Det finns bara en `G.bil`. De kommer in från öster och kör ut framåt genom tunneln i väster.

En eller två gånger om dagen kör en ambulans eller polisbil bara förbi med blåljusen på (`forbiTick()`, `AKUTK.forbi`). Den stannar aldrig, och någon i kön kan säga något om det. I testmenyn: Staden och folket, "Bilarna på gatan".

## Slut
Allt har en tidsgräns (`AKUTK.max`) och städar i `finally`, också om hunden kommer mitt i.
