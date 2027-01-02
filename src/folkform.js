/* ===== FORMERNA FÖR FOLKET PÅ GATAN =====
   Ägaren tyckte att alla såg likadana ut: de lånade formen av de namngivna kunderna, så Swish-Simon gick förbi i ny jacka hela kvällen. De här sexton finns bara för folket (FBAS i folk.js) och de nya kunderna (NYK).
   De är med flit olika i siluetten: längd, bredd, hållning, hår, huvudbonad och plagg. Byggs sist på dator (boot.js), aldrig på telefon. Kvinnor har fem:1.
   Hår och huvudbonader som bara finns här: hs pony, topp, tupp, afro, flator, och hat hatt, sjal, huva (sculpt.js). ty är sorten av jacka (plaggTyp i figur.js) */
const FFORM={
 vDun:{bl:"vDun",n:"Dunjackan",w:1.16,skin:"#e8b99e",coat:"#7a5a72",kind:"zip",ty:"dun",leg:"#2c2e36",hair:"#6a4226",hs:"pony",fem:1,v:255,b:7,sc:.94,ax:.94,bx:"jeans",sk:"kanga"},
 vLang:{bl:"vLang",n:"Den långa",w:.84,skin:"#d8a98c",coat:"#3a3d44",kind:"long",leg:"#26282e",hair:"#4a3a2c",hs:"side",hat:"hatt",hc:"#23262b",v:142,b:0,sc:1.11,ax:.88,hk:.05,sk:"fin"},
 vTupp:{bl:"vTupp",n:"Tuppkammen",w:.9,skin:"#e2b49a",coat:"#1f2024",kind:"zip",ty:"blixt",leg:"#3a2a2c",hair:"#8c2f3a",hs:"tupp",v:232,b:0,sc:1,ax:.96,hk:.07,bx:"cargo",sk:"kanga"},
 vAfro:{bl:"vAfro",n:"Afron",w:.92,skin:"#8a5a3e",coat:"#a8792c",kind:"quilt",leg:"#2b3140",hair:"#1b1412",hs:"afro",fem:1,v:248,b:1,sc:.98,ax:.9,bx:"jeans",sk:"gympa"},
 vSjal:{bl:"vSjal",n:"Sjalen",w:.93,skin:"#cc9672",coat:"#3f4a5c",kind:"long",leg:"#24262c",hair:"#20181a",hs:"bun",hat:"sjal",hc:"#8a4a52",fem:1,v:252,b:2,sc:.95,ax:.88,sk:"kanga",ac:[["vaska","#4a3a30","#2c221c"]]},
 vBred:{bl:"vBred",n:"Den breda",w:1.22,skin:"#a56d4c",coat:"#5a6068",kind:"sweat",leg:"#23252b",hair:"#1c1512",hs:"crop",v:128,b:2,sc:1.03,ax:1.08,bx:"cargo",sk:"gympa",must:"#1c1512"},
 vTant:{bl:"vTant",n:"Tanten",w:.98,skin:"#e6bba2",coat:"#6d4a58",kind:"long",leg:"#4a4048",hair:"#d8d2c6",hs:"bun",fem:1,gl:"#5a3a3a",gam:1,v:285,b:5,sc:.83,ax:.86,hk:.2,sk:"kanga",ac:[["vaska","#3c2a22","#5a4032"],["halsduk","#7d8a6a","#c2b892"]]},
 vFar:{bl:"vFar",n:"Farfar",w:1.02,skin:"#d59d82",coat:"#4a4436",kind:"shirt",leg:"#3b3a3a",hair:"#cfc8ba",hs:"bald",hat:"cap",hc:"#3a4a5a",must:"#cfc8ba",gam:1,v:112,b:4,sc:.93,ax:.92,hk:.17,bx:"lapp",sk:"kanga"},
 vHuva:{bl:"vHuva",n:"Huvan",w:.95,skin:"#6b452f",coat:"#4d5a3a",kind:"zip",ty:"huva",leg:"#2a2c33",hair:"#171210",hs:"short",hat:"huva",hc:"#4d5a3a",v:178,b:1,sc:1.02,ax:.95,hk:.1,bx:"cargo",sk:"gympa",vila:["ficka","ficka"]},
 vChef:{bl:"vChef",n:"Den stora i kostym",w:1.16,skin:"#dfa98e",coat:"#3a4252",kind:"suit",leg:"#333a48",hair:"#7a6a58",hs:"shaved",must:"#6a5a48",gl:"#2a2a2a",v:148,b:9,sc:1.05,ax:.98,sk:"fin"},
 vKort:{bl:"vKort",n:"Den korta",w:1.12,skin:"#cf946f",coat:"#8a3a30",kind:"shirt",leg:"#38404e",hair:"#2a1d16",hs:"curl",must:"#2a1d16",v:172,b:5,sc:.87,ax:.98,bx:"jeans",sk:"kanga",vila:["hips"]},
 vKappa:{bl:"vKappa",n:"Kappan",w:.86,skin:"#f0cbb2",coat:"#8c2f38",kind:"long",leg:"#1f2026",hair:"#2a1c18",hs:"long",fem:1,v:275,b:0,sc:1.03,ax:.86,sk:"kanga",ac:[["vaska","#1f1c20","#3a3034"]]},
 vGrad:{bl:"vGrad",n:"Studenten",w:.87,skin:"#e4b698",coat:"#2f6a7a",kind:"zip",ty:"dun",leg:"#4a4a4c",hair:"#7a5430",hs:"short",hat:"beanie",hc:"#b8862e",gl:"#1f1f22",v:208,b:0,sc:1.01,ax:.88,hk:.1,bx:"jeans",sk:"gympa",ac:[["ryggsack","#6a3a2c","#40241c"]]},
 vTopp:{bl:"vTopp",n:"Knuten",w:.98,skin:"#dba98a",coat:"#5f6b52",kind:"quilt",leg:"#2e2a28",hair:"#8a5a32",hs:"topp",skagg:["#8a5a32","#a06c3e"],v:194,b:2,sc:1.04,ax:.97,bx:"jeans",sk:"kanga"},
 vFlat:{bl:"vFlat",n:"Flätorna",w:.9,skin:"#7a4c34",coat:"#c9bfa8",kind:"suit",leg:"#c9bfa8",hair:"#191312",hs:"flator",fem:1,v:262,b:1,sc:1.05,ax:.87,sk:"fin"},
 vHood:{bl:"vHood",n:"Hon i luvtröjan",w:.94,skin:"#ecc3a8",coat:"#7a6aa0",kind:"sweat",leg:"#22242a",hair:"#c9a86a",hs:"pony",fem:1,v:238,b:2,sc:.92,ax:.88,sk:"gympa",phone:0,vila:["ficka",0]}};
for(const k in FFORM)Object.defineProperty(SP,k,{value:FFORM[k],configurable:true});

/* förebilderna för klädernas och kroppens former, som är gjorda i Blender och delas av alla (folkmodell.js): en per plagg och en per sorts byxa. FOLKM töjer dem sedan efter varje figurs egna mått */
const KITREF=Object.fromEntries([["blixt","zip"],["huva","zip"],["dun","zip"],["suit","suit"],["long","long"],["shirt","shirt"],["vest","vest"],["tee","tee"],["sweat","sweat"]].map(([ty,kind])=>[ty,{n:"ref "+ty,w:1,b:2,skin:"#d8a88c",coat:"#808080",kind,ty,vest:["#b07c38","#55331a"],leg:"#404040",hair:"#4a3a2c",hs:"short",v:170,ax:.94}])),
 KITBEN=Object.fromEntries([["jeans","jeans"],["cargo","cargo"],["lapp","lapp"],["strump","strump"],["fin",""]].map(([n,bx])=>[n,{...KITREF.suit,kind:bx?"zip":"suit",ty:bx?"blixt":"suit",bx}]));
