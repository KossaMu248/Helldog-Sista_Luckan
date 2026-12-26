/* ===== SISTA UTVÄGEN: öppettider, dörrar, gäster, personal, ljud ===== */
/* Måtten ligger i draw.js (PB, PUBR, PUBH, DORRAR), bilden i pubgfx.js. Allt som rör sig drivs av PUB.tick().
   Folket är en fast lista (folk): samma person kommer, sitter, går till vagnen och hem. En figur finns bara medan personen är ute i världen.
   Nästa session: läs personens fält `fyll` (berusning 0-1, alltid 0 nu) och `grupp`, och lyssna på händelserna i BUSS. Se GAME_SYSTEMS.md */
const PUBT={vardag:[18*60,25*60],helg:[18*60,27*60],/* minuter från midnatt, över 24*60 är natten efter */
 forbered:15,sista:30,stanger:6,tomma:16,/* minuter: öppnar snart, sista beställningen, slutar släppa in, alla ut */
 gaster:{dator:[7,3],mobil:[3,1]},/* så många inne och ute när det är som mest */
 stanna:[50,150],kom:[5,14],/* sekunder: hur länge man sitter, hur ofta någon kommer */
 tillVagn:{OPEN:.34,LAST_CALL:.5,CLOSING:.75,CLEARING_OUT:.85},/* hur ofta nästa kund kommer från puben */
 taxi:[45,95]};
const PUB=(()=>{
 const IN={X:700,Z:-1034},UT={X:700,Z:-905},GAT={X:690,Z:-775},GR={X:190,Z:-640},/* nav: innanför dörren, utanför, bakgatan, gränden */
  GRUT=[[190,-150],[208,-40],[208,70],[90,112]],HALV=Math.PI/2;
 /* sittplatser: X, Z, riktning, varifrån man sätter sig. h är sitsens höjd */
 const s=(id,kat,X,Z,ry,fr,o={})=>Object.assign({id,kat,X,Z,ry,fr,sitt:1,av:null},o),st=(id,kat,X,Z,ry,fr=[],o={})=>Object.assign({id,kat,X,Z,ry,fr,sitt:0,av:null},o),MIT=[655,-1068],VA=[470,-1066],BA=[648,-1150];
 const PLATS=[
  s("bas1","PUB_TABLE",412,-1079,0,[MIT,VA,[458,-1079]],{inne:1,stam:"uffe"}),s("bas2","PUB_TABLE",412,-1011,Math.PI,[MIT,VA,[458,-1011]],{inne:1,stam:"lena"}),
  s("bas3","PUB_TABLE",412,-1179,0,[MIT,VA,[458,-1179]],{inne:1}),s("bas4","PUB_TABLE",412,-1111,Math.PI,[MIT,VA,[458,-1111]],{inne:1}),
  s("fon1","PUB_TABLE",515,-1018,HALV,[MIT,[512,-1050]],{inne:1}),s("fon2","PUB_TABLE",575,-1018,-HALV,[MIT,[578,-1050]],{inne:1}),
  s("mit1","PUB_TABLE",530,-1100,HALV,[MIT,[524,-1072]],{inne:1}),s("mit2","PUB_TABLE",590,-1100,-HALV,[MIT,[600,-1074]],{inne:1}),
  st("bar1","PUB_BAR",512,-1188,Math.PI,[MIT,BA],{inne:1,stam:"ronny"}),st("bar2","PUB_BAR",575,-1188,Math.PI,[MIT,BA],{inne:1}),st("bar3","PUB_BAR",638,-1188,Math.PI,[MIT,BA],{inne:1}),
  st("hog1","PUB_TABLE",735,-1088,HALV,[],{inne:1}),st("hog2","PUB_TABLE",764,-1055,Math.PI,[],{inne:1}),
  ...[["ute1",397,-932,1],["ute2",453,-932,-1],["ute3",492,-935,1],["ute4",548,-935,-1],["ute5",402,-842,1],["ute6",458,-842,-1],["ute7",502,-845,1]].map(([id,X,Z,k])=>s(id,"OUTDOOR_SEATING",X,Z,k*HALV,[[664,-885],[X,-886]])),
  st("rok1","SMOKING_AREA",618,-905,.5,[[664,-885]]),st("rok2","SMOKING_AREA",612,-866,2.4,[[664,-885]]),st("rok3","PUB_ENTRANCE",779,-876,-1.5,[[745,-880]]),st("vagg1","WALL_LEAN_POINT",768,-948,.2,[[752,-900]])];
 /* platser som senare system kan använda. Alla är nåbara till fots */
 const ORT={PUB_ENTRANCE:[[700,-925]],PUB_QUEUE:[[745,-885],[775,-862],[748,-835]],PUB_EXIT:[[700,-905],[830,-1236]],PUB_BAR:[],PUB_TABLE:[],OUTDOOR_SEATING:[],SMOKING_AREA:[],WALL_LEAN_POINT:[[118,-420],[262,-470],[1140,-430]],ALLEY:[[190,-300],[190,-480],[1200,-400]],BENCH:[],WASTE_BIN:[[764,-820],[935,-912],[866,-1090]],DRAIN:[[190,-372],[900,-1040]],TAXI_STOP:[[1330,-705],[1262,-640]],COURTYARD:[[910,-1000],[900,-1190],[1150,-1088],[1322,-950]],CART_ENTRANCE:[[90,112]],PEDESTRIAN_EXIT:[[-1395,-680],[1540,-735],[1200,-150]]};
 for(const p of PLATS)ORT[p.kat].push([p.X,p.Z]);
 const D={fram:{o:0,oppen:0},bak:{o:0,oppen:0}};
 let folk=[],F={},lage="CLOSED",jit=0,sn=0,nySt=0,komT=0,tx=null,txT=0,torkT=0,rosT=0,ljT=0,inU=0,forst=1,prat=0;
 const mob=()=>document.body.classList.contains("touch"),px=a=>a.x-WX,pz=a=>Z0(a.y),inne=a=>!!a&&!(a===P&&P.in)&&iPub(px(a),pz(a)),langt=a=>Math.hypot(a.x-P.x,pz(a)-pz(P)),oppet=()=>lage==="OPEN"||lage==="LAST_CALL";
 /* --- öppettider: samma klocka som arbetsdagen. n är arbetsdagens nummer, t kan vara över 24*60 --- */
 const tider=n=>/Fredag|Lördag/.test(veckodag(n))?PUBT.helg:PUBT.vardag;
 function lageVid(n,t,j=0){/* före öppning kan gårdagens natt fortfarande pågå */const f=n>1?tider(n-1):null;if(f&&t+24*60<f[1]+PUBT.stanger+PUBT.tomma)return vid_(f,t+24*60,0);return vid_(tider(n),t,j)}
 function vid_([o,c],t,j){if(t<o-PUBT.forbered)return"CLOSED";if(t<o)return"OPENING";if(t<c-PUBT.sista+j)return"OPEN";if(t<c)return"LAST_CALL";if(t<c+PUBT.stanger)return"CLOSING";if(t<c+PUBT.stanger+PUBT.tomma+j)return"CLEARING_OUT";return"CLOSED_FOR_NIGHT"}
 const HAND={OPEN:"PUB_OPENED",LAST_CALL:"PUB_LAST_CALL",CLOSING:"PUB_CLOSING",CLOSED_FOR_NIGHT:"PUB_CLOSED"};
 /* --- folket --- */
 const pers=(id,o={})=>(F[id]={id,a:null,plats:null,vag:[],t:0,vila:0,fyll:0,grupp:null,...o},folk.push(F[id]),F[id]),spF=id=>SP[id]||TY[id].sp;
 function gaster(ids){folk=[];F={};tx=null;txT=rnd(12,30);forst=1;const m=mob();for(const id of m?["uffe","ronny"]:["uffe","lena","ronny","bettan"])pers(id,{stam:1,grupp:"stammis"});for(const id of ids.slice(0,m?3:4))pers(id)}
 function reset(){for(const k in D)D[k].o=D[k].oppen=0;for(const p of PLATS)p.av=null;lage="CLOSED";inU=0;P.sitt=P.dorr=null;for(const k of["maggan","micke"])F[k]=null}
 const fin=(f,X,Z)=>act(f.id,WX+X,412+Z/KZ,{amb:true,pub:1,sd:rnd(62,84)});
 const ledig=(kat,f)=>{const L=PLATS.filter(p=>!p.av&&kat(p)&&!(P.sitt&&P.sitt.p===p)&&(!p.stam||p.stam===f.id||!F[p.stam]));const e=L.find(p=>p.stam===f.id);return e||pick(L)};
 const antal=i=>folk.filter(f=>f.a&&f.plats&&!!f.plats.inne===!!i).length;
 /* vägen mellan två platser går alltid via naven. d:1 är genom dörren */
 const ur=p=>p.fr.map(q=>({X:q[0],Z:q[1]})).reverse(),till_=p=>[...p.fr.map(q=>({X:q[0],Z:q[1]})),...(p.sitt?[]:[{X:p.X,Z:p.Z}])],UTD=[{...IN,Z:-1020},{X:700,Z:-985,d:1},{X:700,Z:-940,d:1,h:"NPC_EXITED_PUB"},UT],IND=[UT,{X:700,Z:-932},{X:700,Z:-985,d:1,h:"NPC_ENTERED_PUB"},{...IN}];
 function vag(f,till,mal){const L=[];if(f.plats){L.push(...ur(f.plats));if(f.plats.inne&&!(till&&till.inne))L.push(IN,...UTD);else if(!f.plats.inne)L.push(UT)}else if(f.a&&inne(f.a)&&!(till&&till.inne))L.push(IN,...UTD);if(till){if(till.inne&&!(f.plats?f.plats.inne:f.a&&inne(f.a)))L.push(...IND);else if(till.inne)L.push(IN);L.push(...till_(till))}if(mal)L.push(...mal);return L.map(w=>({...w}))}
 function lamna(f){const p=f.plats;if(p){if(f.a&&p.sitt&&f.sit>0)f.res=1;p.av=null}}
 function gaTill(f,p){const v=vag(f,p);lamna(f);f.plats=p;p.av=f;f.vag=v;f.mal="plats";f.t=0}
 function ga(f,mal,typ){const v=vag(f,null,mal);lamna(f);f.plats=null;f.vag=v;f.mal=typ}
 const HEM=()=>Math.random()<.4?[GAT,{X:400,Z:-690},{X:-1400,Z:-690},{X:-1950,Z:-690}]:Math.random()<.5?[GAT,{X:1200,Z:-690},{X:1200,Z:-150,h:"NPC_ENTERED_ALLEY"},{X:1215,Z:130},{X:2100,Z:150}]:[GAT,GR,{X:190,Z:-420,h:"NPC_ENTERED_ALLEY"},...GRUT.slice(0,3).map(q=>({X:q[0],Z:q[1]})),{X:900,Z:150},{X:2000,Z:150}];
 /* kommer utifrån: längs bakgatan eller genom gränden förbi vagnen. Aldrig nära spelaren */
 const INV=()=>[{X:-1850,Z:-690,v:[GAT]},{X:1950,Z:130,v:[{X:215,Z:120},{X:208,Z:-40},{X:190,Z:-150},{X:190,Z:-420,h:"NPC_ENTERED_ALLEY"},GR,GAT]},{X:2000,Z:140,v:[{X:1200,Z:100},{X:1200,Z:-150},{X:1200,Z:-400,h:"NPC_ENTERED_ALLEY"},{X:1200,Z:-690},GAT]}].filter(q=>Math.hypot(q.X-px(P),q.Z-pz(P))>800);
 function kom(f){const max=PUBT.gaster[mob()?"mobil":"dator"],i=antal(1)<max[0]&&(Math.random()<.7||antal(0)>=max[1]),p=ledig(p=>i?p.inne:!p.inne&&antal(0)<max[1],f);if(!p)return;const V=pick(INV());f.a=fin(f,V.X,V.Z);f.plats=null;f.vag=[];const v=[...V.v,UT,...vag({plats:null,a:null},p).filter((w,k)=>k||w.X!==UT.X)];f.plats=p;p.av=f;f.vag=v.map(w=>({...w}));f.mal="plats";f.t=0}
 function satt(f,p){/* direkt på plats, när kvällen börjar */f.plats=p;p.av=f;f.a=fin(f,p.X,p.Z);f.vag=[];f.mal="plats";f.sit=p.sitt;f.t=rnd(...PUBT.stanna);framme(f)}
 function framme(f){const a=f.a,p=f.plats;a.tx=a.x;a.ty=a.y;a.ry3=p.ry;const dr=p.inne||Math.random()<.6;a.arm=p.sitt?"belly":pick(["hips","down","cross"]);a.arm2="belly";a.item=null;if(dr){a.arm="hold";a.item="ol"}else if(p.kat==="SMOKING_AREA"){a.arm="hold";a.item="cigg"}if(a.sp.phone&&!dr){a.arm="phone";a.item="phone"}}
 function stall(a){a.sitt=0;a.pos3=a.ry3=null;a.arm=a.arm2="down";a.item=a.sp.phone?"phone":null;if(a.item)a.arm="phone";a.look=a.look3=a.hdx=a.lean=0}
 function slapp(f){const a=f.a;if(f.plats)f.plats.av=null;f.plats=null;f.vag=[];f.sit=0;f.res=0;f.a=null;f.vila=T+rnd(40,90);if(a){a.sitt=0;if(!(G.slakt&&G.slakt.c===a)&&!(a.lut>0))a.pos3=null;a.ry3=null;a.pub=0}}
 function bort(f){const a=f.a;slapp(f);kill(a)}
 /* --- en person per bildruta --- */
 function steg(f,dt){const a=f.a;if(!a)return;if(!G.actors.includes(a)||a.gone||a.dold||G.slakt&&G.slakt.c===a)return slapp(f);const p=f.plats;
  if(f.res){/* reser sig */f.sit-=dt/.75;sittPos(f,f.gp||p,Math.max(0,f.sit));if(f.sit<=0){f.res=f.sit=0;stall(a)}return}
  if(f.vag.length){const w=f.vag[0];if(w.d){const d=D.fram;d.oppen=Math.max(d.oppen,1.1);if(d.o<.7){a.tx=a.x;a.ty=a.y;return}}if(a.ry3!=null&&!a.sitt)stall(a);a.tx=WX+w.X;a.ty=412+w.Z/KZ;const d=Math.hypot(a.x-a.tx,(a.y-a.ty)*KZ);if(d<(w.d?9:14)){f.fast=0;f.vag.shift();if(w.h)BUSS.ut(w.h,{id:f.id,a});if(!f.vag.length){a.tx=a.x;a.ty=a.y;if(f.mal==="plats"){f.t=rnd(...PUBT.stanna);if(p.sitt)f.gp=p;else framme(f)}else if(f.mal==="hem")bort(f);else if(f.mal==="taxi")f.vantar=1}}
   else{/* fast bakom någon: gå rakt fram en bit */if(d>(f.dd||1e9)-.5)f.fast=(f.fast||0)+dt;else f.fast=Math.max(0,(f.fast||0)-dt*2);f.dd=d;if(f.fast>1.6){const l=Math.min(d,70*dt)/d;a.x+=(a.tx-a.x)*l;a.y+=(a.ty-a.y)*l}}return}
  if(f.mal!=="plats"||!p)return;
  if(p.sitt&&(f.sit||0)<1){/* sätter sig: backar mot stolen och sjunker ner */if(!f.sit)f.fr=[px(a),pz(a)];f.sit=Math.min(1,(f.sit||0)+dt/.85);sittPos(f,p,f.sit);if(f.sit>=1)framme(f);return}
  if(p.sitt)sittPos(f,p,1);f.t-=dt;
  /* småsaker medan man sitter: dricka, titta sig om, prata */
  if(a.item==="ol"){const u=(T*.13+(a.sp.v||0)*.37)%1;a.arm=u<.16?"phone":"hold";a.hdx=u<.16?-.22:0}a.look3=Math.sin(T*.4+(a.sp.v||0))*.35;
  if(f.t<=0)vidare(f)}
 /* sittställningen: glider från platsen man stod på till sitsen */
 function sittPos(f,p,u){const a=f.a,e=u*u*(3-2*u),q=f.fr||p.fr[p.fr.length-1],h=(p.inne?PB.golv:0)+(a.sp.sc?0:0);a.sitt=e;a.pos3=[q[0]+(p.X-q[0])*e,h,q[1]+(p.Z-q[1])*e];a.x=a.tx=WX+a.pos3[0];a.y=a.ty=412+a.pos3[2]/KZ;a.ry3=p.ry}
 function vidare(f){const r=Math.random();if(!oppet()||lage==="LAST_CALL"&&r<.6||r<.3)return hemat(f);const max=PUBT.gaster[mob()?"mobil":"dator"],i=r<.72?f.plats.inne:!f.plats.inne,p=ledig(q=>!!q.inne===!!i&&q!==f.plats&&antal(i)<=max[i?0:1],f);if(p&&(!f.stam||r>.75)){f.gp=f.plats;gaTill(f,p)}else f.t=rnd(...PUBT.stanna)}
 function hemat(f){f.gp=f.plats;if(tx&&tx.st==="vantar"&&!tx.f&&Math.random()<.6){tx.f=f;f.vantar=0;return ga(f,[GAT,{X:1180,Z:-712},{X:1360,Z:-706,h:"NPC_REACHED_TAXI_AREA"}],"taxi")}ga(f,HEM(),"hem")}
 /* --- till korvvagnen --- */
 const kan=f=>f&&f.a&&TY[f.id]&&f.mal==="plats"&&!f.vag.length&&!f.res&&f.plats&&(!f.plats.sitt||f.sit>=1);
 const har=id=>kan(F[id]);
 function kund(L){if(mode!=="spel"||Math.random()>(PUBT.tillVagn[lage]||0))return null;const l=folk.filter(f=>kan(f)&&L.includes(f.id));return l.length?pick(l).id:null}
 let nVag=0;const pavag=()=>nVag;
 function*tillVagn(id){const f=F[id],a=f.a;a.amb=false;f.gp=f.plats;a.sd=95;ga(f,[GAT,GR,{X:190,Z:-400,h:"NPC_ENTERED_ALLEY"},...GRUT.map(q=>({X:q[0],Z:q[1]}))],"vagn");nVag++;let t=0;while(f.a===a&&(f.vag.length||f.res)&&t<75&&!G.closing){yield .1;t+=.1}nVag--;
  if(f.a!==a)return-1;if(G.closing){a.amb=true;f.mal="hem";f.vag=[{X:2000,Z:150}];return-1}slapp(f);stall(a);a.pub=0;a.sd=82;BUSS.ut("NPC_REACHED_CART",{id,a});return nyPsy(a)}
 /* --- personalen --- */
 const MICKE=["Leg, tack.","Jackan hänger du där inne. Tjugo spänn.","Lugnt ikväll. Det är det alltid klockan nio.","Du är korvkillen. Jag har sett klippen.","Ingen dörrmatta längre. Fråga inte.","Jag står här. Det är hela jobbet."],MAGGAN=["Vi har hört den historien förut.","Stor stark, fyrtionio. Du ser ut att behöva två.","Toaletten fungerar. Ibland.","Uffe har suttit där sedan 2003.","Du luktar korv. Det är inget klagomål.","En till är inte en tidsangivelse."],GAST=["Jag skulle bara ta en.","Vad är klockan? Nej, säg inget.","Jag har en jacka här någonstans.","Är det du som skriker i vagnen?","Vi går snart. Vi har gått snart sedan åtta.","Han där sitter på min plats. Sedan 2009."];
 const sag=(a,L)=>{a.n=((a.n??(Math.random()*L.length|0))+1)%L.length;say(a,L[a.n],{d:3})};
 function personal(dt){const m=F.maggan,k=F.micke;if(!m){const a=act("maggan",WX+560,412-1250/KZ,{amb:true,pub:1,sd:46});F.maggan={a,t:3,p:560,st:"torka"};a.ry3=0}if(!k&&lage!=="CLOSED"&&lage!=="CLOSED_FOR_NIGHT"){const a=act("micke",WX+744,412-944/KZ,{amb:true,pub:1,sd:70});F.micke={a}}
  if(m){const a=m.a;m.t-=dt;if(m.t<0){m.t=rnd(4,9);m.st=pick(["torka","torka","glas","sta"]);m.p=pick([505,560,600,648]);a.tx=WX+m.p;a.ry3=null}const g=dist(a.x,a.tx)>3;a.ty=412-1250/KZ;if(!g){a.ry3=m.st==="glas"?Math.PI:0;a.arm=a.arm2=m.st==="torka"?"tend":m.st==="glas"?"hold":"hips";a.item=m.st==="torka"?"trasa":m.st==="glas"?"ol":null;a.item2=null;a.tend=[Math.sin(T*3.4)*13,26];a.lean=m.st==="torka"?.16:0}else{a.arm=a.arm2="down";a.item=null;a.lean=0}}
  if(k){const a=k.a;if(lage==="CLOSED_FOR_NIGHT"&&!k.hem&&a){k.hem=1;a.ry3=null;a.arm=a.arm2="down";k.v=[[700,-880],[690,-775],[400,-690],[-1950,-690]]}if(k.hem){if(!a||a.gone)return;const w=k.v[0];if(!w){kill(a);F.micke={a:null,hem:1,v:[]};return}if(!a.pub)return;a.tx=WX+w[0];a.ty=412+w[1]/KZ;if(Math.hypot(a.x-a.tx,(a.y-a.ty)*KZ)<12)k.v.shift();return}
   if(!k.a)return;if(a.gone){F.micke={a:null,hem:1,v:[]};return}a.tx=WX+744;a.ty=412-944/KZ;/* följer den som kommer med blicken */let b=null,bd=230;for(const c of[...G.actors,P]){if(c===a||c===P&&P.in||!(c.mov||c===P)||inne(c))continue;const d=Math.hypot(c.x-a.x,pz(c)-pz(a));if(d<bd){bd=d;b=c}}const m_=b?Math.atan2(b.x-a.x,pz(b)-pz(a)):.25;a.ry3=cl(m_,-1.3,1.5);a.arm="cross";a.arm2="cross"}}
 /* --- dörrarna --- */
 const iD=(k,X,Z,r=0)=>iRuta(DORRAR[k],X,Z,r);
 function dorrTick(dt){for(const k in D){const d=D[k];if(d.oppen>0)d.oppen-=dt;/* stängs aldrig om någon står i öppningen */if(d.oppen<=0&&d.o>0&&[...G.actors,P].some(a=>!(a===P&&P.in)&&!a.pos3&&iD(k,px(a),pz(a))))d.oppen=.3;const v=d.o,m=d.oppen>0?1:0;d.o=cl(d.o+cl(m-d.o,-dt*1.9,dt*2.8),0,1);if(m&&v===0){noise(.18,320,.16*nara_(700,-965));tone(130,.16,"triangle",.05*nara_(700,-965),90)}if(!m&&v>0&&d.o===0)noise(.12,170,.35*nara_(700,-965))}}
 const nara_=(X,Z)=>cl(1.1-Math.hypot(px(P)-X,(P.in?-60:pz(P))-Z)/900,0,1);
 const genom=(X,Z,r)=>D.fram.o>.6&&iD("fram",X,Z,r)||D.bak.o>.6&&iD("bak",X,Z,r);
 /* spelaren genom dörren: den öppnas, han går några steg själv */
 function gaIn(k,ut){const L=k==="fram"?ut?[[700,-1000],[700,-925]]:[[700,-930],[700,-1016]]:[[782,-1236],[846,-1236]];P.sitt=null;P.dorr={k,L,t:0,ut:ut||k==="bak"};for(const q in K)K[q]=false}
 function dorrGang(dt){const q=P.dorr;if(!q)return;D[q.k].oppen=.9;q.t+=dt;if(P.in||P.lock||G.slakt||q.t>5){const e=q.L[q.L.length-1];if(!P.in&&!P.lock&&!G.slakt){P.x=WX+e[0];P.y=412+e[1]/KZ}P.dorr=null;return}if(D[q.k].o<.75&&q.L.length<2)return;const w=q.L[0],dx=w[0]-px(P),dz=w[1]-pz(P),l=Math.hypot(dx,dz)||1,v=Math.min(l,150*dt);if(q.L.length===1&&D[q.k].o<.75)return;P.x+=dx/l*v;P.y+=dz/l*v/KZ;P.mov=true;P.ph+=dt*12;if(Math.abs(dx)>3)P.dir=dx>0?1:-1;if(l<5){q.L.shift();if(!q.L.length){P.dorr=null;P.mov=false}}}
 const hejda=()=>G.kok||P.beast>0||G.lag||G.vild||P.boja?"Micke: Inte i det där skicket.":P.bar.length?"Micke: Det där får du inte ta med in.":null;
 /* --- saker man kan titta på --- */
 const TITTA=[[662,-800,34,"Läs griffeltavlan","Kvällens erbjudande: Stor stark 49 kr. Hamburgare 89 kr. Inga fler regler, fråga Micke."],[584,-955,26,"Läs lappen i fönstret","”Rökning hänvisas till uteserveringen.” Under den sitter en äldre lapp som säger motsatsen."],[752,-1010,26,"Läs lappen vid garderoben","”Garderob 20 kr. Vi ansvarar inte för borttappade jackor, telefoner eller värdighet.”"],[386,-1240,42,"Känn på toalettdörren","Upptaget. Lappen säger: ”Det finns en anledning till att vi inte har en dörrmatta längre.”"],[735,-1268,30,"Titta på fotografiet","Personalfest 1998. Alla är kvar. Ingen har bytt tröja."],[690,-1165,26,"Läs skylten bakom baren","”Vi har hört den historien förut.”"],[858,-1090,40,"Titta i återvinningen","Tomflaskor, ett kvitto på elva stor stark och en ensam sko."],[952,-1232,36,"Titta på lastpallarna","En leverans från 2014. Ingen har frågat efter den."],[1322,-1088,44,"Läs affischen","”Dansbandsafton 12 mars 2011.” Någon har skrivit: ”Jag var där. Den har inte slutat.”"],[1290,-606,40,"Läs taxiskylten","”Taxi. Väntetid: 5 minuter.” Siffran är inristad i plåten."],[190,-372,30,"Titta i gallret","Där nere ligger en nyckelknippa, tre fimpar och någons fredag."]];
 function nara(){const X=px(P),Z=pz(P);if(P.dorr)return null;if(P.sitt)return{n:"Res dig",f:res};if(Z>-340||Z>-780&&!(X>1240&&X<1360)&&!(Math.abs(X-190)<40&&Z<-330&&Z>-420))return;const L=[],lg=(n,f,x,z,r,v=0)=>{const d=Math.hypot(X-x,Z-z);if(d<r)L.push([d-v,{n,f}])};
  if(inne(P)){lg("Gå ut",()=>gaIn("fram",1),700,-1000,44,30);lg("Gå ut på bakgården",()=>gaIn("bak",1),782,-1236,40,30)}
  else{lg(oppet()?"Gå in":"Stängt",()=>{if(!oppet())return toast(`Stängt. ${/CLOSED_FOR|CLEAR|CLOSING/.test(lage)?"Kom tillbaka imorgon.":"Öppnar "+kl(tider(S.night)[0])+"."}`);const h=hejda();if(h)return toast(h);gaIn("fram")},700,-930,46,30);lg("Känn på dörren",()=>toast("Låst. ”Personal.” Den går bara att öppna inifrån."),832,-1236,34,10)}
  const p=P.sitt?null:PLATS.filter(p=>p.sitt&&!p.av&&!!p.inne===inne(P)).map(p=>[Math.hypot(X-p.X,Z-p.Z),p]).sort((a,b)=>a[0]-b[0])[0];if(p&&p[0]<48&&!(P.beast>0))L.push([p[0],{n:"Sitt ner",f:()=>satt_(p[1])}]);
  for(const f of[...folk,F.maggan,F.micke]){const a=f&&f.a;if(!a||!a.pub||a.sayT>0||inne(a)!==inne(P))continue;lg("Prata",()=>{if(f===F.maggan)sag(a,lage==="LAST_CALL"?["Sista beställningen. Den här gången menar jag det."]:lage==="OPEN"?MAGGAN:["Vi har stängt. Dörren är där du kom in."]);else if(f===F.micke)sag(a,lage==="LAST_CALL"?["Snart dags. Då blir det rörigt här ute."]:lage==="OPEN"?MICKE:["Stängt. Alla ut. Även du, Uffe."]);else sag(a,GAST);BUSS.ut("PUB_TALK",{id:a.id})},px(a),pz(a),f===F.maggan?86:54,f.stam?0:14)}
  for(const[x,z,r,n,t]of TITTA)lg(n,()=>toast(t),x,z,r,4);
  L.sort((a,b)=>a[0]-b[0]);return L.length?L[0][1]:Z<-780?null:undefined}
 function satt_(p){P.sitt={p,u:0,fr:[px(P),pz(P)]};P.mov=false;for(const q in K)K[q]=false}
 function res(){const s_=P.sitt;if(!s_)return;const q=s_.p.fr[s_.p.fr.length-1];P.x=WX+q[0];P.y=412+q[1]/KZ;P.sitt=null}
 function sittTick(dt){const q=P.sitt;if(!q)return;if(P.in||P.lock||G.slakt||P.beast>0||G.lag||q.p.av)return res();q.u=Math.min(1,q.u+dt/.7);P.mov=false;const e=q.u*q.u*(3-2*q.u);P.x=WX+q.fr[0]+(q.p.X-q.fr[0])*e;P.y=412+(q.fr[1]+(q.p.Z-q.fr[1])*e)/KZ;if(q.u>=1&&(K.left||K.right||K.up||K.down||K.ax||K.ay))res()}
 /* --- taxin: kör in från höger, väntar, backar ut --- */
 function taxiTick(dt){if(!tx){txT-=dt;if(txT<0&&lage!=="CLOSED"){tx={X:2150,Z:-625,mal:1450,st:"in",t:0,f:null}}return}
  const d=tx.mal-tx.X,fr=tx.X+(d<0?-1:1)*(BILM[0]+40),iv=[...G.actors,P].some(a=>!(a===P&&P.in)&&!a.pos3&&Math.abs(px(a)-fr)<62&&Math.abs(pz(a)-tx.Z)<BILM[1]+14),v=iv&&Math.abs(d)>6?0:Math.min(300,Math.abs(d)*1.5+16)*dt;tx.v=v/dt*Math.sign(d);tx.X+=Math.abs(d)<=v?d:Math.sign(d)*v;if(iv&&(T*2|0)!==tx.tu){tx.tu=T*2|0;if(tx.tu%5===0)tone(392,.22,"square",.03*nara_(1450,-625))}
  tx.t+=dt;if(tx.st==="in"&&Math.abs(d)<2){tx.st="vantar";tx.t=0}else if(tx.st==="vantar"){const f=tx.f;if(f&&(!f.a||f.mal!=="taxi"))tx.f=null;if(f&&f.vantar){bort(f);tx.f=null;noise(.14,420,.3*nara_(1450,-625));tx.t=99}if(tx.t>38&&!tx.f){tx.st="ut";tx.mal=2200}}else if(tx.st==="ut"&&tx.X>2140){tx=null;txT=rnd(...PUBT.taxi)}}
 const taxi=()=>tx;
 /* --- ljudet: en egen slinga i låg volym, sorl, glas och skratt. Allt går genom ett filter som dämpar när dörren är stängd --- */
 let gG=null,gF,gS,gV,nT=0,nI=0;const TON=[[196,247,294],[165,196,247],[131,165,196],[147,185,220]],TON2=[[220,262,330],[175,220,262],[131,165,196],[196,247,294]],MEL=[[0,2,1,-1,2,-1,1,0],[1,-1,2,1,0,-1,-1,0],[2,1,0,-1,1,-1,0,-1],[0,-1,1,2,-1,2,1,-1]];
 function pt(f,d,ty,v,f2,at=0){const t=AC.currentTime+at,o=AC.createOscillator(),g=AC.createGain();o.type=ty;o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+d);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.01);g.gain.exponentialRampToValueAtTime(.0006,t+d);o.connect(g).connect(gF);o.start(t);o.stop(t+d+.03)}
 function pn(d,f,v,at=0){const t=AC.currentTime+at,q=AC.createBufferSource(),g=AC.createGain(),b=AC.createBiquadFilter();q.buffer=NB;b.type="bandpass";b.frequency.value=f;g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0006,t+d);q.connect(b).connect(g).connect(gF);q.start(t,Math.random());q.stop(t+d)}
 function styrka(){if(mode!=="spel"||G.slutscen)return[0,300];const pa=oppet()?1:lage==="CLOSING"?.45:0,i=inne(P),d=P.in?1085:Math.hypot(px(P)-PB.dX,pz(P)-PB.z1),n=cl(1-d/1300,0,1);return i?[.62,5200,pa]:[.028+.34*n*n*n+D.fram.o*.3*n*n,300+500*n*n+D.fram.o*2600*n,pa]}
 function ljud(dt){if(!AC)return;if(!gG){gF=AC.createBiquadFilter();gF.type="lowpass";gF.frequency.value=300;gG=AC.createGain();gG.gain.value=0;gF.connect(gG).connect(MG);const lop=(f,q)=>{const s=AC.createBufferSource(),b=AC.createBiquadFilter(),g=AC.createGain();s.buffer=NB;s.loop=true;b.type="bandpass";b.frequency.value=f;b.Q.value=q;g.gain.value=0;s.connect(b).connect(g);s.start();return g};gS=lop(520,.8);gS.connect(gF);gV=lop(130,2.2);gV.connect(MG)}
  const[v,f,pa]=styrka(),k=1-Math.exp(-dt*3.2);gG.gain.value+=(v-gG.gain.value)*k;gF.frequency.value+=(f-gF.frequency.value)*k;const n=antal(1);gS.gain.value+=((v?(.05+.02*n)*(n?1:.2)*(.75+.25*Math.sin(T*.9)*Math.sin(T*2.3)):0)-gS.gain.value)*k;const y=P.in||mode!=="spel"?0:cl(1-Math.hypot(px(P)-985,pz(P)+1010)/330,0,1);gV.gain.value+=(y*.16-gV.gain.value)*k;
  if(gG.gain.value<.006||!v)return;ljT-=dt;if(ljT<0){ljT=rnd(1.2,4.5);if(n){const r=Math.random();if(r<.4)pt(rnd(2100,3300),.28,"sine",.05);else if(r<.62){const b=rnd(170,300);for(let i=0;i<5;i++)pt(b*(1.25-i*.06)*rnd(.95,1.05),.09,"triangle",.1,undefined,i*.13)}else if(r<.85){const b=rnd(120,230);for(let i=0;i<7;i++)pt(b*rnd(.85,1.2),.1,"triangle",.07,undefined,i*.11)}else if(r<.93){pt(1250,.07,"square",.03);pt(1680,.16,"square",.03,undefined,.07)}else pn(.25,240,.22)}}
  if(!pa)return;nT-=dt;if(nT>0)return;/* två låtar, fyra ackord var, paus emellan */const steg_=.268;nT+=steg_;if(nT<-1)nT=0;const S_=nI%288,lat=(nI/288|0)%2;nI++;if(S_>=256)return;const takt=S_/8|0,i=S_%8,A=(lat?TON2:TON)[takt%4],h=.8*pa;if(i%2===0)pt(A[0]/2*(i===4?1.5:1),.3,"triangle",.2*h);if(i%4===0)pt(105,.13,"sine",.24*h,46);if(i%4===2)pn(.11,1500,.16*h);pn(.04,7000,.05*h);if(i%2===1)for(const q of A)pt(q*(lat?1:2),.13,"square",.018*h);if(takt%8>1){const m=MEL[(takt+lat)%4][i];if(m>=0)pt(A[m]*2,.26,lat?"sawtooth":"triangle",(lat?.035:.07)*h)}}
 /* --- varje bildruta --- */
 function borja(){forst=0;sn=S.night;jit=Math.round((sr(S.night*7919+11)()-.5)*8);lage=lageVid(S.night,G.time,jit);if(oppet()){const max=PUBT.gaster[mob()?"mobil":"dator"];for(const f of[...folk].sort((a,b)=>(b.stam||0)-(a.stam||0))){const i=antal(1)<max[0]-1,p=ledig(p=>!!p.inne===i,f);if(p&&(i||antal(0)<max[1]-1))satt(f,p);else f.vila=T+rnd(4,30)}if(HAND.OPEN)BUSS.ut("PUB_OPENED",{ater:1})}}
 function titel(){if(S.pub.sedd||P.in||pz(P)>-620||px(P)<250||px(P)>1000)return;S.pub.sedd=1;const e=$("ort");e.hidden=false;e.classList.add("pa");setTimeout(()=>{e.hidden=true;e.classList.remove("pa")},5200)}
 let varI=false;
 function tick(dt){if(!S.pub)S.pub={};if(forst)borja();const ny=G.over?lage:lageVid(S.night,G.time,jit);
  if(ny!==lage){const g=lage;lage=ny;if(HAND[ny])BUSS.ut(HAND[ny],{fran:g});const M=F.maggan&&F.maggan.a;if(ny==="LAST_CALL"&&M&&inne(P)){say(M,"Sista beställningen!",{lv:2});for(let i=0;i<2;i++)tone(1560,.7,"sine",.06,undefined,i*.4)}if(ny==="CLOSING"&&F.micke&&F.micke.a&&!P.in&&langt(F.micke.a)<600)say(F.micke.a,"Då stänger vi. Ut med er.",{lv:2})}
  personal(dt);
  /* folk kommer medan det är öppet */if(oppet()&&!G.closing){komT-=dt*(lage==="LAST_CALL"?.25:1);if(komT<0){komT=rnd(...PUBT.kom);const l=folk.filter(f=>!f.a&&f.vila<T&&(!R3||!R3.har||R3.har(spF(f.id)))&&!G.actors.some(a=>a.id===f.id&&!a.gone));if(l.length&&antal(1)+antal(0)<PUBT.gaster[mob()?"mobil":"dator"].reduce((a,b)=>a+b))kom(pick(l))}}
  /* stängning: en i taget reser sig och går */if(/CLOSING|CLEARING/.test(lage)){nySt-=dt;if(nySt<0){nySt=lage==="CLOSING"?rnd(1.6,3.4):rnd(.5,1.4);const l=folk.filter(f=>f.a&&f.mal==="plats"&&!f.res);if(l.length){const f=pick(l);if(!f.vag.length){f.gp=f.plats;hemat(f)}else if(!inne(f.a)){lamna(f);f.plats=null;f.vag=HEM().map(w=>({...w}));f.mal="hem"}}}}
  if(lage==="CLOSED_FOR_NIGHT")for(const f of folk)if(f.a&&f.mal==="plats"&&!f.res){f.gp=f.plats;if(!f.vag.length||inne(f.a))hemat(f)}
  for(const f of folk)steg(f,dt);taxiTick(dt);dorrTick(dt);dorrGang(dt);sittTick(dt);
  const i=inne(P);if(i!==varI){varI=i;BUSS.ut(i?"PLAYER_ENTERED_PUB":"PLAYER_EXITED_PUB",{tid:G.time})}inU=cl(inU+cl((i?1:0)-inU,-dt*2.6,dt*3),0,1);titel();
  /* prat i närheten */prat-=dt;if(prat<0){prat=rnd(5,11);const l=folk.filter(f=>f.a&&f.plats&&!f.vag.length&&!(f.a.sayT>0)&&langt(f.a)<300&&inne(f.a)===i);if(l.length&&!P.in)say(pick(l).a,pick(GAST),{d:2.8})}}
 return{PLATS,ORT,TITTA,tick,reset,gaster,nara,ljud,inne,genom,taxi,har,kund,tillVagn,pavag,lageVid,tider,hemat,res,
  get lage(){return lage},get folk(){return folk},get F(){return F},D,inU:()=>inU,dov:()=>inU,oppet,musik:()=>!!(gG&&gG.gain.value>.09&&mode==="spel"),satt:(id,pid)=>{const f=F[id],p=PLATS.find(p=>p.id===pid);if(f.a)bort(f);if(p.av)bort(p.av);satt(f,p)}}})();
