/* ===== LANTFOLKET OCH RAGGARNA: hur de ser ut =====
   Raggarna (Conny, Tompa och Mona), bönderna (Göte, Ingvar och Britta) och de åtta i Kyrkbyn. Egna figurer, inga förebilder ur verkligheten eller tv.
   Kropp, ärmar, ben och händer kommer från folkets former (FOLKM). land är huvudet och det de har på sig ovanpå (landmodell.js, LANDM i blmodell.js): det görs i verktyg/blender/land.py. stovel: gummistövlar. bar: bar överkropp, med egen bål och egna överarmar (<namn>_bal och <namn>_arm).
   Vad de säger och var de syns står i lantfolk.js. bl säger till byggtrådarna att huvudet inte ska skulpteras */
const LANTF={
 conny:{n:"Conny",nave:.94,w:.95,skin:"#dfae92",coat:"#dfae92",kind:"tee",bar:1,leg:"#465c75",hair:"#b18b4c",must:"#a07a40",v:168,b:1.5,sc:1.05,ax:.95,hk:-.03,bx:"jeans",sk:"kanga",skf:"#3a2418",gam:1,vila:["ficka","ficka"]},
 tompa:{n:"Tompa",nave:1.14,w:1.15,skin:"#d99d80",coat:"#d99d80",kind:"tee",bar:1,leg:"#3a4a5e",hair:"#1f1815",v:122,b:8,sc:.95,ax:.98,bx:"jeans",sk:"kanga",skf:"#1f1c1b",gam:1,vila:["hips",0]},
 mona:{n:"Mona",w:.9,skin:"#ecbb9f",coat:"#1c1a20",kind:"tee",bar:1,/* egna händer: monahand.py */rodl:1,leg:"#1a181d",hair:"#c9602c",eye:"#5f7d48",flort:1,naglar:"#9c1018",v:252,b:0,sc:1.0,ax:.82,fem:1,bx:"jeans",sk:"fin",skf:"#a81818",vila:["lock","hips"]},
 /* sköterskan på avdelning 7B och på sjukhuset: inte från landet, men gjord på samma sätt som raggarna (ragg_skot.py) */skot:{n:"Sjuksköterskan",w:1,skin:"#b98462",coat:"#7fa3a8",kind:"tee",bar:1,leg:"#6f9398",hair:"#2a2019",v:190,b:0,sc:1,ax:.9,fem:1,hand:.88,bx:"jeans",sk:"gympa",skf:"#e6e2d6"},
 gote:{n:"Göte",w:1.1,skin:"#d5957a",coat:"#8c3c33",kind:"shirt",leg:"#38536e",hair:"#a79f92",hc:"#4c6a3a",v:128,b:5,sc:.98,ax:1,hk:.06,sk:"kanga",gam:1,stovel:"#2f3a2e",vila:["ficka",0]},
 ingvar:{n:"Ingvar",w:1,skin:"#cf9478",coat:"#7a6a4a",kind:"sweat",leg:"#4a4a42",hair:"#9a7350",hc:"#5a3430",v:172,b:2,sc:1.04,ax:.97,hk:.04,sk:"kanga",gam:1,stovel:"#3a352c",vila:["ficka","ficka"]},
 britta:{n:"Britta",w:1.05,skin:"#e4b094",coat:"#566b80",kind:"sweat",leg:"#4a4038",hair:"#9a8a78",hc:"#a8403a",v:246,b:5,sc:.93,ax:.9,fem:1,sk:"kanga",gam:1,stovel:"#34414a",vila:["hips",0]},
 bror:{n:"Bror",w:.97,skin:"#dfae94",coat:"#6e6b5f",kind:"vest",vest:["#6a5a42","#3a3026"],leg:"#3a3630",hair:"#d9d3c6",gl:"#4a3a2a",v:96,b:2,sc:.95,ax:.9,hk:.14,sk:"fin",skf:"#33261d",gam:1},
 evald:{n:"Evald",w:1.08,skin:"#d79b80",coat:"#3f5f7c",kind:"shirt",leg:"#4a4238",hair:"#b9b0a0",must:"#c4bbab",hc:"#54503e",v:118,b:4.5,sc:1,ax:1,hk:.09,sk:"kanga",gam:1,stovel:"#2e302c",vila:["ficka","ficka"]},
 oskar:{n:"Oskar",w:1.03,skin:"#d8a082",coat:"#8a7a5c",kind:"shirt",leg:"#2f2d2c",hair:"#8a8072",hc:"#7a4a2c",v:132,b:3,sc:.98,ax:.96,hk:.06,sk:"kanga",gam:1},
 holger:{n:"Holger",w:.96,skin:"#dca98e",coat:"#33403c",kind:"suit",leg:"#2c2c2e",hair:"#a8a194",slips:[.32,.14,.12],v:142,b:2.5,sc:1.02,ax:.92,hk:.05,sk:"fin",skf:"#1d1917",gam:1},
 verner:{n:"Verner",w:1,skin:"#c98f74",coat:"#4a443a",kind:"sweat",leg:"#2b2a28",hair:"#5a5248",v:112,b:1.5,sc:1.03,ax:.97,hk:.12,sk:"kanga",gam:1,stovel:"#26282a"},
 hedvig:{n:"Hedvig",w:.94,skin:"#e2b198",coat:"#7d8764",kind:"sweat",leg:"#5a4a3c",hair:"#8a7760",v:235,b:2,sc:.93,ax:.86,hk:.1,fem:1,sk:"kanga",skf:"#4a3426",gam:1},
 signe:{n:"Signe",w:1.06,skin:"#ecc0a6",coat:"#8d6c8c",kind:"sweat",leg:"#3c3640",hair:"#ddd8cc",gl:"#7a4358",v:262,b:6,sc:.91,ax:.88,hk:.07,fem:1,sk:"fin",skf:"#4a3038",gam:1},
 elsa:{n:"Elsa",w:1,skin:"#e0ac90",coat:"#9a6450",kind:"shirt",leg:"#33343c",hair:"#70503a",gl:"#3a4a4a",v:228,b:3.5,sc:.95,ax:.89,fem:1,sk:"fin",skf:"#33261d",gam:1}};
for(const k in LANTF)Object.defineProperty(SP,k,{value:Object.assign(LANTF[k],{land:k,bl:"land",hs:"shaved"}),configurable:true});
