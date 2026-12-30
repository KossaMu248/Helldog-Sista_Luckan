/* ===== HOS STYGGEN: det som binder ihop stugan med resten av spelet (session 14A.5) =====
   Stugan, tomten och böckerna ligger i skogstig.js, styggen.js, styggbok.js och sagan.js. Här ligger bara minnet (S.hos) och följderna:
   den första gåvan i grytan, raden Roffe skrev, det andra har skrivit i gästboken sedan sist, filten, Satan vid gärsgården och det Gubben råkar säga i stan.
   HOS.inne() är sant på tomten och är frågan andra system ska ställa: gränsen är STIG.tomt och finns bara där.
   Ingenting här förklaras någonsin i spelet, och ingenting av det syns som ett meddelande. Beskrivs i STYGGENS_STUGA.md */
const HOSK={gava:[2,4],/* godhet för den första gåvan: en tia, en tjugolapp */satTak:4,satPaus:2,satChans:.75,/* högst så många rader från L., så många dagar emellan, chansen per besök */okandChans:.3,gransChans:.55,/* per dag */
 gubPaus:3,gubTak:2,/* högst två av de tre små samtalen i ett spel, och minst tre dagar mellan allt som rör stugan */knak:[55,130]};
/* rader från L. En i taget, och bara om det har hänt */
const HOSL=[
 {id:"forsta",t:"Trevligt ställe. Lite kallt för min smak.",kan:()=>true},
 {id:"avtal",t:"Rolf, om du läser det här har vi fortfarande ett par saker att reda ut.",kan:(m,f)=>f.devilContractsAccepted>=2},
 {id:"sjal",t:"Semester utanför ordinarie verksamhetsområde omfattas också av avtalet.",kan:()=>S.satan.soul.state==="SOLD"},
 {id:"hundra",t:"Jag vill bara påpeka att den där extra hundralappen fortfarande stör mig.",kan:()=>S.satan.soul.state==="SOLD"&&!!S.satan.soul.negotiated},
 {id:"god",t:"Jag förstår verkligen inte vad du ser i det här stället.",kan:m=>m.compassion>=200},
 {id:"ond",t:"Du behöver inte gömma dig här, Rolf.",kan:m=>m.corruption>=250&&m.corruption<300},
 {id:"nej",t:"Jag respekterar naturligtvis ditt beslut. För tillfället.",kan:()=>S.satan.soul.state==="REJECTED"||S.satan.contracts.some(k=>k.state==="REJECTED"&&k.type==="skuld")},
 {id:"sist",t:"Vi ses snart.",kan:()=>MORAL.last()}];
/* en enda osignerad rad per spel */
const HOSO=["Man ser ganska mycket när ingen längre tänker på att man sitter där.","Den som inte lämnar någonting efter sig har ändå varit här.","Det är sällan någon är så ensam som han tror."];
/* fler besökare, påhittade. filt: bara den som själv har vaknat där hittar den raden */
const HOSB=[["h3","Oktober","Kom hit för att få lite lugn och ro. Fick det. Nu går jag hem.","Bengt, Ludvika"],["h2","Höstlovet","Fin promenad. Barnen ville gå tillbaka efter 200 meter.","Familjen Karlsson"],["h1","Samma vecka","Glömde kaffet i bilen. Gick inte tillbaka.","Göran"],
 ["h2","En tisdag","Jag tog ingenting. Ville bara att det skulle stå någonstans.","Anders"],["h1","I snöblask","Det var mycket varmare här inne än jag trodde.","Karin"],["h3","Med bil","Min man ville ta med sig en sten. Han fick gå till bilen.","Birgitta"],
 ["h2","","Fint att sådana här platser fortfarande finns.","Någon från Borlänge"],["h4","","Jag vet inte vem som lagt fram filten, men tack.","Anonym",1]];
/* det Gubben säger om raden Roffe skrev, en för varje rad i GASTRAD. Han förklarar aldrig hur han vet */
const HOSG=[
 [["g","Fem av fem."],["r","Va?"],["g","Det är högt, för att vara du."],1.6],
 [["g","Du tog ingenting med dig."],["r","Varifrån?"],"las",1.4,["g","Nej, just det."],.8],
 [["g","Bästa korven."],["r","Vem säger det?"],"blick",1.2,["g","Det stod så."],1],
 [["g","Var det dåligt med kunder?"],["r","Var då?"],1.2,["g","Där det var helt perfekt."],1.4],
 [["g","Kommunen har inte hittat dit än."],["r","Vart då?"],"las",1.6,["g","Nej. Säg inget."],.8],
 [["g","Du skrev att ingen ville dig någonting."],"blick",1.4,["r","Hur vet du det?"],"le",1.6,["g","Var det skönt?"],2.6,["r","Ja."],1],
 [["g","Satt du en stund?"],["r","När då?"],1.2,["g","När det behövdes."],1.6],
 [["g","Du tackade."],["r","För vad?"],1.4,["g","Det är inte så många som gör det."],1.2],
 [["g","Det blev ingen uteservering."],["r","Var då?"],1.4,["g","Nej. Det var nog bäst."],1]];
function hosNy_(){return{v:1,dagar:[],gav:null,rad:null,val:[],sat:[],okand:null,filt:0,grans:0,gransN:0,gransH:0,fragat:0,gub:{gava:0,stuga2:0,rad:0,filt:0},ep:0}}
/* äldre sparningar: S.gryt och S.gast säger vad Roffe själv har gjort. Det blir minne, aldrig poäng i efterhand */
function hosFlytta(h,s){const N=hosNy_(),tal=v=>Number.isFinite(v)?Math.max(0,v|0):0,dag=Math.max(0,(s.night|0)-1);
 if(h&&typeof h==="object"&&!Array.isArray(h)){N.dagar=(Array.isArray(h.dagar)?h.dagar:[]).filter(Number.isFinite).slice(-60);for(const k of["filt","grans","gransN","gransH","fragat","ep"])N[k]=tal(h[k]);for(const k in N.gub)N.gub[k]=tal(h.gub&&h.gub[k]);
  if(h.gav&&typeof h.gav==="object")N.gav=Object.assign({kr:0,dag:0,kap:1,poang:0},h.gav);if(h.rad&&typeof h.rad.t==="string")N.rad=h.rad;if(Array.isArray(h.val))N.val=h.val.filter(i=>i>2&&i<GASTRAD.length).slice(0,2);
  const sedd=new Set();N.sat=(Array.isArray(h.sat)?h.sat:[]).filter(e=>e&&HOSL.some(q=>q.id===e.id)&&!sedd.has(e.id)&&sedd.add(e.id)).map(e=>({id:e.id,dag:tal(e.dag),last:tal(e.last)}));if(h.okand&&HOSO[h.okand.i])N.okand={i:h.okand.i,dag:tal(h.okand.dag),last:tal(h.okand.last)}}
 if(!N.dagar.length&&s.styggen)N.dagar=[0];const g=Array.isArray(s.gryt)?s.gryt:null;if(!N.gav&&g&&(g[0]>0||g[1]>0))N.gav={kr:g[0]>0&&g[1]>0?0:g[1]>0?20:10,dag,kap:s.kap,poang:0,gammal:1};
 if(!N.rad&&s.gast!=null&&GASTRAD[s.gast])N.rad={i:s.gast,t:GASTRAD[s.gast],dag,kap:s.kap,gammal:1};if(!N.filt&&s.gubben&&s.gubben.sov>0)N.filt=s.gubben.sov;return N}
const HOS=(()=>{
 const h_=()=>S.hos,px=()=>P.x-WX,pz=()=>Z0(P.y);
 /* på tomten, i stugan. Vagnen står vid vägen, så där är man aldrig inne */
 const inne=()=>!!S&&!P.in&&STIG.iTomt(px(),pz()),stuga=()=>inne()&&iStuga(px(),pz());
 /* ===== BESÖKEN: en gång per dag man kommer in kan det ha tillkommit en rad, aldrig fler ===== */
 const satKan=()=>{const h=h_(),m=S.moral,f=m.flags;if(!S.satan.presented||h.sat.length>=HOSK.satTak)return[];const L=HOSL.filter(q=>!h.sat.some(e=>e.id===q.id)&&q.kan(m,f));return MORAL.last()?L.filter(q=>q.id==="sist"):L};
 const okandKan=()=>{const h=h_(),g=S.gubben;return!h.okand&&!MORAL.last()&&g.talat>0&&g.talat<S.night&&h.dagar.filter(d=>d<S.night).length>0};
 function besok(slump=Math.random){const h=h_();if(h.dagar.includes(S.night))return null;h.dagar.push(S.night);let ny=null;const forr=h.dagar.length>1;
  if(okandKan()&&slump()<HOSK.okandChans){h.okand={i:Math.min(HOSO.length-1,slump()*HOSO.length|0),dag:S.night,last:0};ny="okand"}
  else if(forr||S.satan.presented){const L=satKan(),s=h.sat[h.sat.length-1];if(L.length&&(!s||S.night-s.dag>=HOSK.satPaus)&&slump()<HOSK.satChans){const q=!h.sat.length&&L[0].id==="forsta"&&slump()<.6?L[0]:L[Math.min(L.length-1,slump()*L.length|0)];h.sat.push({id:q.id,dag:S.night,last:0});ny=q.id}}
  save();return ny}
 /* ===== GRYTAN: den första gåvan i ett spel räknas, resten är bara mynt. Ingenting syns eller hörs ===== */
 function gava(kr){const h=h_();if(h.gav||G.final)return null;h.gav={kr,dag:S.night,kap:S.kap,poang:0};const e=MORAL.handla("styggenGava",{id:"STYGGEN_FIRST_DONATION",vk:HOSK.gava[kr>=20?1:0],kr:-kr,plats:"Styggens stuga",ctx:{donationAmount:kr,sourceInteractionId:"jarngrytan"}});if(e)h.gav.poang=e.compassionChange;save();return e}
 /* ===== GÄSTBOKEN ===== */
 /* de tre gamla raderna och två av de nya. Vilka två bestäms en gång per spel */
 const valen=()=>{const h=h_();if(h.val.length<2){const L=GASTRAD.map((_,i)=>i).slice(3);h.val=[];while(h.val.length<2)h.val.push(L.splice(Math.random()*L.length|0,1)[0]);h.val.sort((a,b)=>a-b)}return[0,1,2,...h.val]};
 function skrev(i){h_().rad={i,t:GASTRAD[i],dag:S.night,kap:S.kap}}
 const epKan=()=>{const h=h_();return!G.final&&!!S.flagg[SLUT_KLAR]&&/^[EF]$/.test(S.moral.ending||"")&&S.gast!=null&&h.dagar.some(d=>d<S.night||!d)&&!MORAL.last()};
 const rad=(k,t,o={})=>`<div class="${k}"${o.d?` data-hos="${o.d}"`:""}>${o.dag?`<small>${o.dag}</small>`:""}${t}${o.n?`<i>${o.n}</i>`:""}</div>`;
 /* sidorna mellan de gamla raderna och fotot */
 function sidor(){const h=h_(),s=[],B=HOSB.filter(b=>!b[4]||h.filt&&h.dagar.some(d=>d>h.filt));for(let i=0;i<B.length;i+=3)s.push(B.slice(i,i+3).map(([k,d,t,n])=>rad(k,t,{dag:d,n:"/ "+n})).join(""));
  if(S.satan&&S.satan.presented)for(let i=0;i<h.sat.length;i+=2)s.push(h.sat.slice(i,i+2).map(e=>rad("h5",HOSL.find(q=>q.id===e.id).t,{n:"L.",d:"sat:"+e.id})).join(""));return s}
 const okandRad=()=>{const h=h_();return h.okand?rad("hx",HOSO[h.okand.i],{d:"okand"}):""},epRad=()=>epKan()?rad("hx","Det blev folk av dig till slut.",{n:"/ En gammal bekant",d:"ep"}):"";
 /* det som ligger uppslaget är läst */
 let epN=0;function last_(el){const h=h_();if(G.final)return;let ny=0;for(const e of el.querySelectorAll("[data-hos]")){const[k,id]=e.dataset.hos.split(":");if(k==="sat"){const q=h.sat.find(q=>q.id===id);if(q&&!q.last){q.last=S.night;ny=1}}else if(k==="okand"&&h.okand&&!h.okand.last){h.okand.last=S.night;ny=1}else if(k==="ep"&&!h.ep){h.ep=S.night;epN=1;ny=1}}if(ny)save()}
 /* ===== FILTEN: bara den som verkligen somnade över boken och vaknade vid bordet ===== */
 function filt(){h_().filt=S.night}
 /* ===== SATAN VID GÄRSGÅRDEN: en gång per spel. Han går aldrig in ===== */
 let K_=null,rull=null;
 const gransKan=()=>{const h=h_();return!!S.satan.presented&&!h.gransH&&/* gick Roffe därifrån mitt i får han en chans till, en annan dag */h.gransN<2&&h.grans<S.night&&h.dagar.some(d=>d<S.night||!d)&&iSkog()&&!G.final&&!P.in&&!SAT.fig()&&SAT.stilla()&&(!R3||R3.har(SP.satan))};
 /* hur mycket som skymmer en plats: kameran ser snett uppifrån (AZ), så träden på den sidan räknas. Granar är breda ända ner */
 const skym=(X,Z)=>{const s=Math.sin(.62),c=Math.cos(.62);let n=0;for(const t of STIG.tr){const x=t[0]-X,z=t[1]-Z,u=x*s+z*c;if(u>6&&u<460){const l=Math.abs(x*c-z*s),r=t[2]==="g"?86:t[2]==="u"?34:t[3]+16;if(l<r)n+=t[2]==="g"?3:1}}return n};
 /* trädet han lutar sig mot: nära stigens sista del, utanför gränsen, med plats bredvid och fritt för blicken */
 let tradM=null;const trad=()=>{if(tradM)return tradM;let b=null,m=1e9;const V=[STIG.vagar[1].slice(-7)];for(const t of STIG.tr)if((t[2]==="t"||t[2]==="b")&&t[1]<-1090&&STIG.till(t[0],t[1],V)<150)for(const[a,c]of[[.81,-.2],[-.81,.58],[.58,.81],[1,.3]]){const l=Math.hypot(a,c),X=t[0]+a/l*(t[3]+12),Z=t[1]+c/l*(t[3]+12);if(STIG.iTomt(X,Z,40)||!NEM.fri(X,Z,9)||STIG.till(X,Z,V)<20)continue;const d=skym(X,Z)*220+Math.hypot(X+1395,Z+1520);if(d<m){m=d;b={X,Z,s:skym(X,Z)}}}return tradM=b};
 const vid=()=>{const X=STIG.oppning,[cx,cz,a,b]=STIG.gl;return[X,cz+b*Math.sqrt(1-((X-cx)/a)**2)]};
 const mot=(a,X,Z)=>Math.atan2(X-(a.x-WX),Z-Z0(a.y));
 function stall(nu){if(K_)return null;const q=trad();if(!q||!nu&&synlig(q.X,q.Z))return null;const a=act("satan",WX+q.X,412+q.Z/KZ,{amb:true,sd:60,grans:1});a.ry3=mot(a,...STIG.vagar[1][7]);a.arm=a.arm2="cross";a.rock=-.07;a.mov=false;K_={a,q,ry:null,nara:0,t:0};K_.uppg=run(scen(K_));K_.uppg.amb=1;return K_}
 const synlig=(X,Z)=>{if(Math.hypot(X-px(),Z-pz())<330)return true;if(!R3)return false;for(const y of[0,140]){const v=R3.proj(WX+X,y,Z);if(v[0]>-.06&&v[0]<1.06&&v[1]>-.06&&v[1]<1.06)return true}return false},avst=a=>Math.hypot(a.x-P.x,(a.y-P.y)*KZ),bruten=k=>k!==K_||k.a.gone||!iSkog()||P.in||!!G.lag||!!G.slakt||P.beast>0||P.fall>0||!!G.over;
 function*r_(t,v=0){roffe(t);yield 1.35+t.length*.045+v}
 function*gaTill(k,X,Z,max=20){const a=k.a;for(let t=0;t<max&&Math.hypot(a.x-WX-X,Z0(a.y)-Z)>7;t+=.05){if(bruten(k))break;const w=NEM.vag(a,{x:WX+X,y:412+Z/KZ});if(STIG.iTomt(w.x-WX,Z0(w.y),16))break;a.tx=w.x;a.ty=w.y;a.ry3=null;yield .05}a.tx=a.x;a.ty=a.y}
 function*scen(k){const a=k.a,h=h_();
  /* han väntar. Kommer ingen förbi går han igen, och då har inget hänt */for(;;){if(bruten(k))return slut(k);if(avst(a)<205&&!(P.sayT>0)&&SAT.stilla())break;k.t+=.25;if(k.t>200&&avst(a)>560)return slut(k);yield .25}
  const om=h.grans>0;h.grans=S.night;h.gransN++;save();k.ry=()=>mot(P,a.x-WX,Z0(a.y));if(om){a.ry3=mot(a,px(),pz());yield say(a,"God kväll igen, Rolf.")+.4;k.ry=null}else{yield*r_("Vad fan gör du här?");if(bruten(k))return slut(k);a.ry3=mot(a,px(),pz());yield say(a,"Jag var i närheten.")+.9;if(bruten(k))return slut(k);P.look=1;yield 1;P.look=0;yield*r_("I närheten av vadå?",.6);if(bruten(k))return slut(k);SAT.gest(a,"slips",2);k.ry=null;yield 1.6}
  /* han följer med, men bara till öppningen */a.rock=0;a.sd=170;a.arm=a.arm2="rygg";const[ox,oz]=vid();for(let t=0;;t+=.3){if(bruten(k)||t>150)return ga(k);const d=Math.hypot(px()-ox,pz()-oz);if(d<74||STIG.iTomt(px(),pz())&&d<135)break;const x=px(),z=pz(),l=Math.hypot(a.x-WX-x,Z0(a.y)-z);if(l>120&&l<900)yield*gaTill(k,x+(a.x-WX-x)/l*92,Math.max(oz+46,z+(Z0(a.y)-z)/l*92),1.2);else{a.ry3=mot(a,x,z);yield .3}}
  P.lock=true;P.mov=false;for(const q in K)K[q]=false;k.las=1;k.nara=1;{/* snett bredvid Roffe, så att båda syns */const L=[[-76,34],[-64,40],[-44,52],[62,38],[84,46],[38,34]].map(([a,c])=>[ox+a,oz+c]).filter(([X,Z])=>NEM.fri(X,Z,10)&&!STIG.iTomt(X,Z,14)).sort((a,b)=>skym(...a)-skym(...b)+(Math.hypot(a[0]-px(),a[1]-pz())<58?5:0)-(Math.hypot(b[0]-px(),b[1]-pz())<58?5:0));yield*gaTill(k,...(L[0]||[ox+38,oz+34]),9)}if(bruten(k))return ga(k);if(STIG.iTomt(a.x-WX,Z0(a.y),8)){const[X,Z]=STIG.utanfor(a.x-WX,Z0(a.y),26);a.x=a.tx=WX+X;a.y=a.ty=412+Z/KZ}
  a.sd=62;k.ry=()=>mot(P,a.x-WX,Z0(a.y));a.ry3=mot(a,px(),pz());yield .9;
  for(const s of[["r","Ska du inte följa med in?"],["s","Nej.",.7],["r","Är du rädd?"],["slips",1.7],["s","Jag respekterar tomtgränser.",.5],["stangsel",1.5],["r","Du?",.5],["le",1.3],["s","Ha en trevlig kväll, Rolf.",.3]]){if(bruten(k))return ga(k);if(s[0]==="r")yield*r_(s[1],s[2]);else if(s[0]==="s")yield say(a,s[1])+(s[2]||.2);else if(s[0]==="slips"){SAT.gest(a,"slips",1.6);yield s[1]}else if(s[0]==="stangsel"){k.ry=()=>-1.2;yield s[1];k.ry=()=>mot(P,a.x-WX,Z0(a.y));yield .5}else{a.mood="glad";yield s[1];a.mood=undefined}}
  h.gransH=S.night;save();ga(k)}
 const slapp=k=>{if(k.las){k.las=0;P.lock=false}k.ry=null;k.nara=0};
 /* går tillbaka samma väg.  Försvinner när ingen ser */
 function ga(k){slapp(k);const a=k.a;if(a.gone||k!==K_)return slut(k);a.arm=a.arm2="down";a.rock=0;const t=run((function*(){const V=STIG.vagar[1];for(let i=8;i>1;i--){yield*gaTill(k,...V[i],16);if(avst(a)>600)break}slut(k)})());t.amb=1}
 function slut(k){slapp(k);if(!k.a.gone){k.a.gone=true;kill(k.a)}if(K_===k)K_=null}
 /* ===== FRÅGAN: ett vanligt möte senare. Han svarar inte ===== */
 const fragaKan=()=>{const h=h_();return!!h.gransH&&!h.fragat&&S.night>h.gransH&&h.sat.some(e=>e.last&&e.last<S.night)&&!inne()};
 function*fraga(a){if(!fragaKan())return false;h_().fragat=S.night;yield*r_("Du.");if(a.gone)return true;yield say(a,"Ja?")+.2;yield*r_("Du sa ju att du inte gick in där.");if(a.gone)return true;yield say(a,"Det stämmer.")+.3;yield*r_("Hur fan skrev du i gästboken då?");if(a.gone)return true;yield 2.2;yield say(a,"Har du läst mitt avtal?")+.2;yield*r_("Vad har det med saken att göra?");if(a.gone)return true;SAT.gest(a,"klocka",2.4);yield 1.7;yield say(a,"Jag måste vidare.")+.2;return true}
 /* ===== GUBBEN, I STAN: det som rör stugan kommer aldrig tätt ===== */
 const sist=()=>Math.max(S.gubben.stuga||0,...Object.values(h_().gub)),luft=()=>!sist()||S.night-sist()>=HOSK.gubPaus,antal=()=>Object.values(h_().gub).filter(Boolean).length,far=k=>!h_().gub[k]&&luft()&&antal()<HOSK.gubTak&&!MORAL.last();
 const gub={gava:()=>far("gava")&&!!h_().gav&&h_().gav.dag<S.night,rad:()=>far("rad")&&!!h_().rad&&h_().rad.dag<S.night&&!!HOSG[h_().rad.i],stuga2:()=>far("stuga2")&&S.gubben.stuga>0&&!!h_().filt,/* frågan om filten */filt:()=>far("filt")&&S.gubben.stuga>0&&!!h_().filt};
 const gubL=k=>k==="rad"?HOSG[h_().rad.i]:k==="gava"?GREP[h_().gav.kr===20?"gava20":"gava"]:GREP[k];
 /* ===== VARJE BILDRUTA ===== */
 let var_=0,kT=70,pT=0;
 function reset(){if(K_)slut(K_);K_=null;var_=0;epN=0;kT=rnd(...HOSK.knak)}
 function tick(dt){if(!S||!S.hos||mode!=="spel")return;if(G.final){var_=0;return}const i=inne()?stuga()?2:1:0;
  if(i&&!var_&&G.viskT>0){G.viskT=0;$("visk").hidden=true}if(i===2&&var_!==2)besok();var_=i;
  /* det Satan hade tänkt sig får vänta. Glest, så att inte allt kommer på en gång när man går */if(i&&(pT-=dt)<0){pT=1;const E=S.satan.evening;if(E&&E.day===S.night)for(const k of["F","K","V"])E[k]=E[k].map((x,n)=>Math.max(x,G.time+6+n*38))}
  if(i===2){if((kT-=dt)<0){/* väggen knakar */kT=rnd(...HOSK.knak);tone(rnd(92,118),.42,"sawtooth",.012,rnd(70,84));noise(.3,rnd(240,420),.035)}if(epN&&$("sheet").hidden){epN=0;P.glad=3;run((function*(){yield .9;roffe("Jävla gubbe.")})()).amb=1}}
  if(K_&&(K_.a.gone||!G.actors.includes(K_.a)))slut(K_);
  if(!K_&&!(window.TEST&&!window.HOSTEST)&&iSkog()&&!P.in&&pz()<-640&&pz()>-1330&&px()<-900&&px()>-1500&&gransKan()){if(!rull||rull.S!==S||rull.dag!==S.night)rull={S,dag:S.night,ja:Math.random()<HOSK.gransChans};if(rull.ja)stall()}}
 /* ===== UTVECKLARVYN: gränsen, det som växer och det man kan göra ===== */
 function visa(c){const pt=(X,Z)=>{const p=R3.proj(WX+X,skM(X,Z)+3,Z);return[p[0]*vw,p[1]*H]},[cx,cz,a,b]=STIG.gl;c.save();c.lineWidth=2;for(const[e,f]of[[1,"#e8543c"],[1.03,"#87c963"]]){c.strokeStyle=f;c.beginPath();for(let v=0;v<=6.3;v+=.06){const q=pt(cx+Math.cos(v)*a*e,cz+Math.sin(v)*b*e);v?c.lineTo(...q):c.moveTo(...q)}c.stroke()}
  if(G.hosV>1&&STIG.vaxt){c.fillStyle="#87c963";for(const L of STIG.vaxt)for(const o of L)if(Math.hypot(o[0]-px(),o[2]-pz())<420){const q=pt(o[0],o[2]);c.fillRect(q[0]-1.5,q[1]-1.5,3,3)}}
  c.font="600 11px sans-serif";for(const p of GARDPL){if(!p.b||p.omr!=="skog")continue;const X=(p.b[0]+p.b[1])/2,Z=(p.b[2]+p.b[3])/2;if(!STIG.iTomt(X,Z)||!p.n)continue;const q=pt(X,Z);c.fillStyle="#ffd970";c.beginPath();c.arc(q[0],q[1],4,0,7);c.fill();c.fillText(typeof p.n==="string"?p.n:"",q[0]+7,q[1]+4)}c.restore()}
 return{inne,stuga,besok,satKan,okandKan,gava,valen,skrev,sidor,okandRad,epRad,epKan,last:last_,filt,gransKan,stall,trad,skym,vid,fragaKan,fraga,gub,gubL,luft,sagt(k){h_().gub[k]=S.night},tick,reset,visa,ry:()=>K_&&K_.ry?K_.ry():null,nara:()=>!!K_&&!!K_.nara,get grans(){return K_},nollRull(){rull=null}}})();
