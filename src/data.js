"use strict";
/* ===== FIGURER ===== */
/* mannen i kostym heter Ferm ända till slutfilmerna. Först då står det vem han är (SLUT.spela, start) */let satVisa=0;
const SP={
roffe:{n:"Roffe",w:1.2,b:8,h:-105,short:1,skin:"#dfa68c",coat:"#17181d",kind:"sweat",print:1,leg:"#2d3038",hair:"#6f6259",hs:"shaved",goat:["#9c9085","#d8d2c6"],eye:"#3f5a70",v:120,bx:"jeans"},
/* Roffe i bastun: ett stort vitt badlakan från bröstet och ner, utan märke, och tofflor. Samma kropp, bara andra kläder */
badroffe:{n:"Roffe",w:1.2,b:8,h:-105,hy:59.5,short:1,skin:"#dfa68c",coat:"#e2dccd",kind:"tee",rock:"#e2dccd",leg:"#dfa68c",hair:"#6f6259",hs:"shaved",goat:["#9c9085","#d8d2c6"],eye:"#3f5a70",v:120,sk:"fin",skf:"#5a3f2e"},
hund:{n:"Roffe",dog:1,h:0,v:62},

borje:{bl:"borje",n:"Börje",w:1.14,b:6,h:-12,hy:60.5,skin:"#e9b799",coat:"#161d30",kind:"vest",vest:["#b07c38","#55331a"],leg:"#24262e",hair:"#38281f",hs:"crop",eye:"#6b5240",ring:1,v:135,dead:1,bx:"jeans",ax:.97},
pant:{bl:"pant",n:"Rosa Pantern",w:1.1,b:4,h:-4,skin:"#e3ac90",coat:"#ee4390",kind:"tee",leg:"#2b2f3a",hair:"#75675c",hs:"shaved",gam:1,v:145,ac:[["kedja","#c9a14a","34"]],bx:"cargo",hk:.05,sk:"gympa",skf:"#d0c8ba"},
kent:{bl:"kent",n:"Kommun-Kent",w:.95,skin:"#e6b797",coat:"#7f8b99",kind:"suit",leg:"#444c58",hair:"#a58a5a",hs:"side",gl:"#444",v:165,clip:1,ac:[["bricka","#2f5f8a"]],hk:.04,ax:.9},
krister:{bl:"krister",n:"Krister",w:1,skin:"#dfa288",coat:"#e4ddca",kind:"suit",leg:"#33415c",hair:"#6b4a2e",hs:"slick",v:180,ac:[["halsduk","#6f2f2c","#8c4a3c"]],vila:["ficka"],sc:1.02},
ketch:{bl:"ketch",n:"Ketchuptanten",w:1.05,h:-8,skin:"#efc4a9",coat:"#a8485a",kind:"long",leg:"#54424c",hair:"#c9c3bb",hs:"bun",gl:"#83323f",v:300,b:5,sc:.93,hk:.1,ax:.88,ac:[["halsduk","#5d6f63","#c9bfa4"],["vaska","#4a2c28","#5f3a32"]]},
stefan:{bl:"stefan",n:"Stängnings-Stefan",w:1,skin:"#dba788",coat:"#2f5d73",kind:"zip",leg:"#3a3a40",hair:"#5e4630",hs:"short",v:175,b:2,ac:[["bricka","#8f3a2c"]],bx:"cargo",sk:"kanga"},
kalle:{bl:"kalle",n:"Kokt-Kalle",w:.95,skin:"#e6b697",coat:"#c08a2e",kind:"zip",leg:"#384456",hat:"cap",hc:"#33506b",hair:"#6b5236",v:190,b:3,bx:"jeans",hk:.06,vila:["ficka","ficka"],ac:[["halsduk","#47586a","#b9a66e"]]},
polis:{bl:"polis",n:"Polisen",w:1.08,h:4,skin:"#dfae8e",coat:"#1f2d4a",kind:"zip",leg:"#171e2d",hat:"cap",hc:"#151d30",hair:"#4a3626",must:"#4a3626",txt:"POLIS",v:150,b:2,sc:1.03,ac:[["balte","#17171a"]],bx:"cargo",sk:"kanga",skf:"#1f1d1e",vila:[0,"hips"]},
/* kunden som väntar hela kvällen i kapitel 4 */
lasse:{bl:"lasse",n:"Rune",w:1,skin:"#d9a084",coat:"#23262b",kind:"zip",leg:"#34322f",hair:"#8f8a80",hs:"bald",v:118,b:3,sc:.98,hk:.12,bx:"jeans",sk:"kanga",gam:1,vila:["ficka","ficka"]},
sista:{bl:"sista",n:"Kunden",w:.97,skin:"#dca98a",coat:"#5f6b58",kind:"zip",leg:"#353a44",hair:"#6a5a48",hs:"short",v:205,b:2,hk:.06,bx:"jeans",vila:["ficka","ficka"],ac:[["halsduk","#6b6f76","#8f8a7a"]]},
/* Sista Utvägen: personalen och stammisarna. Micke blir ordningsvakt i en senare session */
maggan:{bl:"maggan",n:"Maggan",w:.98,skin:"#e0ab8d",coat:"#3a4a42",kind:"shirt",leg:"#26282e",hair:"#8a3f2a",hs:"bun",gam:1,v:225,b:2,sc:.97,ax:.9,bx:"jeans",sk:"kanga"},
micke:{bl:"micke",n:"Micke",w:1.14,h:6,skin:"#c98f6e",coat:"#1c1f24",kind:"zip",leg:"#1b1d22",hair:"#1f1a17",hs:"crop",must:"#1f1a17",v:120,b:3,sc:1.07,ax:1.02,bx:"cargo",sk:"kanga",skf:"#17181a",ac:[["bricka","#c9b98a"]]},
uffe:{bl:"uffe",n:"Uffe",w:1.08,skin:"#d98f78",coat:"#5a4a3a",kind:"zip",leg:"#3a3c42",hair:"#a39a8c",hs:"bald",must:"#a39a8c",v:135,b:5,hk:.1,bx:"jeans",sk:"kanga",hat:"flat",hc:"#3b4238"},
lena:{bl:"lena",n:"Lena",w:.95,skin:"#e3b094",coat:"#6d3a4a",kind:"long",leg:"#2b2d35",hair:"#c9a05a",hs:"bob",gam:1,v:245,b:2,sc:.95,ax:.88,ac:[["halsduk","#3f5a5a","#8fa39a"]]},
ronny:{bl:"ronny",n:"Ronny",w:1,skin:"#cf957a",coat:"#2c3f5a",kind:"zip",leg:"#39414f",hair:"#5a4030",hs:"side",must:"#5a4030",v:155,b:3,hk:.08,bx:"jeans",vila:["ficka"]},
bettan:{bl:"bettan",n:"Bettan",w:1.05,skin:"#e6b79c",coat:"#4a5a3a",kind:"zip",leg:"#2f3138",hair:"#6b3a2a",hs:"curl",gl:"#5a2a2a",v:260,b:4,sc:.95,ax:.9,ac:[["vaska","#4a3a2a","#2f261c"]]},
grossen:{bl:"grossen",n:"Grossen",w:1.2,skin:"#d79a7a",coat:"#4a5648",kind:"shirt",leg:"#2c2e33",hair:"#8a8378",hs:"crop",must:"#8a8378",v:105,b:7,sc:1.02,ax:1,bx:"cargo",sk:"kanga",hat:"flat",hc:"#2f3a34",ac:[["handduk","#b8ad93"]]},
arne:{bl:"arne",n:"Arne",w:1.12,skin:"#d29a78",coat:"#4c5a3a",kind:"shirt",leg:"#3b4a63",hair:"#a9a294",hs:"crop",must:"#a9a294",v:125,b:6,sc:.99,ax:1,hk:.08,bx:"lapp",sk:"kanga",hat:"flat",hc:"#5a4a34",vila:["ficka","ficka"]},
 /* skivvändaren på rejvet i skogen (rejvet.js) */kada:{bl:"kada",n:"DJ Kåda",w:.98,skin:"#d8a486",coat:"#23252b",kind:"zip",ty:"huva",leg:"#2d3038",hair:"#2a201c",hs:"messy",v:215,b:1,sc:1,bx:"cargo",sk:"gympa",skf:"#8d8f94",ac:[["lur","#23252b","#c23a9a"]]},
 siv:{bl:"siv",n:"Siv",w:1,skin:"#e2b294",coat:"#7a3a3a",kind:"shirt",leg:"#3a3a44",hair:"#c9c3b4",hs:"bun",gam:1,v:245,b:4,sc:.92,ax:.9,bx:"jeans",sk:"kanga",ac:[["halsduk","#4a6a5a"]]},
 benny:{bl:"benny",n:"Benny",w:1.02,skin:"#dba284",coat:"#e0d8c4",kind:"shirt",leg:"#23262c",hair:"#6b4a2c",hs:"side",v:165,b:3,sc:1.02,ax:.96,sk:"gympa",ac:[["handduk","#8c2f26"]]},
/* bara i de stora filmscenerna (bio.js) */
 polis2:{bl:"polis2",n:"Polisen",w:.96,hc:"#151d30",skin:"#d8a585",coat:"#1f2d4a",kind:"zip",leg:"#171e2d",hair:"#7a4a2c",hs:"bun",txt:"POLIS",v:215,sc:.98,ax:.92,ac:[["balte","#17171a"]],bx:"cargo",sk:"kanga",skf:"#1f1d1e"},
 /* prästen på Kyrkbacken: en äldre man med rundkrage */prast:{bl:"prast",n:"Prästen",w:.98,skin:"#dcab90",coat:"#1a191d",kind:"long",leg:"#1b1a1e",hair:"#b4ada0",hs:"bald",gl:"#2a2a2a",v:118,b:3,gam:1,hk:.08,ax:.9,sc:1,sk:"fin"},
 /* läkaren som tar emot blodet (sjukhuset.js). Vem han påminner om sägs aldrig */tand:{bl:"tand",n:"Doktor Tandberg",w:.94,h:6,skin:"#d5d2d4",coat:"#d9d7cb",kind:"long",leg:"#141317",hair:"#0e0d11",hs:"slick",v:84,hk:-.03,ax:.92,sc:1.07,eye:"#6e2a22",krg:["#d9d7cb","#7a1518"],sk:"fin",skf:"#0d0c0e"},
 skot:{bl:"skot",n:"Sjuksköterskan",w:1,skin:"#b98462",coat:"#7fa3a8",kind:"tee",leg:"#6f9398",hair:"#2a2019",hs:"short",v:190,sc:1,sk:"gympa",ac:[["bricka","#e2ddcb"]]},
 sjukroffe:{n:"Roffe",w:1.2,b:8,h:-105,hy:59.5,short:1,skin:"#dfa68c",coat:"#b9c9c6",kind:"tee",leg:"#b9c9c6",hair:"#6f6259",hs:"shaved",goat:["#9c9085","#d8d2c6"],eye:"#3f5a70",v:120},
 /* den äldre mannen med tidningen (gubben.js, GUBBEN_SYSTEM.md). Samma figur på gatan, i kyrkan och i sluten. slit: trasigt blixtlås med tröjan under, skagg: helskägg, vante: vantar utan fingrar, rodn: röd om näsa och kinder */
 gubben:{pa:"gubben",mo:"gubben",smuts:1,bx:"lapp",n:"Gubben",w:.98,skin:"#cf9c80",coat:"#55513a",kind:"zip",slit:"#7d6a52",leg:"#2e2d30",hair:"#b8ad9a",hs:"side",hat:"beanie",hc:"#26292d",must:"#c0b6a2",skagg:["#b5aa96","#cfc5b1"],bryn:1,rodn:1,vante:"#2f3230",eye:"#5d6f78",gam:1,v:92,b:1,hk:.13,sc:.96,ax:.92,sk:"kanga",skf:"#3b322a",lapp:"#37342a"},
/* en äldre herre i mörk kostym. Hornen är bara en skugga (djavul i gfx.js) */satan:{bl:"satan",get n(){return satVisa?"Satan":"Ferm"},w:.98,h:5,skin:"#c79a7e",coat:"#1d1a22",kind:"suit",leg:"#19171d",hair:"#8f8a88",hs:"slick",djavul:1,goat:["#6d6765","#a39c98"],slips:[.3,.035,.075],nasduk:"#8a1f2e",eye:"#a8701c",gam:1,v:70,sc:1.06,skf:"#0d0c0e",sk:"fin",hk:-.03},
};
/* tonlägen: sark, snall, konf, neka. [replik, ton, svar, 1=kunden vinner, handling i MOR (moral.js)] */
const TY={
meny:{sp:{bl:"meny",n:"Menyläsaren",skin:"#e2b295",coat:"#5b7285",kind:"zip",leg:"#3b3f49",hair:"#7a5a3a",hs:"short",gl:"#333",v:170,b:1.5,hk:.07,bx:"jeans",ac:[["ryggsack","#6b5a3c","#3f3626"]],vila:[0,"ficka"]},ex:[
{q:"Jag har läst menyn nu. Vad finns det?",o:[["Korv. Och hamburgare.","snall","Jaha. Stod det?"],["Det som står på menyn du precis läste.","sark","Den var ganska lång."],["Fyra rader. Jag räknade medan du läste.","sark","Fem. Du har stavat fel på en.",1]],t:"…Jag tar väl nåt då."},
{q:"Vad skulle du rekommendera?",o:[["Att du bestämmer dig.","sark","Du är väldigt rak."],["Korven är bra ikväll.","snall","Bara ikväll?"],["Kebaben. Där borta. Långt bort.","konf","Jag kom därifrån. De skickade mig hit.",1]],t:"Du ser osäker ut."}]},
simon:{sp:{skf:"#d0c8ba",bl:"simon",n:"Swish-Simon",skin:"#c98d68",coat:"#2e6e62",kind:"zip",leg:"#2c3140",hat:"cap",hc:"#d6d0c2",hair:"#2a2019",phone:1,v:200,bx:"cargo",hk:.09,ac:[["lur","#23252b","#b8462e"]],vila:["ficka","ficka"]},ex:[
{q:"Om jag tar en, vad gör vi för deal då?",o:[["Du betalar och får en korv.","sark","Så det är en grunddeal."],["På vilken prestation?","sark","Aj."],["Ingen rabatt, men jag bjuder på servett.","snall","Då kör vi. Skaka hand."]],t:"Okej okej. Fullpris. Hård förhandlare."},
{q:"Kan jag swisha på måndag?",o:[["Kan du äta på måndag?","sark","…Touché."],["Nej. Nästa.","neka","Vilken måndag trodde du att jag menade?"],["Vilken måndag?","snall","Det får vi ta då."]],t:"Fredag? Nu? Okej, nu."}]},
bengt:{sp:{bl:"bengt",n:"Bussrems-Bengt",w:1.05,skin:"#d79f83",coat:"#6d5a44",kind:"long",leg:"#3d3a35",hair:"#8f877c",hs:"bald",must:"#8f877c",v:140,b:4,hk:.11,ax:.9,sc:.98,hat:"flat",hc:"#574b3a",lapp:"#4a3626",ac:[["halsduk","#6e3a30","#a88a55"]],vila:["ficka"]},odd:["en bussremsa från 2009","en halv trisslott","ett pantkvitto på 14 kronor","ett presentkort på en videobutik","en skärmdump på någon annans betalning"],ex:[
{q:"Tar ni bussremsa?",o:[["Det är en korvvagn.","sark","Den har hjul."],["Visa. …Den gick ut 2011.","sark","Det gjorde vi alla."],["Kontanter eller kort.","snall","Vi börjar med korven, så ser vi."]],t:"Jag tolkar det som ett ja."},
{q:"Jag har ett dokument här som är värt pengar.",o:[["Du har skrivit det själv.","sark","Därför vet jag att det är äkta."],["Vad står det?","snall","'Värt pengar.'"],["Ut ur kön.","neka","Det är utomhus."]],t:"Tystnad är också ett avtal."}]},
sture:{sp:{bl:"sture",n:"Stureplanskrigaren",w:1,skin:"#e6b18e",coat:"#26334f",kind:"suit",leg:"#e3dcc8",hair:"#b88d45",hs:"slick",v:185,hk:-.04,sc:1.02,ax:.98,skf:"#5b3421",ac:[["halsduk","#b9ab90","#8d7d62"]],vila:["ficka"]},hot:1,ex:[
{q:"Bror, har du inget starkare?",o:[["Du ser ut att få halsbränna av tandkräm.","sark","Jag åt en hel jalapeño på en afterwork."],["Jag kan göra den stark.","snall","Gör den livsfarlig. Men lite sås vid sidan av."],["Drick ett glas mjölk först, så tar vi det sen.","sark","Finns det laktosfri?",1]],t:"Han stirrar. Respekt."},
{q:"Vet du vem min pappa är?",o:[["Nej. Vet du?","sark","Alltså. Oftast."],["Han som köpte korv här klockan nio?","sark","…Sa han nåt om mig?"],["Vet han vem du är?","konf","Vi pratas vid vid jul."]],t:"Han är i alla fall i styrelsen."}]},
viktor:{sp:{skf:"#2f6a8a",bl:"viktor",n:"Väntetids-Viktor",w:.9,h:4,skin:"#e4b498",coat:"#8b3f3a",kind:"zip",leg:"#2e3540",hair:"#3c2c20",hs:"short",v:195,sc:.97,bx:"jeans",ac:[["vaska","#5a4a35","#3a2f23"]],vila:["hips"]},ex:[
{q:"Hur lång väntetid är det egentligen?",o:[["Just nu ungefär en idiot längre än nödvändigt.","sark","Menar du han bakom mig?"],["Två minuter från att du beställer.","snall","Så klockan har inte ens startat?"],["Du har väntat i nio sekunder.","sark","Det kändes längre."]],t:"Och nu gick det ännu mer tid."},
{q:"Jag har stått här i tio minuter.",o:[["Du har pratat i nio.","sark","Då har jag väntat i en. Det är ändå väntan."],["Förlåt. Vad får det vara?","snall","Nu blev jag stressad."],["Då kan du gå i tio också.","neka","Det här skriver jag om."]],t:"Elva nu."}]},
isab:{sp:{bl:"isab",n:"Influencer-Isabelle",w:.86,skin:"#e9bd9f",coat:"#d8c9b0",kind:"long",leg:"#2f2f38",hair:"#d8b26a",hs:"long",phone:1,v:270,sc:.96,ax:.88,ac:[["halsduk","#a9605c","#c98d80"],["vaska","#5b2f33","#7a4246"]]},ex:[
{q:"Kan jag få en gratis om jag taggar dig?",o:[["Jag kan tagga dig hos Arbetsförmedlingen.","sark","De följer mig redan."],["Hur många följare?","snall","437. Men väldigt engagerade."],["Du får exponering om du går ur ljuset.","sark","Alltså det var ganska bra."]],t:"Jag la ut din tystnad. Den går bra."},
{q:"Kan du göra korven lite mer estetisk?",o:[["Den är böjd. Det är hela uttrycket.","sark","Rått."],["Jag kan vända den mot ljuset.","snall","Vi gör tre tagningar."],["Nej.","konf","Filmar du? Jag filmar."]],t:"Han är så autentisk att det är jobbigt."}]},
trev:{sp:{skf:"#23242a",bl:"trev",n:"Den trevliga kunden",w:1,skin:"#cf9a76",coat:"#d6a33c",kind:"zip",leg:"#41506b",hair:"#2b211b",hs:"curl",v:220,smile:1,b:2,bx:"jeans",ac:[["halsduk","#3f6b62","#d9cda9"]],vila:["ficka"]},ex:[
{q:"God kväll! Vilken fin vagn. Hur mår du?",o:[["Vad vill du?","sark","En korv. Och att du ska ha det bra."],["Det är okej. Tack.","snall","Vad skönt att höra!"],["Är du från kommunen?","sark","Nej, från Skarpnäck."]],t:"Ta den tid du behöver."}]},
radd:{sp:{bl:"radd",n:"Den konflikträdda",w:.9,skin:"#ecc5ac",coat:"#8c94a0",kind:"zip",leg:"#4d5361",hair:"#a37b4c",hs:"bob",v:240,sc:.94,ax:.86,hk:.1,ac:[["halsduk","#7a5a78","#a78ba0"]],vila:["ficka","ficka"]},rev:1,ex:[
{q:"Förlåt. Nej, det var inget. Allt är jättebra.",o:[["Säg det då.","konf","Nej nej. Jag skriver det sen."],["Säkert?","snall","Absolut. Jag vill verkligen inte vara till besvär. En korv."],["900 ord eller fler?","sark","Hur visste du?"]],t:"Jag går lite åt sidan så jag inte stör."}]},
goran:{sp:{bl:"goran",n:"Göran",w:1.1,skin:"#d99c80",coat:"#4c5a49",kind:"zip",leg:"#38393d",hair:"#756b60",hs:"bald",v:150,b:6,sc:1.04,hat:"beanie",hc:"#7a3a2a",must:"#756b60",bx:"lapp",sk:"kanga",vila:["hips"]},ex:[
{q:"Senapen förra gången var en skandal. Efter ikväll kommer jag aldrig tillbaka.",o:[["Ska vi skaka hand på det?","sark","Jag menar allvar."],["Tråkigt att höra.","snall","Det ska det vara."],["Lovar du?","sark","På heder och samvete. En korv."]],t:"Det är sista gången du är tyst mot mig."}]},
jurist:{sp:{bl:"jurist",n:"Den självutnämnda juristen",w:.95,skin:"#e1ae90",coat:"#4b3a55",kind:"suit",leg:"#33303c",hair:"#5a4a3c",hs:"side",gl:"#222",v:175,sc:.98,hk:.05,ax:.9,lapp:"#6b4a34",ac:[["vaska","#6a4128","#472a1b"]],vila:[0,"hips"]},ex:[
{q:"Du är enligt lag skyldig att ge mig gratis senap.",o:[["Vilken lag?","snall","Den om senap."],["Du har läst en paragraf på toaletten.","sark","Två. Det var kö."],["Då ses vi i tingsrätten.","konf","Har de öppet nu?"]],t:"Tystnad är ett erkännande. Det har jag läst."},
{q:"Jag har rättigheter.",o:[["Och jag har öppettider. Vi är båda besvikna.","sark","Det där går att överklaga."],["Du har rätt till en korv för 40 kronor.","snall","Jag accepterar under protest."],["Du har rätt att gå.","neka","Jag vill ha det skriftligt."]],t:"Jag åberopar servetten."}]},
fred:{sp:{skf:"#a07c4a",bl:"fred",n:"Fredagsalkisen",w:1.05,skin:"#d98d78",coat:"#7a8291",kind:"zip",leg:"#3d4558",hair:"#8c6a3e",hs:"messy",v:155,sway:1,b:5,bx:"lapp",sk:"kanga",hk:.06,ac:[["halsduk","#2d4f86","#d8c447"]]},ex:[
{q:"Brorsan. Jag känner ägaren.",o:[["Vad trevligt. Hälsa honom.","sark","Ska jag göra! Vem är du?"],["Var är din jacka?","snall","Den gick hem tidigare."],["Du håller upp vagnen just nu.","sark","Varsågod."]],t:"Fan vad du lyssnar bra."},
{q:"Är det här taxikön?",o:[["Ja. Den kommer med bröd.","sark","Till Bagarmossen."],["Taxi är där borta. Vill du ha mat?","snall","Jag vill ha båda men samma bil.",0,"hjalptFull"],["Nej.","konf","Är det säkert? Du har ju lampa."]],t:"Han kör inte om man inte säger adress."}]},
turist:{sp:{bl:"turist",n:"Turisten",w:1,skin:"#f0c3a8",coat:"#c4553d",kind:"zip",leg:"#b9a985",hat:"cap",hc:"#e6dfcd",hair:"#c79a55",v:215,b:3,bx:"cargo",ac:[["ryggsack","#39617a","#27404f"],["kamera","#2a292c"]]},ex:[
{q:"Hello! Is this the Vasa Museum?",o:[["Yes. It sank.","sark","Oh no! Recently?"],["No. But I have korv.","snall","I will have one korv museum."],["Ja.","sark","Amazing. It is smaller than I thought."]],t:"So quiet. So Nordic."}]},
};
const CHAT={
 /* burkarna (ingen.js): var och en säger sin egen rad */gubbBurk1:["vänta hjälper han nån"],gubbBurk2:["KLIPP DET DÄR"],gubbBurk3:["Han är nog ganska snäll egentligen."],gubbBurk4:["han kommer förneka det imorgon"],gubbSand:["lol","alltså nej","varför filmar du honom","han ser trött ut ju","detta är inte kul"],
 gubben:["Vem är gubben där bakom?","Ge honom en korv för fan.","Han verkar rätt skön ändå."],gubben2:["Han sitter där ibland ju.","Han verkar rätt skön ändå.","Ge honom en korv för fan."],gubbenKam:["Är det bara jag som såg honom i kameran?","Han stod ju precis där?"],gubbenMod:["Låt honom vara."],
full:["ROFFE ÄR JU PACKAD","Han har stått och vänt samma korv i tre minuter.","Är det där senap eller öl?","Mod_Pelle: Ska vi stänga för idag kanske?","Han glömde ju precis vad han sålde.","Det här kommer inte sluta bra."],
ligger:["Vem fan ligger bakom vagnen?","Kan någon hjälpa den där killen?","ring nån då","han andas. bra."],
stold:["HAN TOG DEN","STOPPA HONOM","ROSA HAR DEN","spring gubbe spring","korven brinner sen spring","det där är stöld","han gick bara fram och TOG den"],
jakt:["SPRING","han är 50 plus låt honom vara","KORVEN BRÄNNS","ta vänster","jag håller på Rosa","vem vaktar vagnen??"],
fall:["HAN RAMLADE","aj aj aj","det där gjorde ont i mig","ingen såg det. alla såg det.","klipp det"],
klinch:["DE BROTTAS","TVÅ GUBBAR EN KETCHUP","är det här en dans","KNÄNA","boka ett rum"],
hemma:["HAN FICK DEN","REKT","ordningen är återställd","korven är svart men äran är hel"],
gatan:["Vad händer därborta?","Är det samma snubbe som igår?","Roffe det står någon bakom dig.","vad håller de på med"],
taxi:["Zooma på taxin.","fel taxi igen lol"],
bakom:["VAD HÅLLER HAN PÅ MED DÄR BAK?","ZOOMA INTE"],
latfolk:["Mod_Pelle: Låt folk vara ifred."],
gathund:["Killen med hunden är fortfarande kvar.","HUND","vem är den bra hunden"],
undan:["han kom undan","ROSA 1 KORV 0","nån såg var han gömde den","han kommer tillbaka"],
sab:["VAD GJORDE STOLEN","han välte den med FLIT","anarki","ring grannsamverkan"],
spring:["BÖRJE HAR AKTIVERATS","DET VAR HANS BURGARE","ROSA HAR GÅTT FÖR LÅNGT","JAG HAR ALDRIG SETT HONOM RÖRA SIG SÅ FORT"],
small:["OJ","han slog honom","den där kände jag härifrån","klipp det","peka inte på maten","rosa är nere","är det ens lagligt"],
polis:["POLISEN ÄR HÄR","säg ingenting","han bjuder väl inte på korv nu","det var nån annan korvgubbe","jag har klippet om ni vill köpa"],
slakt:["HAN ÅT HUVUDET","det där är inte livsmedelsgodkänt","ring kommunen","klippte någon det??","kunden var i alla fall varm","JAG ÄTER JU","fem av fem","han tuggar med öppen mun","står det på menyn?"],
hund:["HAN HAR HORN","VAD ÄR DET DÄR","det där är inte samma kille","han växte precis","ring nån","är det en HUND"],
ter:["han är tillbaka","vi låtsas som ingenting","nån som såg det där?","tröjan höll iaf"],
sark:["HAHAHA","KLIPPA DET DÄR","rekt","aj","den satt","jag dör","skriv upp den"],
tyst:["han säger inget","tystnaden…","blicken alltså","mästerklass","ljudet dog? nej"],
lose:["HAN BLEV ÄGD","kunden vann den","Roffe 0 kunden 1","aaaaj","ta en kaffe Roffe"],
finger:["HAN GAV FINGRET","internationellt språk","mamma titta inte","5/5 service","KLIPPA DET","så säger man hej i Stockholm"],
finger2:["BÅDA HÄNDERNA","STEREO","dubbelt upp","han menar allvar","tio av tio"],
mask:["GASMASKEN ÄR PÅ","VAD HÄNDER","han dansar???","SKRUVA UPP","grannarna ringer polisen","polisen dansar också","bästa korven i mitt liv","168 BPM"],
neka:["PORTAD","hejdå","han kommer tillbaka imorgon","ännu en stjärna"],
snall:["vem är det här","är han sjuk?","jag gillar inte det här","blev han hackad"],
brand:["DET RYKER","den är svart","brandkåren sa hej","kol med bröd"],
borje:["BÖRJE ÄR HÄR","VÄSTEN!!!","DET ÄR BÖRJE","han har burgarna","två hamburgare. alltid två"],
offer:["VARFÖR TAR HAN DEN INTE","TA BURGAREN FÖR HELVETE","han bjuder på sin EGEN","historia skrivs"],
vol:["VOLYMNIVÅ 3","FÖRHANDLINGARNA HAR BRUTIT SAMMAN","HAN HAR INTE ENS ÄNDRAT ANSIKTSUTTRYCK"],
max:["RIP HÖRLURAR","jag har grannar","HAN HÅLLER FORTFARANDE FRAM DEN","mamma vaknade"],
fred:["FREDEN ÄR SÄKRAD","HISTORISKT AVTAL","diplomati","tack"],
rosa:["ROSA!!!","ROSA PÅ HÖGER SIDA","DET ÄR HAN","Roffe titta inte","ROSA LARM"],
kom:["är det kommunen","måttband = kommunen","GÖM SKYLTEN","han har pärm"],
inget:["sämsta avsnittet hittills","säg nåt då","vänta lite… nej","låt människan äta"],
tel:["RINGER IGEN","svara inte","SVARA","det var inte jag"],
cross:["ALLA TITTAR","DET HÄNDER","jag väckte min bror för det här","SPELA IN"],
stang:["är det stängt?","STEFAN","han står alltid där","släck lampan"],
kombo:["andas Roffe","OJ OJ OJ","han kokar","spela in spela in"]};
const USERS=["KorvKungen92","ExistenzVeteran","SwishPåMåndag","FlashbackFrank","KetchupTanten","PinkAlert","BörjeFan","KoktMedBröd","VästWatch","Mod_Jesper","KorvArkivet","SL_Inspektören","xX_senap_Xx","Gun-Britt"];
const CALLS=[["Säljer ni korv?",["Nej. Det här är Riksbanken.","Ja."],["Jag visste det. *klick*","Oj. Jag hade inte tänkt längre än så."]],
["Är korven vegetarisk om man tar bort korven?",["Då är det bröd.","Fråga brödet."],["Så ja?","*lång tystnad* Det svarade inte."]],
["Har ni öppet när ni har stängt?",["Bara för dig. Så nej.","Ring igen när vi har stängt, så får du se."],["Det var elakt. Vilken tid?","Smart."]],
["Kan jag boka bord?",["Det finns en papperskorg med utsikt.","För hur många?"],["Fönsterplats?","En. Men jag vill sitta avskilt."]],
["Är Börje där?",["Han äter.","Vem är det som frågar?"],["Säg att det var hans fru.","Hans fru."]]];
const ACH={
oppna:["Öppet tills någon förstör det","Öppna luckan."],forsta:["En korv från ett nervsammanbrott","Servera din första kund."],
tyst:["Perfekt tystnad","Svara fem kunder med ingenting."],port:["Nästa","Porta tre kunder."],
ket:["Ketchupkrisen","Byt flaskan trots allt."],borje:["Enter Börje","Möt Börje."],max:["RIP hörlurar","Upplev Börjes högsta volym."],
fred:["Han tog den","Få någon att acceptera hamburgaren."],rosa:["Rosa larm","Se Rosa Pantern."],mott:["Granne med kaos","Prata med Rosa Pantern."],small:["Peka inte på maten","Ge Rosa Pantern en smäll."],tjuv:["Tillbaka i vagnen","Ta tillbaka något som Rosa Pantern stal."],klinch:["Två vuxna män","Hamna i dragkamp med Rosa Pantern."],borjes:["Det där är Börjes","Se Börje springa."],
kent:["Komplettering av kompletteringen","Överlev Kommun-Kent."],
forhor:["Inget att anmärka på","Klara ett polisförhör."],gomd:["Bara sopor","Göm dig för polisen."],gripen:["Rätten att vara tyst","Bli gripen."],
kombo:["Djupa andetag","Lugnade sig. Den här gången."],
stang:["Den sista kunden","Stäng luckan för Stefan."],
goran:["Det var en kort evighet","Göran kommer tillbaka."],bengt:["SL accepterar inte korv","Ta emot fem av Bengts betalningar."],
pant:["Pant-Pelle","Samla tio burkar."],finger:["Internationell handsignal","Ge en kund fingret."],finger2:["Stereo","Ge fingret med båda händerna."],mask:["Gasmasken på","Ta på gasmasken och få hela gatan att dansa."],satan:["Ferm står sist i kön","Servera någon som aldrig har behövt vänta."]};
const UPS={grill:["Större grill","Två platser till på grillen. Följer med till nästa vagn.",400],kaffe:["Bättre kaffe","En stor bryggare. Fem koppar per kväll, och de hjälper mer.",250],skylt:["Köskylt","Ställs vid vagnen. Kunder väntar längre innan de klagar.",300],flaska:["Industriketchup","En riktigt stor flaska. Dubbelt så mycket ketchup varje gång.",200],mick:["Bättre mikrofon","Står på disken bredvid streamingmobilen. Donationerna blir större.",350],bord:["Två rastbord","Ställs till vänster om vagnen och står kvar i stan. Kunderna sitter ner och äter, och fler hittar hit.",350],parasoll:["Parasoller till borden","Kräver rastborden. Då sitter folk kvar även i regn och snö.",200],svar:["Telefonsvarare","Står på disken och blinkar. Busringare får prata med sig själva.",300]};
