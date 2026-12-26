/* ===== ROSA PANTERN: nemesis med egen vilja ===== */
/* Han är aldrig kund: står aldrig i kön, beställer aldrig och betalar aldrig. Allt ligger i NEM:
   G.nem   han själv medan han är på gatan {a figuren, st läget, sak det han bär, g beteendet (generator)}
   S.nem   minnet mellan kvällar, S.sak föremålens tillstånd (sparas), G.los omkullvältbara saker, G.hal hala fläckar
   G.kl    dragkampen. Rörelsen sker i världsmått X,Z (x=X+WX, y=412+Z/2.2) och går runt hus, vagn och containrar */
const NEM=(()=>{
const PN="Rosa Pantern",y0=z=>412+z/2.2,av=(a,X,Z)=>Math.hypot(a.x-WX-X,(a.y-412)*2.2-Z),PX=()=>P.in?CK[0]:P.x-WX,PZ=()=>P.in?-20:(P.y-412)*2.2,pick2=(a,b)=>Math.hypot(a.X-b.X,a.Z-b.Z);
/* --- föremålen. X är platsen framför vagnen där han når dem, niv första kvällen de kan stjälas, p priset hos Grossen --- */
const SAK={ketchup:{n:"ketchupen",X:-10,niv:2,p:25},senap:{n:"senapen",X:-6,niv:2,p:25},tang:{n:"grilltången",X:-18,niv:2,p:40},spade:{n:"stekspaden",X:34,niv:2,p:40},kaffe:{n:"kaffekoppen",X:-112,niv:2,p:30},
 burgare:{n:"en hamburgare",X:-100,niv:2,mat:1},korv:{n:"korvpaketet",X:66,niv:3,mat:1},mobil:{n:"telefonen",X:20,niv:3,p:150},strom:{n:"streamingmobilen",X:108,niv:3,p:300},kassa:{n:"kassaskrinet",X:84,niv:3,p:80,stor:1},meny:{n:"menyskylten",X:168,niv:3,p:60,stor:1},skylt:{n:"HELLDOG-skylten",X:-66,niv:4,p:120,stor:1},borje:{n:"Börjes hamburgare",X:0,niv:9,mat:1}};
const sk=k=>{const o=S.sak||(S.sak={});return o[k]||(o[k]={st:"AVAILABLE",id:1})},FINNS=["AVAILABLE","TARGETED","RETURNED","REPLACED"],finns=k=>FINNS.includes(sk(k).st)&&(k!=="strom"||!!S.live.ag);/* streamingmobilen finns först när den är köpt */
const upptagen=k=>k==="tang"||k==="spade"?P.actT>0&&P.act==="flip":k==="mobil"?!!(P.phone||G.ring):k==="kaffe"?P.drink>0:k==="ketchup"?!!(G.sw||G.ketEv):false,status=k=>finns(k)&&upptagen(k)?"IN_USE":sk(k).st;
const minne=()=>S.nem||(S.nem={mot:0,stal:{},undan:0,miss:0,brak:0,slag:0,ater:0,strunt:0,sist:"",log:[]});
/* självförtroende 0-1: växer när han kommer undan eller ignoreras, krymper när han tas */
const mod=()=>{const m=minne();return cl(.45+.09*m.undan+.05*m.strunt+.03*m.miss-.08*m.ater-.05*m.slag,.12,.92)};
/* --- hinder och vägval --- */
const HINDER=[[0,-60,133,72],[158,-56,8,8],[0,-60,1,1],[0,-60,1,1],[-330,-114,60,33],[792,-114,60,33],[-790,362,28,28],[TAXI.X,TAXI.Z,BILM[0],BILM[1]],[-158,-172,12,12],[985,-172,12,12],[663,-205,52,18],[885,-170,42,6],[-420,-768,60,33],[640,-775,50,26],[-60,-782,40,16],[980,-592,34,18],[-1402,-66,28,28],[1498,-114,60,33],[PLATSER.pant.X,-214,22,14],[PLATSER.brunn.X,PLATSER.brunn.Z,40,40],[PLATSER.affisch.X,PLATSER.affisch.Z,17,17],[TUNNA.X,TUNNA.Z,16,16],...LAMPS.map(x=>[x-WX,-160,7,7])],GR=GRAND,GRX=GR.map(g=>(g[0]+g[1])/2-WX),X0=GA0-WX,X1=GA1-WX,ZB=-216,ZG=BAK[0],ZN=405;
/* polisbilen flyttar sig, så den räknas för sig och inte i rutnätet */
const bilI=(X,Z,r)=>{const B=G.bil;return!!B&&Math.abs(X-B.X)<BILM[0]+r&&Math.abs(Z-B.Z)<BILM[1]+r},fri=(X,Z,r=15)=>friS(X,Z,r)&&!bilI(X,Z,r);
function friS(X,Z,r=15){if(X<X0||X>X1||Z>ZN||Z<ZG)return false;if(Z<ZB&&Z>BAK[1]-r&&!GR.some(g=>X>g[0]-WX+r&&X<g[1]-WX-r))return false;for(const h of HINDER)if(Math.abs(X-h[0])<h[2]+r&&Math.abs(Z-h[1])<h[3]+r)return false;return true}
const sikt=(a,b)=>{const n=Math.ceil(pick2(a,b)/12)||1;for(let i=1;i<=n;i++)if(!fri(a.X+(b.X-a.X)*i/n,a.Z+(b.Z-a.Z)*i/n))return false;return true};
const RU=29,NX=Math.floor((X1-X0)/RU),NZ=Math.floor((ZN-ZG)/RU);let RUT=null;
function ruta(X,Z){let b=-1,bd=1e9;const i0=Math.round((X-X0)/RU),j0=Math.round((Z-ZG)/RU);for(let r=0;r<7&&b<0;r++)for(let i=i0-r;i<=i0+r;i++)for(let j=j0-r;j<=j0+r;j++){if(i<0||j<0||i>NX||j>NZ||!RUT[j*(NX+1)+i]||bilI(X0+i*RU,ZG+j*RU,15))continue;const d=Math.hypot(X0+i*RU-X,ZG+j*RU-Z);if(d<bd){bd=d;b=j*(NX+1)+i}}return b}
/* bredden först över ett rutnät, sedan rätas vägen ut */
function hitta(a,b){if(sikt(a,b))return[b];if(!RUT){RUT=new Uint8Array((NX+1)*(NZ+1));for(let j=0;j<=NZ;j++)for(let i=0;i<=NX;i++)RUT[j*(NX+1)+i]=friS(X0+i*RU,ZG+j*RU)?1:0}
 const s=ruta(a.X,a.Z),e=ruta(b.X,b.Z),W_=NX+1;if(s<0||e<0)return[b];const fr=new Int16Array(RUT.length).fill(-1),Q=[s];fr[s]=s;for(let h=0;h<Q.length&&fr[e]<0;h++){const c=Q[h],i=c%W_,j=c/W_|0;for(const[u,v]of[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]]){const I=i+u,J=j+v;if(I<0||J<0||I>NX||J>NZ)continue;const q=J*W_+I;if(fr[q]>=0||!RUT[q]||bilI(X0+I*RU,ZG+J*RU,15)||u&&v&&(!RUT[j*W_+I]||!RUT[J*W_+i]))continue;fr[q]=c;Q.push(q)}}
 if(fr[e]<0)return[b];const L=[];for(let c=e;c!==s;c=fr[c])L.unshift({X:X0+c%W_*RU,Z:ZG+(c/W_|0)*RU});if(fri(b.X,b.Z))L.push(b);const U=[];let p=a,i=0;while(i<L.length){let j=L.length-1;while(j>i&&!sikt(p,L[j]))j--;U.push(L[j]);p=L[j];i=j+1}return U}
/* --- en löpare med tröghet: acceleration, bromsning och svängar. Används av Rosa Pantern och av Börje --- */
const lopare=(a,X,Z)=>{a.sd=0;a.x=a.tx=X+WX;a.y=a.ty=y0(Z);return{a,X,Z,vx:0,vz:0,mal:null,max:80,acc:420,vag:null,vt:0,fast:0}};
function till(o,X,Z,max){if(!o.mal||o.mal.X!==X||o.mal.Z!==Z){o.mal={X,Z};o.vag=null}if(max)o.max=max}
function ror(o,dt){const a=o.a;let mx=0,mz=0;if(o.mal&&!(o.ner>0)&&!o.las){o.vt-=dt;if(!o.vag||o.vt<0){o.vag=o.rakt?[o.mal]:hitta(o,o.mal);if(!o.vag.length)o.vag=[o.mal];o.vt=.9}while(o.vag.length>1&&pick2(o,o.vag[0])<16)o.vag.shift();const w=o.vag[0],d=pick2(o,w),sl=o.vag.length<2?Math.min(1,d/(o.max*.22+4)):1;if(d>5||o.vag.length>1){mx=(w.X-o.X)/(d||1)*o.max*sl;mz=(w.Z-o.Z)/(d||1)*o.max*sl}else{o.mal=null;o.vag=null}}
 for(const l of G.los){const dx=o.X-l.X,dz=o.Z-l.Z,d=Math.hypot(dx,dz);if(d<20&&d>0){if(!l.ne&&o.max>120&&!(o.ner>0)){valt(l);o.vack=.3}const X=l.X+dx/d*20,Z=l.Z+dz/d*20;if(fri(X,Z)){o.X=X;o.Z=Z}}}if(!P.in&&!P.gomd&&!G.kl&&!(o.ner>0)){const dx=o.X-PX(),dz=o.Z-PZ(),d=Math.hypot(dx,dz)||1;if(d<40){const m=Math.min(40-d,dt*120),X=o.X+dx/d*m,Z=o.Z+dz/d*m;if(fri(X,Z)){o.X=X;o.Z=Z}}}const ax=mx-o.vx,az=mz-o.vz,l=Math.hypot(ax,az),m=o.acc*dt*(o.ner>0?1.6:1);if(l>m){o.vx+=ax/l*m;o.vz+=az/l*m}else{o.vx=mx;o.vz=mz}
 const nx=o.X+o.vx*dt,nz=o.Z+o.vz*dt,X=o.X,Z=o.Z,ut=o.rakt||!fri(X,Z);if(ut||fri(nx,Z))o.X=nx;else o.vx*=.2;if(ut||fri(o.X,nz))o.Z=nz;else o.vz*=.2;
 const v=Math.hypot(o.X-X,o.Z-Z)/(dt||1);a.ph+=v*dt*.105;if(o.mal&&v<o.max*.12&&!(o.ner>0)){o.fast+=dt;if(o.fast>.8)o.vt=0}else o.fast=0;
 a.x=o.X+WX;a.y=y0(o.Z);const g=v>9;a.tx=g?a.x+o.vx*.3+(o.vx<0?-3:3):a.x;a.ty=a.y;if(!g&&o.titta)a.ry3=Math.atan2(o.titta.X-o.X,o.titta.Z-o.Z);else a.ry3=null;
 if(o.ner>0){o.ner-=dt;fallpos(a,o.ner0-o.ner,o.ner);if(o.ner<=0){a.lut=a.dy=0;a.arm=a.arm0||"down";a.arm2=a.arm02||"down";a.mood="irr"}}else if(o.vack>0){o.vack-=dt;a.lean=-.3*Math.max(0,o.vack)/.5}else if(!a.pos3)a.lean=g?Math.min(.2,v/1100):0}
/* fallet: bakåt på rygg, ligger kvar, reser sig */
function fallpos(a,t,kvar){const e=cl(t/.28,0,1),u=cl(kvar/.5,0,1),q=e*e*(u*u*(3-2*u));a.lut=-1.5*q;a.dy=(a.sp?9:14)*q+Math.max(0,Math.sin(cl((t-.28)/.18,0,1)*3.14))*5;a.arm=a.arm2="up";a.lean=0}
function ramla(o,d=1.9,tyst){if(o===P){P.fall=P.fall0=d;P.mov=false;P.hopp=0}else{if(o.ner>0)return;o.a.arm0=null;o.ner=o.ner0=d;o.a.sayT=0;o.vx*=.35;o.vz*=.35}noise(.16,190,.7);tone(95,.25,"square",.16,38);G.shake=Math.max(G.shake||0,9);chat("fall",1);if(tyst)tystnad(1.5);
 const X=o===P?PX():o.X,Z=o===P?PZ():o.Z,l=G.los.find(l=>!l.ne&&Math.hypot(l.X-X,l.Z-Z)<62);if(l)valt(l)}
function tystnad(d){if(G.hush&&!(G.tystT>0))return;G.hush=true;G.tystT=d}
/* --- lösa saker på gatan: står, eller ligger omkull tills någon reser dem --- */
const LOS=[{k:"tavla",n:"trottoarpratare",X:236,Z:22},{k:"stol",n:"stol",X:318,Z:4},{k:"stol",n:"stol",X:392,Z:16},{k:"korg",n:"papperskorg",X:-196,Z:10},{k:"back",n:"brödback",X:274,Z:-34},{k:"muggar",n:"muggtorn",X:352,Z:-26},{k:"kartong",n:"kartongtrave",X:-430,Z:388},{k:"kartong",n:"kartongtrave",X:696,Z:-116},{k:"stol",n:"stol",X:396,Z:-204},{k:"kartong",n:"kartongtrave",X:1398,Z:-116},{k:"korg",n:"papperskorg",X:-1178,Z:-172},{k:"stol",n:"stol",X:-1056,Z:-204},{k:"vimpel",n:"korvskylt",X:-246,Z:-40}];
const nyLos=()=>LOS.map((l,i)=>({...l,i,x0:l.X,z0:l.Z,ne:0,u:0,r:(i*2.4)%.7-.35}));
function valt(l){if(l.ne)return;l.ne=1;if(S.dag){S.dag.skador++;BUSS.ut("PROPERTY_DAMAGED",{sak:l.k,kr:EKO.lagning})}l.r2=rnd(-1,1);l.X+=rnd(-14,14);l.Z=Math.max(-40,l.Z+rnd(-6,16));noise(.18,l.k==="muggar"||l.k==="kartong"?2600:700,.4);tone(l.k==="korg"?420:180,.18,"square",.06,70);if(l.k==="korg")S.rep--}
/* --- hala fläckar efter sås. Hoppa över med mellanslag --- */
const hal=(X,Z,c)=>{G.hal.push({X,Z,c,t:28});if(G.hal.length>6)G.hal.shift()};
/* --- repliker, olika varje gång --- */
const sagt={};const ny=(k,L)=>{const s=sagt[k]||(sagt[k]=[]);let R=L.filter(x=>!s.includes(x));if(!R.length){s.length=0;R=L}const v=pick(R);s.push(v);return v};
const ROP={ketchup:["DU KAN VÄL FÖR HELVETE KÖPA EN EGEN?","Det är EN flaska. Vad ska du med den till?"],senap:["LÄGG TILLBAKA SENAPEN!","Den är inte ens god!"],tang:["Min tång! Jag har händer, inte handskar!","TÅNGEN! NU!"],spade:["Vad ska du steka? Du har inget hem!","Spaden! Ge hit!"],kaffe:["Mitt kaffe! Det är det enda jag har!","Den är inte ens diskad!"],burgare:["Den där var såld!","Du kunde ha bett om en. Jag hade sagt nej."],korv:["Hela paketet?! Vad ska du med fem korvar till?","Det där är lagret, inte ett smakprov!"],mobil:["Min telefon! Jag väntar samtal! Nej, det gör jag inte! GE HIT DEN!","Lägg på! Du vet inte vem som ringer!"],strom:["DE SER DIG! LÄGG PÅ!","Min kamera! Jag har folk i den!"],kassa:["KASSAN! Det är min hyra!","Det är mest växel! VÄXEL!"],meny:["Skylten?! Nu måste jag ju PRATA med dem!","Utan den frågar de mig!"],skylt:["INTE SKYLTEN. INTE. SKYLTEN.","DET ÄR MITT NAMN PÅ DEN!"],borje:["Du tog Börjes. Du tog BÖRJES.","Åh nej. Springer han?"]};
const JAG=["JAG HAR KORV PÅ GRILLEN, DIN JÄVEL!","Stanna! Jag är femtio plus!","Mina knän betalar du!","Vi är två vuxna män!","Jag vet var du står och tittar!","Kom tillbaka så jag slipper springa!"],RET=["Spring, gubbe!","Den är min nu!","Ha! För långsam!","Jag tränar inför det här!","Du bränner korven!"];
const HEM={senap:["Jag har precis sprungit genom halva jävla Gamla stan för en senapsflaska.","Vad fan håller jag på med?"],ketchup:["Åttio meters löpning. För tomatpuré.","Jag borde ha blivit bagare."],skylt:["Så. Nu vet folk var jag bor igen.","Rör den aldrig."],mobil:["Tre missade samtal. Alla om korv.","Jag borde ha låtit honom svara."],strom:["Vi pratar inte om det här.","Hur många såg det där?"],0:["Så där ja. Värdigt.","Jag är för gammal för det här.","Ingen har sett något."]};
/* --- meddelande, mål och markering --- */
const mal=s=>{if(G.nmis===undefined||G.nmis===null)G.nmis=G.mis;G.mis=s},malbort=()=>{if(G.nmis!=null){G.mis=G.nmis;G.nmis=null}};
/* ===== STÖLD OCH ÅTERLÄMNING ===== */
/* det han är ute efter i en strid: något som står nära X */
const valjN=X=>{const L=Object.keys(SAK).filter(k=>k!=="borje"&&k!=="korv"&&SAK[k].niv<=S.kap&&finns(k)&&!upptagen(k)&&Math.abs(SAK[k].X-X)<150&&(k!=="burgare"||G.warm.some(b=>b.k==="burgare"))&&(k!=="kassa"||S.cash>120));return L.length?pick(L):null};
function stjal(n,k){const s=sk(k),m=minne();if(!finns(k)&&k!=="borje"||n.sak)return false;s.st="STOLEN";s.ut=0;s.gomt=0;
 if(k==="ketchup"){G.sw=false;G.swap=0}
 if(k==="kassa"){s.kr=Math.min(S.cash,600,Math.max(40,Math.round((S.cash-G.start)*.5)));s.kr=-bokfor("stold",-s.kr)}
 if(k==="korv"){s.n=Math.min(5,S.stock.korv);S.stock.korv-=s.n}
 if(k==="burgare"){const i=G.warm.findIndex(b=>b.k==="burgare");s.b=i<0?null:G.warm.splice(i,1)[0]}
 n.sak=k;s.st="CARRIED";n.a.item=k==="borje"||k==="burgare"?"burger":"st_"+k;n.a.arm="hold";if(SAK[k].stor)n.a.arm2="hold";m.stal[k]=(m.stal[k]||0)+1;m.sist=k;G.stN=(G.stN||0)+1;G.stT=T;delmal("stold");
 if(G.order)justera(G.order);G.shake=Math.max(G.shake||0,7);tone(740,.09,"square",.07);tone(494,.22,"square",.07,undefined,.09);noise(.15,1200,.3);
 toast(k==="borje"?"HAN TOG BÖRJES HAMBURGARE":`ROSA PANTERN HAR SNOTT ${SAK[k].n.toUpperCase()}`);mal(k==="borje"?"HÄNG MED BÖRJE":`HÄMTA TILLBAKA ${SAK[k].n.toUpperCase()}`);
 if(!(k==="strom"&&LIVE.pa()))chat("stold",3);head(k==="kassa"?"Kassaskrin sprang längs kajen":k==="skylt"?"Korvvagn namnlös. Ägaren också.":`Stöld vid korvvagn: ${SAK[k].n} borta`);BUSS.ut("OBJECT_STOLEN",{id:"pant",sak:k,vem:n.a,typ:MOTE.HARDCORE,live:k==="strom"&&LIVE.pa()});if(k!=="borje"){pat(k==="skylt"?-24:k==="kaffe"?-10:-6);roffe(ny("r"+k,ROP[k]))}
 if(k==="meny")setTimeout(()=>line("FlashbackFrank","har fotat platsen där skylten satt. tråd skapad.",1),1500);if(k==="ketchup")run(tanten());renderCook();return true}
/* saken lämnar handen och ligger på marken */
function slapp(n,X,Z){const k=n.sak;if(!k)return;const s=sk(k);n.sak=null;n.a.item=null;n.a.arm="down";n.a.arm2="down";let p={X:X??n.X+rnd(-26,26),Z:Z??n.Z+rnd(4,24)};if(!fri(p.X,p.Z,8))p={X:n.X,Z:n.Z};p.Z=Math.max(p.Z,-192);s.st="DROPPED";s.X=p.X;s.Z=p.Z;s.t=T;s.gomt=0;tone(520,.08,"square",.06,260);noise(.12,900,.3);if(k==="ketchup"||k==="senap")hal(p.X+rnd(-30,30),p.Z+12,k);mal(`TA UPP ${SAK[k].n.toUpperCase()}`)}
function plocka(k){const s=sk(k);if(s.st!=="DROPPED")return;s.st="RECOVERED";P.bar.push(k);P.item=k==="borje"||k==="burgare"?"burger":"st_"+k;const m=minne();m.ater++;BUSS.ut("OBJECT_RECOVERED",{sak:k,live:k==="strom"&&LIVE.pa()});delmal("ater");S.xp+=25;ach("tjuv");viral(5,"hemma");tone(620,.1,"triangle",.1);tone(930,.2,"triangle",.1,undefined,.1);chat("hemma",2);
 if(k==="kassa"&&s.kr){bokfor("stold",s.kr);toast(`Kassan tillbaka: +${s.kr} kr`);s.kr=0;kassa()}else toast(k==="borje"?"Ge den till Börje.":`Du har ${SAK[k].n}. Bär tillbaka den till vagnen.`);mal(k==="borje"?"GE BÖRJE HANS HAMBURGARE":"TILLBAKA TILL VAGNEN");
 const L=HEM[k]||HEM[0];run((function*(){yield .5;roffe(HEM[k]?L[0]:ny("hem",L));if(HEM[k]){yield 3.4;roffe(L[1])}})());
 const n=G.nem;if(n&&!n.sak&&!n.klar)satt(n,retratt(n,1))}
/* allt han bär läggs på plats när han kliver in i vagnen */
function lamna(){if(!P.bar.length)return;for(const k of P.bar){const s=sk(k);BUSS.ut("OBJECT_RETURNED",{sak:k,live:k==="strom"&&LIVE.pa()});s.st="RETURNED";if(k==="korv")S.stock.korv+=s.n||0;if(k==="burgare"&&s.b){if(G.warm.length<WMAX)G.warm.push(s.b);else S.stock.burgare++;s.b=null}s.n=0}
 const n=P.bar.map(k=>SAK[k].n).join(" och ");P.bar=[];P.item=null;if(n!==SAK.borje.n)toast(n[0].toUpperCase()+n.slice(1)+" är tillbaka på sin plats.");malbort();
 const c=G.queue[0];if(c&&at(c)&&!G.ask)run((function*(){yield .8;if(!c.gone){say(c,"Ursäkta, är det fortfarande öppet?");P.look=-1;yield 1.8;P.look=0;roffe(ny("opp",["…Ja.","Ser det stängt ut?","Vi har aldrig varit mer öppna."]))}})());renderCook()}
function ersatt(k){delmal("ater");const s=sk(k);s.id++;s.st="REPLACED";s.kr=s.n=0;s.b=null;s.gomt=0;if(!uteSaker().length&&!(G.nem&&G.nem.sak))malbort()}
const kanByta=()=>finns("ketchup")||sk("ketchup").st==="DROPPED",uteSaker=()=>Object.keys(SAK).filter(k=>sk(k).st==="DROPPED");
/* sås som är borta stryks från lappen, mot avdrag */
function justera(O){for(const k in SN)if((k!=="stark"&&!finns(k)||sasSlut(k))&&O.s.includes(k)&&!G.tray?.s.includes(k)){O.s=O.s.filter(q=>q!==k);O.rab=(O.rab||0)+10;if(O.c&&!O.c.gone)say(O.c,k==="ketchup"?"Ingen ketchup? Då betalar jag mindre.":k==="stark"?"Ingen stark sås? Då är det ju bara mat. Jag vill ha avdrag.":"Senapen är borta? Då vill jag ha avdrag.");pat(-3)}}
function*tanten(){yield rnd(9,15);if(finns("ketchup")||G.actors.some(a=>a.id==="ketch")||G.hold||G.closing||G.lag)return;const k=act("ketch",WX+640,452,{sd:80});yield*go(k,WX+225,452);k.dir=-1;yield say(k,ny("tant",["Jag hör att ketchupen har sprungit iväg.","En vagn utan ketchup. Då är det bara en bil.","Min syster har alltid en i handväskan."]));yield say(k,"Jag väntar inte. Men jag berättar för alla.");S.rep--;yield*bye(k,1)}
/* ===== HANS BETEENDE ===== */
function satt(n,g){if(G.ask&&G.ask.who===PN){G.ask=null;drawAsk()}n.g=g;n.w=0;n.las=0;n.a.mood="lugn";if(!n.sak&&!(n.ner>0)){n.a.arm="down";n.a.arm2="down"}}
const st=(n,s)=>{n.st=s},UT=[{X:X0+12,Z:90},{X:X1-12,Z:90},{X:GRX[0],Z:-286,g:1},{X:GRX[1],Z:-286,g:1}],PLATS=[{X:-250,Z:330},{X:230,Z:350},{X:560,Z:300},{X:GRX[1]+8,Z:-196},{X:-500,Z:240},{X:-410,Z:6},{X:420,Z:120}],GOMST=[{X:-1040,Z:40},{X:-790,Z:-196},{X:-850,Z:4},{X:560,Z:-190},{X:830,Z:10},{X:1090,Z:-60},{X:-480,Z:370},{X:430,Z:372},{X:980,Z:330},{X:-1350,Z:60},{X:1500,Z:40},{X:1290,Z:350}];
/* gå till en plats. Ger upp efter en stund så att inget kan låsa sig */
function*ga(n,X,Z,v=85,tol=16){till(n,X,Z,v);const t0=T,lim=pick2(n,{X,Z})/Math.max(30,v)*2.2+5;yield()=>pick2(n,{X,Z})<tol||T-t0>lim||!n.mal;n.mal=null;return pick2(n,{X,Z})<tol*2.5}
const nara=n=>!P.in&&av(n.a,PX(),PZ())<130,distr=()=>!!(G.ask||P.phone||G.combo||P.drink>0||P.actT>0||G.ring||P.in&&G.slots.some(s=>s&&(s.f?s.b:s.a)>.7)||!P.in&&!(G.nem&&nara(G.nem))),publik=()=>G.queue.length>2;
const hem=(n)=>{const p=PX();return UT.slice().sort((a,b)=>(pick2(n,a)-.5*Math.abs(a.X-p))-(pick2(n,b)-.5*Math.abs(b.X-p)))[0]};
function bort_(n){n.klar=1;if(n.sak){const s=sk(n.sak);s.st="AVAILABLE"}kill(n.a);G.nem=null;G.nemCd=rnd(...[[70,110],[42,75],[42,75],[34,62]][Math.min(3,S.kap-1)])+(n.stal?50:0);if(!uteSaker().length&&!P.bar.length)malbort()}
function*retratt(n,snabb){st(n,"RETREATING");n.titta=null;const e=hem(n);yield*ga(n,e.X,e.Z,snabb?150:88,26);if(!snabb&&Math.random()<.18&&S.kap>1&&!n.ater&&(G.stN||0)<2&&lugnt()){/* låtsas gå och kommer tillbaka */n.ater=1;st(n,"RETURNING");yield rnd(3,6);yield*stold(n);return}bort_(n)}
function*forbi(n){st(n,"ROAMING");const h=n.X>0?UT[0]:UT[1],z=rnd(200,330);yield*ga(n,rnd(-160,160),z,70,30);if(Math.random()<.55){n.titta={X:0,Z:-40};yield rnd(.8,2.2);n.titta=null}yield*ga(n,h.X,h.Z,72,30);bort_(n)}
function*titta(n){st(n,"OBSERVING");const p=PLATS.slice().sort((a,b)=>Math.abs(pick2(a,n)-420)-Math.abs(pick2(b,n)-420))[Math.random()*4|0];yield*ga(n,p.X,p.Z,68);n.titta={X:0,Z:-40};ach("rosa");chat("rosa",2);if(Math.random()<.5)n.a.arm2=n.a.arm="hips";const d=rnd(7,15);
 for(let t=0;t<d;t+=.2){yield .2;n.titta=P.in?{X:0,Z:-40}:{X:PX(),Z:PZ()};if(t>1.5&&(nara(n)||P.in&&S.kap>1&&Math.random()<.006)){yield*duell(n);break}if(Math.random()<.004){n.a.arm="peka";yield 1.6;n.a.arm=n.a.arm2="down"}}
 if(Math.random()<.3&&!nara(n)){/* går bakom något och tittar fram igen */st(n,"HIDING");yield*ga(n,-404,-60,90);n.titta={X:0,Z:-40};yield rnd(3,6)}yield*retratt(n)}
function*duell(n){const v=Math.random()*4|0;n.titta={X:PX(),Z:PZ()};if(v===0){roffe("Vad fan står du och tittar på?");yield 2;yield say(n.a,"Ingenting.");roffe("Bra. Fortsätt med det någon annanstans.");yield 1.8}else if(v===1){roffe("Har du inget hem?");yield 1.8;yield say(n.a,"Jo. Men det luktar inte korv där.")}else if(v===2){yield say(n.a,"Fin vagn. Lätt att nå.");roffe("Vad sa du?");yield 1.4;yield say(n.a,"Inget.")}else{roffe("Du igen.");yield 1.4;yield say(n.a,"Jag igen.");tystnad(1.6);yield 1.8}}
function*kom(n){/* går fram till vagnen, säger inget, går */st(n,"APPROACHING");yield*ga(n,rnd(60,120),44,74);n.titta={X:20,Z:-60};yield rnd(2,4);if(Math.random()<.6)yield say(n.a,ny("kom",["Mm.","Jaha.","Öppet, alltså.","Jag bara går förbi."]));else tystnad(1.5);yield .8;yield*retratt(n)}
/* gräl vid disken. Fjärde svaret är alltid smällen */
const PROV=[["Är det där en grill eller ett elfel?",[["Gå hem.","Jag är hemma. Gatan är min."],["Vill du känna efter?","Inte idag."],["Det är en livsstil.","Den luktar bränt."]]],["Jag har sett bättre vagnar. På tippen.",[["Du bor väl där.","Bara på helgerna."],["Rör den inte.","Jag rör den med blicken."],["Då har du rest.","Till Högdalen."]]],["Vad händer om någon skulle ta den där flaskan?",[["Prova.","Kanske. Senare."],["Det är en fråga för polisen.","Jag frågade dig."],["Vilken flaska?","Nu tittade du på den."]]],["Folk säger att du har humör.",[["Folk har fel.","Du skriker nu."],["Fråga förra kunden.","Vilken? Det ligger kol där."],["Nej.","Det där var humör."]]],["Vet du vad jag heter?",[["Problem.","Nästan. Det är mitt mellannamn."],["Jag vill inte veta.","Det är ömsesidigt."],["Rosa.","Efter mormor."]]],["Du har något på tröjan. Ett helt djur.",[["Det är jag.","Det förklarar håret."],["Och du har en tvättolycka.","Den är cerise."],["Backa.","Jag står på allmän plats."]]]];
function*prata(n){yield*engang("pant",pantFilm);ach("mott");st(n,"PROVOKING");yield*ga(n,84,54,80);n.titta={X:PX(),Z:-60};const m=minne();const tv=T;yield()=>P.in&&!G.ask&&!G.combo&&!G.slakt||!lugnt()||T-tv>20;if(!lugnt()||!P.in)return yield*retratt(n);
 for(let i=0,L=PROV.slice().sort(()=>Math.random()-.5);i<2;i++){const[q,o]=L[i];n.a.arm=Math.random()<.5?"peka":"shrug";st(n,i?"ARGUING":"PROVOKING");say(n.a,q);const v=yield*ask(PN,q,[...o.map(e=>e[0]),"Ge honom en smäll."],10);n.a.arm="down";m.brak++;
  if(v===3){n.las=1;n.a.tx=n.a.x;const ok=P.in&&(yield*smäll(n.a));n.las=0;if(ok){m.slag++;ach("small");S.xp+=20;S.rep-=3;pat(12);viral(9,"small");chat("small",3);head("Korvgubbe gav nattvandrare en smäll. Båda förnekar.");roffe(ny("smk",["Ingenting att se här.","Den satt."]));n.vack=.5;ramla(n,2.2,1);yield 2.6;yield say(n.a,ny("sma",["Det där kommer du ångra. Fysiskt.","Jag halkade.","Min tröja!"]));vittne()}return yield*retratt(n,1)}
  if(v<0){S.xp+=8;chat("tyst",1);yield say(n.a,"Säg något då.")}else{roffe(o[v][0]);pat(-3);yield 1.7;yield say(n.a,o[v][1])}}
 if(kanAnf()&&Math.random()<.4)return yield*anfall(n,1);
 yield say(n.a,ny("hej",["Vi ses. Du ser mig inte.","Ha en lång kväll.","Jag vet när du stänger."]));yield*retratt(n)}
function vittne(){const a=G.queue.find(a=>TY[a.id]&&!a.gone);if(a&&!G.pvag&&!G.vittne&&!G.lag&&!G.closing&&Math.random()<.25)run(ringer(a,["Hej, är det polisen?","Han slog en rosa man.","Nej, tröjan är rosa. Mannen också, nu."]))}
/* välter något och går */
function*sabotage(n){if(Math.random()<(distr()||!P.in?.55:.25))return yield*vagnsab(n);st(n,"APPROACHING");const L=G.los.filter(l=>!l.ne&&Math.abs(l.X)<460);if(!L.length)return yield*kom(n);const l=pick(L);yield*ga(n,l.X+(n.X>l.X?34:-34),l.Z+16,76,20);n.titta={X:l.X,Z:l.Z};const v=!P.in&&nara(n);yield rnd(.6,1.6);if(v&&Math.random()>mod()){yield say(n.a,"Jag tittade bara.");return yield*retratt(n)}
 st(n,"SABOTAGING");n.a.arm="offer";n.a.arm2="offer";yield .35;valt(l);n.a.arm=n.a.arm2="shrug";chat("sab",2);toast(`Rosa Pantern välte ${{tavla:"trottoarprataren",stol:"en stol",korg:"papperskorgen",back:"brödbacken",muggar:"muggtornet",kartong:"kartongerna",vimpel:"korvskylten"}[l.k]}.`);pat(-4);yield .5;yield say(n.a,ny("sab",["Hoppsan.","Den stod fel.","Vinden.","Så. Mycket bättre."]));if(P.in||nara(n))roffe(ny("sabr",["JAG SÅG DET DÄR!","Res upp den!","Vad har den gjort dig?"]));if(S.kap>1&&Math.random()<.3&&L.length>1){const q=pick(L.filter(x=>x!==l));yield*ga(n,q.X,q.Z+20,130,30);valt(q);chat("sab",1)}yield*retratt(n,1)}
/* välj ett mål: inget han just tog, billigt först */
function valj(){const m=minne(),n0=S.kap,forsta=!Object.keys(m.stal).length,L=Object.keys(SAK).filter(k=>SAK[k].niv<=n0&&finns(k)&&!upptagen(k)&&k!==m.sist&&k!=="borje"&&(k!=="burgare"||G.warm.some(b=>b.k==="burgare"))&&(k!=="korv"||S.stock.korv>5)&&(k!=="kassa"||S.cash>120)&&(!forsta||k==="ketchup"||k==="senap"));if(!L.length)return null;L.sort((a,b)=>(m.stal[a]||0)-(m.stal[b]||0)+rnd(-1.2,1.2));return L[0]}
function*stold(n,k){k=k||valj();if(!k)return yield*kom(n);n.stal=1;const s=sk(k),X=SAK[k].X,m=minne(),mo=mod();st(n,"APPROACHING");s.st="TARGETED";yield*ga(n,X+(n.X>X?1:-1)*rnd(120,190),rnd(110,170),72);
 st(n,"DISTRACTING");n.titta={X:PX(),Z:PZ()};if(!distr()&&Math.random()<.5){yield say(n.a,ny("dis",["Det ringer hos dig.","Någon står bakom dig.","Är det där en inspektör?","Din grill brinner. Kanske."]));chat("rosa",1)}
 const lim=4+14*(1-mo);for(let t=0;t<lim&&!distr();t+=.2)yield .2;
 st(n,"SEARCHING_FOR_OBJECT");yield*ga(n,X,30,mo>.6?104:82,14);n.titta={X,Z:-50};n.a.arm="offer";yield rnd(.7,1.4);
 const sedd=P.in?Math.abs(CK[0]-X)<30&&!distr():nara(n);if(!finns(k)||upptagen(k)||k==="burgare"&&!G.warm.some(b=>b.k==="burgare")||sedd&&Math.random()>mo*.45||!lugnt()){if(finns(k))s.st="AVAILABLE";n.a.arm="down";m.miss++;st(n,"RETREATING");if(sedd){roffe("Vad fan står du och tittar på?");yield 1.8;yield say(n.a,"Ingenting.");roffe("Bra. Fortsätt med det någon annanstans.");S.xp+=10;chat("sark",1);if(kanAnf()&&Math.random()<.35)return yield*anfall(n,1)}else yield say(n.a,"Fel vagn.");return yield*retratt(n)}
 st(n,"STEALING");s.st="AVAILABLE";if(!stjal(n,k))return yield*retratt(n);yield .25;n.titta=null;yield*fly_(n)}
/* flykten: egna vägar, trötthet och misstag. Rättvis: han är långsammare än ett ryck med Shift */
function*fly_(n){const m=minne();st(n,"ESCAPING");n.t0=T;n.jag=0;const tung=n.sak&&SAK[n.sak].stor?16:0,val=()=>{const p={X:PX(),Z:PZ()};return UT.filter(e=>pick2(n,e)>420||n.via).sort((a,b)=>pick2(p,b)-.55*pick2(n,b)-pick2(p,a)+.55*pick2(n,a)+rnd(-160,160))[0]||pick(UT)};
 let e=val(),via=Math.random()<.65?{X:cl(n.X+(e.X>n.X?1:-1)*rnd(180,360),-900,900),Z:rnd(60,350)}:null,miss=rnd(3,5.5),rop=rnd(1,2.5);n.via=0;
 while(1){yield .15;const t=T-n.t0,d=av(n.a,PX(),PZ()),B=G.bj?pick2(n,G.bj):1e9;if(!P.in&&d<520)n.jag=1;if(!n.sak)return yield*retratt(n,1);
  n.max=(t<2.8?216:d>430&&B>400?128:184+mod()*16)-tung;const g=via||e;if(!(n.ner>0))till(n,g.X,g.Z);if(via&&pick2(n,via)<46){via=null;n.via=1}
  rop-=.15;if(rop<0){rop=rnd(3,5.5);if(!P.in&&d<430){Math.random()<.6?roffe(ny("jag",JAG)):say(n.a,ny("ret",RET),{lv:2});chat("jakt",1)}}
  if(!via&&pick2(n,e)<34){/* framme vid en utväg */
   if(e.g&&n.jag&&d<620&&!n.gomd&&Math.random()<.5){/* in i gränden, ut genom en annan */n.gomd=1;st(n,"HIDING");n.a.dold=1;n.mal=null;toast("Han försvann i gränden. Den har en utgång till.");yield rnd(2.2,4);const u=UT.find(q=>q.g&&q!==e);n.X=u.X;n.Z=-270;n.vx=n.vz=0;n.a.dold=0;st(n,"ESCAPING");n.t0=T-3;e=UT[Math.random()*2|0];continue}
   if(d<130&&n.jag||G.bj&&n.sak==="borje"&&t<17){n.via=1;e=val();continue}return undan(n)}
  if(T-n.t0>48)return undan(n);
  miss-=.15;if(miss<0){miss=rnd(3.2,6);const r=Math.random(),l=G.los.find(l=>!l.ne&&Math.hypot(l.X-n.X,l.Z-n.Z)<80);if(l){valt(l);n.vack=.4}
   if(r<(G.bj?.42:.24)&&(n.jag||G.bj)){ramla(n,1.5);say(n.a,"Aj.");if(n.sak&&Math.random()<.35)slapp(n)}else if(r<.5){n.max=60;n.mal=null;n.titta={X:PX(),Z:PZ()};yield .7;n.titta=null}else if(r<.72&&(n.sak==="ketchup"||n.sak==="senap")){hal(n.X,n.Z,n.sak);say(n.a,"Halt där bak!")}}
  if(n.jag&&d<56&&t>6&&!(n.ner>0)&&!G.kl&&!(P.fall>0)&&Math.random()<.05)yield*mothugg(n)}}
function undan(n){const m=minne(),k=n.sak,s=sk(k);BUSS.ut("NEMESIS_ESCAPED",{sak:k,jagad:!!n.jag});if(n.jag)m.undan++;else{m.strunt++;m.undan++}n.sak=null;n.a.item=null;if(SAK[k].mat){s.st="AVAILABLE";s.n=0;s.b=null;toast(k==="borje"?"Hamburgaren är borta. Börje tittar länge efter den.":"Han kom undan. Maten är nog redan uppäten.")}else{const p=GOMST.filter(g=>pick2(g,n)>200&&fri(g.X,g.Z)).sort(()=>Math.random()-.5)[0]||GOMST[0];s.st="DROPPED";s.X=p.X;s.Z=p.Z;s.gomt=1;s.t=T;toast(`Han kom undan med ${SAK[k].n}. Någon ser säkert var han gömmer den.`);run(tips(k))}
 chat("undan",2);viral(4,"undan");bort_(n);if(uteSaker().length)malbort()}
/* andra chansen: någon tipsar om var saken ligger */
function*tips(k){yield rnd(16,30);const s=sk(k);if(s.st!=="DROPPED"||!s.gomt)return;s.gomt=2;line(LIVE.vem("rosa"),`jag ser ${SAK[k].n} på kartan. ${s.X<0?"vänster":"höger"} om vagnen.`,1);toast(`Tips: ${SAK[k].n} är markerad på kartan. Grossen säljer också en ny.`);tone(880,.1,"triangle",.08);tone(1170,.16,"triangle",.08,undefined,.1)}
/* han vänder sig om och knuffas. Högerklick blockerar */
function*mothugg(n){st(n,"CONFRONTING");n.mal=null;n.titta={X:PX(),Z:PZ()};n.a.arm=n.a.arm2="fists";say(n.a,ny("mot",["Kom då!","Backa!","Det är MIN nu!"]),{lv:3});tone(300,.3,"square",.05,600);yield .7;if(av(n.a,PX(),PZ())<72&&!(P.fall>0)&&!P.in&&!G.kl&&!(n.ner>0)){n.a.arm=n.a.arm2="knuff";n.a.h=1;yield .1;if(P.block>0){toast("Blockerat!");n.vack=.5;ramla(n,1.6);if(Math.random()<.6)slapp(n);tone(700,.1,"square",.08)}else knuffad(n)}yield .35;n.a.h=0;n.a.arm=n.sak?"hold":"down";n.a.arm2=n.sak&&SAK[n.sak].stor?"hold":"down";n.titta=null;st(n,"ESCAPING");n.t0=Math.max(n.t0,T-4)}
function knuffad(n){const d=Math.sign(PX()-n.X)||1;P.kx=d*230;P.kz=0;P.vack=.5;noise(.1,400,.5);G.shake=8;if(Math.random()<.5)ramla(P,1.5);else roffe("Oj.")}
/* välter flaskorna eller drar ut servetterna på själva disken. Står Roffe där och ser det blir det inget */
function*vagnsab(n,vad){vad=vad||(Math.random()<.4||!finns("ketchup")&&!finns("senap")?"servett":"flaskor");const X=vad==="servett"?LA.sak.servett+2:LA.sas+2;st(n,"APPROACHING");yield*ga(n,X,32,90,14);n.titta={X,Z:-50};n.a.arm="offer";yield rnd(.7,1.2);if(!lugnt()||!P.in&&nara(n)||P.in&&Math.abs(CK[0]-X)<34&&!distr()){n.a.arm="down";minne().miss++;roffe("Vad fan står du och tittar på?");yield 1.8;yield say(n.a,"Ingenting.");roffe("Bra. Fortsätt med det någon annanstans.");return yield*retratt(n)}
 st(n,"SABOTAGING");n.a.arm2="offer";const s=smu();if(vad==="servett"){for(let i=0;i<7;i++){const x=rnd(-122,-20),z=rnd(-40,3);s.skr.push(["lapp",x|0,yta(x,z),z|0,rnd(6)])}while(s.skr.length>24)s.skr.shift();noise(.3,2600,.3)}else{s.valt=1;for(let i=0;i<12;i++){const x=rnd(-40,24),z=rnd(-50,-8);klick(x,yta(x,z)+.3,z,0,rnd(5,11),finns("ketchup")&&i%2||!finns("senap")?1:0)}noise(.2,700,.5);tone(200,.2,"square",.08,80)}
 if(S.dag){BUSS.ut("PROPERTY_DAMAGED",{sak:vad,kr:0})}chat("sab",2);toast(vad==="servett"?"Rosa Pantern drog ut alla servetter. Tryck C i vagnen för att städa.":"Rosa Pantern välte flaskorna. Tryck C i vagnen för att städa.");pat(-5);renderCook();yield .4;n.a.arm=n.a.arm2="shrug";yield say(n.a,ny("sab",["Hoppsan.","Den stod fel.","Vinden.","Så. Mycket bättre."]));roffe(ny("sabr",["JAG SÅG DET DÄR!","Res upp den!","Vad har den gjort dig?"]));yield*retratt(n,1)}
/* ===== KASTSTRIDEN (session 4) ===== */
/* Behöver ingen beställning. Bara från kapitel 4, högst en gång per kväll. Själva striden är pantKastare() i lucka.js. Medan den pågår styrs kroppen därifrån (n.las, n.strid) */
const kanAnf=()=>S.kap>3&&!G.anf&&P.in&&G.open&&lugnt()&&!n_sak();const n_sak=()=>!!(G.nem&&G.nem.sak);
function*anfall(n,redan){const m=minne(),a=n.a;st(n,"CONFRONTING");if(!redan)yield*ga(n,CK[0]-70,66,105);const t0=T;yield()=>P.in&&lugnt()&&!G.ask&&!G.combo&&!G.kok&&!(P.beast>0)||T-t0>16;if(!P.in||!lugnt()||G.ask||G.combo||G.kok)return yield*retratt(n);
 G.anf=1;m.strid=(m.strid||0)+1;n.strid=1;n.las=1;n.mal=null;n.titta=null;n.vx=n.vz=0;a.tx=a.x;a.ty=a.y;a.lean=0;a.sd=110;st(n,"THROWING_OBJECTS");G.hold++;G.gral=a;
 const ut=yield*begarMote(MOTE.HARDCORE,a,{svar:cl(Math.round(2+mod()*2+(m.strid>2?1:0)),2,5)});
 G.hold=Math.max(0,G.hold-1);if(G.gral===a)G.gral=null;n.strid=0;n.las=0;G.testDrag=null;n.X=a.x-WX;n.Z=(a.y-412)*2.2;n.vx=n.vz=0;a.sd=0;a.tx=a.x;a.ty=a.y;a.ry3=null;a.lean=a.twist=a.hdx=a.look3=0;a.mood=undefined;
 if(n.sak){m.vinst=(m.vinst||0)+1;a.arm="hold";if(SAK[n.sak].stor)a.arm2="hold";return yield*fly_(n)}
 a.item=null;if(ut==="helldog"){m.slag++;a.brand=1;a.glod=1;a.arm=a.arm2="up";say(a,"MIN TRÖJA! DEN ÄR I BOMULL!",{lv:5});chat("small",2);const e=hem(n);st(n,"RETREATING");yield*ga(n,e.X,e.Z,250,26);return bort_(n)}
 if(ut==="perfekt")m.slag++;else m.strunt++;if(!G.closing&&!G.slutar&&!G.over&&Math.random()<.5)return yield*falsk(n);yield*retratt(n)}
/* låtsas gå, väntar tills Roffe börjat laga igen och kommer tillbaka */
function*falsk(n){st(n,"RETREATING");n.ater=1;yield say(n.a,ny("fal",["Okej. Du vann. Hej då.","Jag går hem nu. På riktigt.","Vi säger så. Oavgjort."]));const h=n.X>0?1:-1;yield*ga(n,h*rnd(470,560),rnd(140,240),88,30);st(n,"HIDING");n.titta={X:0,Z:-40};const t0=T;yield()=>T-t0>4&&P.in&&(P.actT>0||G.slots.some(Boolean)||G.ask)||T-t0>15;n.titta=null;if(!lugnt())return yield*retratt(n);st(n,"RETURNING");yield*stold(n)}
/* kapitel 3 tillhör Börje: ingen Rosa från strax före hans scen tills den är över */
const skydd=()=>{const e=G.tl&&G.tl[0];return S.kap===3&&!!(G.borjeEv||e&&e[1]==="borje1"&&G.time>e[0]-14)};
/* hur spänd kön är, 0 till 1. En irriterad kö lockar honom */
const spand=()=>G.queue.reduce((s,c)=>Math.max(s,c.irr||0),0)/100;
/* kunderna ser att Roffe springer iväg */
function lamnad(dt){if(P.in||!G.open||!(n_sak()||P.bar.length||G.kl)){G.utT=0;G.utS=0;return}G.utT=(G.utT||0)+dt;const Q=G.queue.filter(c=>c.psy&&!c.gone&&at(c)&&!(c.sayT>0));if(!Q.length)return;
 if(!G.utS&&G.utT>3.5){G.utS=1;say(Q[0],ny("gar",["Går han nu?","Springer han?","Han lämnade grillen på.","Ska jag… ta själv?","Är det här en del av upplevelsen?"]));reta(Q[0],"ignorera",.4)}
 else if(G.utS===1&&G.utT>20){G.utS=2;const c=Q.reverse().find(c=>c!==(G.order&&G.order.c)&&c.psy.tal<60&&!c.slutar);if(c){say(c,ny("gick",["Han sprang. Jag med.","Jag går till kebaben. Där står de still.","Säg till honom att jag var här."]));S.rep--;run(bye(c))}}}
/* ===== STÖLDEN AV BÖRJES HAMBURGARE ===== */
function*borjes(n){if(G.actors.some(a=>a.id==="borje"))return yield*forbi(n);S.met.borje=1;const b=act("borje",WX+(n.X>0?-560:560),y0(110),{sd:0,item:"burger",arm:"hold"}),B=G.bj=lopare(b,b.x-WX,110);B.acc=240;st(n,"OBSERVING");n.stal=1;till(B,250,112,78);yield*ga(n,430,240,80);n.titta={X:250,Z:112};yield()=>!B.mal;B.titta={X:300,Z:400};b.arm="hold";yield 1.4;
 st(n,"STEALING");yield*ga(n,288,122,120,20);b.item=null;sk("borje").st="AVAILABLE";if(!stjal(n,"borje"))return yield*retratt(n);n.titta=null;b.arm="hold";b.nod=1;run(borjeSpringer(B));yield*fly_(n)}
function*borjeSpringer(B){const b=B.a;tystnad(2.4);yield 1.6;b.nod=0;B.titta=G.nem?{X:G.nem.X,Z:G.nem.Z}:B.titta;yield .9;b.arm=b.arm2="belly";yield .9;b.arm=b.arm2="down";ach("borjes");chat("spring",3);chat("VÄNTA SPRINGER HAN?",1,"BörjeFan");say(b,"Nä.",{lv:4});for(let i=0;i<8;i++)tone(58,.16,"square",.09,40,i*.42);
 B.titta=null;let t=0;const s=sk("borje");while(t<60){yield .12;t+=.12;const n=G.nem;if(G.lag||G.over)break;if(s.st==="RECOVERED"){till(B,PX(),PZ()+(PZ()>330?-44:44),120);if(av(b,PX(),PZ())<70)B.mal=null;continue}
  if(s.st==="DROPPED"){till(B,s.X,s.Z,150);if(pick2(B,s)<30){s.st="AVAILABLE";b.item="burger";b.arm="hold";break}continue}
  if(!n||n.sak!=="borje")break;till(B,n.X,n.Z,Math.min(196,120+t*9));if((t*2.4|0)!==((t-.12)*2.4|0)){noise(.05,120,.35);G.shake=Math.max(G.shake||0,2)}if(t>1&&pick2(B,n)<44&&!(n.ner>0)&&!G.kl){ramla(n,2.4,1);slapp(n);say(b,"Den var min.",{lv:3})}}
 B.mal=null;if(b.item){yield 1.2;yield say(b,"Tack.");toast("Börje åt upp den. Han sa ingenting mer.");S.xp+=60;S.rep+=2;viral(12,"borjes");chat("fred",2);head("Man i rutig väst sprang. Forskare på plats.")}else if(G.bj===B){yield 1;yield say(b,ny("bju",["Jaha.","Den var varm."]))}
 if(!uteSaker().length&&!(G.nem&&G.nem.sak)&&!P.bar.length)malbort();G.bj=null;b.sd=80;b.ry3=null;b.lean=0;yield*bye(b)}
function geBorje(){const i=P.bar.indexOf("borje");if(i<0||!G.bj)return;P.bar.splice(i,1);P.item=P.bar.length?"st_"+P.bar[P.bar.length-1]:null;sk("borje").st="AVAILABLE";G.bj.a.item="burger";G.bj.a.arm="hold"}
/* ===== DRAGKAMPEN ===== */
/* A och D håller balansen, mellanslag på rätt ögonblick ger övertag, F släpper */
function kanTa(){const n=G.nem;return n&&!P.in&&!G.kl&&!(P.fall>0)&&!G.lag&&!n.a.dold&&!n.klar&&/ESCAP|CONFR|STEAL|SEARCH|RECOV|ARGU|PROVO|SABOT|OBSERV|DISTR/.test(n.st)&&av(n.a,PX(),PZ())<66?n:null}
function ta(){const n=kanTa();if(!n)return;if(n.ner>0){if(n.sak){slapp(n);plocka(sista)}return}
 const d=n.X>=PX()?1:-1;let X=(n.X+PX())/2,Z=(n.Z+PZ())/2;for(let i=0;i<14&&!(fri(X-30,Z)&&fri(X+30,Z));i++)Z+=8;const F={m:0,x:0,v:rnd(-.3,.3),on:1,t:0,n:"Dragkamp",kl:1};G.kl={n,d,X,Z,t:0,puls:1.1,g:.25,F};G.fh=F;fhVisa(1);n.g=null;n.mal=null;n.las=1;n.titta=null;n.vx=n.vz=0;if(G.ask&&G.ask.who===PN){G.ask=null;drawAsk()}st(n,"GRAPPLING");for(const k in K)K[k]=false;ach("klinch");chat("klinch",3);noise(.12,300,.5);roffe(ny("kl",["Ge hit!","Släpp!","Nu så, för helvete!"]));say(n.a,"SLÄPP MIG!",{lv:3});if(!sagt.klT){sagt.klT=1;toast("A och D håller balansen. Tryck mellanslag när rutan lyser grön. F släpper.")}}
const pulsNu=()=>{const q=G.kl;return q&&q.puls<.42&&q.puls>0};
function ryck(){const q=G.kl;if(!q||q.ry>0)return;q.ry=.35;if(pulsNu()){q.g+=.2;q.F.v-=q.F.x*1.6;q.puls=rnd(.9,1.6);tone(520,.08,"square",.08);G.shake=4}else{q.g=Math.max(0,q.g-.07);q.F.v+=pick([-1,1])*.55;tone(150,.12,"square",.07)}}
function slutKl(ut){const q=G.kl;if(!q)return;const n=q.n;G.kl=null;G.fh=null;fhVisa(0);n.las=0;P.vack=0;n.a.rock=n.a.lean=0;n.a.arm=n.sak?"hold":"down";n.a.arm2="down";n.a.mood="irr";const m=minne();m.brak++;BUSS.ut("CLINCH_ENDED",{ut:ut||"slapp",sak:n.sak});P.mov=false;
 if(ut==="vinst"){n.X+=q.d*10;ramla(n,2.3,1);if(n.sak){const k=n.sak;slapp(n);plocka(k)}else S.xp+=10;head("Två vuxna män i dragkamp om "+(SAK[m.sist]?SAK[m.sist].n:"ingenting"));viral(8,"klinch");satt(n,efter(n,1))}
 else if(ut==="fall"){ramla(P,1.7,1);ramla(n,2.1);if(n.sak)slapp(n,q.X,q.Z+20);satt(n,efter(n))}
 else if(ut==="los"){P.kx=-q.d*150;P.vack=.45;if(!n.sak)return satt(n,retratt(n,1));say(n.a,"Ha!");n.t0=T;satt(n,fly_(n))}
 else{/* spelaren släppte */P.kx=-q.d*60;if(n.sak){n.t0=T;satt(n,fly_(n))}else satt(n,retratt(n,1))}}
/* efter fallet: sticker, eller tar saken igen om han hinner före */
function*efter(n,tom){st(n,"RECOVERING");yield()=>!(n.ner>0);yield .3;const k=m_sist(),s=k&&sk(k);if(!tom&&s&&s.st==="DROPPED"&&!n.igen&&Math.random()<mod()*.7&&pick2(n,s)<av({x:s.X+WX,y:y0(s.Z)},PX(),PZ())+30){n.igen=1;yield*ga(n,s.X,s.Z,150,18);if(s.st==="DROPPED"&&pick2(n,s)<40){s.st="CARRIED";n.sak=k;n.a.item=k==="borje"||k==="burgare"?"burger":"st_"+k;n.a.arm="hold";say(n.a,"Tack för lånet!");mal(`HÄMTA TILLBAKA ${SAK[k].n.toUpperCase()}`);return yield*fly_(n)}}
 say(n.a,ny("eft",["Det här är inte slut.","Jag hade ändå tänkt lämna den.","Min rygg…","Vi säger ingenting om det här."]));yield 1.2;yield*retratt(n,1)}
let sista=null;const m_sist=()=>minne().sist;
/* knuff med vänster musknapp */
function knuffa(){const n=G.nem;if(P.in||G.kl||P.fall>0||P.knCd>0||P.gomd||G.lag)return;P.knCd=.9;P.knuff=.32;noise(.08,600,.3);if(!n||n.klar||n.a.dold||n.ner>0||av(n.a,PX(),PZ())>78)return;const dx=n.X-PX(),dz=n.Z-PZ(),l=Math.hypot(dx,dz)||1;n.vx+=dx/l*330;n.vz+=dz/l*330;n.vack=.5;G.shake=6;tone(120,.15,"square",.14,60);minne().brak++;if(Math.random()<.45||P.vf>170)ramla(n,1.8,Math.random()<.4);else say(n.a,"Hallå!");if(n.sak&&Math.random()<.6)slapp(n);if(!/ESCAP|CONFR/.test(n.st))satt(n,retratt(n,1));else if(!n.sak)satt(n,efter(n,0));vittne()}
/* ===== REGI: när han dyker upp och vad han gör ===== */
const lugnt=()=>G.open&&!G.hold&&!G.closing&&!G.over&&!G.lag&&!G.slakt&&!(G.hell>0)&&!G.meter&&!G.vittne&&!G.pvag&&!skydd();
const VAD={forbi,titta,kom,prata,sabotage,stold,borjes,anfall,vagnsab,falsk};
function kalla(typ,k){if(G.nem)bort_(G.nem);const p=PX(),e=[...UT].filter(e=>!e.g||Math.abs(e.X-p)>150).sort((a,b)=>Math.abs(b.X-p)-Math.abs(a.X-p)+rnd(-700,700))[0],a=act("pant",e.X+WX,y0(e.Z),{sd:0}),n=G.nem=Object.assign(lopare(a,e.X,e.Z),{st:"ROAMING",typ,sak:null,g:null,w:0});minne().mot++;S.met.pant=1;n.g=VAD[typ](n,k);const L=minne().log;L.push(typ);if(L.length>12)L.shift();return n}
function regi(){const m=minne(),n0=S.kap,L=m.log,W_={forbi:3,titta:3};if(n0>1){W_.kom=1.6;W_.prata=2.2*(1+.5*spand());W_.sabotage=G.los.some(l=>!l.ne)?2.2:0;const ute=uteSaker().length+P.bar.length;W_.stold=(G.stN||0)<(n0>3?3:2)&&!ute&&T-(G.stT||-999)>110?(n0>2?4.4:3.2)*(.6+mod())*(distr()?1.5:1)*(publik()?1.25:1)*(1+.4*spand()):0;if(n0===2&&!(G.stN>0)&&G.time>22.4*60&&!ute)W_.stold=30;if(n0>3&&!G.anf&&P.in&&!ute)W_.anfall=(G.time>23*60?16:4)*(1+spand())}
 if(n0>2&&!G.sedd.borjes&&borjeKlar()&&!G.actors.some(a=>a.id==="borje")&&!uteSaker().length)W_.borjes=n0===4?4:1.4;
 for(const k of L.slice(-2))if(W_[k]&&W_[k]<30)W_[k]*=.25;let s=0;for(const k in W_)s+=W_[k];let r=Math.random()*s;for(const k in W_){r-=W_[k];if(r<=0){if(k==="borjes")G.sedd.borjes=1;return kalla(k)}}}
/* ===== VARJE BILDRUTA ===== */
let gl_=null;
function tick_(dt){const n=G.nem,q=G.kl;if(G.tystT>0){G.tystT-=dt;if(G.tystT<=0)G.hush=false}if(q&&(G.lag||G.over||G.slakt))slutKl("");
 for(const l of G.los)l.u+=((l.ne?1:0)-l.u)*Math.min(1,dt*(l.ne?9:6));for(const h of G.hal)h.t-=dt;if(G.hal.length&&G.hal[0].t<0)G.hal.shift();
 for(const k of["knuff","knCd","vack","block","hopp"])if(P[k]>0)P[k]-=dt;if(P.fall>0){P.fall-=dt;P.mov=false}
 if(P.kx&&!P.in&&!q){const X=PX()+P.kx*dt;if(fri(X,PZ()))P.x=X+WX;P.kx*=Math.exp(-7*dt);if(Math.abs(P.kx)<8)P.kx=0}
 /* det som ligger omkull gör lite skada, inte mer */
 if(P.in&&P.bar.length)lamna();lamnad(dt);
 if(!n){if(lugnt()&&!last()){G.nemCd-=dt;if(G.nemCd<=0){if(andrum())G.nemCd=6;else{G.nemCd=20;regi()}}}}
 else if(n.strid){/* striden äger honom */if(n.g){if(typeof n.w==="number"){n.w-=dt;if(n.w<=0)steg(n)}else if(n.w())steg(n)}}
 else{sista=n.sak||sista;if(skydd()&&!n.stop&&!n.sak&&!q&&!(n.ner>0)&&!n.klar){n.stop=1;satt(n,retratt(n,1))}if(G.hold&&!n.stop&&!n.sak&&!q&&!(n.ner>0)&&/ROAM|OBSERV|HIDING|APPROACH|DISTR|SEARCH/.test(n.st)&&!n.klar){n.stop=1;satt(n,retratt(n))}
  if(!lugnt()&&!n.stop&&!q&&(G.lag||G.closing||G.over||G.slakt||G.meter)){n.stop=1;if(n.sak)undan(n);else satt(n,retratt(n,1))}
  if(G.nem===n&&!q){if(G.slakt&&!G.smack&&!n.skr&&n.a){n.skr=1;say(n.a,"AAAAH!",{lv:4})}if(!G.smack||G.smack.c!==n.a){if(n.las!==1)ror(n,dt)}if(n.g&&!(n.ner>0&&n.st!=="RECOVERING"&&n.st!=="PROVOKING"&&n.st!=="ARGUING")){if(typeof n.w==="number"){n.w-=dt;if(n.w<=0)steg(n)}else if(n.w())steg(n)}}}
 if(G.bj)ror(G.bj,dt);if(G.kl)kamp(dt);
 /* halkar på sås och snubblar på trottoarkanten i språng */
 if(!P.in&&!G.kl&&!(P.fall>0)&&!(P.hopp>0)&&!P.gomd&&P.mov&&P.vf>170){const X=PX(),Z=PZ(),h=G.hal.find(h=>h.t<27.2&&Math.hypot(h.X-X,h.Z-Z)<24);if(h){h.t=0;G.hal=G.hal.filter(o=>o!==h);ramla(P,1.7,1);roffe("SÅS!")}else if(gl_!==null&&(gl_<-150)!==(Z<-150)&&Math.random()<.16){ramla(P,1.3);roffe("Kanten!")}else{const l=G.los.find(l=>!l.ne&&Math.hypot(l.X-X,l.Z-Z)<19);if(l){valt(l);P.vack=.3;P.ork=Math.max(0,P.ork-.2)}}gl_=Z}else if(!P.in)gl_=PZ();
 /* kapad sändning */
 const kap=!!(G.nem&&G.nem.sak==="strom"&&LIVE.pa());if(kap!==G.kap){G.kap=kap;$("chat").classList.toggle("kap",kap);if(!kap&&PIP&&PIP.kap)pipSlut()}if(kap&&!PIP&&!window.TEST){pip([{w:"pant",z:44,dy:-1,bg:"gata",ry:.12,mood:"glad",tyst:1,sk:1,ro:.05,t:ny("live",["Hej allihop. Ny ledning.","Gubben är efter oss. Titta.","Gilla och prenumerera!","Hur vänder man på kameran?","Det här är hans batteri."])},{w:"roffe",z:66,dy:-9,bg:"gata",mood:"rasande",arm:"up",arm2:"up",sk:1,tyst:1,ro:-.07,d:2.4}]);if(PIP)PIP.kap=1}if(kap&&Math.random()<dt*.5)chat("kapad",1)}
function steg(n){const r=n.g.next();if(G.nem!==n)return;if(r.done){if(!n.klar)bort_(n)}else n.w=r.value??0}
function kamp(dt){const q=G.kl,n=q.n,F=q.F;q.t+=dt;q.ry-=dt;q.puls-=dt;if(q.puls<=0){q.puls=rnd(1,1.7);q.g=Math.max(0,q.g-.03)}F.t+=dt;const inn=(K.right?1:0)-(K.left?1:0);F.v+=(F.x*1.3+Math.sin(F.t*2.1+1)*.55+Math.sin(F.t*3.7)*.35+inn*3.3)*dt;F.v*=Math.exp(-1.2*dt);F.x+=F.v*dt;F.ute=Math.abs(F.x)>.42;q.g=cl(q.g+dt*(F.ute?-.05:.035),0,1.05);F.m=q.g*100
 fhRita(F);$("fh").classList.toggle("nu",!!pulsNu());const s=Math.sin(q.t*7)*2;q.X+=(F.x*16-(q.ox||0))*Math.min(1,dt*5);q.ox=(q.ox||0)+(F.x*16-(q.ox||0))*Math.min(1,dt*5);const e_=q.t<.4?Math.min(1,dt*13):1,mj=(a,b)=>a+(b-a)*e_;P.x=mj(P.x,WX+q.X-q.d*27);P.y=mj(P.y,y0(q.Z));n.X=mj(n.X,q.X+q.d*27);n.Z=mj(n.Z,q.Z);n.a.x=n.X+WX;n.a.y=y0(n.Z);n.a.tx=n.a.x;n.a.ty=n.a.y;n.a.ry3=-q.d*Math.PI/2;n.a.arm=n.a.arm2="klinch";n.a.mood="arg";n.a.lean=.13+(q.ry>0?.08:0);n.a.rock=q.d*F.x*.26+s*.008;P.mov=false;
 if(Math.abs(F.x)>=1)return slutKl("fall");if(q.g>=1)return slutKl("vinst");
 else if(q.t>14)slutKl(Math.random()<.5?"los":"fall")}
/* ===== KOPPLINGAR ===== */
function reset_(){for(const k in SAK){const s=sk(k);if(s.st==="CARRIED"||s.st==="STOLEN")s.st=SAK[k].mat?"AVAILABLE":"DROPPED";if(s.st==="DROPPED"&&SAK[k].mat)s.st="AVAILABLE";if(s.st==="DROPPED"){if(s.X===undefined||!fri(s.X,s.Z)){s.X=GOMST[0].X;s.Z=GOMST[0].Z}s.gomt=2}else s.st="AVAILABLE"}
 Object.assign(G,{nem:null,kl:null,bj:null,los:nyLos(),hal:[],nmis:null,nemCd:S.kap>1?rnd(24,40):rnd(40,70),stN:0,stT:-999,tystT:0,kap:false,hand:0,anf:0,utT:0,utS:0});Object.assign(P,{bar:[],fall:0,knuff:0,knCd:0,vack:0,block:0,hopp:0,ork:1,kx:0,vf:0,item:null});gl_=null;if($("liv")){$("chat").classList.remove("kap")}if(!finns("ketchup"))G.ket=0}
/* innan kvällen sparas: det han bär göms, det du bär läggs på plats */
function natt(){const n=G.nem;if(G.kl)slutKl("");if(n&&n.sak){const k=n.sak,s=sk(k);if(SAK[k].mat)s.st="AVAILABLE";else{const p=pick(GOMST);s.st="DROPPED";s.X=p.X;s.Z=p.Z;s.gomt=2}n.sak=null}if(P.bar.length){for(const k of P.bar){if(k==="korv")S.stock.korv+=sk(k).n||0;sk(k).st="AVAILABLE"}P.bar=[];P.item=null}for(const k in SAK)if(FINNS.includes(sk(k).st))sk(k).st="AVAILABLE";if(G.nem){kill(G.nem.a);G.nem=null}}
/* vad E gör */
function nara_(){if(P.fall>0)return null;if(G.kl)return document.body.classList.contains("touch")?{k:"␣",n:"Ryck till",f:ryck}:null;if(G.lag||P.gomd)return;const X=PX(),Z=PZ();for(const k in SAK){const s=sk(k);if(s.st==="DROPPED"&&Math.hypot(s.X-X,s.Z-Z)<48)return{n:"Ta upp "+SAK[k].n,f(){plocka(k)}}}
 if(P.bar.includes("borje")&&G.bj&&av(G.bj.a,X,Z)<95)return{n:"Ge Börje hamburgaren",f:geBorje};const n=kanTa();if(n)return{k:"F",n:n.ner>0&&n.sak?"Ta tillbaka den":"Ta tag i honom",f:ta};
 const l=G.los.find(l=>l.ne&&Math.hypot(l.X-X,l.Z-Z)<46);if(l)return{n:{tavla:"Res upp skylten",stol:"Res upp stolen",korg:"Res upp papperskorgen",back:"Stapla brödbacken",muggar:"Plocka ihop muggarna",kartong:"Stapla kartongerna",vimpel:"Häng upp korvskylten"}[l.k],f(){l.ne=0;l.X=l.x0;l.Z=l.z0;S.xp+=5;if(l.k==="korg")S.rep++;noise(.1,900,.2);tone(300,.08,"triangle",.07)}}}
function tangent(c,e){if(G.kl){if(c==="f"){slutKl("");return true}if(e.code==="Space"){ryck();return true}return/^[a-z1-9]$/.test(c)&&!"ad".includes(c)}if(P.fall>0)return e.code==="Space"||c==="e"||c==="f";if(c==="f"&&kanTa()){ta();return true}if(e.code==="Space"){hoppa();return true}return false}
function hoppa(){if(P.in||P.hopp>0||P.fall>0||P.gomd||G.kl||P.lock)return;P.hopp=.55;P.ork=Math.max(0,P.ork-.08);tone(260,.14,"triangle",.07,430)}
function mus(b){if(P.in||mode!=="spel"||G.ask||G.lag)return false;if(b===2){P.block=.6;tone(210,.06,"square",.04);return true}if(b===0){if(G.kl)ryck();else if(G.nem&&!G.nem.a.dold&&av(G.nem.a,PX(),PZ())<150)knuffa();else return false;return true}return false}
/* fart i språng: orken tar slut under en jakt */
function fart(dt,ror_){const j=G.nem&&/ESCAP|HIDING/.test(G.nem.st),spr=(K.shift||K.touch)&&ror_;if(!j||!spr)P.ork=Math.min(1,P.ork+dt/(ror_?6:3.5));else P.ork=Math.max(0,P.ork-dt/7.5);if(P.ork<=.02)P.matt=1;if(P.ork>.3)P.matt=0;const v=(spr?(j&&P.matt?172:235):145)*(P.vack>0?.45:1)*(P.bar.some(k=>SAK[k].stor)?.9:1);P.vf=ror_?(P.vf||0)+(v-(P.vf||0))*Math.min(1,dt*7):0;return P.vf}
/* Roffes kropp när han ramlar, brottas, knuffas, blockerar eller hoppar */
function kropp(){if(P.in)return null;const q=G.kl;if(q)return{arm:"klinch",arm2:"klinch",lean:.15+(q.ry>0?.1:0),rock:-q.d*q.F.x*.26,ry:q.d*Math.PI/2,mood:"rasande"};if(P.fall>0){const o={};fallpos(o,P.fall0-P.fall,P.fall);o.mood=P.fall0-P.fall>.6?"ledsen":"arg";return o}
 const n_=G.nem,mot=n_&&av(n_.a,PX(),PZ())<200?Math.atan2(n_.X-PX(),n_.Z-PZ()):null;if(P.block>0)return{ry:P.mov?null:mot,arm:"block",arm2:"block",lean:-.06,mov:P.mov};if(P.knuff>0)return{ry:mot,arm:"knuff",arm2:"knuff",h:1,lean:.22,mov:P.mov};if(P.hopp>0)return{arm:"up",arm2:"up",dy:Math.sin(P.hopp/.55*3.14)*24,mov:P.mov};if(P.bar.some(k=>SAK[k].stor))return{arm:"hold",arm2:"hold",mov:P.mov,item:P.item,lean:.05};return null}
const pil=()=>{const L=[],n=G.nem;if(n&&n.sak&&!n.a.dold&&!G.kl)L.push({x:n.a.x,h:176,Z:n.Z,c:"#ff6fb0"});for(const k in SAK){const s=sk(k);if(s.st==="DROPPED"&&s.gomt!==1)L.push({x:s.X+WX,h:40,Z:s.Z,c:"#f0c869"})}return L};
/* det som saknas kan köpas nytt hos Grossen */
const kop=()=>Object.keys(SAK).filter(k=>SAK[k].p&&sk(k).st==="DROPPED").map(k=>({k,n:SAK[k].n,p:SAK[k].p}));
const verktyg=k=>finns(k==="korv"?"tang":"spade");
/* spelarens steg: glider längs väggar, stannar vid stolar om man går */
const ga2=(X,Z,nx,nz)=>{if(!fri(X,Z))return[nx,Math.max(nz,Z)>26?nz:Z+2];const st_=(a,b)=>!fri(a,b)||b<-200&&b<Z&&b>-250&&!GR.some(g=>a>g[0]-WX+15&&a<g[1]-WX-15)||P.vf<170&&G.los.some(l=>{const d=Math.hypot(l.X-a,l.Z-b);return d<17&&d<Math.hypot(l.X-X,l.Z-Z)});if(st_(nx,Z))nx=X;if(st_(nx,nz))nz=Z;return[nx,nz]};
/* nästa punkt på vägen för andra som jagar, till exempel polisen */
const vag=(a,b)=>{const p={X:a.x-WX,Z:(a.y-412)*2.2},m={X:b.x-WX,Z:(b.y-412)*2.2},w=hitta(p,m),v=w.find(q=>pick2(q,p)>14)||m;return{x:v.X+WX,y:y0(v.Z)}};
return{/* sk är köskylten och gas gasolflaskan, om de är köpta */vagnMatt(x,b,s,sk,gas){HINDER[0][0]=x;HINDER[0][2]=b;HINDER[1][0]=s;HINDER[2]=sk==null?[x,-60,1,1]:[sk,-26,7,7];HINDER[3]=gas==null?[x,-60,1,1]:[gas,-22,10,10];RUT=null},SAK,LOS,ga2,vag,sk,finns,status,minne,mod,fri,hitta,tick:tick_,reset:reset_,natt,nara:nara_,tangent,mus,fart,kropp,pil,kop,ersatt,kanByta,justera,verktyg,kalla,ta,ryck,knuffa,plocka,slapp,stjal,slutKl,pulsNu,uteSaker,valt,ramla,PN,ZB,akt:()=>!!(G.nem&&(G.nem.sak||G.kl||/ESCAP|CONFR|GRAPP|STEAL|THROW/.test(G.nem.st))),valj:valjN,skydd,kanAnf,regi,
 /* läget som andra system ser: COOLDOWN när han inte är här, DROPPING_OBJECT just när han tappat något */
 lage:()=>!G.nem?"COOLDOWN":uteSaker().some(k=>T-sk(k).t<1&&!sk(k).gomt)?"DROPPING_OBJECT":G.nem.st}})();
