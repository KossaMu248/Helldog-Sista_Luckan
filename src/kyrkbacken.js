/* ===== KYRKBACKEN: området man åker till med nattbussen. Kyrkan, kyrkogården, sjukhuset och församlingshemmet =====
   Ligger i samma värld som stan men långt österut (X över KYB.gr), så att S.omr fortfarande är "stad": ingenting i vagnen, köerna eller sparningen byter läge.
   Rummen inne är egna platser ännu längre bort. De har bara golv, norra och västra väggen, eftersom kameran alltid ser åt nordväst.
   Här finns måtten, var man får gå och vilket rum man är i. Utseendet: kyrkgfx.js (KYRKG). Det man gör: kyrkliv.js (KYBL). Beskrivs i CHURCH_HILL.md */
/* sjukhuset inne, i rummets egna mått: receptionen och väntrummet i väster, salen i mitten och blodcentralen i öster, med korridoren framför (sjukhus.js). w1 och w2 är väggarna mellan dem, sz den låga väggen mot korridoren med dörrar vid d1 och d2 */
const SJH={w1:-40,w2:320,sz:-132,d1:[70,150],d2:[440,520],disk:[-540,-330],skot:[-540,-384],lapp:[-212,-34],akv:[-66,-330],aut:[-142,-452],tid:[-500,-176],
 sang:{offer:14,tom:124,evert:246},sz_:-390,vak:[182,-322],stol:[508,-290],dr:[424,-262],stall:[450,-334],kyl:[366,-452],hylla:[468,-460],lada:[612,-392],spegel:[330,-236],skriv:[622,-214],bulle:[566,-160]};
SJH.H=[[-547,-393,123,87],/* bänkarna */[-646,-172,16,98],[-210,-211,128,34],[-274,-458,104,16],[SJH.tid[0],SJH.tid[1],22,22],[SJH.lapp[0],SJH.lapp[1],12,11],[SJH.akv[0],SJH.akv[1],20,46],[SJH.aut[0],SJH.aut[1],26,18],[-76,-454,18,16],
 /* väggarna, med öppningar för dörrarna */[SJH.w1,-306,5,174],[SJH.w2,-306,5,174],[15,SJH.sz,55,5],[235,SJH.sz,85,5],[380,SJH.sz,60,5],[595,SJH.sz,75,5],
 ...[SJH.sang.offer,SJH.sang.tom,SJH.sang.evert].map(x=>[x,SJH.sz_,34,72]),[232,-34,62,20],
 [SJH.stol[0],SJH.stol[1],34,42],[SJH.stall[0],SJH.stall[1],9,9],[SJH.kyl[0],SJH.kyl[1],34,24],[SJH.hylla[0],SJH.hylla[1],56,16],[SJH.lada[0],SJH.lada[1],34,76],[SJH.skriv[0],SJH.skriv[1],24,48],[SJH.bulle[0],SJH.bulle[1],16,12]];
const KYB={gr:5400,X:9000,x1:3190,/* gatan där ute: X från 9000, x1 bred. Byn ligger väster om noll (byn.js) */
 /* kyrkan är lika stor som taket ovanpå (taket.js, 1100 x 560) och så hög (kh) att taket aldrig syns från marken */kh:640,
 hall:[170,196],/* hållplatsen */hem:[80,400,-430,-236],kyrka:[440,1540,-822,-262],gard:[1640,2440,-812,-236],sjuk:[2580,3120,-500,-236],
 /* dörrarna ute: X, Z */dorr:{hem:[240,-236],kyrka:[770,-222],sjuk:[2820,-236]},grind:[1994,2086],
 /* rummen: mittpunkt, bredd och djup. Söderkanten är Z 0 */rum:{kyrka:{X:13000,b:600,d:800},hem:{X:14600,b:740,d:460},sjuk:{X:16200,b:1340,d:480,in:-300},/* ovanpå kyrkan (taket.js): tak är ute, resten inne */tak:{X:18000,b:1100,d:560},loft:{X:19600,b:470,d:320},klock:{X:21200,b:360,d:330},verk:{X:22800,b:400,d:330},/* i byn */handel:{X:24400,b:560,d:420},hus:{X:26000,b:400,d:320}},
 bank:[-180,-260,-340,-420,-500],/* bänkraderna i kyrkan */
 /* gravarna står i gravar.js: GRAVAR, en person per sten. De här har egna platser */
 gosta:[1786,-420],evert:[2292,-420],rut:[2300,-700],tom:[[1694,-764],[1756,-764],[1818,-764],[1880,-764]],lund:[2040,-752],bankG:[2292,-672],
 /* det man gör: den öppna graven, klockan på Pihls grav, stenen som lutar */oppen:[2236,-560],pihl:[1870,-510],lutar:[1702,-600],pump:[1964,-282],
 /* lyktorna vid vägen */lykt:[60,440,1010,1290,1590,2520,3160],
 /* hinder: X, Z, halva bredden, halva djupet. Ute räknat från KYB.X, i rummen från rummets mitt */
 H:[[170,232,70,12],[1950,-590,10,10],[640,-196,18,8],[2610,-196,46,12],/* kyrkans torn, portal och strävpelare */[535,-240,102,24],[655,-250,16,18],[885,-250,16,18],[1050,-250,16,18],[1215,-250,16,18],[1380,-250,16,18],[1530,-250,22,18],[546,-206,30,12]],
 HR:{kyrka:[[0,-764,64,26],[222,-690,40,14],[-262,-600,36,58],[-150,-660,18,18],[140,-658,24,42],[-205,-768,54,30]],hem:[[70,-366,190,18],[-180,-190,112,42],[180,-190,112,42],[-346,-250,16,70],[306,-437,55,24],[300,-391,12,12]],sjuk:SJH.H,handel:[[20,-250,132,18],[0,-400,280,16],[-262,-280,16,78],[-242,-108,20,42],[226,-352,28,28],[224,-120,34,34],[128,-196,24,18],[186,-206,10,10],[-196,-46,16,15]]}};
for(const x of KYB.lykt)KYB.H.push([x,-170,6,6]);for(const[x,z]of KYB.tom)KYB.H.push([x,z,10,5]);KYB.H.push([KYB.lund[0],KYB.lund[1],26,12],[KYB.bankG[0],KYB.bankG[1]-6,34,8],[KYB.oppen[0],KYB.oppen[1],30,56],[KYB.oppen[0]+86,KYB.oppen[1]-20,34,40],[KYB.pump[0],KYB.pump[1],9,9]);
for(const z of KYB.bank)for(const s of[-1,1])KYB.HR.kyrka.push([s*130,z,96,15]);
/* ===== TAKET ovanpå kyrkan: huset, altanen, tornet och frukostbordet. Allt räknat från takets mitt, huset (hx, hz) är altandörrens linje. Hindren följer måtten */
const TAKM={hx:-80,hz:-268,dg:13,dj:74,steg:[22,76],torn:[-550,-392,-420,-284],torndorr:[-482,-262],skor:[404,-268],bord:[282,-222],sits:[217,-219],dorr:[170,20],pump:[-150,30],brev:[72,100],/* inne: sängen, stolen vid elden, trappan ner i klockrummet, lådan där gubben sitter */sang:[-172,-236],stol:[96,-196],stolR:-1.95,/* mot elden */ner:[-112,-110,70,104],gub:[118,-196]};
{const m=TAKM,h=(x,z,a,b)=>[m.hx+x,m.hz+z,a,b],[a,b]=m.steg;KYB.HR.tak=[h(0,-72,268,72),h((a-268)/2,m.dj-3,(a+268)/2,5),h((b+268)/2,m.dj-3,(268-b)/2,5),h(-265,m.dj/2,5,m.dj/2),h(265,m.dj/2,5,m.dj/2),h(a,m.dj+14,3,14),h(b,m.dj+14,3,14),h(8,14,54,12),h(-150,18,26,12),[(m.torn[0]+m.torn[1])/2,(m.torn[2]+m.torn[3])/2,(m.torn[1]-m.torn[0])/2,(m.torn[3]-m.torn[2])/2],[m.skor[0],m.skor[1],66,36],[m.bord[0],m.bord[1],40,22],[m.sits[0],m.sits[1],23,14]];
 KYB.HR.loft=[[m.sang[0],m.sang[1],52,82],[-58,-286,20,20],[20,-296,80,40],[166,-300,60,20],[-224,-98,10,68],[-212,-26,16,20],[m.stol[0],m.stol[1],20,20],[201,-98,22,42]];
 KYB.HR.klock=[[0,-225,118,48],[m.ner[0],m.ner[1]-5,m.ner[2]/2+6,m.ner[3]/2+4],[150,-290,20,20]];KYB.HR.verk=[[12,-280,82,34],[-170,-215,32,115],[m.gub[0]+18,m.gub[1]-4,46,17],[176,-290,14,14],[-122,-300,22,12]]}
const takH=(x,Z)=>{const m=TAKM,X=x-m.hx,z=Z-m.hz;return Math.abs(X)<268&&z>-150&&z<=m.dj?m.dg:X>m.steg[0]-2&&X<m.steg[1]+2&&z>m.dj&&z<m.dj+28?z<m.dj+9?10:z<m.dj+17?6.6:3.2:0},kbH=(X,Z)=>Math.abs(X-KYB.rum.tak.X)<KYB.rum.tak.b/2+60?takH(X-KYB.rum.tak.X,Z):trappH(X-KYB.X,Z)+BY.H(X-KYB.X,Z);
/* kyrkans trappa: tre låga steg framför vapenhuset [mitt, halva bredden, stegens framkanter] */KYB.trappa=[770,82,[-184,-196,-208]];const trappH=(x,Z)=>Z>-222.5&&Math.abs(x-770)<82?Z<-208?18:Z<-196?12:Z<-184?6:0:0;
/* är Roffe där, och i vilket rum */
const iKBx=X=>X>KYB.gr,iKB=()=>!P.in&&iKBx(P.x-WX),rumX=X=>{for(const k in KYB.rum)if(Math.abs(X-KYB.rum[k].X)<KYB.rum[k].b/2+60)return k;return null},iKBin=()=>iKB()?rumX(P.x-WX):null,/* under tak: taket ovanpå kyrkan är ute */iKBtak=()=>{const v=iKBin();return!!v&&v!=="tak"};
/* var man får gå */
function friKB(X,Z,r=15){if(AKV.iX(X))return AKV.fri(X,Z,r);if(NBY.iX(X))return NBY.fri(X,Z,r);if(SLV.iX(X))return SLV.fri(X,Z,r);const k=rumX(X);if(k){const R=KYB.rum[k],x=X-R.X;if(Math.abs(x)>R.b/2-r-4||Z<-R.d+r+6||Z>-r-2)return false;for(const h of KYB.HR[k])if(Math.abs(x-h[0])<h[2]+r&&Math.abs(Z-h[1])<h[3]+r)return false;return true}
 const x=X-KYB.X;/* granarna mellan kyrkan och byn */if(BY.sk===1&&Math.abs(x-BY.bandX)<46+r&&!(byOppen()&&Z>BY.bandZ[0]+r*.6&&Z<BY.bandZ[1]-r*.6))return false;/* byn nedanför (byn.js) */if(x<BY.xo+r)return BY.fri(x,Z,r)&&(BY.sk>1||!BYDJ.tatt(x,Z,r));if(x>KYB.x1-r)return false;const g=KYB.gard,ig=x>g[0]+8+r&&x<g[1]-8-r&&Z<g[3]-10-r&&Z>g[2]+10+r,gr=x>KYB.grind[0]+r&&x<KYB.grind[1]-r&&Z<-190&&Z>g[3]-70;if(Z>214-r+15)return false;if(Z<-222+r&&!ig&&!gr)return false;
 for(const h of KYB.H)if(Math.abs(x-h[0])<h[2]+r&&Math.abs(Z-h[1])<h[3]+r)return false;return GRAVS.fri(x,Z,r)}
