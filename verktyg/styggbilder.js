/* Verktyget som gjorde bilderna i böckerna hos Styggen (src/styggbilder.js). Klistra in i konsolen på dist/index.html när allt är byggt (window.ALLA), kör await SB.alla(1): bilderna skickas till en liten mottagare på port 8766 och bakas sedan in i filen som base64.
   Bilderna är spelets egna figurer och hus, tagna med filmkameran (R3.scen) och framkallade som gamla handkolorerade planscher. Figurerna nedan finns bara här: spelet behöver aldrig bygga dem */
window.SB=(()=>{const u=(x,z)=>STIG.ut(x,z),R=STIG.stuga.ry;
 Object.assign(SP,{sb1:{n:"",w:1,skin:"#c4967a",coat:"#8d7352",kind:"long",leg:"#54483a",hair:"#b5ada0",hs:"messy",must:"#b5ada0",v:112,hk:.07,hat:"flat",hc:"#352d25",sk:"kanga",ac:[["halsduk","#7a3a2c"]]},
  sb2:{n:"",w:1.02,b:3,skin:"#d8a98c",coat:"#17161a",kind:"long",leg:"#17161a",hair:"#8f887c",hs:"slick",gl:"#2a2a2a",v:140,ac:[["halsduk","#ece6d6"]],sk:"fin"},
  sb3:{n:"",w:1.05,b:5,skin:"#d79f83",coat:"#4b5a4a",kind:"suit",leg:"#38362f",hair:"#6b4f34",hs:"side",must:"#6b4f34",v:150,sk:"kanga"},sb4:{n:"",w:.96,skin:"#dcab8d",coat:"#6d5a44",kind:"zip",leg:"#38404a",hair:"#4a382a",hat:"cap",hc:"#4a4038",v:180,sk:"kanga",bx:"lapp"}});
 const forb=(inne,t=100)=>{S=S0();S.night=3;S.kap=2;S.bil=1;S.omr="skog";S.vad=1;S.pass=inne?"natt":"dag";S.dag=nyDag();$("menu").hidden=true;start();G.iz=1;G.tl=[];G.spawnT=1e9;for(const o of[...G.queue])kill(o);G.time=EKO.oppnar+t;const p=inne?u(-60,20):u(0,240);P.in=false;P.x=WX+p[0];P.y=412+p[1]/KZ;VAD.satt("mulet");VAD.nu.moln=.25;VAD.nu.vat=0;for(let i=0;i<30;i++){update(.05);render()}VAD.satt("mulet");VAD.nu.moln=.2;VAD.nu.vat=0;VAD.nu.regn=0};
 const kam=(a,b,fov,h={})=>{const p=u(a[0],a[2]),q=u(b[0],b[2]);return Object.assign({gata:1,omr:"skog",torr:1,bg:"gata",tj:1.5,ps:170,fov,kam:[[p[0],a[1],p[1],q[0],b[1],q[1]]],foll:[p[0],190,p[1],.5]},h)},fig=(id,w,x,y,z,ry,o={})=>{const p=u(x,z);return Object.assign({id,w,x:p[0],y,z:p[1],ry:R+ry},o)};
 const V={
  stuga:()=>{forb();return kam([190,140,385],[-85,105,0],52)},
  mark:()=>{forb();return kam([270,270,400],[-60,30,20],58)},
  tak:()=>{forb();return kam([40,150,345],[14,250,0],62,{fig:[fig("a","sb1",0,262,4,.12,{arm:"cheer",arm2:"cheer",mood:"rasande"}),fig("b","sb3",-46,0,196,2.75,{arm:"shrug",arm2:"shrug",nick:-.35}),fig("c","sb4",128,0,176,-2.5,{arm:"huvud",arm2:"hips",nick:-.35})]})},
  prast:()=>{forb(1);return{rum:"kyrka",tj:1.6,ps:150,fov:30,kam:[[30,118,110,2,104,-120]],fig:[{id:"p",w:"sb2",x:0,y:0,z:-104,ry:.12,arm:"point",arm2:"hips",mood:"arg"}]}},
  hund:()=>{forb();const p=u(196,150);return kam([186,92,325],[206,80,140],55,{hund:[{i:0,X:p[0]+30,Z:p[1]+20,ry:R+.6,sitt:0,ligg:0,blink:2,skall:0,glad:1}],fig:[fig("a","sb1",186,0,140,.15,{arm:"hold",arm2:"rygg",mood:"glad"})]})},
  gryta:()=>{forb(1);return kam([168,132,58],[74,70,-22],36)},
  elden:()=>{forb(1);return kam([20,70,20],[-125,48,-8],40,{foll:[...((p)=>[p[0],60,p[1]])(u(-95,-8)),1.7]})},
  dorr:()=>{forb();return kam([-60,100,330],[-70,92,100],40)},
  foto:()=>{forb();return kam([-30,88,352],[-40,84,100],40,{fig:[fig("f1","meny",-104,0,150,.1,{arm:"cheer",mood:"glad"}),fig("f2","sb3",-50,0,158,0,{arm:"hips",arm2:"hips",mood:"glad"}),fig("f3","siv",6,0,150,-.15,{mood:"irr",arm:"cross",arm2:"cross2"})]})}};
 /* samma bilder med Roffe i, till boken i slut A (src/roffebilder.js): kör await SB.roffe(1) */
 Object.assign(V,{
  r_man:()=>{forb();return kam([40,112,330],[-66,86,100],46,{fig:[fig("r1","roffe",-30,0,150,.12,{arm:"hips",arm2:"hips",mood:"irr"})]})},
  r_mark:()=>{forb();return kam([270,250,420],[-20,40,60],50,{fig:[fig("r1","roffe",92,0,196,.5,{arm:"down",arm2:"down",mood:"ledsen",nick:.2})]})},
  r_tak:()=>{forb();return kam([40,150,345],[14,250,0],62,{fig:[fig("r1","roffe",0,262,4,.12,{arm:"cheer",arm2:"cheer",mood:"rasande"}),fig("k1","kent",-46,0,196,2.75,{arm:"hold",arm2:"hold",item:"parm",nick:-.35}),fig("k2","polis",128,0,176,-2.5,{arm:"hips",arm2:"hips",nick:-.35})]})},
  r_prast:()=>{forb(1);return{rum:"kyrka",tj:1.6,ps:150,fov:30,kam:[[30,118,120,2,102,-120]],fig:[{id:"r1",w:"roffe",x:0,y:0,z:-104,ry:.12,arm:"point",arm2:"hips",mood:"arg"}]}},
  r_hund:()=>{forb();const p=u(196,150);return kam([186,92,325],[206,74,140],55,{hund:[{i:0,X:p[0]+38,Z:p[1]+20,ry:R+.6,sitt:0,ligg:0,blink:2,skall:0,glad:1}],fig:[fig("r1","roffe",176,0,140,.15,{arm:"belly",arm2:"belly",mood:"lugn"})]})},
  r_gryta:()=>{forb(1);return kam([176,122,66],[58,66,-14],44,{fig:[fig("r1","roffe",25,undefined,-8,Math.PI/2,{sitt:1,arm:"belly",arm2:"belly",nick:.25,mood:"ledsen"})]})},
  r_elden:()=>{forb(1);return kam([70,96,30],[-120,56,-8],46,{foll:[...((p)=>[p[0],60,p[1]])(u(-95,-8)),1.7],fig:[fig("r1","roffe",-62,undefined,-2,-Math.PI/2+.25,{arm:"varm",arm2:"varm",nick:.2})]})},
  r_dorr:()=>{forb();return kam([-60,100,330],[-70,84,100],40,{fig:[fig("r1","roffe",-80,0,122,.05,{arm:"palm",arm2:"down",mood:"ledsen"})]})},
  r_foto:()=>{forb();return kam([-30,88,372],[-40,80,100],42,{fig:[fig("r1","roffe",-122,0,150,.1,{arm:"cheer",arm2:"down",mood:"glad"}),fig("r2","roffe",-44,0,162,0,{arm:"hips",arm2:"hips",mood:"lugn"}),fig("r3","roffe",36,0,150,-.15,{mood:"irr",arm:"cross",arm2:"cross2"})]})}});
 const C=(w,h)=>{const c=document.createElement("canvas");c.width=w;c.height=h;return c},UT={};
 async function ta(k,W=660,H=350){let s=V[k]();for(const q of["a","b"])for(const f of s.fig||[]){const sp=SP[f.w]||TY[f.w].sp;if(!R3.har(sp))R3.parts(sp)}const g=$("g3")||document.querySelector("canvas"),a=g.width/g.height;for(let i=0;i<14;i++)R3.scen(s,2,.12,a,1);const c=C(W,H),x=c.getContext("2d"),sh=g.width/(W/H),sy=(g.height-sh)/2;x.imageSmoothingQuality="high";R3.scen(s,2,.02,a,1);sy>=0?x.drawImage(g,0,sy,g.width,sh,0,0,W,H):x.drawImage(g,(g.width-g.height*W/H)/2,0,g.height*W/H,g.height,0,0,W,H);return UT[k]=c}
 /* framkallar: k "plansch" (sepia med lite färg kvar och trasig kant), "foto" (blekt färgfoto) eller "guld" (pärmens tryck) */
 function kalla(c,k){const W=c.width,H=c.height,o=C(W,H),x=o.getContext("2d");x.drawImage(c,0,0);const I=x.getImageData(0,0,W,H),d=I.data,q=sr(W+H),L=[];for(let i=0;i<d.length;i+=16)L.push(d[i]*.3+d[i+1]*.59+d[i+2]*.11);L.sort((a,b)=>a-b);const lo=L[L.length*.03|0],hi=L[L.length*.975|0],kant=Array.from({length:4},()=>{let v=0;return Array.from({length:Math.max(W,H)},()=>v=cl(v+(q()-.5)*2.4,-7,7))});
  for(let y=0;y<H;y++)for(let X=0;X<W;X++){const i=(y*W+X)*4,l0=d[i]*.3+d[i+1]*.59+d[i+2]*.11,l=Math.pow(cl((l0-lo)/(hi-lo),0,1),k==="guld"?.9:.72),g=(q()-.5)*(k==="guld"?0:9);
   if(k==="guld"){d[i]=226;d[i+1]=182;d[i+2]=92;const e=Math.min(X,W-X,y,H-y);d[i+3]=255*cl((l-.24)*1.9,0,.96)*cl(e/26,0,1);continue}
   const m=k==="foto"?.8:.55,s_=l0>4?l*200/Math.max(l0,14):0,B=k==="foto"?[[44,34,34],[238,226,200]]:[[34,22,15],[232,218,186]];for(let c_=0;c_<3;c_++)d[i+c_]=B[0][c_]+(B[1][c_]-B[0][c_])*l+cl((d[i+c_]-l0)*s_*.9,-90,90)*m*(.35+l*.65)+g;
   if(k==="plansch"){const e=Math.min(X-9-kant[0][y],W-9-X-kant[1][y],y-9-kant[2][X],H-9-y-kant[3][X]);d[i+3]=255*cl(e/5+(q()-.5)*.7,0,1)}}
  x.putImageData(I,0,0);return o}
 const HUR={stuga:"plansch",mark:"plansch",tak:"plansch",prast:"plansch",hund:"plansch",gryta:"plansch",elden:"plansch",dorr:"plansch",foto:"foto"};
 async function alla(spara){const ut=[];for(const k in HUR)await ta(k);for(const k in UT){UT[k]=kalla(UT[k],HUR[k]||"guld");if(spara){const b=await new Promise(r=>UT[k].toBlob(r,"image/webp",.62));ut.push(k+" "+(b.size/1024|0));await fetch("http://127.0.0.1:8766/"+k,{method:"POST",body:new Blob([b],{type:"text/plain"})})}}return ut.join()}
 async function roffe(){const ut={};for(const k in V)if(k[0]==="r"&&k[1]==="_"){await ta(k);UT[k]=kalla(UT[k],k==="r_foto"?"foto":"plansch");ut[k.slice(2)]=UT[k].toDataURL("image/webp",.52)}return ut}
 return{V,UT,ta,roffe,forb,C,kalla,alla,async titta(L,rak){for(const k of L)if(!rak)await ta(k);document.querySelectorAll(".sbv").forEach(e=>e.remove());const d=document.createElement("div");d.className="sbv";d.style.cssText="position:fixed;inset:0;z-index:9999;background:#e2d6b6;display:flex;flex-wrap:wrap;gap:6px;padding:6px";for(const k of L){UT[k].style.width="470px";d.append(UT[k])}document.body.append(d);return ERR.splice(0).join("|").slice(0,300)}}})();
