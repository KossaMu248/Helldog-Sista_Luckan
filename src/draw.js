/* ===== RITNING ===== */
const W=2400,H=540,WX=1180,INK="#15100f";
const rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a),pick=a=>a[Math.random()*a.length|0],cl=(v,a,b)=>v<a?a:v>b?b:v;
/* fast slump. SRR minns var varje slumpföljd stod när en bild började målas, så att bilden kan målas om likadant senare (se lat() i gfx.js) */
let SRR=null;function sr(s){const g=()=>{if(SRR&&!SRR.has(g))SRR.set(g,s);s=(s*16807)%2147483647;return s/2147483647};g.st=v=>v===undefined?s:(s=v);return g}
/* målar f och lämnar tillbaka var slumpen stod innan */
function srMinns(f){const u=SRR,m=SRR=new Map();try{f()}finally{SRR=u;if(u)for(const[g,v]of m)if(!u.has(g))u.set(g,v)}return m}
/* målar f med slumpen från m, och ställer sedan tillbaka allt som det var */
function srIgen(m,f){const nu=new Map();for(const[g,v]of m){nu.set(g,g.st());g.st(v)}const u=SRR;SRR=null;try{return f()}finally{SRR=u;for(const[g,v]of nu)g.st(v)}}
const RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
function cv(w,h,k){const c=document.createElement("canvas");c.width=w*k;c.height=h*k;const x=c.getContext("2d");if(!x){c.width=c.height=0;const e=new Error("Slut på bildminne ("+Math.round(w*k)+"x"+Math.round(h*k)+")");e.minne=1;throw e}x.scale(k,k);return[c,x]}
const TUNNA_={stad:[299,-459],skog:[514,-206]},/* i stan står den i nischen i gränden. På gården vid lyktan */TUNNA={/* var han står när han doppar huvudet, räknat från tunnan */get fr(){return iSkog()?[-37,32]:[-48,-8]},get X(){return TUNNA_[iSkog()?"skog":"stad"][0]},get Z(){return TUNNA_[iSkog()?"skog":"stad"][1]}};/* vattentunnan, där Roffe kan kyla ner sig */
/* gatans ändar i spelmått (x). Husen fortsätter en bit utanför */
/* OST är hur mycket längre österut stan är sedan den byggdes ut (torget, bion, hotellet). oX(a,b): en punkt som från början låg vid x = b, vid gatans gamla ände. Är Roffe långt österut följer den med, a framför honom, så att folk och bilar alltid kommer in utanför bild och aldrig mitt framför honom. vX är samma sak åt väster */
const OST=1570,oX=(a,b)=>iSkog()?b:Math.min(b+OST,Math.max(b,P.x-WX+a)),vX=b=>iSkog()?b:Math.max(b,P.x-WX-2400);
/* KAJ är hur mycket djupare gatan är sedan kajen flyttades ut: allt som står vid vattnet ligger på Z + KAJ. GDX är hur långt österut Grossen har flyttat, KDX hur långt västerut Kommunens hus har flyttat. GARAGE är det öppna garaget där bilen står till salu */
const KAJ=150,GDX=850,/* Grossens skyltfönster: ett riktigt hål i väggen */GROF=[1462,1542,32,104],KDX=-2500,ANSL=-1615,/* anslagstavlan vid Kommunens hus */GARAGE={X:1000,x0:918,x1:1082,h:122,Z:-388};
const GA0=-560,GA1=3060+OST,/* gården är längre västerut än gatan */GS0=-1140/* gårdens ände, oberoende av gatans */,gA0=()=>iSkog()?GS0:GA0;
/* gränderna (x från, till) leder upp från gatan till bakgatan. BAK är bakgatans djup i Z, HUSF husens framkant */
const GRAND=[[330,470],[1290,1450],[2310,2450],[3640,3780],/* torget: räknas som en bred gränd */[3980,4460]],BAK=[-800,-556],HUSF=-225;
/* trottoaren: kantstenen går vid Z -148, stenen är TRO hög och bryts av gränderna. markH är markens höjd, med ett mjukt steg vid kanten */
/* ===== SISTA UTVÄGEN: mått för puben, uteserveringen, bakgården och passagen. Allt i världsmått (X, Z) =====
   NORR är hur långt upp man kan gå. PB är huset: x0-x1, bakvägg z0, fasad z1, dörrens mitt dX, bakdörrens Z bZ, golvets höjd. PUBR är ytorna norr om bakgatan där man får gå */
/* PUBD är hur mycket djupare lokalen är sedan den byggdes ut norrut (hela rutor, 12 x 29). Baren, hyllorna och Maggan står mot bakväggen och följer med. Dörrarna till toaletten och bakgården står kvar, mitt på väggarna.
   DGOLV är dansgolvet [x0, x1, z0, z1], JUKE jukeboxen */
/* toaletten: bas båsens mitt i Z (det första är gästernas, det andra Roffes), xb hur långt ut de går, pis pissoarerna (den sista är gästernas), ho handfaten */const WCX=90,/* så mycket toaletten har byggts ut västerut: båsen, pissoarerna och rännan följer västra väggen (ägaren, så att avrättningen får plats) */WCM={bas:[-1247,-1165],xb:278-WCX,pis:[-1102,-1060,-1018,-976],ho:[314,346],/* söderväggen mot bakgatan, och tvättrännan: kranarna (Z) och rännans mitt och halva längd */z1:-832,ran:[-926,-895,-864],rz:-895,rl:52};
const PUBD=348,NORR=-1290-PUBD,DGOLV=[449,740,-1492,-1290],JUKE=[752,-1290-PUBD+15],PB={x0:370,x1:804,z0:-1290-PUBD,z1:-965,dX:700,dB:28,bZ:-1236,bX:804,golv:4,rum:158},
 /* nischerna i gränden: 48 djupa urtag i husen på var sida */NISCH=[[62,160,-407,-341],[220,318,-509,-443]],
 PUBR=[[370,804,-962,-740],[376,796,-1284-PUBD,-977],/* toaletten */[204-WCX,366,-1288,WCM.z1-4],[812,1018,-1284,-854],[985,1360,-1135,-1042],[1284,1360,-1135,-740]],
 DORRAR={fram:[672,728,-1015,-915],bak:[776,836,-1264,-1208],wc:[328,414,-1266,-1214],gro:[695+GDX,751+GDX,-287,-186]},
 iRuta=(q,X,Z,r=0)=>X>q[0]+r&&X<q[1]-r&&Z>q[2]+r&&Z<q[3]-r,norrFri=(X,Z,r)=>PUBR.some(q=>iRuta(q,X,Z,r)),
 iWc=(X,Z)=>X>198-WCX&&X<=PB.x0&&Z<WCM.z1+6&&Z>-1299,iPub=(X,Z)=>!iSkog()&&(X>PB.x0&&X<PB.x1&&Z<PB.z1-3&&Z>PB.z0-9||iWc(X,Z)),
 /* Grossens lokal i huset bakom skylten, och det som står där inne */GROR=[596+GDX,884+GDX,-524,-250],GROH=[[652,-508,40,14],[742,-508,40,14],[834,-508,40,14],[606,-432,9,24],[606,-374,9,24],[606,-316,9,24],[722,-405,30,17],[822,-318,12,56],[846,-367,30,5],[862,-450,18,34]].map(h=>[h[0]+GDX,h[1],h[2],h[3]]),iGro=(X,Z)=>!iSkog()&&iRuta(GROR,X,Z+0,-8)&&Z<-244,
 /* hinder: [X, Z, halva bredden, halva djupet] */
 PUBH=[/* baren går ända in till västra väggen */[533,-1245-PUBD,161,47],[410,-1045,32,46],[410,-1145,32,46],[410,-1345,32,46],[410,-1455,32,46],[768,-1562,12,12],[JUKE[0],JUKE[1],25,14],[545,-1018,44,17],[560,-1109,44,31],[762,-1085,12,12],[655,-1003,3,27],/* toaletten: båsen, pissoarerna, handfaten, städhinken, skylten. WCM är toalettens mått */[240-WCX,-1206,38,84],[213-WCX,(WCM.pis[0]+WCM.pis[3])/2,11,(WCM.pis[3]-WCM.pis[0])/2+19],[213-WCX,WCM.rz,13,WCM.rl],[354,-936,9,42],[352,-852,9,9],/* rännan, bänken och papperskorgen */...WCM.ho.map(x=>[x,-1282,14,8]),[355,-1186,8,8],/* skylten tätt intill hinken: mitt i rummet spärrade den vägen mellan båsen och väggen */[353,-1164,8,6],[72,-396,8,8],[306,-502,12,7],[781,-996,9,10],/* muren mellan uteserveringen och bakgården */[808,-900,5,62],
  [506,-808,136,3],[640,-938,3,23],[640,-831,3,24],[425,-932,42,14],[520,-935,42,14],[605,-944,24,13],[430,-842,42,14],[530,-845,44,14],[788,-828,10,10],[662,-818,11,8],
  [985,-912,32,50],[834,-1090,15,44],[985,-1232,27,32],[832,-945,14,30],[912,-837,108,5],[1290,-582,7,7],...GROH,[116,-272,7,24],[1134,-330,7,24],[-846,-330,7,24]];
/* sluttningen ner mot sjön på gården. SJO är strandlinjen, skM markens höjd, skH även bryggans däck */
const SJO=X=>812+46*Math.sin(X*.006+1)+24*Math.sin(X*.017),skM=(X,Z)=>{if(Z<455)return Z<-1500&&X<-1400?STIG.kulle(X,Z):0;const u=cl((Z-455)/150,0,1),s=Z-(SJO(X)-34);return-44*u*u*(3-2*u)-(s>0?s*.32:0)},skH=(X,Z)=>Z>764&&Math.abs(X-SYD.brygga.X)<34?-35:X<-1560&&Z<-1700?Math.max(skM(X,Z),STIG.takY(X,Z)):skM(X,Z);
/* fälten på en figur som bara finns i sluten, se fig() i slutgfx.js */
const SLFALT=["brost","fot","fram","fut","handV","hb","stodP","vip","niv","kork","sikt","kis","rek","pump","hoj","bet","oga","kind","flin","hem","ving","gloria","krita","tar","tom","smuts","hop","hjart","amb","stor","blink","fjaril","pocka","gnist","lyft","av","hl","fal","ben","gles","B","dy","gap","shake","horn","fup"],SLHIN=[];/* rasmassorna i slut A: [X, Z, halva bredden, halva djupet] */
/* vad som syns utanför bilrutorna i film: 0 staden i natt, 1 landet i mörker, 2 landet i glädje, 3 staden i glädje. tand är hur många fönster som lyser */
const VAGL={v:0,tand:1};
const TRO=6.5,markH=(X,Z)=>iKBx(X)?kbH(X,Z):iSkog()?skH(X,Z):iPub(X,Z)?PB.golv:UTE.inne(X,Z)?TRO:Z<=PB.z1+27&&Z>=PB.z1-3&&Math.abs(X-PB.dX)<34?PB.golv*.5:Z>-142||Z<-236||GRAND.some(g=>X+WX>g[0]&&X+WX<g[1])?0:TRO*Math.min(1,(-142-Z)/9);
/* bilarna: halva längden och halva bredden. BILZ är polisbilens körfält. Roffes egen bil ligger i desoto.js */
const BILM=[150,54],BILZ=104;
/* husens portar mot gatan: fylls i när fasaderna målas (gfx.js), används av folket (folk.js). o är hur öppen den är */
const PORTAR=[];/* containrarna och bajamajan på trottoaren står mellan portarna, aldrig framför en. tests/dorrar.py går ut genom varje dörr */const KONT=[-1664,640],/* den högra står vid kajen sedan Benny byggde sitt trädäck */KONTZ=[400,350+KAJ],/* bajamajan och containern i väster hör till vägarbetet i hörnet mot kajen (bygget i gfx.js). De får aldrig stå framför anslagstavlan eller där folk kommer in på gatan (Z -186 och 220). BYGGE är avspärrningen framför och stenhögen: [X, Z, halva bredden, halva djupet] */BAJA=[-1566,400],BYGGE=[[-1690,478,50,4],[-1582,478,50,4],[-1500,440,20,24]],KORG=985;/* mellan två portar */
/* torget i öster: ytan, statyn, träden, tidningskiosken, busskuren, kaffeautomaten och färjan vid kajen. H är hindren [X, Z, halva bredden, halva djupet]. Se torget.js */
const TORG={x0:2800,x1:3280,staty:[3040,-392],trad:[[2872,-300],[3208,-300],[2872,-470],[3208,-470]],kiosk:[3222,-388],kur:[2140,-196],kaffe:[2446,-206],tavla:[2520,392+KAJ],farja:[2740,590+KAJ],klocka:[3330,-215],H:[[3040,-392,34,34],[2872,-300,9,9],[3208,-300,9,9],[2872,-470,9,9],[3208,-470,9,9],[3222,-388,44,30],[2520,398+KAJ,7,7]]},iTorg=(X,Z)=>!iSkog()&&X>TORG.x0&&X<TORG.x1&&Z>-556;
/* kurens och kaffeautomatens hinder räknas från dem själva, så att de följer med om något flyttas */TORG.H.push([TORG.kur[0],-216,58,8],[TORG.kaffe[0],-216,17,12]);
/* pollarna i grändernas mynningar, alla på samma Z. Folk på gatan går runt dem (sma() i folk.js) */const POLLARE=[-826,-734,144,236,1154,1246],POLLZ=-142;
/* bänkarna: X, Z, riktning. Två platser på varje, se PLA i folk.js */const BANKAR=[[-560,350+KAJ,0],[420,350+KAJ,0],[985,350+KAJ,0],[895,-207,0],[2960,-296,0],[3120,-296,0],[2000,350+KAJ,0],[2700,350+KAJ,0],[3180,350+KAJ,0]];
const PLATSER={pant:{X:-1245,Z:-196},kikare:{X:-1290,Z:396+KAJ},brunn:{X:1370,Z:282},affisch:{X:1432,Z:-176}};/* de nya platserna, X och Z i världsmått */
/* fontänen och kajen (kajen.js): FR fontänens radie, lador blomsterlådorna på var sida om bänkarna med halva måtten i L, ankare rundeln [X, Z, radie], boj livbojarna, pollare de låga lyktorna, eka och svan ligger i vattnet.
   Inget får stå framför bänkarna (Z + 30), i polisbilens körfält eller vid ett gömställe. H är hindren */
const KAJD=(()=>{const L=[40,17],lador=BANKAR.filter(b=>b[1]===350+KAJ).flatMap(b=>[[b[0]-106,b[1]-6],[b[0]+106,b[1]-6]])/* inte mot containern */.filter(q=>Math.abs(q[0]-KONT[1])>130),ankare=[1690,492,56],boj=[[-330,548],[1230,548],[2330,548]],pollare=[[-250,520],[250,520],[1290,520],[1830,520],[2400,520],[2980,520]],FR=92;
 return{FR,L,lador,ankare,boj,pollare,eka:[1040,640],svan:[[330,700,60],[1700,690,70],[1790,720,46],[-430,690,54]],H:[...lador.map(q=>[q[0],q[1],L[0]+2,L[1]+2]),[ankare[0],ankare[1],50,50],...boj.map(q=>[q[0],q[1],17,5]),...pollare.map(q=>[q[0],q[1],8,8])]}})();
const LAMPS=[168,585,940,1532,1780,2064,-172,2480,2680,3158,3420,3800,4220,4640];
/* ===== UTESERVERINGARNA (servering.js) =====
   Bennys trädäck ligger på gatan utanför Kebabkompaniet, 120 enheter öster om grändens mynning så att den är fri, i höjd med trottoaren och öppet åt den, så att den som bara ska förbi aldrig behöver gå på det. Mot söder slutar det innan polisbilens körfält (BILZ).
   disk är serveringsdisken [X, Z, halva bredden, halva djupet], B Bennys plats bakom den, pall hans pall. bord och korv är mitten på bänkborden: 88 breda och 86 djupa, en bänk på var sida, två platser på varje.
   korv är Roffes egna bord, som man köper (S.up.bord). Alla mått passar rutnätet i NEM (29 enheter), så att folk kommer fram mellan dem: kör tests/servering.py om något flyttas */
const UTE={x0:387,x1:801,z0:-146,z1:22,disk:[441,-62,12,42],B:[405,-62],pall:[407,-32],bord:[[553,-72],[697,-72]],/* Roffes bord står ute på gatan, en bit från trottoaren, med bänkarna åt sidorna */korv:[[-440,-6],[-590,-6]],/* skylten på staketet, mitt [X] */skylt:[673],BH:[44,43],
 pa:()=>!iSkog()&&!(G&&G.final),korvPa:()=>UTE.pa()&&!!S.up.bord&&!vagnBorta(),inne:(X,Z)=>X>UTE.x0&&X<UTE.x1&&Z>UTE.z0&&Z<UTE.z1&&UTE.pa(),
 nyckel:()=>(UTE.pa()?1:0)+(UTE.korvPa()?2:0),hin:()=>UTE.H[UTE.nyckel()]};
{const b=q=>[q[0],q[1],...UTE.BH],D=[UTE.disk,[UTE.x0,-62,3,82],[UTE.x1,-62,3,82],[(UTE.x0+UTE.x1)/2,19,(UTE.x1-UTE.x0)/2,3],...UTE.bord.map(b)],/* vridna ett kvarts varv */K=UTE.korv.map(q=>[q[0],q[1],UTE.BH[1],UTE.BH[0]]);UTE.H=[[],D,K,[...D,...K]]}
/* Bennys griffeltavla på däcket (benny.js) */const BENTAV=[479,6];
const SIGNS=[[60,190,"#6b2f2a","Sista rundan","#f3b657"],[2920,210,"#24405c","Nätkafé","#a3c9b6"],[1500,190,"#7a5a1c","Kebabkompaniet","#efe9d6"],[1770+GDX,170,"#2e4a3c","Grossen","#efe9d6"],[2080+KDX,230,"#3c4652","Kommunens hus","#efe9d6"],[3340,180,"#2f5a6a","Tvättomaten","#e6efe9"],[3780,200,"#5a2030","Bio Mörkret","#f3b657"],[4460,180,"#33413a","Hotell Kajen","#efe9d6"]];
function burger(c,x,y,s=1){c.save();c.translate(x,y);c.scale(s,s);c.lineWidth=2;c.strokeStyle=INK;const R=(yy,h,f,r,w=22)=>{c.fillStyle=f;c.beginPath();c.roundRect(-w/2,yy,w,h,r);c.fill();c.stroke()};R(2,6,"#c98a45",[1,1,5,5]);R(-1,4,"#5b2f1e",2,25);R(-3,2.5,"#7faa4a",1,24);R(-12,9,"#d99a50",[10,10,2,2]);c.fillStyle="#f6e3b8";for(const p of[[-5,-8],[0,-10],[5,-7]])c.fillRect(p[0],p[1],2,1.3);c.restore()}
/* är det tak över punkten? Rummen på kyrkbacken och i byn, puben, Grossen, Styggens stuga och fårhuset. Där faller varken regn eller snö, inte heller i närbilder */
function inomhus(X,Z){if(iKBx(X)){const r=rumX(X);return!!r&&r!=="tak"}if(iSkog())return iStuga(X,Z)||Math.abs(X-GARD.bod.X)<GARD.bod.W/2&&Math.abs(Z-GARD.bod.Z)<GARD.bod.D/2;return iPub(X,Z)||X>GROR[0]-6&&X<GROR[1]+6&&Z>GROR[2]-6&&Z<GROR[3]+6}
