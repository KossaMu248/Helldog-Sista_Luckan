/* ===== KYRKBACKEN: området man åker till med nattbussen. Kyrkan, kyrkogården, sjukhuset och församlingshemmet =====
   Ligger i samma värld som stan men långt österut (X över KYB.gr), så att S.omr fortfarande är "stad": ingenting i vagnen, köerna eller sparningen byter läge.
   Rummen inne är egna platser ännu längre bort. De har bara golv, norra och västra väggen, eftersom kameran alltid ser åt nordväst.
   Här finns måtten, var man får gå och vilket rum man är i. Utseendet: kyrkgfx.js (KYRKG). Det man gör: kyrkliv.js (KYBL). Beskrivs i CHURCH_HILL.md */
const KYB={gr:8000,X:9000,x1:2520,/* gatan där ute: X från 9000, x1 bred */
 hall:[170,196],/* hållplatsen */hem:[80,400,-430,-236],kyrka:[480,980,-480,-262],gard:[1062,1598,-640,-236],sjuk:[1910,2450,-500,-236],
 /* dörrarna ute: X, Z */dorr:{hem:[240,-236],kyrka:[770,-222],sjuk:[2150,-236]},grind:[1284,1376],
 /* rummen: mittpunkt, bredd och djup. Söderkanten är Z 0 */rum:{kyrka:{X:13000,b:600,d:800},hem:{X:14600,b:740,d:460},sjuk:{X:16200,b:860,d:460}},
 bank:[-180,-260,-340,-420,-500],/* bänkraderna i kyrkan */
 /* gravstenarna: x, z, sort. gosta och de tomma gravarna har egna platser */
 sten:(()=>{const L=[];for(const[j,z]of[-330,-430,-530].entries())for(const[i,x]of[1106,1182,1258,1412,1488,1564].entries())L.push([x,z,(i*5+j*3)%7]);return L})(),
 gosta:[1182,-430],evert:[1412,-330],rut:[1508,-514],tom:[[1096,-604],[1156,-604],[1216,-604],[1276,-604]],lund:[1412,-600],bankG:[1500,-486],
 /* hinder: X, Z, halva bredden, halva djupet. Ute räknat från KYB.X, i rummen från rummets mitt */
 H:[[170,232,70,12],[60,-170,6,6],[440,-170,6,6],[1020,-170,6,6],[1640,-170,6,6],[2490,-170,6,6],[1600,-590,10,10],[1552,-480,14,6],[640,-196,18,8],[1940,-196,46,12]],
 HR:{kyrka:[[0,-764,64,26],[222,-690,40,14],[-262,-600,36,58],[-150,-660,18,18],[140,-640,24,22],[292,-300,8,60]],hem:[[70,-366,190,18],[-170,-190,116,40],[190,-190,116,40],[-346,-250,16,70],[330,-330,30,60]],sjuk:[[-270,-120,90,22],[-60,-370,34,70],[110,-370,34,70],[280,-370,34,70],[330,-120,46,40],[-400,-330,20,60]]}};
for(const[x,z]of KYB.sten)KYB.H.push([x,z,17,7]);for(const[x,z]of KYB.tom)KYB.H.push([x,z,10,5]);KYB.H.push([KYB.lund[0],KYB.lund[1],26,12],[KYB.bankG[0],KYB.bankG[1]-6,34,8]);
for(const z of KYB.bank)for(const s of[-1,1])KYB.HR.kyrka.push([s*130,z,96,15]);
/* kyrkans trappa: tre låga steg framför vapenhuset [mitt, halva bredden, stegens framkanter] */KYB.trappa=[770,82,[-184,-196,-208]];const trappH=(x,Z)=>Z>-222.5&&Math.abs(x-770)<82?Z<-208?18:Z<-196?12:Z<-184?6:0:0;
/* är Roffe där, och i vilket rum */
const iKBx=X=>X>KYB.gr,iKB=()=>!P.in&&iKBx(P.x-WX),rumX=X=>{for(const k in KYB.rum)if(Math.abs(X-KYB.rum[k].X)<KYB.rum[k].b/2+60)return k;return null},iKBin=()=>iKB()?rumX(P.x-WX):null;
/* var man får gå */
function friKB(X,Z,r=15){const k=rumX(X);if(k){const R=KYB.rum[k],x=X-R.X;if(Math.abs(x)>R.b/2-r-4||Z<-R.d+r+6||Z>-r-2)return false;for(const h of KYB.HR[k])if(Math.abs(x-h[0])<h[2]+r&&Math.abs(Z-h[1])<h[3]+r)return false;return true}
 const x=X-KYB.X;if(x<16+r||x>KYB.x1-r)return false;const g=KYB.gard,ig=x>g[0]+8+r&&x<g[1]-8-r&&Z<g[3]-10-r&&Z>g[2]+10+r,gr=x>KYB.grind[0]+r&&x<KYB.grind[1]-r&&Z<-190&&Z>g[3]-70;if(Z>214-r+15)return false;if(Z<-222+r&&!ig&&!gr)return false;
 for(const h of KYB.H)if(Math.abs(x-h[0])<h[2]+r&&Math.abs(Z-h[1])<h[3]+r)return false;return true}
