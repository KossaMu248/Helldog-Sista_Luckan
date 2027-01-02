/* ===== VAGNARNA: man börjar med den sämsta och byter upp sig =====
   Vagnens mått ligger här, i vagnens x (0 är WX). LA är den som används nu, satVagn() byter. Höjd och djup är lika för alla.
   x0/x1 kanterna, r0/r1 hur långt Roffe kan gå, klart/brod brickorna [mitt, bredd], sas flaskornas x, GX/GW grillens mitt och bredd,
   kol färdiga bitar per rad, st platserna som i ST, sak var stöldsakerna ligger, skylt menytavlans x (till vänster, så att gränden till höger är fri), syn hur många kunder vagnen drar av sig själv, ro hur mycket väntan retar, sm hur långt han får stå åt sidan i kaststriden */
const VAGN=[0,
 {n:"Rishögen",t:"Plywood, röd färg så långt den räckte och två barnvagnshjul. Grillen värmer på ena sidan.",pris:200,varde:100,slots:4,max:4,varm:4,kall:0,fart:.8,takt:1.1,ko:-1,hyra:15,syn:0,ro:.9,dricks:[0,0,0,5],lager:{korv:20,burgare:10,brod:25},
  x0:-78,x1:72,r0:-58,r1:44,klart:[-60,28],brod:[-28,30],sas:-7,GX:34,GW:60,kol:2,st:[[-54,-200,-46],[-32,-50,-14],[-8,-26,12],[32,-2,200]],sak:{spade:24.5,korv:49.5,mobil:3.5,kassa:68.2,strom:[72,-32],mick:[71.5,-48],kaffe:-72,servett:-71,tang:-14},skylt:-153,sm:[-12,0]},
 {n:"Släpkärran",t:"En gammal mintgrön glassvagn med Helldog sprejat i svart ovanpå. Fyra platser på grillen och plats för sex färdiga.",pris:450,varde:225,slots:4,max:6,varm:6,kall:2,fart:.9,takt:1.05,ko:0,hyra:35,syn:.07,ro:.75,dricks:[0,0,5,10],lager:{korv:24,burgare:14,brod:30},
  x0:-114,x1:98,r0:-90,r1:70,klart:[-86,46],brod:[-41,40],sas:-10,GX:46,GW:92,kol:4,st:[[-84,-200,-58],[-42,-68,-18],[-8,-32,14],[46,0,200]],sak:{spade:25.5,korv:51.4,mobil:4,kassa:70.5,strom:[100,-25],mick:[87.5,-1.5],kaffe:-104,servett:-101,tang:-16},skylt:-189,sm:[-36,4]},
 {n:"Helldog-vagnen",t:"Riktig plåt, sex platser på grillen och varmhållare för åtta. Fem bitar är klara när du öppnar.",pris:1400,varde:700,slots:6,max:8,varm:8,kall:5,fart:1,takt:1,ko:0,hyra:60,syn:.16,ro:.6,dricks:[0,5,5,10],lager:{korv:24,burgare:14,brod:30},
  x0:-125,x1:125,r0:-102,r1:96,klart:[-98,50],brod:[-44,50],sas:-12,GX:52,GW:126,kol:4,st:[[-98,-200,-68],[-46,-78,-18],[-8,-38,20],[52,4,200]],sak:{spade:27,korv:60.3,mobil:5,kassa:79.2,strom:[107.5,-1.5],mick:[95,-1.5],kaffe:-116,servett:-114,tang:-14},skylt:-200,sm:[-46,8]},
 {n:"Helldog XL",t:"Rundad foodtruck med dubbla hjul, eld på sidorna och kylskåp. Åtta snabba platser, varmhållare för tolv, längre kö och bättre dricks.",pris:3600,varde:1800,slots:8,max:8,varm:12,kall:8,fart:1.25,takt:.85,ko:1,hyra:110,syn:.26,ro:.45,dricks:[0,5,10,20],lager:{korv:36,burgare:24,brod:50},
  x0:-125,x1:172,r0:-102,r1:96,klart:[-98,50],brod:[-44,50],sas:-12,GX:52,GW:126,kol:4,st:[[-98,-200,-68],[-46,-78,-18],[-8,-38,20],[52,4,200]],sak:{spade:27,korv:60.3,mobil:5,kassa:79.2,strom:[107.5,-1.5],mick:[95,-1.5],kaffe:-116,servett:-114,tang:-14},skylt:-200,sm:[-46,8]}];
let LA=VAGN[3],WMAX=8;
/* i slut A och B står alltid den sista vagnen där (ägaren: den första har man inte kvar då). S.vagn rörs inte. Ronderna mot han bakom disken väljer själva */const vagnT=()=>G.final&&/[AB]/.test(G.final.k)&&!G.final.boss?4:VAGN[S.vagn]?S.vagn:3,platserN=()=>Math.min(LA.max,LA.slots+(S.up.grill?2:0));
/* grillådans bredd. På de stora vagnarna är den lite smalare än ytan GW, så att såserna får plats mellan bröden och grillen */const GRB=L=>L.GW>100?L.GW-14:L.GW;
/* platsen för färdig bit nummer i */
const varmPos=(L,i)=>{const l=i/L.kol|0;return[L.klart[0]-(L.kol-1)*5.5+(i%L.kol)*11+l%2*3,102+l*5.4,-34+(i%2)*2]};
/* flyttar allt som beror på vagnens mått: platserna, disken, stöldsakerna och hindren på gatan */
function satVagn(){LA=VAGN[vagnT()];WMAX=LA.varm;["klart","brod","sas","grill"].forEach((k,i)=>{for(let j=0;j<3;j++)ST[k][j]=LA.st[i][j]});
 const X=(k,x)=>DISK[k][0]=x,Q=LA.sak;X("stor",LA.brod[0]-8);X("ketchup",LA.sas);X("korv",LA.klart[0]);X("burgare",LA.klart[0]+(LA.kol>2?14:5));X("brod",LA.brod[0]);X("servett",Q.servett);X("grill",LA.GX);
 const N=NEM.SAK,s={ketchup:LA.sas,senap:LA.sas+4,tang:Q.tang-4,spade:Q.spade,kaffe:Q.kaffe+4,burgare:LA.klart[0]-2,korv:Q.korv,mobil:Q.mobil,strom:Q.strom[0],kassa:Q.kassa,meny:LA.skylt+10,skylt:LA.x0+59};for(const k in s)N[k].X=s[k];/* hans hörna ligger till vänster om vagnen: till höger går folk in i gränden */STOLP[0]=LA.x0-165;{const p=PL.find(p=>p.stolp);if(p){p.x=WX+STOLP[0];p.b=[STOLP[0]-13,STOLP[0]+13,STOLP[1]-13,STOLP[1]+15]}}NEM.vagnMatt((LA.x0+LA.x1)/2,(LA.x1-LA.x0)/2+8,LA.skylt,S.up.skylt?koX(LA):null,S.up.grill?LA.x1+15:null)}
/* inom vagnens bredd, med marginal */
const iVagn=(x,m=0)=>x>LA.x0-m&&x<LA.x1+m,paGrill=(x,z)=>Math.abs(x-LA.GX)<LA.GW/2&&z<-9,paMat=(x,z)=>x>LA.klart[0]-LA.klart[1]/2&&x<LA.klart[0]+LA.klart[1]/2+4&&z<-9;
/* --- såserna: S.sas[k] är [portioner kvar i flaskan, flaskor i reserv]. De fylls aldrig på av sig själva, nya köps hos Grossen --- */
const SAS={ketchup:{n:"Ketchup",b:"Ketchupen",p:15,r:1},senap:{n:"Senap",b:"Senapen",p:15,r:1},stark:{n:"Stark sås",b:"Den starka såsen",p:20,r:0}},FLASKA=8,
 sasNy=()=>{const o={};for(const k in SAS)o[k]=[FLASKA,SAS[k].r];return o},sasMax=k=>k==="ketchup"&&S.up.flaska?FLASKA*2:FLASKA,sasKvar=k=>S.sas[k][0]+S.sas[k][1]*sasMax(k),sasSlut=k=>sasKvar(k)<1,
 sasTxt=k=>k!=="stark"&&!NEM.finns(k)?"Stulen":S.sas[k][0]||(S.sas[k][1]?"Byt":"Slut"),sasSkal=k=>`${SAS[k].b} är slut. Köp ny hos Grossen.`,
 sasByt=k=>{const s=S.sas[k];if(s[1]<1)return false;s[1]--;s[0]=sasMax(k);return true},
 sasLag=()=>Object.keys(SAS).filter(k=>sasKvar(k)<5);
/* köskyltens plats: längre ut på vagnar med gavel, annars skyms den */const koX=L=>L.x0-222;
const sasHtml=()=>`<h3>Såserna</h3><p>${Object.keys(SAS).map(k=>`${SAS[k].n}: ${sasKvar(k)||"slut"}${sasKvar(k)?" portioner":""}`).join(". ")}. ${sasLag().length?"<b>Köp mer hos Grossen innan du öppnar.</b>":"Nya flaskor finns hos Grossen."}</p>`;
/* --- köpa och sälja --- */
const vagnPris=k=>VAGN[k].pris-VAGN[vagnT()].varde;
function kopVagn(k){const g=vagnT(),V=VAGN[k];if(k===g||!V||S.cash+VAGN[g].varde<V.pris||KOM.sparrat()&&V.pris>=VAGN[g].varde)return false;bokfor("utrustning",VAGN[g].varde);bokfor("utrustning",-V.pris);S.vagn=k;S.nyvagn=1;BUSS.ut("WAGON_CHANGED",{fran:g,till:k,kr:V.pris-VAGN[g].varde});return true}
const vagnHtml=()=>{const g=vagnT(),b=[["Grill",v=>v.slots+" platser"],["Varmhållare",v=>v.varm+" bitar"],["Klart vid öppning",v=>v.kall||"Inget"],["Kön tröttnar",v=>["Fort","Rätt fort","Långsamt","Sällan"][VAGN.indexOf(v)-1]],["Hyra per kväll",v=>v.hyra+" kr"]];
 return`<h3>Vagnhandeln</h3><p>Du säljer den gamla och köper nästa. ${VAGN[g].n} är värd ${VAGN[g].varde} kr i inbyte.</p><div class="vagnar">${VAGN.slice(1).map((v,i)=>{const k=i+1,p=vagnPris(k),rad=S.cash>=p;return`<div class="vg${k===g?" min":""}"><canvas data-vb="${k}" width="300" height="190"></canvas><b>${v.n}</b><p>${v.t}</p><dl>${b.map(x=>`<dt>${x[0]}</dt><dd>${x[1](v)}</dd>`).join("")}</dl><button data-vk="${k}" ${k===g||!rad?"disabled":""}>${k===g?"Din vagn":p>0?`Byt upp dig, ${p} kr`:`Byt ner dig, få ${-p} kr`}</button></div>`}).join("")}</div>`};
/* --- affischer: sitter tre kvällar och drar kunder. X och Z i världsmått, v hur mycket de drar --- */
const AFF=[{id:"pelare",X:PLATSER.affisch.X,Z:PLATSER.affisch.Z,r:75,p:40,v:.14,n:"stor affisch"},
 ...[[585,-1,560],[1780,2,1780],[2480,3,2480]].map(([x,i,k])=>({id:"stolpe"+k,X:x-WX,Z:-160,r:44,p:15,v:.07,n:"affisch",st:1})),
 /* i gränderna sitter de på plank som lutar mot väggen (gr), på bakgatan på husväggen (vg). Aldrig intill vagnen: där har alla redan hittat fram */...[["grand1",-846,-330],["grand2",116,-272],["grand3",1134,-330]].map(([id,X,Z])=>({id,X,Z,r:44,p:15,v:.09,n:"affisch",gr:1})),{id:"bakgata",X:170,Z:-818,r:44,p:15,v:.07,n:"affisch",vg:1},
 {id:"container2",X:KONT[1],Z:KONTZ[1],r:84,p:15,v:.07,n:"affisch",yt:[KONT[1],34,KONTZ[1]+31]}];
/* lyktorna står på andra platser på gården: affischen ska sitta på en riktig stolpe även där */const AFFG={600:[470,-178],1300:[1570,-160]},affP=a=>a.st&&iSkog()&&AFFG[a.X]||[a.X,a.Z];
const affUppe=a=>((S.aff||{})[a.id]||0)>=S.night,affN=()=>AFF.filter(affUppe).length;
function affischera(a){if(affUppe(a)){const n=S.aff[a.id]-S.night;return toast(n?`Den sitter ${n===1?"en kväll":n+" kvällar"} till.`:"Den sitter kvällen ut.")}if(!betala(a.p))return;(S.aff=S.aff||{})[a.id]=S.night+2;noise(.5,2600,.2);viral(a.id==="pelare"?4:2,"reklam");S.rep++;S.xp+=a.id==="pelare"?15:5;G.spawnT=Math.min(G.spawnT,4);chat("snall",1);
 const n=affN();toast(`${n} av ${AFF.length} affischer uppe. De sitter i tre kvällar.`);roffe(a.id==="pelare"?"KORV. Resten får de räkna ut själva.":pick(["KORV. Med pil.","Rakt nog.","Tejpen är dyrare än korven.","Så. Nu är jag i reklambranschen.","Nu kommer det fler. Tyvärr."]))}
/* hur gärna folk kommer: en ny vagn är okänd. Affischer hjälper direkt, ryktet tar över med tiden, sändningen spär på */
const dragning=()=>cl(.72+VAGN[vagnT()].syn+AFF.reduce((s,a)=>s+(affUppe(a)?a.v:0),0)+cl(S.rep/110,-.1,.4)+GRO.drag()+SERV.drag()+cl((S.live&&S.live.ag?S.live.folj:0)/8000,0,.15),.6,1.6);
const kandOrd=()=>{const d=dragning();return d<.8?"Ingen vet att du finns":d<.95?"Några hittar hit":d<1.15?"Folk känner till vagnen":"Hela stan pratar om korven"};
const synasHtml=()=>`<h3>Synlighet: ${kandOrd()}</h3><p>${affN()} av ${AFF.length} affischer sitter uppe nästa kväll. Plank i gränderna, bakgatan, lyktstolpar en bit bort och affischpelaren går att klistra på, och varje affisch lockar fler kunder i tre kvällar. En finare vagn och gott rykte drar folk hela tiden.</p>`;
